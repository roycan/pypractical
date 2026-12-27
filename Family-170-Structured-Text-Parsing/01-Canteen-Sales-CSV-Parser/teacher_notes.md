# Teacher Notes — Canteen Sales CSV Parser

Family 170, Problem 01 · SG 20 §3 "Read a CSV file"
(`references/SG 20 Handling Data Sources v2.md`, line 317)

---

## Learning Objectives

**Primary:** parse raw text in a published data format into a specified Python
data structure, preserving its contents and order and applying the required
type conversions.

What students should be able to do afterwards:

- read a CSV block that starts with a header row and turn it into records;
- keep the record order the text gives them, including repeated items;
- convert text values to `int` and `float` at the right moment;
- quote a field that contains a comma, and know why the quotes disappear;
- ignore blank lines without losing a record.

**Deliberately not taught here:** totals, averages and any other whole-dataset
statistic. SG 20's module objective 3 ("calculate sums and averages") is a
separate objective that is **deferred to a future assessment** — owner decision,
2026-12-17. A student who adds up quantities in this function is solving a
different problem; the suite does not reward it and does not punish it.

## Concepts Reinforced

Functions, parameters, return values, strings, lists of dictionaries,
`for` loops, `int()` / `float()` conversion, string splitting, the header-row
convention, order preservation.

---

## Provenance

Guide: `references/SG 20 Handling Data Sources v2.md` (read in full this
session; the export repeats its whole body at lines 465–904).

| Retained from SG 20 | Source |
|---|---|
| School-canteen sales scenario and the `item,quantity,price` schema | lines 44, 54 |
| The 20 CSV records, verbatim and in original order | lines 54–74 |
| "Values read from a CSV file are strings. Use `int()` and `float()` before doing calculations." | line 319 |
| `csv.DictReader` uses the first row as the field names | line 319 |
| Header row excluded from the data records | line 332 (`DictReader`) |
| Repeated items are ordinary records (Water appears four times) | lines 55, 59, 65, 68 |

The shipped `DEFAULT_CSV_TEXT` was compared byte-for-byte against guide lines
54–74 before it entered the starter: identical, 21 lines, 287 bytes, no
trailing newline.

| PyPractical adaptation | Why |
|---|---|
| Dataset seeded as a module-level string instead of a downloaded `sg20_csv_canteen.csv` | K-Upp grades one Python file; there is no readable on-disk data file. Recorded in `OOP_ASSESSMENT_PROGRESSION.md` §9 as a proposed adaptation. |
| One function returning records instead of a script that prints totals | The learning objective is parsing; printing and totalling are separate behaviors. |
| Exact output contract: field names, field order, types, input order, blank-line rule, header-only → `[]` | The guide never states these; automated grading needs them published. |
| Quoted-comma fixture | The shipped 20 records contain no quoted field, so the rule is published in the statement and exercised by a test-only fixture. |
| Equal-weight 8-test `unittest` scoring | Replaces the guide's no-rubric-for-§3 presentation. |

| Removed or deferred | Source / reason |
|---|---|
| `open(...)`, `with`, filenames, "run it while that folder is your current working folder" | lines 321, 331 — no file system in the runtime |
| GitHub download of the datasets | line 49 |
| The printed per-row amounts and the two totals | lines 339, 341–342 — presentation, and it is the deferred summation objective |
| XML (§5, lines 401–431) | the vendored Brython runtime has no `xml` module — owner decision: deferred |
| TXT and JSON variants (§4, lines 355–399) | possible future Family 170 problems; owner authorization required first |
| Independent Learning Activity 1 and its rubric | line 435 — non-graded, pairs, multi-file submission, written analysis |
| Sample totals from the guide's sample output | see defect 1 below — they describe a 3-record subset |

### Owner decisions recorded for this assessment (2026-12-17)

1. **CSV is the first format**, even though the syllabus entry recommends JSON
   (`topics.md:29` — "SG 20 Handling Data Sources [choose one: JSON
   (recommended), CSV, TXT, or XML files]"). This is a deliberate sequencing
   decision, not a property of the source: CSV carries the header row, the
   quoted-field rule and the string-to-number conversion, so it teaches more of
   the format skill in one pass. JSON and TXT remain possible future Family 170
   problems.
2. **Function-based, no classes.** SG 20 contains no classes at all; the
   starter follows SPEC-002 (module docstring, function definition, function
   docstring, TODO, placeholder `return []`).
3. **`price` is a `float`**, matching the guide's own `float(row["price"])`
   (line 335) — so `15` becomes `15.0`.
4. **Blank lines are ignored; the data is otherwise well formed.** Missing and
   extra field behavior is outside the published contract and is not tested.
5. **Summation and averaging are deferred** to a separate future objective.

### Source defects — reported, not corrected (the export is the owner's file)

1. **Every sample output in SG 20 describes a 3-record subset, not the shipped
   datasets.** Recomputed from the guide: the 20 CSV records give **104 items
   and 2,195.00 of sales**; the guide prints `Total items sold: 12` /
   `Total sales: 225.0` (lines 345–353), `Total: 12` / `Average: 4.0`
   (374–379), `Total sales: 225` / `Average sales per product: 75.0`
   (394–399) and the same 12/4.0 for XML (423–431). Each equals the **first
   three records only** (4+3+5 = 12, 60+105+60 = 225). Root cause: the
   narrative says "three products" (lines 44, 403) while the datasets hold 20.
   No number from those sample outputs appears in this assessment.
2. `read_xml.py` calls `root.findall("product")` (line 413) while the dataset
   uses `<canteen_item>` (line 214; 20 occurrences, zero `<product>`), so the
   shipped XML code prints nothing and totals 0. Already recorded in
   `OOP_ASSESSMENT_PROGRESSION.md` §9; re-verified this session.
3. Line 321 says to save the script "in the same folder as **sales.csv**"
   while the code opens `sg20_csv_canteen.csv` (line 331).
4. The export duplicates the whole guide body (lines 465–904) and renumbers
   the module objectives 4–6 in the copy (lines 477–479).

---

## The Eight Tests

| # | Test | Behavior graded |
|---|---|---|
| 1 | `test_default_dataset_returns_twenty_records` | 20 records from the default dataset; nothing printed; the dataset itself untouched (header first, 21 lines) |
| 2 | `test_record_values_match_the_dataset` | **every field of all 20 records** — `item`, `quantity` and `price` of each, in input order, against `EXPECTED_RECORDS` (a table computed independently of `solution.py`, see below) |
| 3 | `test_field_types_are_converted` | keys are `item`, `quantity`, `price` in that order; `str` / `int` / `float` |
| 4 | `test_input_order_is_preserved` | the 20 items in recorded order (a sorted answer fails) |
| 5 | `test_quoted_field_with_comma_stays_one_value` | `"Chocolate Bar, large"` is one value |
| 6 | `test_blank_lines_are_ignored` | blank lines produce no record |
| 7 | `test_text_without_trailing_newline` | the last record survives when the text ends without a newline |
| 8 | `test_header_only_input_returns_empty_list` (**hidden**) | header-only text → `[]`, with and without a trailing newline |

Scoring policy is unchanged: **8 equal-weight tests**. Test 1 also carries the
"prints nothing" and "dataset untouched" assertions because the suite is fixed
at eight; both are published in the statement's Constraints.

Every expected value was produced by an independent checker that reads its
input from the **starter** and parses it with a hand-written character scanner
(no `csv` module, no solution code), then compared with the reference
solution's output. The independent computation and the solution agreed on the
default dataset and on all six fixtures. Test 2 embeds that computation as
`EXPECTED_RECORDS` — all 20 records with all three fields each — so the test
never derives an expected value from `solution.py`. The table was also checked
line by line against the dataset printed in the study guide (lines 54–74).

## Mutation / non-vacuity matrix

Run with `scripts/mutation_matrix.py`; every variant is compiled before it is
run, and each must fail at least one test. **15 wrong implementations** plus
the unfilled starter were run, including
`corrupt_intermediate_quantity` (record 13's `quantity` 10 → 11, item name,
position and `int` type untouched) and `corrupt_intermediate_price` (record 6's
`price` 15.0 → 15.5, item name, position and `float` type untouched) — each of
those fails exactly `test_record_values_match_the_dataset`, which is the test
that now compares all 20 records field by field. Results are in the
implementation report for this assessment.

## Runtime evidence

- **Static:** `csv`, `io`, `json`, `statistics` present in the vendored
  `brython_stdlib.js` VFS (445 modules); `xml` absent.
- **Standalone browser probe:** `csv.DictReader` over `io.StringIO` — header
  parsing, quoted commas, blank-line skipping, missing/extra field handling,
  no-trailing-newline, header-only → `[]`, `csv.writer` round-trip, `int` /
  `float` / `round`, `json.loads` — all verified in the real runtime.
- **Whole-run injected probe:** the exact `brython-runner.js` template, three
  variants (reference, unfilled starter, wrong answer), real browser, vendored
  bundle. The import guard fetched `/solution.py` and got **404** (the
  LMS-faithful signature), so the injected student code is what ran. Reference
  8/8 `success=True`; unfilled starter 6 failures + 1 error, identical to
  CPython.
- **Exact shipped-solution probe:** run after authoring — see the
  implementation report.
- **Logged-in LMS submission:** **not performed.** The owner will verify the
  solution by hand in K-Upp; that check is pending.
- **Classroom testing:** `classroom_tested: false`. Difficulty 3/5 and
  25 minutes are provisional.

---

## Common Mistakes (expected)

- Returning the values as text — `quantity` stays `"4"` instead of `4`.
- Splitting every line on commas, which shreds `"Chocolate Bar, large"` into
  three pieces (this is exactly what test 5 catches).
- Keeping the header as the first record, or dropping it from the field names.
- Losing the last record when the text has no trailing newline.
- Sorting the records by item name, or dropping repeats as "duplicates".
- Returning a dictionary of records instead of a list of dictionaries.
- Printing the list instead of returning it.
- Computing totals while parsing — that is the deferred objective, not this one.

## Suggested teaching strategy

1. Show the three-line excerpt in the statement and ask what one record looks
   like as a dictionary — before any code.
2. Let students hand-parse the first two records; then ask what changes for
   `"Chocolate Bar, large"`.
3. Discuss why `price` must be `float` while `quantity` is `int`.
4. Ask where the four Water records go. The answer is: four dictionaries, in
   place.
5. Run the suite locally (`python3 -m unittest tests`) and let students read a
   failure message before changing code.

## Verification notes for the reviewer

- Constructor AST checks do not apply: this assessment is function-based.
- The starter supplies the signature and a placeholder `return []` per
  SPEC-002, so the unfilled submission runs and reports 7 failing tests
  locally (header-only passes, because `[]` is the right answer for it).
- `problem.md`'s `## Example` block is the exact stdout of `solution.py`
  (Gate P compares them).
