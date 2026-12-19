# Changelog

All notable changes to PyPractical are documented in this file.

PyPractical follows the principle that educational resources improve through continuous refinement.

Changes are recorded not only for technical updates, but also for improvements in pedagogy, assessment quality, classroom experience, and contributor feedback.

---

# Changelog Categories

Changes should be grouped using the following headings whenever appropriate.

## Added

New assessments, assessment families, documentation, templates, or features.

---

## Improved

Better explanations, clearer stories, stronger hints, improved teacher notes, or refinements that enhance the learning experience.

---

## Fixed

Corrections to problems, examples, teacher solutions, unit tests, expected outputs, or documentation.

---

## Verified

Items that have been independently reviewed or classroom-tested.

Examples include:

* verified expected outputs
* classroom validation
* reviewed assessment timing
* confirmed grading accuracy

Verification is considered an important milestone in the life of an assessment.

---

## Deprecated

Assessments or materials that should no longer be used.

Whenever practical, explain the preferred replacement.

---

## Removed

Material intentionally removed from the project.

Document the reason whenever possible.

---

# Versioning Philosophy

PyPractical values educational stability.

Minor improvements should not require teachers to redesign their courses.

Version numbers should reflect meaningful improvements rather than frequent cosmetic changes.

Suggested format:

Major.Minor.Patch

Example:

1.2.3

where:

Major

Significant curriculum or assessment changes.

Minor

New assessment families or important educational improvements.

Patch

Corrections, clarifications, typo fixes, and verified expected outputs.

---

# Release Template

## Version X.Y.Z

Release Date:

YYYY-MM-DD

### Added

*

### Improved

*

### Fixed

*

### Verified

*

### Deprecated

*

### Removed

*

---

# Actual Releases

## Version 0.6.0 — Family 190 OOP From-Scratch Bridge Practices

Release Date:

2026-12-19

### Added

* `Family-190-OOP-From-Scratch-Bridge/` — new formative practice family
  (owner decision): four non-isomorphic problems that bridge scaffolded
  template-filling exercises and independent OOP implementation. One shared
  practice objective — *author class(es) from scratch against a
  behavior-only statement* — applied in four concept contexts; the family
  does not claim isomorphism (Family 150 precedent). These are practice
  activities, not band assessments: no band is assigned and no band
  definition or existing family assignment changes.
* `01-Thermostat` (encapsulation, 8 tests): default 22, range 10–35
  inclusive, read-only `temperature` property (`AttributeError` on
  assignment), the exact refuse-and-warn message at both write points
  (constructor included).
* `02-Person-Teacher` (inheritance, 7 tests): both classes written from
  scratch; `Teacher` inherits `introduce` (identity-tested) and chains
  with `super().__init__(name, age)`; behavior tests cannot prove the
  super call rather than duplicated parent assignments — published
  limitation.
* `03-City-Commute` (duck-typing polymorphism, 8 tests): three
  independent classes, contract-graded `commute()` (tested with a
  test-defined `Scooter`), required `main()` with list and loop whose
  exact output is graded; the output test cannot prove list-and-loop
  syntax rather than explicit calls — published limitation.
* `04-Notifications` (abstraction, 7 tests): student-declared ABC,
  the concrete message constructor owned by `Notification`, failure-by-design
  `TypeError` tests, and the `__abstractmethods__` non-vacuity guard;
  scheduled after the scaffolded sensor-abc LMS activity.
* SPEC-005 §2b (additive): the practice-problem shape — no class skeleton
  or signatures in the starter, published interface and behavior only,
  structural tests limited to published concept-essential requirements;
  revision-history row 1.3. §1–§4 otherwise unchanged.
* Family 190 registered in `tools/verify.py` (`VALID_FAMILY_NUMBERS`,
  `EXPECTED_FOLDERS`); root `README.md` (directory tree + new Round 5
  section); `inceptions/context.md` (file map, numbering range, Round 5
  row, current totals).

### Verified

* Shipped CPython suites: **8 / 7 / 8 / 7 = 30/30** passing.
* Whole-run injected Brython probe (vendored runtime; runner template
  extracted from `k-upp_lms/public/js/brython-runner.js`; 12 variants):
  every reference variant **all-pass** (8, 7, 8, 7); every unfilled
  starter reports one `NameError` per test (8/7/8/7); classic wrong
  variants match CPython exactly — `no_validation` **4**,
  `no_inheritance` **5**, `hardcoded_commute` **1**, `concrete_base`
  **3**. Server log shows repeated `GET /solution.py … 404`, so the
  injected namespace, not a served file, was graded.
* Mutation matrix: **16 variants** (4 unfilled starters + 12 wrong),
  every one fails at least one test, each attributed by failing test name
  (40 failing-test attributions + 4 suite-level import failures).
  Three documented limitation variants pass all tests **by design** and
  record the accepted limitations: `L1_no_super_duplicates_parent`,
  `L2_main_without_list_loop`, `L3_child_rewrites_init`.
* Independent value verification: contract-derived expected output ==
  problem.md Example fence == `solution.py` stdout for all four; the 01
  rule swept across boundary values (−5…100, sets at 10/20/35 ×
  −5…50) and 02–04 templates checked with multiple names/messages;
  published numbers (default 22, range 10–35, demo drivers) cross-checked
  against the statement text.
* Constructor byte checks: `super().__init__(name, age)` =
  `737570657228292e5f5f696e69745f5f286e616d652c2061676529` present in
  02's `problem.md`, `solution.py` and `teacher_notes.md` (and the family
  README); zero occurrences of `super().init(`, `def init(`,
  `Person.init(`, `Teacher.init(` anywhere in Family 190; `def __init__`
  counts 1 / 2 / 3 / 1 across the four solutions.
* Gate P `190/01`–`190/04` **PASS** · Gate R **PASS** · Gate ALL
  **67 | 67 PASS | 0 FAIL** · `run_all_tests.sh` **67 folders / 758
  tests** · verifier self-tests **22/22** · worked-example lint **PASS
  on all four**.
* Baseline delta: 63 → **67** problem folders, 728 → **758** test methods
  (+4 folders, +30 tests).

### Status

* `classroom_tested: false`. **No logged-in K-Upp or classroom
  verification has been performed** — the owner verifies each activity by
  hand in the actual LMS as it is entered. Difficulty 3/5 is provisional.
* Outstanding owner-side correction (k-upp_lms repo, out of scope here):
  `plans/sensor-abc-activity.md` line 493 ships the vacuous
  `assertRaises(TypeError, Sensor, msg=…)` form; fix before that
  scaffolded activity is used.
* Staging note: `43-oop-class-spec.md` (§2b) is **not** part of the
  Family 190 commit — the file also carries pre-existing uncommitted
  §2/§2a work, so safe separation of the two changes is not possible; it
  stays unstaged for the owner to stage with his spec work.

## Version 0.3.0 — Family 055 Encapsulation + Inheritance Exam Family

Release Date:

2026-10-14

### Added

* `Family-055-Encapsulation-Inheritance/` — the integration practical-exam
  family (SG 8 + SG 9 in one problem): 4 isomorphic variants
  (01-Library-Book, 02-Video-Game-Edition, 03-Streaming-Account,
  04-Sports-Captain), each with the full 6 deliverables. A provided parent
  class + one student-written child class with `super().__init__(...)` reuse,
  a protected `_value` with getter, and validate-before-store (`<= 0` rejected
  with a printed message; `0` documented as the "not recorded" placeholder).
* Family README following 20-FAMILY_TEMPLATE, including the broken-solution
  matrix explanation.

### Verified

* Gate P green for all 4 variants: 48 equal-weight tests, 4 worked-example
  lints, and 16/16 broken-solution mutations caught by their intended tests.

---

## Version 0.2.0 — x10 Renumbering and Verification Gates

Release Date:

2026-10-14

### Added

* `tools/verify.py` — single automated gate entry point:
  `renumber` (structure + stale-reference audit), `family` (per-problem unit
  tests + worked-example lint + broken-solution matrix), and `all` (full-repo
  run). The broken-solution matrix proves each grading test guards its concept
  by mutating a temp copy of the solution and asserting the right test fails.
* `tools/renumber_refs.py` — one-shot, mapping-table-driven reference sweep
  used for the renumbering (kept for the record; content-based one-shot guard).

### Improved

* Family directories renumbered to the zero-padded x10 scheme
  (Family-01 to Family-010 ... Family-13 to Family-130), inserting gap numbers
  for future integration families. All living-document references swept; the
  stale TV-Recorder path in `43-oop-class-spec.md` now points at
  Family-030-Classes-and-Objects. Historical `plans/` records and this
  changelog's history keep the old names on purpose.

### Verified

* Baseline gate green before the renumber (50 problem folders, 50 PASS).
* Gate R and Gate ALL green after the renumber (stale-reference audit clean,
  all suites still passing via `python3 -m unittest tests`).

---

## Version 0.1.0 — Round 1 Foundation

Release Date:

2026-08-02

### Added

* SPEC-005 class-based (OOP) problem specification (`43-oop-class-spec.md`), extending
  SPEC-001/SPEC-002 to cover classes, attributes, and methods.
* Canonical function reference problem — Parking Garage Daily Report
  (`Family-01-Minimum-Cost/01-Parking-Garage/`), 6 deliverables.
* Canonical OOP reference problem — TV Recorder Scheduler
  (`Family-02-Intro-OOP/01-TV-Recorder/`), 6 deliverables.
* `metadata.yml` schema established (title, family, difficulty, estimated_time,
  language, concepts, grading, version).
* Round 1 plan with per-task feasibility/confidence scorecard
  (`plans/round-1-foundation-plan.md`).

### Improved

* `41-python-template-spec.md` (SPEC-002): docstring standard set to Google style
  bank-wide.
* OOP placeholder rule documented in SPEC-005 (`__init__` and void methods use a bare
  `return`; value methods use `return False`/`0`/`[]`/`""`/`None`).

### Verified

* All 26 unit tests pass by execution (12 parking-garage + 14 tv-recorder).
* Every expected value independently verified by hand and by running the suites.

---

# Example Release

## Version 1.0.0

Initial public release.

### Added

* Project philosophy
* Design principles
* Curriculum framework
* Assessment templates
* First assessment family
* Automatic grading support

### Verified

* Teacher reference solutions
* Expected outputs
* Classroom timing estimates

---

## Version 1.1.0

### Added

* Internet Café assessment
* Theme Park assessment

### Improved

* Clearer hints for beginners
* Better teacher notes
* Improved workflow documentation

### Fixed

* Corrected expected output in Parking Garage assessment
* Improved wording in starter code documentation

### Verified

* Classroom tested in three Grade 9 sections
* Hidden tests reviewed

---

# Classroom Feedback

Some changes originate from classroom experience rather than code review.

Whenever practical, record observations such as:

* students consistently misunderstood an instruction
* completion time differed from expectations
* a story proved particularly engaging
* a hint revealed too much
* a common misconception suggested a better explanation

Teaching experience is one of the most valuable sources of improvement.

---

# Contributor Recognition

Educational improvement is a collaborative effort.

Whenever practical, acknowledge contributors whose ideas significantly improved an assessment, workflow, or document.

Recognition encourages a healthy and generous community.

---

# A Living History

A changelog is more than a list of edits.

It is the story of how PyPractical grows.

Every improvement reflects a lesson learned from a teacher, a student, or a contributor.

Every version represents another step toward creating assessments that teachers can trust and students can enjoy.

We preserve that history because future contributors deserve to understand not only what changed—but why it changed.
