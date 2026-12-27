# Teacher Notes — Anime Character Report

> Family 030 · Classes and Objects · Assessment 05 · Difficulty 2/5 · ~15 minutes

## Learning Objective

Students implement one method on an **already supplied class**: walk a
collection the object already owns, compare each record against a threshold,
and print the matching records in order.

This is a **Band 1** assessment (`OOP_ASSESSMENT_PROGRESSION.md`): the class,
the constructor, the collection, the data, and the method signature are given;
the student writes one method body. No class design, no object relationships,
no file handling.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| `DEFAULT_CHARACTERS` (the three default records) | The body of `show_characters(powerLevel)` only |
| `class Anime` and its docstring | |
| `Anime.__init__` (builds each object's own copy of the roster) | |
| `Anime.add_character` (provided, marked *Do NOT modify*) | |
| The `show_characters` signature and docstring | |
| Everything outside the `TODO` | |

The constructor copies each record (`[dict(record) for record in
DEFAULT_CHARACTERS]`), so no two `Anime` objects share mutable dictionaries and
no test can leak state into another test.

## Expected Behavior

- `powerLevel` is compared with `>=`: a character exactly at the threshold is
  printed.
- One line per matching character, formatted exactly `<name>: <power_level>`
  with no leading or trailing spaces.
- Matches are printed in roster order — not sorted by power level.
- Nothing is printed when no character matches (not even a blank line).
- Nothing else is printed: no header, no count, no labels.

The seven tests are equal-weight and cover: above the threshold, exactly at the
threshold, below the threshold, order preservation, no match, a single match,
and a threshold that falls between two roster values.

## Provenance and Adaptations (SG 18 Activity 1)

Adapted from SG 18, "Introduction to Data Handling", Activity 1 — *Creating a
Anime JSON File* (`references/SG 18 - Introduction to Data Handling (reading
and writing data from a text file) Version1.md`, line 115).

Retained from the source:

- the `Anime` class and its `characters` collection,
- the four-field character record (`name`, `series`, `power_level`,
  `special_move`) and the three default characters,
- `show_characters(powerLevel)` and its filter-and-display behavior,
- `add_character(...)`, kept as supplied code so the class keeps its original
  shape.

Adapted or removed — **this is a PyPractical adaptation, not a faithful copy**:

- the original task of creating `anime.json` is removed,
- `read_json()` and `save_anime()` are removed; there is **no file I/O and no
  JSON parsing or serialization** in this assessment,
- the default roster is a module-level list in the single submission file
  instead of a data file read from disk,
- `add_character()` is supplied rather than assessed.

**This assessment does not test file I/O or JSON persistence.** The in-memory
roster must never be described to students as a JSON file or as persistence.
The original activity is worth over 20 points with a rubric in Annex A; this is
a single-objective 15-minute variant.

## Common Student Mistakes

- Using `>` instead of `>=`, which drops a character exactly at the threshold.
- Printing the whole record (`print(character)`) instead of the required line
  format.
- Sorting by `power_level` (or printing the highest first), which breaks the
  published roster order.
- Printing a header such as `Report:` or a blank line when nothing matches.
- Reading `powerLevel` from the wrong field, or comparing the character's name.
- Modifying `self.characters` (removing or reordering records) while reporting.
- Editing the supplied `__init__`, `add_character`, or `DEFAULT_CHARACTERS`.

## Suggested Teaching Strategy

1. Read the `Anime` class aloud first: students should see that the roster
   already exists before they write anything.
2. Trace one call by hand — `show_characters(90)` — naming each record that
   matches and the line it prints.
3. Ask what changes at exactly `75` to surface the `>=` decision.
4. Compare a sorted answer with the published order to show why the roster
   order is part of the contract.
5. Have students run the suite and read the failing assertion, not just the
   pass count.

## Automatic Assessment

`tests.py` runs 7 equal-weight behavior tests, all through the published
interface (`show_characters`) and all capturing stdout with
`contextlib.redirect_stdout` and `io.StringIO`. Every test builds its own
`Anime` object, so no test depends on another. The tests check observable
output only — no loop structure, no private attributes, no persistence — and
introduce no requirement the statement does not publish. A student's score is
the percentage of passing tests.
