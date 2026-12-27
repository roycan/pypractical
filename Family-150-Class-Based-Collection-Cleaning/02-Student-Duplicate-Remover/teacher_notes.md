# Teacher Notes — Student Duplicate Remover

> Family 150 · Class-Based Collection Cleaning · Assessment 02 · Difficulty 3/5 · ~20 minutes

## Learning Objective

Students implement **one class from a published specification**: a class whose
state owns a collection of structured records, plus a method that removes the
records that duplicate one already retained, reports each removal, and keeps
the survivors in order.

This is a **Band 3** assessment (`OOP_ASSESSMENT_PROGRESSION.md`): the student
owns the class, the constructor, and the data flow. The dataset and the class
contract are given; no second class, no relationships, no persistence.

One primary objective only — **exact-record deduplication**. Missing-value
handling is deliberately **not** part of this assessment (see Provenance).

Family 150 holds two related but **not isomorphic** assessments: Assessment 01
removes records with missing grades, Assessment 02 removes later exact
duplicates. They share the collection-cleaning structure and grade different
removal criteria.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| `DEFAULT_STUDENTS` (the seven default records) and its four-field schema | `class Students` with its class docstring |
| The textual class contract and duplicate rule in `problem.md` | `__init__(self)` with its method docstring |
| The method name, signature, and behavior rules | `remove_duplicates(self)` with its method docstring |
| Everything outside the `TODO` | — |

The starter contains **no** class, constructor, method signature, or body —
students build the class from the specification.

## Expected Behavior — the duplicate rule

Published verbatim in `problem.md`:

- Two records are duplicates **only if all four fields are equal**: `id`,
  `name`, `math`, `science`.
- Keep the first occurrence; remove every subsequent exact occurrence.
- Removals are printed in encounter order, one line each, exactly
  `<id> <name> <math> <science>`, using Python's normal value representation
  so `None` appears literally.
- Survivors keep their original relative order.
- Matching `id` alone does **not** establish duplication — records that share
  an `id` but differ anywhere else are both kept.
- A grade of `None` is an ordinary value; incompleteness is not a removal
  reason.
- Nothing else is printed: no header, no count, no status message, no blank
  line. Nothing is printed when there are no duplicates.
- A second call after a successful pass prints nothing and changes nothing.
- `DEFAULT_STUDENTS` is never modified; each instance owns a fresh list of
  fresh dictionary copies. Equivalent copying expressions are accepted and
  never graded.

**Out of the published schema:** empty strings and absent dictionary keys
never occur, so they are not part of this problem — no test exercises them.

The eight tests are equal-weight and cover: collection ownership (full
collection, list and records), the default exact-duplicate removal plus the
repeated-call check (folded into that test so the suite stays at eight
equal-weight tests — no scoring-policy change), first occurrence retained,
three occurrences of one record with both later ones reported once, survivor
order on the default sheet, nothing-to-remove (a fixture with no duplicates,
including `None` and `0` records, asserting no output and no change), one
duplicate pair producing exactly one line, and a hidden test that records
sharing an `id` but differing in another field all survive.

## Provenance (SG 18 Activities 2 and 3)

Source: `references/SG 18 - Introduction to Data Handling (reading and writing
data from a text file) Version1.md`. Supporting lines: Activity 2 **line 157**
(its instruction: "remove duplicate student information" and "display/print
the records that were removed either due to duplicate record or incomplete
student information"); Activity 3 **line 162** (`remove_duplicate()` as a
named requirement); Learning Resource 2 **line 129** (the guide's only
definition of duplicates: "Duplicates (e.g., the same record appearing more
than once)").

**Retained from SG 18:**

- the `Students` class concept and its collection of student records;
- the original four-field record structure (`id`, `name`, `math`, `science`);
- the original four records and their order (including the exact duplicate
  Alex Rivera record);
- duplicate removal as an activity requirement (Activity 2's "remove
  duplicate student information"; Activity 3's `remove_duplicate()`);
- reporting the removed duplicate records ("print each one found on the
  screen", Activity 3).

**PyPractical adaptations:**

- a fixed in-memory dataset (`DEFAULT_STUDENTS`) instead of a downloaded JSON
  file;
- students implement the class and the constructor themselves from the
  textual class contract, instead of studying and modifying given code;
- **the exact four-field equality rule** — the guide never states which
  fields have to match, so this is a deliberate PyPractical completion, not a
  quotation from the guide;
- **first-occurrence-wins** — the guide does not say which copy survives;
- the exact output contract (line format, order, once-per-removal rule,
  empty behavior, repeated-call behavior);
- equal-weight `unittest` scoring with a percentage score.

**Removed or deferred:**

- `read_json()`, `update_json()`, `count_records()` and every `filename`
  parameter;
- `import json`, JSON reading and writing, and file persistence;
- **the student-selected dataset** — Activity 3 has each student download an
  arbitrary JSON file, and its teacher note requires that no two students use
  the same source;
- instructor-set scoring — Activity 3 says "The score to be given in this
  challenge activity will be up to your CS3 instructor", which cannot be
  auto-graded;
- missing-value removal as an assessed behavior (it is Assessment 01);
- statistics and summaries.

**Why Activity 3 matters here:** it confirms that deduplication is a named,
separate capability in the guide (`remove_duplicate()` with "find any
duplicate records and print each one found"), but it never defines what makes
two records duplicates. Line 129's definition — "the same record appearing
more than once" — is the closest the guide comes, and it does not say whether
a shared `id` alone is enough. The four-field rule and the first-occurrence
policy are therefore PyPractical decisions and must be taught as such; do not
tell students the guide states them.

**Relationship to Assessment 01:** Assessment 01 covers the guide's other
half — "removing student information with incomplete data" — and explicitly
defers duplicate removal. The two share the same seed records and the same
schema so students meet one dataset twice, but they grade different criteria.

**Guide inconsistencies disclosed** (same activity, as in Assessment 01):
three different titles (lines 23, 54, 157); "(non-graded)" at line 157 vs
"100%" in the outline; Annex A's rubric scoring guide (lines 218-222) written
for Activity 1 and not describing this activity.

**This assessment does not test missing-value cleaning, statistics, file I/O,
or JSON persistence.** The in-memory grade sheet must never be described to
students as a JSON file or as persistence.

## Common Student Mistakes

- Writing the class but leaving `__init__` out, or assigning
  `self.students = DEFAULT_STUDENTS` so instances share one list.
- Copying the list but not the records, so the dictionaries are still shared.
- Removing records because the `id` matches, ignoring the other fields — the
  hidden test is built to catch exactly this.
- Removing every copy of a duplicated record instead of keeping the first.
- Keeping the last occurrence instead of the first, which moves the survivor
  and breaks the order contract.
- Removing records that have a `None` grade — that is Assessment 01's job.
- Sorting the survivors instead of preserving entry order.
- Printing a duplicate more than once (one `print` per field check), or
  printing nothing at all.
- Printing `Data cleaned successfully!`, a header, a count, or a blank line.
- Using a set of records: dictionaries are unhashable, and no technique is
  graded — a list of retained records compares fields directly.
- Renaming the attribute (`self.roster`) or the method (`clean_data()`),
  which breaks the published contract.
- Editing `DEFAULT_STUDENTS`.

## Suggested Teaching Strategy

1. Read the class contract and the duplicate rule aloud: name, one attribute,
   one method, all four fields must match, first copy wins.
2. Trace `remove_duplicates()` by hand over the seven records, naming the one
   record removed and the six kept.
3. Ask what happens to the two Alex Rivera records (identical → one goes) and
   to Bianca Cruz (`None` grade → stays). Those two questions mark the
   boundary between this assessment and Assessment 01.
4. Ask what would happen if two students had the same `id` but different
   grades — the question the hidden test answers.
5. Have students run the suite and read the failing assertion, not just the
   pass count.

## Automatic Assessment

`tests.py` runs 8 equal-weight behavior tests, all through the published
interface (`__init__`, `students`, `remove_duplicates`), with stdout captured
using `contextlib.redirect_stdout` and `io.StringIO`. Every test builds its
own `Students` object and its own fixture records, so no test can
contaminate another; fixtures are assigned to the public `students` attribute
rather than touching the defaults. Tests assert published behavior only — no
loop structure, no copying expression, no equality or lookup technique, no
private attributes, no persistence — and introduce no requirement the
statement does not publish. A student's score is the percentage of passing
tests.

Classroom testing is **not** complete: `classroom_tested: false` in
`metadata.yml`. Difficulty `3/5` and 20 minutes are provisional values
pending classroom testing.