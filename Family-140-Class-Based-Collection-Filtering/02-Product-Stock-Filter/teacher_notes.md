# Teacher Notes — Product Stock Filter

> Family 140 · Class-Based Collection Filtering · Assessment 02 · Difficulty 3/5 · ~20 minutes

## Learning Objective

Students implement **one class from a published specification**: a class whose
state owns a collection of structured records, plus a method that filters that
collection by a threshold.

This is a **Band 3** assessment (`OOP_ASSESSMENT_PROGRESSION.md`): the student
owns the class, the constructor, and the data flow. The dataset and the class
contract are given; no second class, no relationships, no persistence.

One primary objective only — **filtering a class-owned collection**. The
guide's second objective, descriptive statistics, is deliberately **not** part
of this assessment.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| `DEFAULT_PRODUCTS` (the five default records) and its four-field schema | `class Product` with its class docstring |
| The textual class contract in `problem.md` | `__init__(self)` — a fresh list of fresh record copies |
| The method names, signatures, and behavior rules | `filter_by_stock(self, stock)` |
| Everything outside the `TODO` | The two method docstrings |

The starter contains **no** class, constructor, signature, or body — students
build the class from the specification.

## Expected Behavior

- Each `Product` object owns a fresh list of fresh dictionary copies: no shared
  list between instances, and no record shared with `DEFAULT_PRODUCTS`.
  Equivalent copying expressions are accepted; the expression itself is never
  graded.
- `stock` is compared with `<=`: a product exactly at the threshold is printed.
- One line per matching product, formatted exactly
  `<inum> (<name>) - Stock: <stock>` with no leading or trailing spaces.
- Matches are printed in collection order — never sorted by stock quantity.
- Nothing is printed when no product matches (not even a blank line).
- Nothing else is printed: no header, no count, no labels.
- `price` is part of the record but is never printed by this method.

The eight tests are equal-weight and cover: collection ownership (the full
collection, list and records), at or below the threshold, exactly at the
threshold, above the threshold, order preservation, no match, a single match,
and a threshold falling between two stock values.

## Provenance and Adaptations (SG 19 Activity 1)

Source: `references/SG 19 Basic Data Analysis - Version 2.md` — Activity 1,
*Data Filtering and Statistical Computation* (line 100; 20 minutes, 20 points).
Key lines: dataset line 109, `Product` class line 114, `filter_by_stock` task
line 119, statistics task line 124, driver lines 133 and 138, rubric lines
155–158.

**Retained from SG 19:**

- the `Product` class concept and its `products` instance variable;
- the product collection as a list of dictionaries;
- the four-field record structure (`inum`, `name`, `price`, `stock`);
- all five records and their original order (Notebook 20, Pen Set 8, Stapler 5,
  Folder 50, Calculator 12);
- `filter_by_stock(self, stock)` and its inclusive rule — the guide's own task
  says "a stock quantity of 15 or lower", its driver comment says
  "stock <= 15", and its rubric awards points for printing "a stock quantity of
  15 or lower";
- printing one line per filtered product (the guide's task 6 prints the
  filtered products and the rubric scores "Filtered Products Printing").

**Excluded — the guide's second objective:**

- `compute_summary_stats` / `compute_summary_statistics` (task 4) and the
  statistics printing (task 7): count, total, mean, median, min and max price;
- `import statistics`.

The guide's stated learning objective is two-part ("filters out low-stock items
**and** computes descriptive statistics on pricing and inventory levels") and
its rubric splits 5+4 points for filtering against 6 points for statistics.
This assessment keeps the filtering half only. Statistics is a separate
learning objective with a separate assessment — do not add it here, and do not
let a student's extra mean/median code count toward this score.

**Excluded — the single-file (K-Upp) rule:**

- `import json`, `read_json()`, and the `filename="inventory.json"`
  constructor parameter;
- task 1 (writing `inventory.json`) and task 2 (reading it back);
- any second submitted file.

**PyPractical adaptations:**

- the seed is an in-memory module-level list (`DEFAULT_PRODUCTS`) in the one
  submitted file, instead of the guide's `inventory_data = {"products": [...]}`
  wrapper written to and read from `inventory.json`;
- students implement the class, the constructor, and the filter method
  themselves from the textual class contract, instead of uncommenting the
  guide's commented skeleton;
- the constructor takes no parameters (there is no file to name);
- printing moved from the guide's driver loop into the method, because the
  graded submission is one file with no separate driver step;
- `show_products()` (print **every** product) is not part of this assessment —
  printing everything is not filtering and would add a second observable
  behavior;
- `price` is retained in the record schema but omitted from the printed line,
  because price exists to serve the excluded statistics objective;
- an exact output contract is published, because the guide's sample output is
  an image with no specification;
- scoring is equal-weight `unittest` with a percentage score, replacing the
  guide's 20-point rubric.

**Source ambiguity resolved:** the guide's rubric line 155 says "stock < 15"
while the task (line 119), the driver comment (line 138) and rubric line 157
all say "15 or lower". The task statement governs, so the contract is inclusive
(`<=`), exactly as `problem.md` publishes.

**This assessment does not test statistics, file I/O, JSON persistence, or
record insertion.** The in-memory stock list must never be described to
students as a JSON file or as persistence.

## Common Student Mistakes

- Writing the class but leaving `__init__` out, or assigning
  `self.products = DEFAULT_PRODUCTS` so instances share one list (and one
  edit changes every object).
- Copying the list but not the records (`DEFAULT_PRODUCTS[:]`), so the
  dictionaries are still shared.
- Using `<` instead of `<=`, which drops a product exactly at the threshold.
- Using `>`/`>=` (the opposite direction from Assessment 01), which returns
  the high-stock items instead of the low-stock ones.
- Printing the whole record (`print(product)`) instead of the required line
  format.
- Sorting by `stock` (or printing the lowest stock first), which breaks the
  published collection order — the roster order is 20, 8, 5, 50, 12, so a
  sorted report is visibly different.
- Printing a header such as `Stock Report:` or a blank line when nothing
  matches.
- Renaming the attribute (`self.inventory`) or the parameter
  (`self.max_stock`), which breaks the published contract.
- Editing `DEFAULT_PRODUCTS`.
- Adding the guide's statistics (mean, median, total) — that is a different
  objective and is not scored here.

## Suggested Teaching Strategy

1. Read the class contract aloud first: name, one attribute, two methods, and
   the ownership rule. Students should be able to restate it before coding.
2. Trace `filter_by_stock(15)` by hand on the five records, naming each match
   and the line it prints.
3. Ask what changes at exactly `12` to surface the `<=` decision, and what the
   method prints at `4`.
4. Ask why the report comes out 8, 5, 12 instead of 5, 8, 12 — that is where
   the collection-order rule is made or broken.
5. Have students run the suite and read the failing assertion, not just the
   pass count.

## Automatic Assessment

`tests.py` runs 8 equal-weight behavior tests, all through the published
interface (`__init__`, `products`, `filter_by_stock`), with stdout captured
using `contextlib.redirect_stdout` and `io.StringIO`. Every test builds its
own `Product` object; the ownership test performs no mutation, so no test can
contaminate another. The tests assert published behavior only — no loop
structure, no copying expression, no private attributes, no statistics, no
persistence — and introduce no requirement the statement does not publish. A
student's score is the percentage of passing tests.

Classroom testing is **not** complete: `classroom_tested: false` in
`metadata.yml`.