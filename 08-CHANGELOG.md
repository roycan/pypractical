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

## Version 0.8.0 — Family 200 Q4 UML-to-Python Implementation Assessments

Release Date:

2027-01-01

### Added

* `Family-200-UML-to-Python-Implementation/` — new Q4 family with four
  **non-isomorphic** assessments sharing one capability: read a published UML
  `classDiagram` (with visibility, multiplicities, inheritance, aggregation,
  composition, dependency) plus a self-sufficient plain-text Contract Legend,
  and write every class from scratch against a skeleton-free starter.
  Family 200 is separate from Family 180 (whose scope deliberately excludes
  visibility, multiplicities, and more than two classes) and Family 190
  (behavior-led with no published UML structure).
* `01-Museum-Loan-Display` (Band 2, `3/5`, ~20 min, 8 tests / 8 points) —
  aggregation `Display "0..*" o-- "0..*" Artwork`, identity-based storage,
  shared membership across displays, independently usable artworks.
* `02-Greenhouse-Sensor-Bay` (Band 2, `3/5`, ~25 min, 10 tests / 10 points) —
  composition `Bay "1" *-- "2..*" Sensor`, whole-created owned stateful parts,
  floor `mean()`, no cross-bay mutable state leakage, `Bay.record` delegation.
  `test_no_sensor_is_passed_into_constructor` uses only the three published
  positional arguments with no private implementation introspection.
* `03-Field-Trip-Fare-Audit` (Band 2, `3/5`, ~20 min, 10 tests / 10 points) —
  dependency `Auditor "1" ..> "1" RegularFare` and `GroupFare`, one
  `policy.quote(trip)` call per `audit()`, no stored collaborator or trip.
* `04-Museum-Exhibition-Service` (Band 4 with Band 2 UML delivery, `4/5`,
  ~50 min, 14 tests / 14 points) — eight classes interlocking inheritance
  (`CollectionItem <|-- Painting`, `Sculpture`), aggregation, composition and
  dependency in one `Curator.stage(...)` workflow; protected `_` state.
* Every canonical `problem.md` publishes a Mermaid `classDiagram` and an
  exhaustive plain-text Contract Legend, has no `starter.py` reference in
  student-facing text, and has a `## Example` ```text block matching
  `solution.py` stdout; student classes never print.
* Family 200 registered in `tools/verify.py` (`VALID_FAMILY_NUMBERS`,
  `EXPECTED_FOLDERS`); `OOP_ASSESSMENT_PROGRESSION.md` (Draft 1.0: §3, §4,
  §5.4, §7, §8, §9, §10, §11, §12); root `README.md` (tree + Round 6);
  `inceptions/context.md` (file map, Round 6 row, current totals).

### Verified

* Gate R **PASS**; Gate ALL **71 | 71 PASS | 0 FAIL**;
  `run_all_tests.sh` **71 folders OK / 0 FAILED / 800 tests**
  (758 + 8 + 10 + 10 + 14); `tools/test_verify_checks.py` **22/22**;
  `tools/check_examples.py` **71 PASS / 0 MISMATCH**.
* Per-assessment CPython suites: **8 / 10 / 10 / 14 OK** on `solution.py`;
  unfilled starter substituted for solution scores **0/N** in every folder.
* §6.2 relationship mutation matrix (24 named relationship mutations, plus
  unfilled starters) run in isolated scratch copies; every variant fails at
  least one relevant test; no vacuous test required rewriting.
* K-Upp `renderMarkdown(text, {mermaid: true})` probe on converted
  `question_text`: `hasMermaid: true` and no `<del>` in contract lines.

### Status

* `classroom_tested: false` for all four assessments. These are **drafts for
  teacher review**: no classroom run or logged-in LMS activity has been
  performed; difficulty and timing are provisional. SG 9 and SG 15 are
  bibliographic/pedagogical references only; no institutional study-guide
  material is reproduced.

### Correction note (2027-01-02) — PR #5 quality revision

The Version 0.8.0 entries above are preserved verbatim as the historical
record. Four corrections apply to the current state:

1. **Dependency notation:** assessments 03 and 04 use plain dashed dependency
   arrows (`Auditor ..> RegularFare : uses per audit`,
   `Auditor ..> GroupFare : uses per audit`,
   `Curator ..> ThresholdPolicy : uses per stage call`) with **no multiplicity
   ends**. The per-call collaborator, exact collaborator method invoked,
   non-retention as a permanent association, and different collaborators on
   successive calls are **behavioral requirements** in the plain-text Contract
   Legends, not UML multiplicities. All other relationships, visibilities and
   multiplicities are unchanged.
2. **Mutation count reconciliation:** the 0.8.0 summary line "24 named
   relationship mutations, plus unfilled starters" was an undercount of the
   independent verification set. The reproducible breakdown is:
   - **24 named relationship mutations** from blueprint §6.2: 01 = 5
     (`aggregation_to_composition`, `no_shared_artwork`, `shared_display_list`,
     `removed_artwork_broken`, `constructor_param_order`), 02 = 5
     (`composition_to_aggregation`, `shared_readings_list`,
     `record_not_delegated`, `float_mean`, `total_readings_sums_values`),
     03 = 5 (`dependency_to_association`, `policy_cached_first`,
     `policy_ignored_hardcoded`, `no_quote_call`, `trip_stored`), 04 = 9
     (`drop_inheritance`, `drop_super`, `aggregation_to_composition`,
     `composition_to_aggregation`, `shared_case_state`, `dependency_stored`,
     `policy_ignored`, `capacity_ignored`, `staged_count_not_incremented`) —
     5 + 5 + 5 + 9 = 24.
   - **2 additional targeted cases** from independent verification:
     `break-on-remove` (01: `remove_artwork` pops the matching `Artwork` and
     mutates its `insured_value = 0`, caught by test 8) and
     `stage-skip-policy-call` (04: `Curator.stage` skips the
     `policy.is_display_ready(item)` gate, caught by tests 8, 10, 11).
   - **26 mutation cases total**, all caught in isolated scratch copies
     (0 vacuous); the 24 blueprint cases retain exact CPython/Brython
     failing-test-name parity.
   - **Unfilled-startup starter checks** (0/8, 0/10, 0/10, 0/14) are tested
     **separately** and are **not** counted as relationship mutations.
3. **K-Upp renderer current state:** Mermaid rendering is merged on k-upp
   `origin/main` via PR #1 (`bd00d4c`; main `a9e6167`, vendored Mermaid 11.17.2).
   Offline `renderMarkdown(text, {mermaid: true})` and vendored `mermaid.parse`
   probes cover all four corrected diagrams; no live student session claimed.
   The plain-text Contract Legend stays in all four assessments as a
   self-sufficient fallback.
4. **Band 4 clarification:** Assessment 04's intended capability is Band 4
   (implement multiple interacting objects); the supplied UML design is a
   Band 2-style design-to-code contract and does not demote the assessment to
   Band 2 or raise it to Band 6. Framework unchanged; all 4 assessment names,
   objectives, difficulties, points (8/10/10/14 = 42) and the single-TestCase
   convention are unchanged.

## Version 0.7.0 — SG24–SG28 Assessment Portfolio Dispositions

Release Date:

2026-12-22

### Added

* SG24–SG28 portfolio dispositions recorded in `OOP_ASSESSMENT_PROGRESSION.md` §8: SG 24 ILA 1 retained as human-reviewed (each student authors four feedback elements — strength, room for improvement, suggested action, expected result; one shared pair report of at most half a page; source rubric 10 pts unchanged); SG 27 Activity 2-A retained as automated, 8 points, mapped only to rubric criterion 1; SG 26 contribution evidence folded into the SG 28 Final review with no separate grading cycle; SG 28 Final retained with the approved review process (smoke test, read-only GitHub contribution check, cursory code review, one teacher-authored review of at most half a page per group; teacher retains all judgments and grades); SG 25 Team Up, SG 27 Activity 1, SG 27 Activity 2-H and SG 28 Activities 1–4 not retained as separate graded assessments. No family, band definition, rubric, or `CURRICULUM.md` change accompanies the decision; no band is recorded for the standalone SG 27 Activity 2-A because catalogue conventions attach bands to families and assessments.
* `45-kupp-code-activity-spec.md` (SPEC-006) — K-Upp `code_py` authoring spec: vendored Brython runtime constraints, test-format rules (single `TestCase` class), the pre-filled score flow, and validation tiers — kept separate from the CPython rules in `42-unittest-spec.md`.

### Verified

* K-Upp runtime constraints probed through the real `brython-runner.js` against the vendored Brython (Python 3.12.0 final): `time.sleep()` raises `NotImplementedError`; file modes `"a"`/`"x"` raise `ValueError`; modes `"w"`/`"r"` work; virtual files persist within one page session only and never across browsers; classes, composition, inheritance, `super()`, f-strings and `json/math/random/sys` imports work.
* SG 27 Activity 2-A eight-test suite through the real runner: reference solution 8/8 pass; god-class mutant 0/8 (T5 fails); reader-with-file-duties mutant 3/8 (T5 fails); wrong-order mutant 7/8 (T8 fails); results parsed correctly; identical results in a clean browser context; gradebook-neutralized reference re-run 8/8; score pre-fill math confirmed with `lib/grading.js` (8/8→8, 7/8→7, 3/8→3, 0/8→0).
* Platform runner counting issue discovered and documented in k-upp_lms `docs/reference/python/brython-test-format.md`: a test block with more than one `TestCase` class reports inflated totals (3+2+3 classes → `tests_run: 16`) and a wrong passed/total ratio when any test fails — author in one class until the runner is fixed.

### Deprecated

* Nothing.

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
  `k-upp_lms/plans/sensor-abc-activity.md` line 493 ships the vacuous
  `assertRaises(TypeError, Sensor, msg=…)` form; fix before that
  scaffolded activity is used.
* Staging note: `43-oop-class-spec.md` (§2b) is **not** part of the
  Family 190 commit — the file also carries pre-existing uncommitted
  §2/§2a work, so safe separation of the two changes is not possible; it
  stays unstaged for the owner to stage with his spec work.

## Version 0.5.0 — Family 180 Problem 01: Cookie Order

Release Date:

2026-12-18

### Added

* `Family-180-UML-Based-Class-Implementation/` — new Band 2 family (owner
  decision): *read a published UML class diagram as the implementation
  contract and implement the classes it specifies, including class names,
  typed attributes, constructor parameter order, method signatures, and the
  published relationship.* The diagram is the sole carrier of structure, the
  statement publishes behavior only, and the starter carries no skeleton.
* `Family-180-UML-Based-Class-Implementation/01-Cookie-Order/` — first
  assessment, adapted from SG 15 Annex C
  (SG 15, *Fundamentals of Software Development Life Cycle (SDLC)*,
  line 401). Two related classes (`Cookie`, `Order`) from one Mermaid
  `classDiagram`, one association, 8 equal-weight tests. No inheritance,
  visibility, or multiplicity — SG 15 mentions none of them.
* **Published contract:** `Cookie(flavor, price)` with `describe()`;
  `Order(buyer)` with `add_cookie(cookie)` (stores the very object it is
  given, returns nothing) and `total()` (sum of the prices, `0.0` when empty);
  each order owns its own empty list; no printing, no files, no third class.
* Family 180 registered in `tools/verify.py` (`VALID_FAMILY_NUMBERS` and
  `EXPECTED_FOLDERS`), the family README, `OOP_ASSESSMENT_PROGRESSION.md`
  (audit heading/intro and new audit row, Band 2 "Shipped" bullet,
  recommended-order row 6, audit conclusions, Family 030 band column
  `1, 2` → `1`, §8 note, two provenance rows, open question 4, revision
  0.9), root `README.md` (directory tree + new Round 4 section) and
  `inceptions/context.md` (file map, numbering range, Round 4 row).
* SG 15 traceability recorded: the Annex C class diagram (line 401) → Family
  180 Problem 01 as a **PyPractical extension** (the guide has students
  *create* the diagram and grades it with a human rubric); the guide's naming
  conventions and "check relationships between classes" (line 403) are
  retained as source content; multiplicity, visibility, and inheritance are
  excluded because SG 15 never mentions them.

### Verified

* Shipped CPython suite: **8/8**.
* Whole-run injected Brython probe (vendored runtime, real runner template):
  reference **8/8 pass**; unfilled starter **8 `NameError`s** (one per test);
  `related_object_copied` fails exactly the identity test;
  `constructor_param_order` **6** failing tests; `renamed_attribute` **3** —
  counts match CPython. Server log shows `GET /solution.py … 404`, so the
  injected namespace, not a served file, was graded.
* Mermaid diagram parsed by the k-upp LMS's own vendored
  `mermaid.min.js` (`mermaid.parse` → OK).
* Mutation matrix: **14 variants** (unfilled starter + 13), every one fails
  at least one test; per-test attribution recorded in `teacher_notes.md`.
  The "structure supplied in the starter" case is not test-visible by
  construction and is documented as such rather than forced.
* Gate P `180/01` **PASS** · Gate R **PASS** · Gate ALL **63 | 63 PASS |
  0 FAIL** · `run_all_tests.sh` **63 folders / 728 tests** · verifier
  self-tests **22/22** · documentation lint **clean**.
* Baseline delta: 62 → **63** problem folders, 720 → **728** test methods
  (+1 folder, +8 tests).

### Status

* `classroom_tested: false`. **No logged-in LMS activity has been performed
  for this assessment** — the owner verifies every activity by hand in the
  actual K-Upp LMS as it is entered.
* Mermaid rendering in the LMS Markdown problem view is assumed supported per
  the owner's instruction; no presentation-feasibility investigation was
  performed, and progression §5.4 / open question 2 remain open.

## Version 0.4.5 — Family 170 Problem 01: Canteen Sales CSV Parser

Release Date:

2026-12-17

### Added

* `Family-170-Structured-Text-Parsing/` — new Band 3 family (owner decision):
  *parse raw text in a published data format into a specified Python data
  structure, preserving its contents and order and applying the required type
  conversions.* Deliberately **function-based**: its source (SG 20) contains no
  classes, so the shape differs from Families 140/150/160 while the band
  placement does not. Scope excludes summation/averaging, filtering, cleaning,
  grouping, file persistence and interpretation; XML is deferred because the
  vendored Brython runtime has no `xml` module.
* `Family-170-Structured-Text-Parsing/01-Canteen-Sales-CSV-Parser/` — first
  assessment, adapted from SG 20 §3 "Read a CSV file"
  (SG 20, *Handling Data Sources v2*, line 317). Students write
  `parse_sales(csv_text)` from a published textual contract; the starter
  supplies `DEFAULT_CSV_TEXT` (all 20 original records, original order, byte-
  identical to guide lines 54–74) plus the function signature and a placeholder
  `return []` per SPEC-002. 8 equal-weight tests. No file I/O, no JSON, no
  statistics.
* **Parsing contract (published):** header row `item,quantity,price` excluded
  from the records; one dictionary per record in input order with exactly
  `item` (`str`), `quantity` (`int`), `price` (`float`); a quoted `item` may
  contain a comma and the quotes are not part of the value; blank lines are
  ignored; text with no trailing newline keeps its last record; header-only
  input → `[]`; returns the list and prints nothing; no totals or averages.
* Family 170 registered in `tools/verify.py` (`VALID_FAMILY_NUMBERS` and
  `EXPECTED_FOLDERS`), the family README, `OOP_ASSESSMENT_PROGRESSION.md`
  (audit heading/intro, new audit row, Band 3 SG 20 traceability bullet, new
  conclusions bullet, two provenance rows, revision 0.6), root `README.md`
  (tree + Round 3 paragraph) and `inceptions/context.md` (file map, numbering
  range, Round 3 row).
* SG 20 traceability recorded: §3 "Read a CSV file" → Family 170 Problem 01;
  §4 "Read TXT and JSON files" → possible future Family 170 problems (separate
  authorization required); §5 XML → deferred. CSV was chosen as the first
  format **despite the syllabus recommending JSON** (`topics.md:29`) — recorded
  as a deliberate owner sequencing decision, not a source fact.
* SG 20's four sample outputs are recorded as a source defect (see below).

### Fixed

* The shipped `tests.py` asserts, inside the record-count test, that the
  function prints nothing and that `DEFAULT_CSV_TEXT` is left untouched
  (header first, 21 lines). Both rules are published in the statement, and the
  suite stays at eight equal-weight tests.
* `test_record_values_match_the_dataset` now compares **every field of all 20
  records** against `EXPECTED_RECORDS` — a table computed independently from
  the starter's dataset with a hand-written character scanner, with no
  `solution.py` involvement — instead of spot-checking three records and a
  repeat count. The suite stays at eight equal-weight tests.

### Verified

* **Independent expected-value check (pre-authoring):** an input reader took
  `DEFAULT_CSV_TEXT` from the proposed starter and a hand-written character
  scanner (no `csv` module, no solution code) computed every expected value —
  20 records, first/thirteenth/last records, Water ×4, key order, `str`/`int`/
  `float` types, 21 lines, quantity sum 104, revenue 2,195.00 — and the
  reference solution agreed on the default dataset and on all six fixtures.
  The guide's own sample totals (12 items / 225.00, a three-record subset)
  were rejected and appear nowhere in the assessment.
* **Whole-run injected Brython probe (pre-authoring):** the exact
  `brython-runner.js` template, vendored bundle, real browser; three variants
  (reference, unfilled starter, wrong naive-split answer). Reference 8/8
  `success=True`; unfilled starter 6 failures + 1 error, byte-for-byte the
  same test names as CPython; import-guard fetches for `/solution.py`,
  `/solution/__init__.py` and the two site-packages paths all returned **404**
  (the LMS-faithful signature), so the injected student code is what ran.
* **Exact shipped-solution probe (post-authoring):** run in a directory that
  serves no `solution.py`, so the guard takes the LMS path — see the
  implementation report for counts.
* Mutation matrix: 15 wrong implementations plus the unfilled starter, each
  compiled before running, each failing at least one test. Two of them corrupt
  a single number on an intermediate record while leaving its item name, its
  position and its type intact (`corrupt_intermediate_quantity`,
  `corrupt_intermediate_price`); each fails exactly
  `test_record_values_match_the_dataset`, which is the strengthened test.
* Gate P, Gate R, Gate ALL, `run_all_tests.sh`, `tools/test_verify_checks.py`
  and the documentation lint — see the implementation report for exact counts.
* Constructor AST checks are **not applicable**: this assessment is
  function-based.

### Source defects reported, not corrected

* All four SG 20 sample outputs (lines 345–353, 374–379, 394–399, 423–431)
  describe the first three records only — 12 items and 225.00 — while the
  datasets printed beside them hold 20 records (104 items, 2,195.00).
* `read_xml.py` calls `root.findall("product")` while the dataset uses
  `<canteen_item>` (lines 214, 413); SG 20's XML code therefore prints nothing.
* Line 321 names `sales.csv` while the code opens `sg20_csv_canteen.csv`.
* The export duplicates the whole guide body at lines 465–904.

## Version 0.4.4 — Family 160 Problem 01: Cafe Sales by Category

Release Date:

2026-12-17

### Added

* `Family-160-Class-Based-Collection-Grouping/` — new Band 3 family (owner
  decision): *implement a class that owns a collection of structured records,
  groups them by a specified key, and computes specified aggregate values for
  each group.* Scope is deliberately narrow — whole-dataset descriptive
  statistics, filtering, cleaning/deduplication, JSON/file persistence,
  interpretation and arbitrary data processing are excluded, and the README
  states that this is **data** grouping, unrelated to Family 120's UML
  relationship aggregation.
* `Family-160-Class-Based-Collection-Grouping/01-Cafe-Sales-By-Category/` —
  first assessment, adapted from SG 19 Activity 2
  (SG 19, *Basic Data Analysis - Version 2*, line 202). Students
  write `Cafe`, `__init__(self)`, and `aggregate_sales(self)` from a textual
  class contract; the starter supplies only `DEFAULT_SALES` (all 20 original
  records, original order, six fields) and the schema. 8 equal-weight tests.
  No file I/O, no JSON, no statistics module.
* **Aggregation contract (published):** group by `category`;
  `items_sold` = sum of `quantity_sold`; `total_revenue` = sum of
  `unit_price * quantity_sold` rounded to 2 dp; `avg_unit_price` = the
  **unweighted** mean of `unit_price` rounded to 2 dp (explicitly not
  revenue ÷ units); keys in first-appearance order; empty collection → `{}`;
  returns the nested dictionary and prints nothing; never mutates
  `DEFAULT_SALES` or the instance's records.
* Family 160 registered in `tools/verify.py` (`VALID_FAMILY_NUMBERS` and
  `EXPECTED_FOLDERS`), the family README, `OOP_ASSESSMENT_PROGRESSION.md`
  (audit heading/intro, new audit row, Band 3 placement bullet, conclusions,
  revision 0.5), root `README.md` (tree + Round 3) and `inceptions/context.md`
  (file map, numbering range, Round 3 row). `CURRICULUM.md` was inspected and
  needs no change: it contains no `Family-` registry at all (0 occurrences).
* SG 19 traceability recorded: Activity 1 → Family 140 Problem 02
  (filtering), Activity 2 → Family 160 Problem 01 (grouping and aggregation)
  — same guide, different objectives, not equivalent assessments.

### Fixed

* Test 1 now also asserts the published seed survives untouched (20 records,
  original ids 201-220, exactly the six published fields), folded into the
  existing ownership test so the suite stays at eight equal-weight tests.
  Without it, an implementation that writes into `DEFAULT_SALES` — the source's
  own `compute_summary_stats()` does exactly that (SG 19 line 230) — could pass
  every other test.

### Verified

* Pre-authoring numeric probe in the real Brython runtime (vendored
  `brython.min.js` 1,181,069 B + `brython_stdlib.js` 4,138,465 B, exact
  `brython-runner.js` injected template): `round()` on six values, the four
  category totals/averages, nested-dict equality, key order and `repr()` are
  byte-identical to CPython; empty input returns `{}`; the method prints
  nothing; fresh list/dicts confirmed. No rounding or output substitution was
  needed, so the approved contract shipped unchanged.
* Gate P: deliverables complete, 8 tests, worked example matches
  `solution.py`; Gate R PASS; Gate ALL 61 problem folders, 61 PASS, 0 FAIL;
  `run_all_tests.sh` 61 folders OK, 712 tests (was 60 / 704 — +1 folder,
  +8 tests, both from the new assessment); `tools/test_verify_checks.py`
  22/22; doc/link/Mermaid lint exit 0.
* Constructor AST: `node.name == "__init__"` is `True`, hex
  `5f5f696e69745f5f`, length 8, args `['self']`; class methods
  `['__init__', 'aggregate_sales']`; no bare `init`.
* 13 wrong implementations each fail at least one test, run through the
  skill's `scripts/mutation_matrix.py` (exit 0, "all variants graded"):
  unfilled starter 1 error, missing constructor 6, shared list 1, shared
  dictionaries 1, records-instead-of-aggregates 4, average = revenue ÷ units 2,
  wrong numeric field 2, alphabetically sorted categories 1, divide by the
  dataset size 2, seed mutated 5, print instead of return 7, one aggregate
  omitted 2, wrong empty-input behavior 1. Two fixture defects were found and
  fixed before interpretation (a docstring slice that produced an
  `IndentationError`, and an assertion that mistook the docstring's mention of
  `avg_unit_price` for the field itself); both were compiled before running.
* End-to-end Brython run of the shipped files through the injected runner:
  teacher solution 8/8 `success=True`; values, `repr`, key order and `round()`
  all identical to CPython.

## Version 0.4.3 — Family 150 Problem 02: Student Duplicate Remover

Release Date:

2026-12-17

### Added

* `Family-150-Class-Based-Collection-Cleaning/02-Student-Duplicate-Remover/`
  — second assessment of the Band 3 cleaning family, adapted from SG 18
  Activity 2 (line 157, "remove duplicate student information" / "display/print
  the records that were removed") and Activity 3 (line 162, `remove_duplicate()`
  as a named requirement). Students write `Students`, `__init__(self)`, and
  `remove_duplicates(self)` from a textual class contract; the starter supplies
  only `DEFAULT_STUDENTS` (the same seven records as Assessment 01) and the
  schema. 8 equal-weight tests. No file I/O, no JSON, no missing-value
  cleaning.
* **Duplicate rule (published):** two records are duplicates only when all
  four fields — `id`, `name`, `math`, `science` — are equal; keep the first
  occurrence, remove every later exact occurrence, report each removal once in
  encounter order as `<id> <name> <math> <science>`, preserve survivor order,
  print nothing when there are no duplicates, and print nothing on a repeated
  call. Matching `id` alone does not establish duplication, and a `None` grade
  is an ordinary value — incompleteness is not a removal reason. This is an
  explicit PyPractical completion of the guide's undefined term: SG 18 line
  129 defines duplicates only as "the same record appearing more than once",
  and Activity 3 never says which fields must match.
* Family 150 documentation updated (family README variants table + revision
  1.1, progression audit row now 2 problems from SG 18 Activity 2 + Activity
  3, Band 3 placement bullet, conclusions, revision 0.4, root README Round 3,
  `inceptions/context.md` file map).

### Fixed

* Stale "deduplication deferred" wording in the family README, the
  progression placement/conclusions text, the root README and the context
  file map — Assessment 02 now exists, and all four now name both assessments
  and state that they are related but not isomorphic.

### Verified

* Gate P: deliverables complete, 8 tests, worked example matches
  `solution.py`; Gate R PASS; Gate ALL 60 problem folders, 60 PASS, 0 FAIL;
  `run_all_tests.sh` 60 folders OK, 704 tests (was 59 / 696 — +1 folder,
  +8 tests, both from the new assessment); `tools/test_verify_checks.py`
  22/22; doc/link/Mermaid lint exit 0.
* Expected values independently recomputed from `starter.py` with a separately
  written deduplicator (removal line, survivor ids `[1, 2, 4, 5, 6, 7]`,
  repeated call silent, ownership, `DEFAULT_STUDENTS` untouched, the
  same-id/different-field boundary keeping all three records, the
  three-occurrence fixture removing exactly two) and checked against the
  worked example and the `tests.py` literals.
* Constructor AST, both assessments: `node.name == "__init__"` is `True`, hex
  `5f5f696e69745f5f`, length 8, args `['self']`; no bare `init` method.
* 13 wrong implementations each fail at least one test, run through the
  skill's `scripts/mutation_matrix.py` (exit 0, "all variants graded"):
  unfilled starter 1 error, shared list 1, shared dictionaries 1, missing
  constructor 4, id-based deduplication 1, remove-all-copies 5, keep-last 4,
  sorted survivors 1, no print 3, print twice 3, extra header 5, return
  instead of print 3, no-op 5. Two fixture defects were found and fixed
  before interpretation (an `if` branch left bodyless after deleting its
  `print`, and a nested-`if` rewrite that broke indentation); both were
  re-compiled and re-run rather than counted.
* Brython runtime probe using the LMS vendored bundle and the exact
  `public/js/brython-runner.js` injected-program template: teacher solution
  8/8 pass; unfilled starter 8 errors; id-based deduplication 1 failure
  (the hidden same-id boundary test); keep-last 4; extra header 5 — identical
  counts to CPython.

## Version 0.4.2 — Family 150 Problem 01: Student Data Cleaner

Release Date:

2026-12-17

### Added

* `Family-150-Class-Based-Collection-Cleaning/` — Band 3 family (owner
  decision): *implement a class that owns a collection of structured records,
  removes records according to a specified data-quality criterion, reports
  each removed record, and preserves the order of surviving records.* Scope
  is deliberately narrow — aggregation, statistics, normalization,
  persistence and arbitrary data processing are excluded, and the family's
  README explicitly does **not** call its assessments isomorphic, because
  different cleaning criteria are different objectives.
* `Family-150-Class-Based-Collection-Cleaning/01-Student-Data-Cleaner/` —
  first assessment, adapted from SG 18 Activity 2
  (SG 18, *Introduction to Data Handling (reading and writing data
  from a text file) Version1*, line 157). Students write `Students`,
  `__init__(self)`, and `clean_data(self)` from a textual class contract; the
  starter supplies only `DEFAULT_STUDENTS` (the four original SG 18 records in
  order, plus three disclosed synthetic records for boundary coverage). 8
  equal-weight tests. No file I/O, no JSON, no duplicate removal.
* **Missing-value policy (published):** a grade is missing only when its
  value is `None`; a grade of `0` is valid; a record is removed when `math`
  **or** `science` is `None`; a both-missing record is reported once;
  survivors keep entry order. This corrects the guide's `if not` bug, which
  discards a legitimate zero grade. Empty strings and absent keys are outside
  the published schema and are neither required nor tested.
* Family 150 registered in `tools/verify.py` (`VALID_FAMILY_NUMBERS` and
  `EXPECTED_FOLDERS`), the family README, `OOP_ASSESSMENT_PROGRESSION.md`
  (audit row, Band 3 placement, conclusions, revision 0.3), root `README.md`
  (tree + Round 3) and `inceptions/context.md` (file map, numbering range,
  Round 3 row).

### Fixed

* `OOP_ASSESSMENT_PROGRESSION.md`: placement-audit heading now spans
  Family 010 – Family 150 and the Band 3 conclusions record that cleaning
  finally has a home (previously listed as still needing a placement
  decision).

### Verified

* Gate P: deliverables complete, 8 tests, worked example matches
  `solution.py`; Gate R PASS; Gate ALL 59 problem folders, 59 PASS, 0 FAIL;
  `run_all_tests.sh` 59 folders OK, 696 tests (was 58 / 688 — +1 folder,
  +8 tests, both from the new assessment); `tools/test_verify_checks.py`
  22/22; doc/link/Mermaid lint exit 0.
* Expected values independently recomputed from `starter.py` with a separately
  written cleaner (removal lines, survivor ids `[1, 1, 4, 7]`, second call
  prints nothing, ownership, `DEFAULT_STUDENTS` untouched) and checked against
  the worked example and the `tests.py` literals.
* Constructor AST: `node.name == "__init__"` is `True`, hex
  `5f5f696e69745f5f`, length 8, args `['self']`; no bare `init` method.
* 11 wrong implementations each fail the suite (unfilled starter 1 error,
  missing constructor 7 errors, shared list 1 failure, shared dictionaries 1
  failure, `if not` falsy check 3, `and` instead of `or` 4, no-op 5, sorted
  survivors 2, extra success message 2, return instead of print 4,
  both-missing reported twice 2) — none passes.
* Brython runtime probe using the LMS vendored bundle and the exact
  `public/js/brython-runner.js` injected-program template: teacher solution
  8/8 pass; unfilled starter, shared dictionaries, falsy `not` check and
  `and`-instead-of-`or` variants all fail as predicted — identical behaviour
  to CPython.

## Version 0.4.1 — Family 140 Problem 02: Product Stock Filter

Release Date:

2026-12-16

### Added

* `Family-140-Class-Based-Collection-Filtering/02-Product-Stock-Filter/` —
  second assessment of the family, adapted from SG 19 Activity 1
  (*Data Filtering and Statistical Computation*,
  SG 19, *Basic Data Analysis - Version 2*, line 100). Students
  write `Product`, `__init__`, and `filter_by_stock(stock)` from a textual
  class contract; the starter supplies only `DEFAULT_PRODUCTS` (the five
  original records, four-field schema `inum`/`name`/`price`/`stock`). Inclusive
  `<=` threshold on stock, published line format, roster-order output, empty
  result prints nothing. 8 equal-weight tests.
* SG 19's second objective — `compute_summary_stats` and `import statistics`
  (6 of the guide's 20 rubric points) — is **excluded**: filtering only, so the
  assessment keeps one primary learning objective. JSON, `read_json()`, the
  `filename` parameter and `inventory.json` are excluded by the single-file
  (K-Upp) rule.

### Improved

* `OOP_ASSESSMENT_PROGRESSION.md` family audit row for Family 140: source now
  "SG 18 Activity 1 + SG 19 Activity 1 (adapted)", problem count 1 → 2.
* Family 140 `README.md` assessment table and revision history (1.1); root
  `README.md` repository tree annotation and Round 3 roadmap note now name both
  assessments.

### Verified

* Gate P: deliverables complete, 8 tests, worked example matches
  `solution.py`; Gate R PASS; Gate ALL 58 problem folders, 58 PASS, 0 FAIL;
  `run_all_tests.sh` 58 folders OK, 688 tests (was 57 / 680 — +1 folder,
  +8 tests, both from the new assessment); `tools/test_verify_checks.py` 22/22;
  doc/link/Mermaid lint exit 0.
* Expected outputs independently recomputed from `starter.py` with a separately
  written filter (7 thresholds: 4, 5, 8, 10, 12, 15, 50) and matched against
  `solution.py`, the worked example and the `tests.py` literals; ownership
  checks (fresh list, fresh dictionaries, values equal) pass.
* 9 wrong implementations each fail the suite (unfilled starter 1 suite-level
  error, missing constructor 8 errors, shared list 1 failure, shared
  dictionaries 1 failure, `<` instead of `<=` 3, sorted by stock 3,
  whole-record print 5, extra header 5, return instead of print 5) — none
  passes.
* Brython runtime probe using the LMS vendored bundle and the exact
  `public/js/brython-runner.js` injected-program template: teacher solution
  8/8 pass; unfilled starter 8 errors; shared dictionaries 1 failure; strict
  `<` 3 failures — identical counts to CPython.

## Version 0.4.0 — Family 140 Class-Based Collection Filtering

Release Date:

2026-12-14

### Added

* `Family-140-Class-Based-Collection-Filtering/` — Band 3 family (owner
  decision): *implement a class that owns a collection of structured records
  and filters those records according to a specified criterion.* Scope is
  deliberately narrow — grouping, aggregation, cleaning, sorting-as-an-objective
  and persistence are explicitly outside the family's claim.
* `Family-140-Class-Based-Collection-Filtering/01-Anime-Character-Report/` —
  first assessment, adapted from SG 18 Activity 1
  (SG 18, *Introduction to Data Handling (reading and writing data
  from a text file) Version1*, line 115). Students write `Anime`,
  `__init__`, and `show_characters(powerLevel)` from a textual class contract;
  the starter supplies only `DEFAULT_CHARACTERS` (three original records,
  four-field schema). 8 equal-weight tests. No file I/O, no JSON, no
  `add_character()` (record insertion deferred as a separate capability).
* **SPEC-005 §2a — textual class contract**: a prose design contract is
  permitted for simple classes where a diagram adds no structural
  information. UML stays required where inheritance, associations,
  multiplicities, composition, or interacting classes carry meaning. Mirrored
  in `30-PROBLEM_TEMPLATE.md` §2B, `06-WORKFLOW.md`, `42-unittest-spec.md`,
  and `OOP_ASSESSMENT_PROGRESSION.md` Bands 2–3.

### Fixed

* `OOP_ASSESSMENT_PROGRESSION.md`: family audit counted 13 families (14
  existed); Family 030 problem count 4 → 5; open question 4 (Band 3
  placement) resolved as Family 140; revision history row added.
* Root `README.md` repository tree was missing Family 110 and Family 120, and
  claimed each family holds 3–4 problems (they hold 1–9).

### Verified

* Gate R PASS; Gate ALL 57 problem folders, 57 PASS, 0 FAIL;
  `run_all_tests.sh` 57 folders OK, 680 tests (was 56 / 672 — +1 folder,
  +8 tests, both from the new assessment); `tools/test_verify_checks.py` 22/22;
  doc/link/Mermaid lint exit 0.
* Expected outputs independently recomputed from `starter.py` with a separately
  written filter (6 thresholds) and re-checked against the `tests.py` literals.
* 9 wrong implementations each fail the suite (unfilled starter, missing
  constructor, shared list, shared dictionaries, `>` instead of `>=`,
  sorted output, printing whole records, extra heading, return-instead-of-print).
* Brython (vendored LMS bundle + the injected `SimpleTestRunner` template):
  teacher solution 8/8 success; unfilled starter 8 errors; shared-dictionaries
  1 failure; `>` 3 failures. Classroom testing still incomplete
  (`classroom_tested: false`).

---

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
