# Family 080 — Migration Plan: `NotImplementedError` → Python `abc`

**Status:** Proposal for owner review — not started, not authorized to execute yet
**Scope:** `Family-080-Abstraction/` (4 problems) + the documents that describe it
**Explicitly out of scope:** any other family, any study-guide file in `references/`, `tools/verify.py`
**Source alignment:** SG 12, *Abstraction (The Need-to-Know Principle)*

---

## 1. Why

SG 12 teaches the real mechanism, not the stand-in:

| SG 12 evidence | Line |
|---|---|
| "Use the abc module in Python to create **Abstract Base Classes (ABCs)**." | 66 |
| "Introduce the **@abstractmethod** decorator … any class containing an abstract method becomes an **Abstract Base Class (ABC)** and strictly prohibits **Instantiation**." | 124 |
| `from abc import ABC, abstractmethod` worked example | 167 |
| "The Import: from abc import ABC, abstractmethod" / "The Rule: @abstractmethod goes right above the function that has no body (pass)" | 234, 236 |
| Activity 3 "Spot the Error!" — two of three snippets "crash with a TypeError" | 240 |
| Checklist: "Did you import ABC and abstractmethod? Does the Sensor class have (ABC) next to its name?" | 245 |

The bank's Family 080 instead defines abstraction as a method that raises
`NotImplementedError` (`README.md` lines 7–15, `01-Shapes/starter.py` line 25).
Students who studied SG 12 will not recognise their own guide in this family.

The LMS runtime already enforces `abc` (verified against the vendored Brython:
import works, `__abstractmethods__` is set, instantiating an abstract class or an
unimplemented child raises `TypeError`), so nothing blocks the migration on the
platform side.

---

## 2. Audit (current state)

### 2.1 Inventory

| File | Count | Contains `NotImplementedError` |
|---|---|---|
| `starter.py` | 4 | yes (base-class method body) |
| `solution.py` | 4 | yes (same body) |
| `problem.md` | 4 | prose: "leaves it unimplemented — calling it raises an error" |
| `teacher_notes.md` | 4 | yes: "Abstract methods (a method that raises `NotImplementedError`)" |
| `README.md` | 1 | yes: overview + primary objective + concepts |
| `metadata.yml` | 4 | no — concepts are `abstraction`, `abstract methods`, `inheritance`, `subclasses`, `classes`, `objects` |
| `tests.py` | 4 | no — never mention the base-class failure mode |

Structure is identical across all four problems:

| Problem | Base class | Subclasses | Abstract method |
|---|---|---|---|
| `01-Shapes` | `Shape` | `Rectangle`, `Triangle` | `area()` |
| `02-Land-Area` | `Plot` | `Rectangular`, `Triangular` | `area()` |
| `03-Fabric-Order` | `Cloth` | `FullRoll`, `HalfRoll` | `units()` |
| `04-Screen-Grid` | `Screen` | `Standard`, `Compact` | `pixels()` |

### 2.2 Test impact (the important part)

For `01-Shapes/tests.py` (verified directly for all four problems — evidence
table after the conclusion):

- Tests instantiate **only subclasses** (`Rectangle`, `Triangle`) — never the base.
- Tests never call `base.area()` to observe the `NotImplementedError`.
- Inheritance assertions are `isinstance(x, Shape)` — unaffected by the base
  changing from `class Shape:` to `class Shape(ABC):`.
- Worked-example lint (`tools/verify.py` `_check_example`) compares
  `problem.md`'s Example block with `solution.py` stdout — the base-class body
  change does not alter any printed output.

Evidence gathered by inspection of all four problems (base class never
instantiated anywhere):

| Problem | Base class | Instantiated in `tests.py` | Instantiated in `problem.md` Example | tests |
|---|---|---|---|---|
| `01-Shapes` | `Shape` | 0 | 0 | 12 |
| `02-Land-Area` | `Plot` | 0 | 0 | 12 |
| `03-Fabric-Order` | `Cloth` | 0 | 0 | 12 |
| `04-Screen-Grid` | `Screen` | 0 | 0 | 12 |

Every `tests.py` imports the base plus its two subclasses and asserts only
through subclasses (`isinstance`, method results), and every Example block
instantiates only subclasses. So the conclusion below holds for all four, not
by analogy.

**Conclusion: converting the base class changes no test result and no worked
example.** The observable behaviour that *does* change is exactly the one SG 12
teaches: `Shape()` starts raising `TypeError`, and a subclass that forgets
`area()` now fails at instantiation instead of at call time.

### 2.3 `tools/verify.py` dependencies

- `MATRIX_SPECS` has **no** Family 080 entry (the family predates the broken-solution
  matrix), so `gate_problem` prints "not applicable" — no mutation spec to update.
- Gate P for this family = deliverables + unit tests + worked-example lint. All
  three stay green after migration (verified by step 6 below).
- The new declared-ABC check only fires on problems that declare an ABC. Family
  080 currently declares `abstraction` / `abstract methods`, which the check
  deliberately does **not** match. If the migration adds `- ABC` to metadata, the
  check then requires an `abc` import — satisfied by the migration itself.

---

## 3. Proposed changes, per file

### 3.1 `starter.py` and `solution.py` (8 files)

```python
# before
class Shape:
    """An abstract shape. Subclasses must implement area()."""

    def __init__(self, name):
        self.name = name

    def get_name(self):
        """Return the shape's name."""
        return self.name

    def area(self):
        """Return the area of the shape. ..."""
        raise NotImplementedError("Subclasses must implement area().")
```

```python
# after
from abc import ABC, abstractmethod


class Shape(ABC):
    """An abstract shape. Subclasses must implement area()."""

    def __init__(self, name):
        self.name = name

    def get_name(self):
        """Return the shape's name."""
        return self.name

    @abstractmethod
    def area(self):
        """Return the area of the shape.

        Every kind of shape computes area differently, so the base Shape
        leaves this method for each subclass to implement.
        """
        pass
```

Rules for the edit:

- `pass` in the **provided abstract method** is the one exception to the "no
  `pass`" rule, authorised by SPEC-005 §3 (placeholder table row: "provided
  abstract method (ABC scaffold)").
- Import goes at the top of the file, after the module docstring.
- Subclass bodies are untouched; `super().__init__(name)` calls stay.
- `starter.py` and `solution.py` must receive the identical base-class edit.

### 3.2 `problem.md` (4 files)

The Story/Task/Class Specification prose currently says the base class "leaves it
unimplemented — calling it raises an error". Replace with SG 12's own framing:

- "`Shape` is an **abstract base class**: its `area` method is marked
  `@abstractmethod`, so `Shape` itself cannot be instantiated."
- Task section: add "Do **not** modify `Shape`" (already present) plus "the
  `Shape` class already imports `ABC` and `abstractmethod`".
- **Do not** publish the exact error text: the LMS's Brython message reads
  "Can't instantiate abstract class interface with abstract method area" (no
  class name). Wording must say "raises a `TypeError`", never quote a sentence
  containing the class name.
- Example and Explanation outputs are unchanged.

### 3.3 `teacher_notes.md` (4 files) and `README.md` (1 file)

- Replace "Abstract methods (a method that raises `NotImplementedError`)" with
  "Abstract methods (declared with `@abstractmethod`; the abstract class cannot
  be instantiated)".
- `README.md` overview and Primary Learning Objective follow the same rewrite.
- Keep the family's existing progression lines, difficulty (3/5), and variant
  table.

### 3.4 `metadata.yml` (4 files) — owner decision needed

Option A (recommended): add `- ABC` to `concepts`, so the bank's metadata
declares what students actually meet, and the new verify check enforces the
import.
Option B: leave metadata unchanged (the check then stays silent for this
family).

### 3.5 Tests — deliberately unchanged

Per the owner decision on ABC testing: this family supplies the ABC scaffold,
students write only the concrete subclasses. Therefore

- **no** `assertRaises(TypeError, Shape)` is added to student-scored tests, and
- abstract-instantiation behaviour is verified during assessment **validation**
  (a manual/CI probe against `solution.py`), not in the graded suite.

Optional non-graded addition for later: a hidden test asserting
`issubclass(Rectangle, Shape)` already exists in spirit via
`isinstance(rectangle, Shape)`; adding `assertIn("area",
Shape.__abstractmethods__)` is possible but is again scaffold validation, not
student behaviour — owner's call.

---

## 4. Execution steps (when authorized)

1. Edit `starter.py` + `solution.py` in all four problems (identical base-class
   change, `abc` import).
2. Edit `problem.md` prose in all four problems (Story, Task, Class
   Specification, Explanation wording; no change to Example output).
3. Edit `teacher_notes.md` in all four problems and `README.md`.
4. Optionally add `- ABC` to the four `metadata.yml` files (decision 3.4).
5. Run `python3 tools/verify.py family Family-080-Abstraction/01-Shapes` for each
   problem, then `python3 tools/verify.py all` and `./run_all_tests.sh`.
6. Probe the migrated solution against the LMS runtime (Brython): `Shape()`
   raises `TypeError`, `Rectangle("R1", 4, 5).area()` returns `20`, and a
   subclass missing `area()` refuses instantiation. Do this in the LMS before
   publishing — CPython passing is not sufficient evidence for the browser
   runtime.
7. Review `git diff` (no commit; owner reviews).

Estimated touch count: 17 files (8 code, 4 statements, 4 teacher notes, 1 README)
+ optional 4 metadata.

## 5. Risks

| Risk | Mitigation |
|---|---|
| Student-facing wording drifts from SG 12 | Reuse SG 12 phrasing (lines 66, 124, 167) rather than paraphrasing |
| Quoting the wrong error message | Publish only "raises a `TypeError`"; never quote the bundled sentence |
| `starter.py` and `solution.py` diverge | Same edit applied to both; gate runs both (tests import `solution.py`, LMS runs the starter) |
| Students' existing submissions/tests assume `Shape()` works | No test or example does; checked in §2.2 |
| The family's isomorphic variants stop being isomorphic | All four get the identical treatment |
| `__pycache__` stale bytecode | Ignore — regenerated on run (already git-ignored) |

## 6. Rollback

Single logical change (base class + prose). Revert the 17 touched files from
`git checkout -- Family-080-Abstraction/ …`; no data, schema, or tooling is
involved.

## 7. Open decisions for the owner

1. Add `- ABC` to the four `metadata.yml` concepts (§3.4)?
2. Any test addition for abstract behaviour, given the scaffold belongs to the
   starter (§3.5)?
3. Migrate all four problems in one pass, or pilot `01-Shapes` first?
4. Should `Family-090`'s "Previous: Family 080" line and the two sibling
   progression notes be touched at all? (Recommended: no — they name the family,
   not its mechanism.)
