# Teacher Notes — Anime Character Report

> Family 140 · Class-Based Collection Filtering · Assessment 01 · Difficulty 3/5 · ~20 minutes

## Learning Objective

Students implement **one class from a published specification**: a class whose
state owns a collection of structured records, plus a method that filters that
collection by a threshold.

This is a **Band 3** assessment (`OOP_ASSESSMENT_PROGRESSION.md`): the student
owns the class, the constructor, and the data flow. The dataset and the class
contract are given; no second class, no relationships, no persistence.

One primary objective only — **filtering a class-owned collection**. Record
insertion (`add_character`) is deliberately not part of this assessment.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| `DEFAULT_CHARACTERS` (the three default records) and its four-field schema | `class Anime` with its class docstring |
| The textual class contract in `problem.md` | `__init__(self)` — a fresh list of fresh record copies |
| The method names, signatures, and behavior rules | `show_characters(self, powerLevel)` |
| Everything outside the `TODO` | The two method docstrings |

The starter contains **no** class, constructor, signature, or body — students
build the class from the specification.

## Expected Behavior

- Each `Anime` object owns a fresh list of fresh dictionary copies: no shared
  list between instances, and no record shared with `DEFAULT_CHARACTERS`.
  Equivalent copying expressions are accepted; the expression itself is never
  graded.
- `powerLevel` is compared with `>=`: a character exactly at the threshold is
  printed.
- One line per matching character, formatted exactly `<name>: <power_level>`
  with no leading or trailing spaces.
- Matches are printed in roster order — never sorted by power level.
- Nothing is printed when no character matches (not even a blank line).
- Nothing else is printed: no header, no count, no labels.

The eight tests are equal-weight and cover: collection ownership (the full
collection, list and records), above the threshold, exactly at the threshold,
below the threshold, order preservation, no match, a single match, and a
threshold falling between two roster values.

## Provenance and Adaptations (SG 18 Activity 1)

Source: `references/SG 18 - Introduction to Data Handling (reading and writing
data from a text file) Version1.md`, line 115 — Activity 1, *Creating a Anime
JSON File*.

**Retained from SG 18:**

- the `Anime` class concept and its `characters` instance variable;
- the character collection as a list of dictionaries;
- the four-field record structure (`name`, `series`, `power_level`,
  `special_move`);
- the original three records and their order (Naruto Uzumaki 95, Sailor Moon
  75, Goku 100);
- `show_characters(powerLevel)` and its inclusive threshold rule — the guide's
  own driver adds Edward Elric at exactly `90` and then calls
  `show_characters(90)` under the comment "shows characters whose power level
  is >= to 90".

**PyPractical adaptations:**

- the seed is an in-memory module-level list (`DEFAULT_CHARACTERS`) in the one
  submitted file, instead of `anime.json` written and re-read from disk;
- students implement the class and the constructor themselves, from the
  textual class contract;
- all file operations are removed: no `read_json()`, no `save_anime()`, no
  JSON parsing or serialization, no file creation;
- `add_character()` is removed **from this assessment** as a separate
  capability (record insertion), not because of the single-file rule;
- an exact output contract is published, because the guide specifies none;
- scoring is equal-weight `unittest` with a percentage score, replacing the
  guide's "over 20points" rubric in Annex A.

**This assessment does not test file I/O, JSON persistence, or record
insertion.** The in-memory roster must never be described to students as a
JSON file or as persistence, and no test exercises `add_character`.

## Common Student Mistakes

- Writing the class but leaving `__init__` out, or assigning
  `self.characters = DEFAULT_CHARACTERS` so instances share one list (and one
  edit changes every object).
- Copying the list but not the records (`DEFAULT_CHARACTERS[:]`), so the
  dictionaries are still shared.
- Using `>` instead of `>=`, which drops a character exactly at the threshold.
- Printing the whole record (`print(character)`) instead of the required line
  format.
- Sorting by `power_level` (or printing the highest first), which breaks the
  published roster order.
- Printing a header such as `Report:` or a blank line when nothing matches.
- Renaming the attribute (`self.people`) or the parameter (`self.powerLevel`),
  which breaks the published contract.
- Editing `DEFAULT_CHARACTERS`.

## Suggested Teaching Strategy

1. Read the class contract aloud first: name, one attribute, two methods, and
   the ownership rule. Students should be able to restate it before coding.
2. Trace `show_characters(90)` by hand on the three records, naming each match
   and the line it prints.
3. Ask what changes at exactly `75` to surface the `>=` decision, and what the
   method prints at `101`.
4. Draw two `Anime` boxes on the board and ask where the records live — this
   is where the shared-list mistake is made or avoided.
5. Have students run the suite and read the failing assertion, not just the
   pass count.

## Automatic Assessment

`tests.py` runs 8 equal-weight behavior tests, all through the published
interface (`__init__`, `characters`, `show_characters`), with stdout captured
using `contextlib.redirect_stdout` and `io.StringIO`. Every test builds its
own `Anime` object; the ownership test performs no mutation, so no test can
contaminate another. The tests assert published behavior only — no loop
structure, no copying expression, no private attributes, no persistence — and
introduce no requirement the statement does not publish. A student's score is
the percentage of passing tests.

Classroom testing is **not** complete: `classroom_tested: false` in
`metadata.yml`.
