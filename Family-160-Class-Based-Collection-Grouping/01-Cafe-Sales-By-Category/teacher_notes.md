# Teacher Notes — Cafe Sales by Category

> Family 160 · Class-Based Collection Grouping · Assessment 01 · Difficulty 3/5 · ~25 minutes

## Learning Objective

Students implement **one class from a published specification**: a class whose
state owns a collection of structured records, plus one method that groups
those records by a published key and computes three published aggregate values
per group, returning the result.

This is a **Band 3** assessment (`OOP_ASSESSMENT_PROGRESSION.md`): the student
owns the class, the constructor, and the data flow. The dataset and the class
contract are given; no second class, no relationships, no persistence.

One primary objective only — **grouping a class-owned collection and
aggregating each group**. Filtering, cleaning, whole-dataset statistics,
file/JSON handling, and interpretation are deliberately **not** part of this
assessment (see Provenance).

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| `DEFAULT_SALES` (the 20 café records) and its six-field schema | `class Cafe` with its class docstring |
| The textual class contract and aggregation contract in `problem.md` | `__init__(self)` with its method docstring |
| The grouping key, the three formulae, the rounding, the order rule | `aggregate_sales(self)` with its method docstring |
| Everything outside the `TODO` | — |

The starter contains **no** class, constructor, method signature, or body —
students build the class from the specification.

## Expected Behavior — the aggregation contract

Published verbatim in `problem.md`:

- Grouping key: `category` (`Coffee`, `Milk Tea`, `Juice`, `Water`).
- `items_sold` = sum of `quantity_sold` in the group.
- `total_revenue` = sum of `unit_price * quantity_sold` in the group,
  rounded to two decimals.
- `avg_unit_price` = arithmetic **mean of `unit_price`** in the group,
  rounded to two decimals — **unweighted**, one vote per record. It is not
  revenue ÷ units (that would give 3.65 for Coffee, not 3.66).
- Return a nested dictionary: `category` → `{"items_sold": …,
  "total_revenue": …, "avg_unit_price": …}` with exactly those three field
  names.
- Categories come out in **first-appearance order**: Coffee, Milk Tea, Juice,
  Water.
- Empty `sales` → `{}`.
- Prints nothing; changes no record; never touches `DEFAULT_SALES`.
- Equivalent grouping techniques are accepted and never graded.

**Expected values (verified in CPython and in the real Brython runtime):**

| Category | Records | Items sold | Total revenue | Average unit price |
|---|---:|---:|---:|---:|
| Coffee | 5 | 235 | 858.00 | 3.66 |
| Milk Tea | 5 | 270 | 1172.00 | 4.28 |
| Juice | 5 | 160 | 490.00 | 3.06 |
| Water | 5 | 350 | 372.50 | 1.10 |

Rounding is `round(value, 2)` applied to the two money values only; `items_sold`
stays a whole number. The runtime probe confirmed `round()` and the nested-dict
float representation are byte-identical between CPython and the vendored
Brython, so these literals are safe to publish.

The eight tests are equal-weight and cover: collection ownership (full
collection, list and records), all four categories present, items sold per
category, total revenue per category, average unit price per category,
first-appearance key order, a controlled single-record-group fixture (which
also asserts the instance's records were not changed), and a hidden test that
an empty collection returns `{}`.

## Provenance (SG 19 Activity 2)

Source: `references/SG 19 Basic Data Analysis - Version 2.md`. Activity 2
begins at **line 202**; supporting lines: dataset **line 219**; grouping task
**lines 233-236**; driver with the three calculations **line 241**; grouping
algorithm **lines 178-185** (and its Learning Resource 2 definition at lines
166-169); rubric **line 261**; module objective 3 **line 42**.

**Retained from SG 19:**

- the Daily Grind Cafe scenario and its purpose (lines 211, 213);
- all 20 original records, in their original order, with all six fields
  (`id`, `day`, `item`, `category`, `unit_price`, `quantity_sold`);
- grouping by `category` (lines 233-234, 241);
- the three aggregates and their formulae, exactly as the source's driver
  computes them (line 241): sum of `quantity_sold`, sum of
  `unit_price * quantity_sold`, and the **unweighted** mean of `unit_price`;
- first-appearance grouping order (the source's driver iterates the grouped
  dictionary, so its output order is Python's insertion order).

**PyPractical adaptations:**

- an in-memory module-level `DEFAULT_SALES` instead of `cafe_sales.json`
  written with `json.dump()` and read with `json.load()`;
- students implement the class and the constructor themselves from a textual
  class contract — the source supplies a commented skeleton to uncomment
  (tasks 2-3), which is a fill-in exercise;
- `filename="cafe_sales.json"` and `read_json()` removed; the attribute is
  published as `sales` (the source's `self.sales = self.read_json()`);
- **the nested aggregate return structure**: in the source the method only
  groups and the *printing* lives in supplied code the student merely
  uncomments (task 5, line 239). Publishing the aggregates as the return
  value makes the objective observable and grades the rubric's verb, "extracts
  the category, quantity sold, revenue, and unit price" (line 261);
- an exact contract for field names, rounding, key order and empty input —
  the source specifies none of these for the method;
- non-mutation of the seed published as a requirement;
- equal-weight `unittest` scoring with a percentage score, replacing the
  25-point rubric.

**Removed or deferred:**

- JSON file creation and reading, `read_json()`, `filename` parameters,
  `import json`, and every external data file (K-Upp grades one Python file);
- `compute_summary_stats()` and **all whole-dataset descriptive statistics**
  (count, total, mean, median, min, max; `import statistics`) — that is a
  separate learning objective (module objective 2, line 41) and is out of this
  family's scope;
- the printed summary table and its column formatting (source task 5 is
  "Uncomment the code" — presentation, not student-written);
- the "highest-selling drink" interpretation (line 213, workflow step 6,
  line 276);
- Google Colab instructions, pair-programming requirements, and the Google
  Drive link used by Activity 1 (line 161).

**This assessment does not teach file persistence or whole-dataset
descriptive statistics.** The in-memory `DEFAULT_SALES` list must never be
described to students as a JSON file.

**Source defects disclosed (not reproduced):**

1. **Variable mismatch in the driver** (line 241): it assigns
   `grouped_sales = daily_grind.aggregate_sales()` and then iterates
   `grouped_categories.items()` — that name never exists, so the printed
   driver would raise `NameError`.
2. **The grouping algorithm contradicts the driver** (lines 233-234 vs 241):
   the instruction tells students to append "the numerical value" to each
   key's list (Learning Resource 2's demo returns `category -> list[numbers]`),
   while the driver indexes `item["quantity_sold"]` and `item["unit_price"]`,
   i.e. it needs `category -> list[records]`. The published nested-aggregate
   return structure **resolves this contradiction**: the method groups records
   internally and returns computed aggregates, so neither reading of the
   source's step list can produce a half-correct submission.
3. **The source mutates its own dataset** (line 230):
   `compute_summary_stats()` writes `total_revenue` into every record. Our
   contract forbids mutation and a test asserts it.

**Relationship to SG 19 Activity 1:** Activity 1 (line 100) is *filtering* a
products dataset plus statistics, and is published as Family 140 Problem 02
(filtering only). Activity 2 (line 202) is *grouping and aggregation* over the
café dataset. Same guide, different datasets, different capabilities, different
rubrics (20 vs 25 points) — **related, not equivalent assessments.**

## Common Student Mistakes

- Writing the class but leaving `__init__` out, or assigning
  `self.sales = DEFAULT_SALES` so instances share one list.
- Copying the list but not the records, so the dictionaries are still shared.
- Returning `category -> list[records]` (the source's step-by-step wording)
  instead of the three aggregates.
- Averaging revenue ÷ units sold instead of the unweighted mean of
  `unit_price` — the most likely error; tests 4 and 5 separate them.
- Dividing by the whole dataset's record count (20) instead of the group's.
- Sorting the categories alphabetically instead of first-appearance order.
- Mutating the seed (adding `total_revenue` to records, as the source does).
- Printing the table instead of returning the dictionary.
- Dropping one aggregate (returning only `items_sold` and `total_revenue`).
- Keying on `day` or `item` instead of `category`.
- Forgetting `{}` for an empty collection, or raising `KeyError` when a new
  category is first seen.
- Renaming the attribute (`self.records`) or the method (`group_sales()`),
  which breaks the published contract.

## Suggested Teaching Strategy

1. Read the class contract and the aggregation contract aloud: one attribute,
   one method, three values, first-appearance order, no printing.
2. Trace one grouping pass by hand: collect the five Water records (they are
   scattered through the list), then compute its three numbers.
3. Ask what Coffee's average is two ways — `(3.50+2.80+4.00+3.80+4.20)/5`
   versus `858/235` — and make the difference the day's punchline.
4. Ask why the categories come out in that order, and what an empty list
   would return.
5. Have students run the suite and read the failing assertion, not just the
   pass count.

## Automatic Assessment

`tests.py` runs 8 equal-weight behavior tests, all through the published
interface (`__init__`, `sales`, `aggregate_sales`), asserting **returned
values** rather than printed output — the method is required to print nothing,
so no stdout capture is needed. Every test builds its own `Cafe` object and
its own fixture records, so no test can contaminate another; fixtures are
assigned to the public `sales` attribute rather than touching the defaults.
No test requires a particular grouping technique, and no test reads a file or
imports a package outside the standard library. A student's score is the
percentage of passing tests.

Classroom testing is **not** complete: `classroom_tested: false` in
`metadata.yml`. Difficulty `3/5` and 25 minutes are provisional values
pending classroom testing.