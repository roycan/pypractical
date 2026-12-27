# Family 170 – Structured Text Parsing

## Overview

This family teaches students to turn raw text into data Python can use. The
text arrives as one string — a block of CSV, JSON, or line-per-value TXT — and
the student's job is to read the format's rules, produce the records it
describes, and keep every value and every position the text intended.

The family is deliberately about *parsing*, not about what happens next.
Filtering, cleaning, grouping and aggregating already have their own families
(140, 150, 160); those families start from records that already exist. This
family starts one step earlier, from the text those records came from.

## Primary Learning Objective

Parse raw text in a published data format into a specified Python data
structure, preserving its contents and order and applying the required type
conversions.

**In scope**

- Reading one published text format from a single string.
- Producing the published structure: list of dictionaries, exact field names,
  exact field types.
- Preserving every record and its input order, repeats included.
- Applying the published type conversions (`str` → `int`, `str` → `float`).
- Published boundary rules: blank lines, quoted fields, no trailing newline,
  header-only input.

**Out of scope**

- Summation, averaging and any whole-dataset statistic — a separate future
  objective (owner decision, 2026-12-17).
- Filtering, cleaning, deduplication, grouping and aggregation — Families 140,
  150 and 160.
- File reading, writing and persistence: K-Upp grades one Python file and the
  runtime has no readable data files.
- Interpretation, reporting and presentation formatting.
- XML: the current K-Upp Brython runtime has no `xml` module, so XML parsing
  is deferred until the runtime supports it (verified this session —
  `import xml.etree.ElementTree` raises `ModuleNotFoundError: xml`).

This is **text** parsing. It has nothing to do with Family 120's UML
relationship aggregation, and nothing to do with Family 080's abstraction.

## Concepts Reinforced

- Functions, parameters and return values
- Strings: splitting, stripping, quoting
- Lists and dictionaries as records
- `for` loops over lines and over fields
- `int()` and `float()` conversion at the right moment
- The header-row convention of CSV
- Order preservation as a requirement, not an accident

These support the objective rather than compete with it: no class, no
inheritance, no statistics.

## Prerequisites

Students should already understand:

- Function definitions, parameters and `return`
- Lists and dictionaries
- `for` loops and `if` statements
- `int()` and `float()`
- Reading short program listings

A natural runway is Family 010 (functions and accumulators) and the
collection-based Families 140–160, which all assume records already exist.

## Estimated Classroom Time

- Reading the problem: 3–5 minutes
- Planning: 3–5 minutes
- Coding: 10–15 minutes
- Testing and debugging: 5–10 minutes

Total: approximately **20–30 minutes**

## Difficulty

Intermediate — recorded as `3/5` in each problem's metadata.

## Assessment Type

Independent Practical (Band 3 of `OOP_ASSESSMENT_PROGRESSION.md`).

## Assessment Philosophy

Parsing is the moment where a student stops treating a program's input as
magic. One string becomes twenty dictionaries with real types, in the right
order, with nothing lost and nothing invented — and every one of those words
is a testable promise. The family publishes the promise exactly, then grades
only what the caller can observe, so two very different correct programs both
pass.

## Assessment Variants

| Problem | Story | Status |
| --- | --- | --- |
| 01 Canteen Sales CSV Parser | School canteen sales, CSV with a header row | Complete |
| 02 JSON Records Parser | Same canteen records delivered as a JSON string | Planned |
| 03 Line-per-value TXT Parser | Quantities delivered one number per line | Planned |

All three grade the same objective: format text in, ordered typed records out.
They are equivalent problems with different formats, not different objectives.

## Learning Progression

**Previous family**

- Family 160 – Class-Based Collection Grouping: records already in hand,
  grouped and aggregated.

**Current family**

- Family 170 – Structured Text Parsing: the text that records come from.

**Next**

- Band 4 work (Family 090 / Family 100): objects calling objects.

Note on shape: Families 140, 150 and 160 are class-based, because their
objectives are about a class owning a collection. Family 170 is
**function-based**, because its source (SG 20) contains no classes at all and
the objective is a transformation, not state. The difference is deliberate and
is recorded in the assessment progression.

## Common Student Mistakes

- Returning values as text: `quantity` stays `"4"` instead of `4`.
- Splitting every line on commas, which shreds `"Chocolate Bar, large"`.
- Keeping the header as the first record, or losing it as the field names.
- Dropping the last record when the text has no trailing newline.
- Sorting the records, or dropping repeats as duplicates.
- Returning a dictionary of records instead of a list of records.
- Printing the result instead of returning it.
- Adding up quantities while parsing — the deferred statistics objective.

## Teaching Notes

- Hand-parse the first two records on the board before any code appears.
- Ask what changes when an item contains a comma; let students discover
  quoting instead of being told.
- Ask where the four Water records go. Four dictionaries, in place.
- Run the suite locally and read a failure message together before anyone
  edits code.
- The dataset is data, not an answer: it is printed in the starter exactly as
  the study guide prints it.

## Automatic Assessment

- All grading uses Python `unittest`, run in-browser on Brython through the
  k-upp LMS.
- Eight tests, equal weight; score = percentage of passing tests.
- Test 8 (`test_header_only_input_returns_empty_list`) is hidden.
- The tests grade returned values only. No particular parsing technique is
  required: `csv.DictReader`, `io.StringIO`, or a hand-written splitter all
  pass if the published behavior is met.
- Every expected value was verified by an independent checker that reads its
  input from the starter, not from the solution.

## Future Extensions

- JSON and TXT variants (owner authorization required first).
- The deferred summation/averaging objective as its own assessment.
- Writing records back out with `csv.DictWriter` (output direction).
- Quoted fields that contain line breaks, once the contract is ready for them.
- XML, when the vendored Brython runtime ships an `xml` module.

## Revision History

| Version | Date | Summary |
| --- | --- | --- |
| 1.0 | 2026-12-17 | Initial release: Family 170 created; Problem 01 Canteen Sales CSV Parser (SG 20 §3) |
