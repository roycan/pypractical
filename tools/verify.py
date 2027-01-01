#!/usr/bin/env python3
"""Verification gates for PyPractical.

Usage:
    python3 tools/verify.py renumber      Gate R: structure + stale-reference audit after
                                          the x10 family renumbering.
    python3 tools/verify.py family DIR    Gate P: one problem folder -- unit tests, worked
                                          example lint, and (for Family-055 problems) the
                                          broken-solution matrix.
    python3 tools/verify.py all           Gate ALL: Gate P for every problem folder in the
                                          repo, then a summary.

Every gate exits 0 only when all checks pass. The broken-solution matrix copies a
problem folder under temp/verify-work/ (git-ignored) and never touches the real
files; the copy is deleted afterwards.

Gate P also runs two targeted OOP checks (SPEC-004 / SPEC-005), neither of which
is a blanket rule:

  * unsafe ``assertRaises(..., msg=...)`` in the call form -- that form forwards
    ``msg`` to the callable, so the assertion passes against wrong solutions;
  * declared-ABC consistency -- a problem that declares an ABC (metadata concept
    token, an ``abc`` import, or an ``__abstractmethods__`` assertion) must
    actually import the ``abc`` module.

Procedural assessments are untouched, and no problem is required to use ABCs.

Family numbering convention checked by Gate R:
    folder style   Family-050-Inheritance        (3 digits, zero padded)
    prose style    Family 050                    (3 digits, zero padded)
Any other Family number width (e.g. "Family 5", "Family 05", "Family 50") is
reported as a stale or unpadded reference.
"""

import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tokenize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_examples import extract_example_section, extract_expected, normalize

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMP_WORK = os.path.join(REPO_ROOT, "temp", "verify-work")

VALID_FAMILY_NUMBERS = {10, 20, 30, 40, 50, 55, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200}

EXPECTED_FOLDERS = [
    "Family-010-Minimum-Cost",
    "Family-020-Intro-OOP",
    "Family-030-Classes-and-Objects",
    "Family-040-Encapsulation",
    "Family-050-Inheritance",
    "Family-055-Encapsulation-Inheritance",
    "Family-060-Method-Overriding",
    "Family-070-Polymorphism",
    "Family-080-Abstraction",
    "Family-090-Relationships-Association",
    "Family-100-Relationships-Composition",
    "Family-110-Relationships-Dependency",
    "Family-120-Relationships-Aggregation",
    "Family-130-SOLID-Single-Responsibility",
    "Family-140-Class-Based-Collection-Filtering",
    "Family-150-Class-Based-Collection-Cleaning",
    "Family-160-Class-Based-Collection-Grouping",
    "Family-170-Structured-Text-Parsing",
    "Family-180-UML-Based-Class-Implementation",
    "Family-190-OOP-From-Scratch-Bridge",
    "Family-200-UML-to-Python-Implementation",
]

OLD_FOLDERS = [
    "Family-01-Minimum-Cost",
    "Family-02-Intro-OOP",
    "Family-03-Classes-and-Objects",
    "Family-04-Encapsulation",
    "Family-05-Inheritance",
    "Family-06-Method-Overriding",
    "Family-07-Polymorphism",
    "Family-08-Abstraction",
    "Family-09-Relationships-Association",
    "Family-10-Relationships-Composition",
    "Family-11-Relationships-Dependency",
    "Family-12-Relationships-Aggregation",
    "Family-13-SOLID-Single-Responsibility",
]

SCAN_SKIP_DIRS = {"plans", ".git", "temp", "__pycache__", "pics"}
# Files skipped by the stale-reference scan because they intentionally encode
# old family names: CHANGELOG history, and the tools that carry the mapping.
SCAN_SKIP_FILES = {"08-CHANGELOG.md", "verify.py", "renumber_refs.py"}

DELIVERABLES = ["problem.md", "starter.py", "solution.py", "tests.py",
                "teacher_notes.md", "metadata.yml"]


# --- Broken-solution matrix (Family-055 integration family) -------------------
# Each mutation simulates one classic student mistake in solution.py. The gate
# asserts that the named test then FAILS -- proving that test really guards
# its concept. "expected_fails" maps mutation name -> test method name.

def _mutate_drop_inheritance(text, spec):
    """Remove the '(Parent)' part of the child class statement."""
    pattern = r"class\s+%s\s*\(\s*%s\s*\)\s*:" % (re.escape(spec["child"]),
                                                  re.escape(spec["parent"]))
    new_text, count = re.subn(pattern, "class %s():" % spec["child"], text)
    return new_text if count else None


def _mutate_drop_super(text, spec):
    """Delete the super().__init__(...) call."""
    pattern = r"^[ \t]*super\(\)\.__init__\([^\n]*\)[ \t]*\r?\n"
    new_text, count = re.subn(pattern, "", text, flags=re.MULTILINE)
    return new_text if count else None


def _mutate_make_public(text, spec):
    """Turn the protected _attr into a public attr everywhere."""
    attr = "_" + spec["int_attr"]
    pattern = r"(?<![A-Za-z0-9])" + re.escape(attr)
    new_text, count = re.subn(pattern, spec["int_attr"], text)
    return new_text if count else None


def _mutate_boundary(text, spec):
    """Use '< 0' instead of '<= 0', letting zero slip past validation."""
    new_text, count = re.subn(r"<=\s*0", "< 0", text)
    return new_text if count else None


def _mutate_relational_boundary(text, spec):
    """Rewrite the relational bound '<=' against the parent field to '<'.

    Applies to non-isomorphic practice extensions whose validation compares a
    proposed value with inherited parent state (e.g. '<= self.max_speed');
    moving the boundary to '<' wrongly rejects the equal-to-maximum case.
    """
    new_text, count = re.subn(r"<=\s*self\.", "< self.", text)
    return new_text if count else None


def _mutate_no_property(text, spec):
    """Drop the property machinery: remove the '@property' and '@x.setter' lines.

    Applies to the isomorphic exam variants (01-04), whose encapsulation half
    exposes the protected value through a @property getter and a @x.setter.
    Removing only '@property' would leave '@x.setter' with no property to attach
    to (an AttributeError at class-definition time), so both decorators go: the
    getter and setter become plain methods, the value is no longer exposed as an
    attribute, and the protected backing field is never set.
    """
    new_text, count = re.subn(r"^[ \t]*@property[ \t]*\r?\n", "", text,
                              flags=re.MULTILINE)
    if not count:
        return None
    new_text, count = re.subn(r"^[ \t]*@\w+\.setter[ \t]*\r?\n", "", new_text,
                              flags=re.MULTILINE)
    return new_text if count else None


def _mutate_setter_no_validate(text, spec):
    """Force the setter's guard to never trigger, so it stores invalid values.

    Applies to the isomorphic exam variants (01-04), whose setter is the single
    validation point. Disabling the guard lets a zero or negative value through
    both at construction and on a later assignment.
    """
    new_text, count = re.subn(r"if\s+\w+\s*<=\s*0\s*:", "if False:", text)
    return new_text if count else None


MUTATIONS = {
    "drop_inheritance": _mutate_drop_inheritance,
    "drop_super": _mutate_drop_super,
    "make_public": _mutate_make_public,
    "no_property": _mutate_no_property,
    "setter_no_validate": _mutate_setter_no_validate,
    "boundary": _mutate_boundary,
    "relational_boundary": _mutate_relational_boundary,
}

# The five mutations shared by the isomorphic exam variants (01-04). Specs
# without a "mutations" key run exactly this set, so adding a new mutation to
# MUTATIONS never changes what existing specs are checked against. "make_public"
# is deliberately NOT in this set: renaming the protected backing field to the
# property name makes the getter recurse, so it is used only by 05-Race-Car,
# which still exposes its value through a plain getter method.
DEFAULT_MUTATIONS = ["drop_inheritance", "drop_super", "no_property",
                     "setter_no_validate", "boundary"]

MATRIX_SPECS = {
    "01-Library-Book": {
        "child": "Book", "parent": "Publication", "int_attr": "number_of_pages",
        "expected_fails": {
            "drop_inheritance": "test_book_is_subclass_of_publication",
            "drop_super": "test_book_inherits_title_via_super",
            "no_property": "test_value_stored_in_protected_attribute",
            "setter_no_validate": "test_post_construction_update_validates",
            "boundary": "test_zero_pages_prints_warning",
        },
    },
    "02-Video-Game-Edition": {
        "child": "DeluxeEdition", "parent": "Game", "int_attr": "bonus_levels",
        "expected_fails": {
            "drop_inheritance": "test_deluxe_edition_is_subclass_of_game",
            "drop_super": "test_deluxe_edition_inherits_title_via_super",
            "no_property": "test_value_stored_in_protected_attribute",
            "setter_no_validate": "test_post_construction_update_validates",
            "boundary": "test_zero_bonus_levels_prints_warning",
        },
    },
    "03-Streaming-Account": {
        "child": "PremiumAccount", "parent": "Account", "int_attr": "max_screens",
        "expected_fails": {
            "drop_inheritance": "test_premium_account_is_subclass_of_account",
            "drop_super": "test_premium_account_inherits_email_via_super",
            "no_property": "test_value_stored_in_protected_attribute",
            "setter_no_validate": "test_post_construction_update_validates",
            "boundary": "test_zero_screens_prints_warning",
        },
    },
    "04-Sports-Captain": {
        "child": "Captain", "parent": "Member", "int_attr": "trophies_won",
        "expected_fails": {
            "drop_inheritance": "test_captain_is_subclass_of_member",
            "drop_super": "test_captain_inherits_name_via_super",
            "no_property": "test_value_stored_in_protected_attribute",
            "setter_no_validate": "test_post_construction_update_validates",
            "boundary": "test_zero_trophies_prints_warning",
        },
    },
    "05-Race-Car": {
        "child": "Racer", "parent": "Vehicle", "int_attr": "top_speed",
        "mutations": ["drop_inheritance", "drop_super", "make_public",
                      "relational_boundary"],
        "expected_fails": {
            "drop_inheritance": "test_racer_is_subclass_of_vehicle",
            "drop_super": "test_racer_inherits_name_via_super",
            "make_public": "test_value_stored_in_protected_attribute",
            "relational_boundary": "test_top_speed_equal_to_max_is_valid",
        },
    },
}


# --- Helpers -----------------------------------------------------------------

def _read_text(path):
    """Return the file's text, or None when it is not UTF-8 text."""
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except (UnicodeDecodeError, OSError):
        return None


def _iter_scan_files():
    """Yield living text files that are scanned for stale references."""
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        dirnames[:] = [d for d in dirnames if d not in SCAN_SKIP_DIRS]
        for name in sorted(filenames):
            if name in SCAN_SKIP_FILES:
                continue
            path = os.path.join(dirpath, name)
            if _read_text(path) is not None:
                yield os.path.relpath(path, REPO_ROOT)


def _run_unittest(workdir, verbose=False):
    """Run 'python3 -m unittest tests' inside workdir; return the CompletedProcess."""
    args = [sys.executable, "-m", "unittest", "tests"]
    if verbose:
        args.append("-v")
    return subprocess.run(args, cwd=workdir, capture_output=True, text=True)


def _unittest_summary(result):
    """Return (ran_count_or_None, passed_bool, failed_test_names)."""
    output = result.stdout + result.stderr
    match = re.search(r"Ran (\d+) tests?", output)
    ran = int(match.group(1)) if match else None
    passed = result.returncode == 0 and re.search(r"^OK", output, re.MULTILINE) is not None
    failed_names = re.findall(r"^(?:FAIL|ERROR): (\S+)", output, re.MULTILINE)
    return ran, passed, failed_names


# --- Targeted OOP checks (SPEC-004 / SPEC-005) -------------------------------
# Neither check is a blanket rule. Procedural assessments are unaffected, and no
# problem is required to use ABCs: only problems that DECLARE an ABC are held to
# the abc-module rule.

# Metadata concept tokens that declare an ABC assessment. Deliberately narrow:
# Family-080 declares "abstraction" / "abstract methods" while still using
# NotImplementedError, and must not be swept into the ABC rule.
ABC_DECLARATION_RE = re.compile(
    r"^[ \t]*-[ \t]*\"?(ABC|abc module|abstract base class|@abstractmethod)"
    r"\"?[ \t]*$",
    re.IGNORECASE | re.MULTILINE)

ABC_IMPORT_RE = re.compile(
    r"^[ \t]*(?:from[ \t]+abc[ \t]+import|import[ \t]+abc\b)", re.MULTILINE)


def _code_only(source):
    """Return `source` with comments and string literals blanked out.

    Prose must not satisfy a code rule: an indented ``from abc import ABC``
    example quoted inside a starter docstring is not an import, and an
    ``assertRaises(..., msg=...)`` example quoted in a tests.py docstring is not
    a test. Line structure is preserved, so reported line numbers stay correct.
    Falls back to the raw source when the file cannot be tokenized (a broken
    file already fails the other gates).
    """
    lines = source.split("\n")
    try:
        spans = [(tok.start, tok.end) for tok in
                 tokenize.generate_tokens(io.StringIO(source).readline)
                 if tok.type in (tokenize.STRING, tokenize.COMMENT)]
    except Exception:
        return source
    for (start, end) in spans:
        first, last = start[0] - 1, end[0] - 1
        for row in range(first, min(last, len(lines) - 1) + 1):
            lo = start[1] if row == first else 0
            hi = end[1] if row == last else len(lines[row])
            if hi > lo:
                lines[row] = lines[row][:lo] + " " * (hi - lo) + lines[row][hi:]
    return "\n".join(lines)


def _bracket_state(text):
    """Return (bracket_depth, colon_at_depth_zero), ignoring string literals.

    A depth-0 colon outside a string ends a compound-statement header, which is
    how ``with open("f") as fh: self.assertRaises(...)`` (a plain call in a
    body) is told apart from ``with self.assertRaises(...)`` (a
    context-manager item).
    """
    depth, colon, quote, escaped = 0, False, None, False
    for ch in text:
        if quote:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == ":" and depth == 0:
            colon = True
    return depth, colon


def _logical_statement_prefix(text, pos):
    """Source of the logical statement containing `pos`, back to its first line.

    A ``with`` header wrapped over several lines must still read as a
    context-manager form, so continuation lines (open brackets) are walked
    backwards rather than looking only at the line the call starts on.
    """
    parts = text[:pos].split("\n")
    acc = parts[-1]
    i = len(parts) - 2
    while i >= 0 and _bracket_state(acc)[0] != 0:
        acc = parts[i] + "\n" + acc
        i -= 1
    return acc


def _unsafe_assertraises(tests_path):
    """Return [(lineno, reason)] for unsafe assertRaises call forms.

    The call form ``assertRaises(Exc, Cls, msg=...)`` forwards ``msg`` to the
    callable, so ``Cls(msg=...)`` raises TypeError for any class that takes no
    arguments and the assertion passes against wrong solutions. The
    context-manager form (``with self.assertRaises(...)``) accepts ``msg`` as an
    assertion message and is safe.
    """
    text = _read_text(tests_path)
    if text is None:
        return []
    text = _code_only(text)  # docstring/comment examples are not tests
    issues = []
    for match in re.finditer(r"\bassertRaises\s*\(", text):
        prefix = _logical_statement_prefix(text, match.start())
        if re.match(r"\s*with\s", prefix) and not _bracket_state(prefix)[1]:
            continue  # context-manager form: msg= is an assertion message
        depth = 0
        index = match.end() - 1
        while index < len(text):
            if text[index] == "(":
                depth += 1
            elif text[index] == ")":
                depth -= 1
                if depth == 0:
                    break
            index += 1
        call = text[match.end() - 1:index + 1]
        if re.search(r"\bmsg\s*=", call):
            lineno = text.count("\n", 0, match.start()) + 1
            issues.append((lineno,
                           "assertRaises call form passes msg= to the callable; "
                           "use assertRaises(Exc, Cls) or the context-manager "
                           "form (SPEC-004)"))
    return issues


def _check_abc_consistency(problem_dir):
    """Return (failures, notes) for declared-ABC consistency.

    A problem that declares an ABC must import the ``abc`` module. A supplied
    ABC scaffold with no abstract-behavior assertion produces a non-fatal note:
    scaffold validation is an assessment-review step, and abstract-instantiation
    is not student-scored when students do not write the ABC.
    """
    metadata = _read_text(os.path.join(problem_dir, "metadata.yml")) or ""
    starter = _read_text(os.path.join(problem_dir, "starter.py")) or ""
    solution = _read_text(os.path.join(problem_dir, "solution.py")) or ""
    tests = _read_text(os.path.join(problem_dir, "tests.py")) or ""
    # Prose does not count: a docstring example of an abc import, or of an
    # abstract-behavior assertion, must not satisfy these rules.
    code = _code_only(starter + "\n" + solution)
    starter_code = _code_only(starter)
    tests_code = _code_only(tests)

    failures = []
    notes = []

    if ABC_DECLARATION_RE.search(metadata) and not ABC_IMPORT_RE.search(code):
        failures.append("declares an ABC in metadata but neither starter.py nor "
                        "solution.py imports the abc module")
    if "__abstractmethods__" in tests_code and not ABC_IMPORT_RE.search(code):
        failures.append("tests.py reads __abstractmethods__ but neither "
                        "starter.py nor solution.py imports the abc module")
    if ABC_IMPORT_RE.search(starter_code) and \
            "__abstractmethods__" not in tests_code \
            and "assertRaises" not in tests_code:
        notes.append("supplied ABC scaffold with no abstract-behavior assertion "
                     "in tests.py -- confirm scaffold validation during "
                     "assessment review (SPEC-005 §4)")

    return failures, notes


# --- Gate R: renumber --------------------------------------------------------

def gate_renumber():
    """Structure + stale-reference audit. Returns True when everything passes."""
    problems = []

    for folder in EXPECTED_FOLDERS:
        if not os.path.isdir(os.path.join(REPO_ROOT, folder)):
            problems.append("missing expected folder: %s" % folder)
    for folder in OLD_FOLDERS:
        if os.path.isdir(os.path.join(REPO_ROOT, folder)):
            problems.append("old folder still present: %s" % folder)

    re_ok = re.compile(r"Family[-\s]+\d{3}(?![0-9])")
    re_short = re.compile(r"Family[-\s]+\d{1,2}(?![0-9])")
    re_long = re.compile(r"Family[-\s]+\d{4,}")
    re_number = re.compile(r"Family[-\s]+(\d{3})(?![0-9])")

    for rel_path in _iter_scan_files():
        text = _read_text(os.path.join(REPO_ROOT, rel_path))
        if text is None:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            where = "%s:%d" % (rel_path, lineno)
            for match in re_short.finditer(line):
                problems.append("%s stale/unpadded family reference %r -- "
                                "use 3 digits, e.g. 'Family 050'" % (where, match.group(0)))
            for match in re_long.finditer(line):
                problems.append("%s oversized family reference %r" % (where, match.group(0)))
            for match in re_number.finditer(line):
                if int(match.group(1)) not in VALID_FAMILY_NUMBERS:
                    problems.append("%s unknown family number %r" % (where, match.group(0)))

    for problem in problems:
        print("  FAIL  %s" % problem)
    print("Gate R (renumber): %s" % ("PASS" if not problems else "FAIL"))
    return not problems


# --- Gate P: one problem folder ----------------------------------------------

def _check_deliverables(problem_dir):
    missing = [name for name in DELIVERABLES
               if not os.path.isfile(os.path.join(problem_dir, name))]
    return missing


def _check_example(problem_dir):
    """Compare the problem.md Example text block with solution.py's output."""
    text = _read_text(os.path.join(problem_dir, "problem.md"))
    expected_raw = extract_expected(extract_example_section(text))
    if expected_raw is None:
        return False, "no parseable ```text block in the Example section"
    result = subprocess.run([sys.executable, "solution.py"], cwd=problem_dir,
                            capture_output=True, text=True)
    if normalize(expected_raw) == normalize(result.stdout):
        return True, "example output matches solution.py"
    return False, ("example output differs from solution.py\n"
                   "    --- expected ---\n%s\n    --- actual ---\n%s"
                   % (normalize(expected_raw), normalize(result.stdout)))


def _check_matrix(problem_dir, spec):
    """Run every mutation on a temp copy; each must fail its expected test."""
    all_ok = True
    with open(os.path.join(problem_dir, "solution.py"), encoding="utf-8") as handle:
        original = handle.read()

    for name in spec.get("mutations", DEFAULT_MUTATIONS):
        mutate = MUTATIONS.get(name)
        if mutate is None:
            print("  FAIL  matrix.%s: unknown mutation name" % name)
            all_ok = False
            continue

        expected_test = spec["expected_fails"].get(name)
        if expected_test is None:
            print("  FAIL  matrix.%s: no expected test in the spec" % name)
            all_ok = False
            continue

        mutated = mutate(original, spec)
        if mutated is None:
            print("  FAIL  matrix.%s: mutation did not apply -- solution.py drifted "
                  "from the canonical form" % name)
            all_ok = False
            continue

        work = os.path.join(TEMP_WORK, "%s--%s" % (os.path.basename(problem_dir), name))
        if os.path.isdir(work):
            shutil.rmtree(work)
        shutil.copytree(problem_dir, work, ignore=shutil.ignore_patterns("__pycache__"))
        with open(os.path.join(work, "solution.py"), "w", encoding="utf-8") as handle:
            handle.write(mutated)

        result = _run_unittest(work, verbose=True)
        _, _, failed_names = _unittest_summary(result)
        shutil.rmtree(work)

        if expected_test in failed_names:
            print("  ok    matrix.%s: '%s' fails as intended" % (name, expected_test))
        else:
            all_ok = False
            print("  FAIL  matrix.%s: expected '%s' to fail, but failing tests were: %s"
                  % (name, expected_test, failed_names or "none"))
    return all_ok


def gate_problem(problem_dir, label):
    """Gate P for one problem folder. Returns True when everything passes."""
    print("-- %s" % label)
    ok = True

    missing = _check_deliverables(problem_dir)
    if missing:
        print("  FAIL  missing deliverables: %s" % ", ".join(missing))
        ok = False
    else:
        print("  ok    deliverables complete")

    result = _run_unittest(problem_dir)
    ran, passed, failed_names = _unittest_summary(result)
    if passed:
        print("  ok    unit tests (%s tests)" % ran)
    else:
        ok = False
        print("  FAIL  unit tests: ran=%s failed=%s" % (ran, failed_names or "see output"))
        tail = (result.stdout + result.stderr).strip().splitlines()[-15:]
        for line in tail:
            print("        %s" % line)

    example_ok, example_msg = _check_example(problem_dir)
    if example_ok:
        print("  ok    worked example: %s" % example_msg)
    else:
        ok = False
        print("  FAIL  worked example: %s" % example_msg)

    abc_failures, abc_notes = _check_abc_consistency(problem_dir)
    for item in abc_failures:
        ok = False
        print("  FAIL  abc: %s" % item)
    for item in abc_notes:
        print("  --    abc: %s" % item)

    for lineno, reason in _unsafe_assertraises(os.path.join(problem_dir, "tests.py")):
        ok = False
        print("  FAIL  tests.py:%d %s" % (lineno, reason))

    spec = MATRIX_SPECS.get(os.path.basename(problem_dir))
    is_family_055 = "Family-055" in problem_dir
    if spec is not None:
        if _check_matrix(problem_dir, spec):
            mutation_count = len(spec.get("mutations", DEFAULT_MUTATIONS))
            print("  ok    broken-solution matrix (%d mutations)" % mutation_count)
        else:
            ok = False
    elif is_family_055:
        ok = False
        print("  FAIL  broken-solution matrix: no MATRIX_SPECS entry for %s"
              % os.path.basename(problem_dir))
    else:
        print("  --    broken-solution matrix: not applicable (pre-Family-055 problem)")

    return ok


# --- Gate ALL ----------------------------------------------------------------

def _problem_dirs():
    dirs = sorted(glob.glob(os.path.join(REPO_ROOT, "Family-*", "0*")))
    return [d for d in dirs if all(
        os.path.isfile(os.path.join(d, name)) for name in ("problem.md", "solution.py", "tests.py"))]


def gate_all():
    """Gate P for every problem folder; returns True when all pass."""
    if os.path.isdir(TEMP_WORK):
        shutil.rmtree(TEMP_WORK)
    os.makedirs(TEMP_WORK, exist_ok=True)

    dirs = _problem_dirs()
    passed = failed = 0
    for problem_dir in dirs:
        label = os.path.relpath(problem_dir, REPO_ROOT)
        if gate_problem(problem_dir, label):
            passed += 1
        else:
            failed += 1
    shutil.rmtree(TEMP_WORK, ignore_errors=True)

    print("=" * 60)
    print("Gate ALL: %d problem folders | %d PASS | %d FAIL" % (len(dirs), passed, failed))
    return failed == 0


# --- Entry point -------------------------------------------------------------

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    command = sys.argv[1]

    if command == "renumber":
        return 0 if gate_renumber() else 1

    if command == "family":
        if len(sys.argv) < 3:
            print("usage: python3 tools/verify.py family <problem-dir>")
            return 2
        problem_dir = sys.argv[2]
        if not os.path.isabs(problem_dir):
            problem_dir = os.path.join(REPO_ROOT, problem_dir)
        if not os.path.isdir(problem_dir):
            print("no such problem folder: %s" % problem_dir)
            return 2
        os.makedirs(TEMP_WORK, exist_ok=True)
        try:
            ok = gate_problem(problem_dir, os.path.relpath(problem_dir, REPO_ROOT))
        finally:
            shutil.rmtree(TEMP_WORK, ignore_errors=True)
        return 0 if ok else 1

    if command == "all":
        return 0 if gate_all() else 1

    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
