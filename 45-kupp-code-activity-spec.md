# SPEC-006 — K-Upp `code_py` activity authoring (Brython runtime)

**Status:** Draft for owner review (2026-12-22)
**Applies to:** Python activities (`code_py`) authored for the K-Upp LMS
**Relationship to existing docs:** complements — does not change —
[`42-unittest-spec.md`](42-unittest-spec.md) (SPEC-004, CPython `unittest`
suites for family problems) and [`43-oop-class-spec.md`](43-oop-class-spec.md)
(SPEC-005). Platform behavior source: k-upp_lms
`docs/reference/python/brython-test-format.md`.

## 1. Purpose

Family problems run their tests under CPython (`python3 -m unittest tests`).
K-Upp activities do not: they run entirely in the browser under the vendored
Brython bundle. This spec records the constraints, test-format rules, and
score flow that apply to K-Upp Python activities so an author never assumes
CPython behavior inside an activity template.

## 2. Platform facts (verified against k-upp_lms, 2026-12-22)

- `code_py` executes **entirely in the browser** — vendored Brython, Python
  3.12.0 final (`public/vendor/brython/brython.min.js` header). No server-side
  Python, no Pyodide.
- An activity's authoring content lives in three fields, stored per activity in
  the `questions` table: `question_text` (instructions, rendered as plain
  pre-wrap text — no Markdown rendering on this path), `starter_code`, and
  `unittest_code`.
- The runner (`public/js/brython-runner.js`) concatenates imports + student
  code + test code + an injected `SimpleTestRunner` into **one program**;
  student code and tests share one global scope, so tests instantiate student
  classes directly. The unittest vs simple format is auto-detected; the runner
  drives execution — never add `unittest.main()`.
- `GET /api/activity/:id/tests` returns the test block (used by the gradebook
  re-run).

## 3. Runtime constraints (probe-verified 2026-12-22)

Each construct below was executed through the real `brython-runner.js`
against the vendored bundle in a browser — not run under CPython, not read
from a capability table. Full table with error strings: k-upp_lms
`docs/reference/python/brython-test-format.md`,
§ *Environment-specific runtime limitations (verified)*.

| Construct | Behavior |
|---|---|
| `time.sleep(...)` | Raises `NotImplementedError` (blocking calls unsupported in the browser) |
| `open(path, "a")`, `open(path, "x")` | Raise `ValueError: Invalid mode ...` |
| `open(path, "w")`, `open(path, "r")` | Work; write, read-back, truncate verified |
| Missing-file read | Raises `FileNotFoundError` |
| Virtual files | Persist only within one page session (a reload starts clean) and never across browsers — tests must write their own file first (mode `"w"`) to be deterministic |
| Classes, composition, inheritance, `super()`, f-strings, properties | Work |
| `import json, math, random, sys` | Work (`sys.version` = `3.12.0`) |
| Captured `print()` output | Lines separated by blank lines — normalize whitespace before asserting on printed text |

## 4. Authoring rules

1. **One primary objective** per activity (repo-wide rule); tests are
   equal-weight; the score is `passed / total × points_possible`.
2. **Single `TestCase` class.** The injected runner accumulates counts on a
   shared instance and sums them per class, so a test block with more than one
   `unittest.TestCase` class reports inflated totals and a wrong passed/total
   ratio whenever anything fails (3+2+3 classes reported as `tests_run: 16`;
   3/8 real passes reported as 9/16). One class counts exactly (8/8, 7/8, 3/8,
   0/8 each verified). This is a platform runner bug — documented in the k-upp
   test-format guide; author in one class until it is fixed.
3. **Prove every runtime claim by probe** before it enters a template; never
   compose student-facing output or exception wording from CPython knowledge.
4. **Publish the complete interface** in the instructions: class names,
   constructors, argument types, return values, attributes, accessors, the
   entry point, and the required operation order — tests may only assert what
   is published.
5. **Disclose source adaptations.** When a printed study-guide starter is
   changed to fit this runtime (removed sleeps, replaced file writes), say so
   in the instructions.
6. **Demonstrate each test failing** against each wrong-answer variant before
   the activity ships (repo rule; see the `k-upp-lms` skill pitfalls).
7. **No unproven requirements:** do not require ABCs, inheritance, or
   polymorphism unless the activity's objective is that construct *and* the
   construct is probe-verified.
8. **Orchestration entry points** (e.g., `run_system(reader, manager,
   notifier)`) are tested with doubles; delegation from an optional `main()`
   cannot be proven by tests — publish that as a known limitation.

## 5. Score flow (verified)

1. Student clicks Run Tests: the runner executes the combined program and
   returns `passedTests` / `totalTests`.
2. On submit, the server normalizes `{passed, total}` into
   `submissions.self_reported_tests` and leaves `submissions.score` **NULL** —
   a posted score is never trusted (k-upp_lms `lib/routes/submissions.js`).
3. The gradebook pre-fills `score = passed / total × points_possible`
   (`lib/grading.js` `computeAutoScore`); the teacher saves it. Verified:
   8/8 → 8, 7/8 → 7, 3/8 → 3, 0/8 → 0 for an 8-point activity; invalid input
   → `null`.
4. The teacher can re-run any student's tests from the gradebook
   (`neutralizeStudentCode` + `runTests` + the same formula; neutralized
   reference solution re-verified at 8/8).

**Phrasing rule:** say "tests run automatically and the score is pre-filled",
not "automatically scored" — the final score is written by the teacher.

## 6. Validation tiers

- **Local runner** (vendored bundle + real `brython-runner.js` in a browser):
  required for every activity — reference solution passes, each mutant fails
  the tests that target its defect, result JSON parses.
- **Local LMS** (server + a development database): student view, submission,
  gradebook pre-fill, and the re-run button end to end.
- **Live platform:** never touched without explicit owner authorization.

## 7. First delivery instance

**SG27 Activity 2-A — The "Broken" Science Lab (automated component):**
8 equal-weight tests in one `TestCase` class, 8 points mapped only to rubric
criterion 1, entry point `run_system(sensor_reader, file_manager, notifier)`,
in-memory `FileManager` log behind a published accessor, source starter
adapted (no `time.sleep()`, no append mode) with the adaptation disclosed.
Recorded in [`OOP_ASSESSMENT_PROGRESSION.md`](OOP_ASSESSMENT_PROGRESSION.md)
§8 (portfolio dispositions, owner decision 2026-12-22). Status: local-runner
validated; LMS-draft creation blocked pending a safe development database
(see owner closeout).

## Revision history

- 1.0 — 2026-12-22 — initial spec; runtime constraints and score flow
  probe-verified against the vendored bundle; multi-class counting issue
  discovered and recorded.
