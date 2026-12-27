# Teacher Notes — Student Data Cleaner

> Family 150 · Class-Based Collection Cleaning · Assessment 01 · Difficulty 3/5 · ~20 minutes

## Learning Objective

Students implement **one class from a published specification**: a class whose
state owns a collection of structured records, plus a method that removes the
records failing a published data-quality criterion, reports each removal, and
keeps the survivors in order.

This is a **Band 3** assessment (`OOP_ASSESSMENT_PROGRESSION.md`): the student
owns the class, the constructor, and the data flow. The dataset and the class
contract are given; no second class, no relationships, no persistence.

One primary objective only — **removing records that fail a data-quality
criterion**. Deduplication is deliberately **not** part of this assessment
(see Provenance).

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| `DEFAULT_STUDENTS` (the seven default records) and its four-field schema | `class Students` with its class docstring |
| The textual class contract and missing-value policy in `problem.md` | `__init__(self)` — a fresh list of fresh record copies |
| The method name, signature, and behavior rules | `clean_data(self)` |
| Everything outside the `TODO` | The two method docstrings |

The starter contains **no** class, constructor, signature, or body — students
build the class from the specification.

## Expected Behavior — the missing-value policy

This is the policy the assessment grades, and it is published verbatim in
`problem.md`:

- A required grade is **missing** when its value is `None`.
- A grade of `0` is a **real grade**, not a missing one.
- A record is incomplete when `math` is `None` **or** `science` is `None`.
- A record with both grades missing is removed and reported **once**.
- Survivors keep their original relative order.
- Removals are printed in encounter order, one line each, exactly
  `<id> <name> <math> <science>`, using Python's normal value
  representation so `None` appears literally.
- Nothing else is printed: no header, no count, no status message, no blank
  line. Nothing is printed when nothing is removed.
- `DEFAULT_STUDENTS` is never modified; each instance owns a fresh list of
  fresh dictionary copies. Equivalent copying expressions are accepted and
  never graded.

**Out of the published schema:** empty strings (`""`) and absent dictionary
keys never occur in `DEFAULT_STUDENTS`, so they are not part of this problem.
Students are not required to handle them and no test exercises them. Say this
out loud if a student asks — do not let it turn into an unstated requirement.

The eight tests are equal-weight and cover: collection ownership (full
collection, list and records), all incomplete records removed with exact
output, math-only missing, science-only missing, both-missing reported once,
survivor order with the duplicate records retained, nothing-to-clean, and a
hidden test that zero grades are kept.

## Provenance (SG 18 Activity 2)

Source: `references/SG 18 - Introduction to Data Handling (reading and writing
data from a text file) Version1.md`, **line 157** — Activity 2, *Data Cleaning
Transformation Coding*. Supporting lines: outline line 23, study schedule line
54, Learning Resource 2 lines 120-155 (cleaning definition lines 126-131),
Annex A rubric lines 197-234.

**Retained from SG 18:**

- the `Students` class concept and its collection of student records;
- the original four-field record structure (`id`, `name`, `math`, `science`);
- the original four records **and their order** (Alex Rivera 88/92, Bianca
  Cruz `None`/87, the identical second Alex Rivera record, Carlos Tan 75/75);
- the removal rule — students without a grade in math or science are removed
  (the guide's own code: `if not student["math"] or not student["science"]`);
- reporting the removed records (the guide's instruction: "display/print the
  records that were removed").

**PyPractical adaptations:**

- single-file module-level data (`DEFAULT_STUDENTS`) instead of a JSON file
  written to and read from disk;
- students implement the class and the constructor themselves from the
  textual class contract, instead of studying and modifying given code;
- `self.data = {"students": [...]}` becomes the public `self.students` list —
  the wrapper exists only so the guide can serialize to a file;
- **None-only missing-value semantics, correcting the guide's `if not` bug:**
  the guide's falsy test discards a legitimate grade of `0`. This assessment
  publishes `is None` instead, and `0` is explicitly valid;
- an exact output contract (line format, order, single-report rule, empty
  behavior) — the guide specifies none;
- equal-weight `unittest` scoring with a percentage score, replacing the
  guide's rubric;
- three synthetic records (ids 5, 6, 7) added for boundary coverage.

**Dataset provenance — original vs added:**

| id | name | math | science | Origin |
|---|---|---|---|---|
| 1 | Alex Rivera | 88 | 92 | SG 18 original |
| 2 | Bianca Cruz | None | 87 | SG 18 original (missing math) |
| 1 | Alex Rivera | 88 | 92 | SG 18 original — exact duplicate, retained on purpose |
| 4 | Carlos Tan | 75 | 75 | SG 18 original |
| 5 | Dina Reyes | 91 | None | PyPractical — missing science |
| 6 | Enzo Lim | None | None | PyPractical — both missing (reported once) |
| 7 | Faye Ocampo | 0 | 0 | PyPractical — zero grades, must be kept |

The four original records come first and keep their original order; the added
records follow them and are clearly marked in the `starter.py` and
`solution.py` comments.

**Removed or deferred:**

- `save_raw()`, `load_raw()`, `save_cleaned()` and every `filename`
  parameter;
- `import json`, all JSON handling, and the `{"students": [...]}` file
  wrapper;
- **Duplicate removal is assessed separately in Family 150, Problem 02 —
  Student Duplicate Remover.** The original duplicate Alex Rivera record
  stays in the collection after cleaning on purpose: a test asserts that
  both copies survive, so this assessment visibly does not deduplicate;
- statistics and summaries (they belong to SG 19, not here);
- the guide's `print("Data cleaned successfully!")` status message — a
  status line is extra output and would break the published contract.

**Guide inconsistencies disclosed:**

- The activity has three different titles: outline line 23 "Data Cleaning
  Transformation Coding", study schedule line 54 "Data Cleaning and
  Summarizing Data", and the activity cell itself line 157 "Data Cleaning
  Transformation Coding".
- Scoring is contradictory: line 157 labels the activity "(non-graded)" while
  the outline (line 23) shows "100%".
- Annex A's rubric (lines 200-211, "Applies to all coding exercises", 20
  points) has a scoring guide (lines 218-222) written for **Activity 1** — it
  lists creating `anime.json`, `read_json`, `add_character`, `save_method`
  and `show_characters`. It does not describe this activity at all.

**This assessment does not test deduplication, statistics, file I/O, or JSON
persistence.** The in-memory grade sheet must never be described to students
as a JSON file or as persistence.

## Common Student Mistakes

- Writing the class but leaving `__init__` out, or assigning
  `self.students = DEFAULT_STUDENTS` so instances share one list.
- Copying the list but not the records (`DEFAULT_STUDENTS[:]`), so the
  dictionaries are still shared.
- Using truthiness (`if not student["math"]`) instead of `is None`, which
  throws away a legitimate grade of `0`.
- Using `and` instead of `or`, which only removes students missing *both*
  grades.
- Printing a record twice when both grades are missing (two `if` statements
  that both print, or a `print` inside each field check).
- Sorting the survivors instead of preserving entry order.
- Printing `Data cleaned successfully!`, a header, a count, or a blank line.
- Removing the duplicate Alex Rivera records — deduplication is a different
  assessment.
- Renaming the attribute (`self.roster`) or the method (`clean()`), which
  breaks the published contract.
- Editing `DEFAULT_STUDENTS`.

## Suggested Teaching Strategy

1. Read the class contract and the missing-value policy aloud: name, one
   attribute, one method, and the `None` rule. Students should be able to
   restate the policy before coding.
2. Trace `clean_data()` by hand on the seven records, naming each removal and
   the line it prints.
3. Ask what happens to Faye Ocampo (`0`, `0`) and to Enzo Lim
   (`None`, `None`) — those two questions surface the `is None` rule and the
   report-once rule.
4. Ask why the two Alex Rivera records both survive, to fix the boundary of
   this assessment.
5. Have students run the suite and read the failing assertion, not just the
   pass count.

## Automatic Assessment

`tests.py` runs 8 equal-weight behavior tests, all through the published
interface (`__init__`, `students`, `clean_data`), with stdout captured using
`contextlib.redirect_stdout` and `io.StringIO`. Every test builds its own
`Students` object; the ownership test performs no mutation, so no test can
contaminate another. Tests that need a fixture without incomplete records
assign a fresh list of fresh copies to the public `students` attribute rather
than touching the defaults. The tests assert published behavior only — no
loop structure, no copying expression, no private attributes, no persistence
— and introduce no requirement the statement does not publish. A student's
score is the percentage of passing tests.

Classroom testing is **not** complete: `classroom_tested: false` in
`metadata.yml`. Difficulty `3/5` and 20 minutes are provisional values
pending classroom testing.