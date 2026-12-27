# Student Duplicate Remover

## Story

The same class grade sheet is used again: records live in one collection,
each student has an `id`, a `name`, a `math` grade and a `science` grade.

This time the adviser is not looking for missing grades — the sheet has been
typed in twice in places, and the same student record can appear more than
once. The adviser wants a pass that keeps the first copy of every record,
drops every later exact copy, and shows what was dropped.

Some records have a missing grade (`None`). That is not a reason for removal
here: a record is removed only because it duplicates one that was already
kept.

The data model has been written as a specification — you write the class.

## Task

Write the `Students` class from the class specification below, including its
constructor `__init__(self)` and its `remove_duplicates()` method.

`starter.py` gives you the dataset and its schema. It does not give you the
class.

## Class Specification

### Students

A `Students` object holds the class grade sheet.

**Class name:** `Students`

**Attributes:**

- `students` — **public** (default visibility, no leading underscore). A
  list of dictionaries. Each dictionary has exactly four fields: `id` (whole
  number), `name` (text), `math` (whole number or `None`), and `science`
  (whole number or `None`).

**Constructor:** `__init__(self)` — no parameters other than `self`.

- It sets `self.students` from the module-level `DEFAULT_STUDENTS` that
  `starter.py` supplies.
- Each `Students` object must own a **fresh list containing fresh dictionary
  copies**. No two instances may share the list, and no instance may share a
  dictionary with `DEFAULT_STUDENTS`.
- Any implementation that produces that result is acceptable; the exact
  copying expression is not graded.

`DEFAULT_STUDENTS` is supplied and must not be modified.

## What Counts as a Duplicate

Two records are duplicates **only if all four fields are equal**: `id`,
`name`, `math`, and `science`.

- Keep the **first** occurrence of a record.
- Remove every **subsequent** exact occurrence of a record that has already
  been kept.
- Preserve the original relative order of the surviving records.
- Matching `id` alone does **not** make two records duplicates. Two records
  that share an `id` but differ in `name`, `math`, or `science` are two
  different records, and both are kept.
- A grade of `None` is an ordinary value for this comparison. A record with
  a missing grade is not removed unless it is an exact duplicate of a record
  already kept.

## Required Methods

### Students.`__init__(self)`

Initialize the grade sheet.

Parameters: none besides `self`.

Returns: nothing (a constructor).

Behavior: sets `students` to a fresh list of fresh copies of the records in
`DEFAULT_STUDENTS`, in their original order.

### Students.remove_duplicates()

Remove the later exact duplicates and report each removal.

Parameters: none besides `self`.

Returns: nothing. The method only prints.

Behavior:

- Look at the records in `students` in their current order.
- Keep a record when no previously kept record has all four fields equal to
  it; otherwise remove it.
- Print one line for each removed record, as it is removed, so removals come
  out in the order the duplicate occurrences are encountered.
- Print each removed record **exactly once**.
- After the call, `students` holds only the retained records, in their
  original relative order.
- Never modify `DEFAULT_STUDENTS`.
- Print nothing other than those removal lines: no header, no count, no
  status message, no labels, no blank lines. If there are no duplicates,
  print nothing at all.
- Calling the method a second time after a successful pass prints nothing
  and leaves the collection unchanged.

Each removal line has exactly this format — no leading spaces, no trailing
spaces:

```text
<id> <name> <math> <science>
```

Values are printed with Python's normal representation, so a missing grade
appears literally as `None`. For example, a duplicate record for student `1`
named `Alex Rivera` is printed as:

```text
1 Alex Rivera 88 92
```

## Constraints

- Only exact record equality decides removal — never `id` alone, never
  `name` alone, and never whether a grade is missing.
- Missing-value cleaning is **not** part of this problem. Incomplete records
  are kept unless they are exact duplicates.
- Use the supplied dataset; do not modify `DEFAULT_STUDENTS`.
- Dictionaries cannot be put in a set — that is not required, and no
  particular equality or lookup technique is graded.
- No file handling, no JSON, and no classes other than `Students`.

## Example

```python
sheet = Students()
sheet.remove_duplicates()
sheet.remove_duplicates()
```

Output

```text
1 Alex Rivera 88 92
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

The first record and the third record have all four fields equal, so the
third record is the one removed, and it is printed once. The first record is
kept, which is why it is still the first record in the sheet afterwards.

The survivors are Alex Rivera, Bianca Cruz, Carlos Tan, Dina Reyes, Enzo Lim
and Faye Ocampo — six records, in their original relative order. Bianca
Cruz, Dina Reyes and Enzo Lim have missing grades and are **kept**: this
problem does not clean missing values. Faye Ocampo's `0` grades are kept for
the same reason.

The second call finds no duplicate left, so it prints nothing at all — not
even a blank line — and the collection is unchanged.

## Hint

1. Give `Students` an `__init__` that builds `self.students` from
   `DEFAULT_STUDENTS`, copying every record so each object owns its own.
2. In `remove_duplicates`, keep a second list of the records you have
   retained so far, and walk through `self.students` one record at a time.
3. Compare a record with the records already retained — a list membership
   test on dictionaries compares all four fields, which is exactly the rule
   this problem publishes.
4. Print only when the record was already retained, and append it to the
   retained list only when it was not.
5. Assign the retained list back to `self.students` after the walk.