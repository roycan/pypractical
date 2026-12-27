# Student Data Cleaner

## Story

A class adviser keeps the term grade sheet as records. Every student has an
`id`, a `name`, a `math` grade and a `science` grade, and all of the records
live in one collection.

Some records are incomplete: a student who has no grade in a subject cannot be
reported. The adviser wants a cleaning pass — remove every incomplete record,
show what was removed, and leave the rest of the sheet in the order it was
entered.

The data model has been written as a specification — you write the class.

## Task

Write the `Students` class from the class specification below, including its
constructor `__init__(self)` and its `clean_data()` method.

`starter.py` gives you the dataset and its schema. It does not give you the
class.

## Class Specification

### Students

A `Students` object holds the class grade sheet.

**Class name:** `Students`

**Attributes:**

- `students` — **public** (default visibility, no leading underscore). A
  list of dictionaries. Each dictionary has four fields: `id` (whole number),
  `name` (text), `math` (whole number or `None`), and `science` (whole number
  or `None`).

**Constructor:** `__init__(self)` — no parameters other than `self`.

- It sets `self.students` from the module-level `DEFAULT_STUDENTS` that
  `starter.py` supplies.
- Each `Students` object must own a **fresh list containing fresh dictionary
  copies**. No two instances may share the list, and no instance may share a
  dictionary with `DEFAULT_STUDENTS`.
- Any implementation that produces that result is acceptable; the exact
  copying expression is not graded.

`DEFAULT_STUDENTS` is supplied and must not be modified.

## Missing-Value Policy

These rules decide everything this problem grades:

- A required grade is **missing** when its value is `None`.
- A grade of `0` is a **real grade**, not a missing one.
- A record is **incomplete** when `math` is `None` **or** `science` is `None`.
- A record with **both** grades missing is incomplete like any other, and it
  is reported **once**.
- Empty strings and absent dictionary keys are not part of this dataset's
  schema: they never occur in `DEFAULT_STUDENTS`, and you do not have to
  handle them.

## Required Methods

### Students.`__init__(self)`

Initialize the grade sheet.

Parameters: none besides `self`.

Returns: nothing (a constructor).

Behavior: sets `students` to a fresh list of fresh copies of the records in
`DEFAULT_STUDENTS`, in their original order.

### Students.clean_data()

Remove the incomplete records and report each removal.

Parameters: none besides `self`.

Returns: nothing. The method only prints.

Behavior:

- Look at the records in `students` in their current order.
- Remove a record when its `math` grade is `None` or its `science` grade is
  `None`. Grades of `0` are kept.
- Print one line for each removed record, as it is removed, so the removals
  come out in the order the records were entered.
- Print each removed record **exactly once**, including a record whose two
  grades are both missing.
- After the call, `students` holds only the surviving records, in their
  original relative order.
- Never modify `DEFAULT_STUDENTS`.
- Print nothing other than those removal lines: no header, no count, no
  status message, no labels, no blank lines. If nothing is removed, print
  nothing at all.

Each removal line has exactly this format — no leading spaces, no trailing
spaces:

```text
<id> <name> <math> <science>
```

Values are printed with Python's normal representation, so a missing grade
appears literally as `None`. For example, student `2` named `Bianca Cruz`,
who is missing `math`, is printed as:

```text
2 Bianca Cruz None 87
```

## Constraints

- Only `math` and `science` decide removal — never `id`, never `name`, and
  never whether another record looks the same.
- Duplicate records are **kept**. Removing duplicates is not part of this
  problem.
- A grade of `0` is a real grade.
- Use the supplied dataset; do not modify `DEFAULT_STUDENTS`.
- No file handling, no JSON, and no classes other than `Students`.

## Example

```python
report = Students()
report.clean_data()
report.clean_data()
```

Output

```text
2 Bianca Cruz None 87
5 Dina Reyes 91 None
6 Enzo Lim None None
```

## Explanation

The default grade sheet, in order, is:

| id | name | math | science |
|---|---|---|---|
| 1 | Alex Rivera | 88 | 92 |
| 2 | Bianca Cruz | None | 87 |
| 1 | Alex Rivera | 88 | 92 |
| 4 | Carlos Tan | 75 | 75 |
| 5 | Dina Reyes | 91 | None |
| 6 | Enzo Lim | None | None |
| 7 | Faye Ocampo | 0 | 0 |

The first call removes three records. Bianca Cruz is missing `math`, Dina
Reyes is missing `science`, and Enzo Lim is missing both — Enzo Lim is printed
once, not twice. They come out in the order they were entered.

The survivors are Alex Rivera, Alex Rivera, Carlos Tan and Faye Ocampo, in
that order. The two identical Alex Rivera records are **both kept**: this
problem does not remove duplicates.

Faye Ocampo has `0` in both subjects. Zero is a real grade, so that record is
kept too.

The second call finds nothing to remove, so it prints nothing at all — not
even a blank line.

## Hint

1. Give `Students` an `__init__` that builds `self.students` from
   `DEFAULT_STUDENTS`, copying every record so each object owns its own.
2. In `clean_data`, walk through `self.students` one record at a time and
   build a second list for the survivors.
3. Print a removal line only when a grade is `None` — remember that `0` is a
   grade, so test with `is None`, not with truthiness.
4. Assign the survivor list back to `self.students` after the walk.