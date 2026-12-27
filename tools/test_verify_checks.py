"""Self-test for the targeted OOP checks in tools/verify.py (SPEC-004 / SPEC-005).

Run:  python3 tools/test_verify_checks.py
Fixtures are written under temp/oop-fixtures/ (git-ignored).

Scope under test, per SPEC-004/005 and the review findings:

  * unsafe ``assertRaises(..., msg=...)`` call form, including the three
    escape paths found in review (compound-statement header on the same line,
    prose quoted in a docstring, wrapped ``with`` header);
  * declared-ABC consistency, including quoted metadata tokens and abc imports
    that appear only inside docstrings;
  * no blanket ABC rule: Family-080-style metadata and procedural problems stay
    clean.
"""
import os
import re
import shutil
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))

import verify  # noqa: E402

FIX = os.path.join(REPO, "temp", "oop-fixtures")
shutil.rmtree(FIX, ignore_errors=True)
os.makedirs(FIX)

results = []


def check(name, actual, expected):
    ok = actual == expected
    results.append(ok)
    print("%s %s\n     actual=%r\n     expect=%r" % (
        "ok  " if ok else "FAIL", name, actual, expected))


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


# --- assertRaises safety -----------------------------------------------------

unsafe = os.path.join(FIX, "unsafe", "tests.py")
write(unsafe, (
    "import unittest\n"
    "class T(unittest.TestCase):\n"
    "    def test_a(self):\n"
    "        self.assertRaises(TypeError, Sensor, msg=\"doc text\")\n"
))
issues = verify._unsafe_assertraises(unsafe)
check("unsafe call form flagged", len(issues), 1)
check("unsafe line number", issues[0][0] if issues else None, 4)

safe = os.path.join(FIX, "safe", "tests.py")
write(safe, (
    "import unittest\n"
    "class T(unittest.TestCase):\n"
    "    def test_a(self):\n"
    "        self.assertRaises(TypeError, Sensor)\n"
    "    def test_b(self):\n"
    "        with self.assertRaises(TypeError, msg=\"doc text\"):\n"
    "            Sensor()\n"
))
check("safe forms not flagged", verify._unsafe_assertraises(safe), [])

multiline = os.path.join(FIX, "multiline", "tests.py")
write(multiline, (
    "class T(unittest.TestCase):\n"
    "    def test_a(self):\n"
    "        self.assertRaises(\n"
    "            TypeError,\n"
    "            Sensor,\n"
    "            msg=\"doc text\",\n"
    "        )\n"
))
check("multiline unsafe call flagged",
      len(verify._unsafe_assertraises(multiline)), 1)

# Escape path 1: a plain call written on the same line as a compound-statement
# header. The old line-scoped "with" exemption let this through.
compound = os.path.join(FIX, "compound_header", "tests.py")
write(compound, (
    "class T(unittest.TestCase):\n"
    "    def test_a(self):\n"
    "        with open(\"f.json\") as fh: self.assertRaises(\n"
    "            TypeError, Sensor, msg=\"doc text\")\n"
))
check("call after compound header flagged",
      [n for n, _ in verify._unsafe_assertraises(compound)], [3])

# Escape path 2: prose quoted in a tests.py docstring is not a test.
prose = os.path.join(FIX, "prose_docstring", "tests.py")
write(prose, (
    "class T(unittest.TestCase):\n"
    "    \"\"\"Never write: self.assertRaises(TypeError, Sensor, msg=\"x\")\"\"\"\n"
    "    def test_a(self):\n"
    "        self.assertRaises(TypeError, Sensor)\n"
))
check("docstring prose not flagged", verify._unsafe_assertraises(prose), [])

# A with-header wrapped over lines is still the context-manager form.
wrapped_with = os.path.join(FIX, "wrapped_with", "tests.py")
write(wrapped_with, (
    "class T(unittest.TestCase):\n"
    "    def test_a(self):\n"
    "        with mock.patch(\n"
    "            \"x\"\n"
    "        ), self.assertRaises(TypeError, msg=\"doc text\"):\n"
    "            pass\n"
))
check("wrapped with-header exempt",
      verify._unsafe_assertraises(wrapped_with), [])

# A real call in the body of a with-statement is still flagged.
with_body = os.path.join(FIX, "with_body", "tests.py")
write(with_body, (
    "class T(unittest.TestCase):\n"
    "    def test_a(self):\n"
    "        with open(\"f.json\") as fh:\n"
    "            self.assertRaises(TypeError, Sensor, msg=\"doc text\")\n"
))
check("call in with-body flagged",
      [n for n, _ in verify._unsafe_assertraises(with_body)], [4])

# --- _code_only (prose stripping) --------------------------------------------

check("_code_only removes docstring import",
      verify.ABC_IMPORT_RE.search(
          verify._code_only("def f():\n    '''from abc import ABC'''\n")),
      None)
check("_code_only keeps real import",
      bool(verify.ABC_IMPORT_RE.search(
          verify._code_only("from abc import ABC\n"))), True)
check("_code_only keeps msg keyword",
      bool(re.search(r"\bmsg\s*=", verify._code_only('x = f(msg="y")'))), True)

# --- declared-ABC consistency ------------------------------------------------

def fixture(name, metadata, starter, solution, tests):
    path = os.path.join(FIX, name)
    write(os.path.join(path, "metadata.yml"), metadata)
    write(os.path.join(path, "starter.py"), starter)
    write(os.path.join(path, "solution.py"), solution)
    write(os.path.join(path, "tests.py"), tests)
    return path


META_ABC = ("title: X\nconcepts:\n  - ABC\n  - inheritance\n")
META_ABC_QUOTED = ("title: X\nconcepts:\n  - \"abc module\"\n")
META_ABSTRACTION = ("title: Shapes\nconcepts:\n  - abstraction\n"
                    "  - abstract methods\n")
NO_IMPORT = "class A:\n    pass\n"
WITH_IMPORT = "from abc import ABC, abstractmethod\n\nclass A(ABC):\n    pass\n"
DOCSTRING_IMPORT = ("\"\"\"Example: from abc import ABC, abstractmethod\"\"\"\n"
                    "class A:\n    pass\n")
TESTS_PLAIN = "import unittest\nclass T(unittest.TestCase):\n    pass\n"
TESTS_ABSTRACT = ("import unittest\n"
                  "class T(unittest.TestCase):\n"
                  "    def test_refuses(self):\n"
                  "        self.assertRaises(TypeError, A)\n")

p = fixture("declared_no_import", META_ABC, NO_IMPORT, NO_IMPORT, TESTS_PLAIN)
failures, notes = verify._check_abc_consistency(p)
check("metadata-declared ABC without import fails", len(failures), 1)

# Escape path 3: a quoted YAML concept token must still declare an ABC.
p = fixture("declared_quoted_no_import", META_ABC_QUOTED, NO_IMPORT,
            NO_IMPORT, TESTS_PLAIN)
failures, notes = verify._check_abc_consistency(p)
check("quoted metadata token without import fails", len(failures), 1)

p = fixture("family080_style", META_ABSTRACTION, NO_IMPORT, NO_IMPORT,
            TESTS_PLAIN)
failures, notes = verify._check_abc_consistency(p)
check("abstraction-only metadata does not fail", failures, [])
check("abstraction-only metadata produces no note", notes, [])

p = fixture("scaffold_no_assert", META_ABC, WITH_IMPORT, WITH_IMPORT,
            TESTS_PLAIN)
failures, notes = verify._check_abc_consistency(p)
check("scaffold with import passes", failures, [])
check("scaffold without abstract assertion notes", len(notes), 1)

p = fixture("scaffold_with_assert", META_ABC, WITH_IMPORT, WITH_IMPORT,
            TESTS_ABSTRACT)
failures, notes = verify._check_abc_consistency(p)
check("scaffold with abstract assertion: no note", (failures, notes), ([], []))

p = fixture("tests_read_abstractmethods", META_ABSTRACTION, NO_IMPORT,
            NO_IMPORT, "def t():\n    return A.__abstractmethods__\n")
failures, notes = verify._check_abc_consistency(p)
check("__abstractmethods__ without import fails", len(failures), 1)

# Escape path 4: an abc import quoted only in a docstring is not an import.
p = fixture("docstring_only_import", META_ABC, DOCSTRING_IMPORT,
            DOCSTRING_IMPORT, TESTS_ABSTRACT)
failures, notes = verify._check_abc_consistency(p)
check("docstring-only abc import fails", len(failures), 1)

# --- existing assessments stay clean -----------------------------------------

real = os.path.join(REPO, "Family-080-Abstraction", "01-Shapes")
failures, notes = verify._check_abc_consistency(real)
check("Family 080 Shapes untouched", (failures, notes), ([], []))
check("Family 080 Shapes tests clean",
      verify._unsafe_assertraises(os.path.join(real, "tests.py")), [])

passed = sum(results)
print("\n%d/%d checks passed" % (passed, len(results)))
sys.exit(0 if passed == len(results) else 1)
