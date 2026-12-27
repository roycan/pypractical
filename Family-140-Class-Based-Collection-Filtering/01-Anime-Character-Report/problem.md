# Anime Character Report

## Story

A local anime fan club runs a small website that tracks the club's favorite
characters. Every character is stored as a record with four fields, and all of
the records live in one collection.

The club wants a short report: given a minimum power level, print every
character who reaches it. The data model has been written as a specification —
you write the class.

## Task

Write the `Anime` class from the class specification below, including its
constructor and its `show_characters(powerLevel)` method.

`starter.py` gives you the dataset and its schema. It does not give you the
class.

## Class Specification

### Anime

An `Anime` object holds the club's roster of characters.

**Class name:** `Anime`

**Attributes:**

- `characters` — **public** (default visibility, no leading underscore). A
  list of dictionaries. Each dictionary has four fields: `name` (text),
  `series` (text), `power_level` (whole number), and `special_move` (text).

**Constructor:** `__init__(self)` — no parameters other than `self`.

- It sets `self.characters` from the module-level `DEFAULT_CHARACTERS` that
  `starter.py` supplies.
- Each `Anime` object must own a **fresh list containing fresh dictionary
  copies**. No two instances may share the list, and no instance may share a
  dictionary with `DEFAULT_CHARACTERS`.
- Any implementation that produces that result is acceptable; the exact
  copying expression is not graded.

`DEFAULT_CHARACTERS` is supplied and must not be modified.

## Required Methods

### Anime.`__init__(self)`

Initialize the roster.

Parameters: none besides `self`.

Returns: nothing (a constructor).

Behavior: sets `characters` to a fresh list of fresh copies of the records in
`DEFAULT_CHARACTERS`, in their original order.

### Anime.show_characters(powerLevel)

Print a report of the characters that meet a power-level threshold.

Parameters:

- `powerLevel` — the minimum `power_level` a character must have to be printed.

Returns: nothing. The method only prints.

Behavior:

- Print one line for every character whose `power_level` is **greater than or
  equal to** `powerLevel`.
- A character exactly at the threshold is included.
- Print the matching characters in the order they appear in `characters`.
- Print nothing at all when no character matches.
- Print nothing other than those lines: no header, no count, no labels, no
  blank lines.

Each line has exactly this format — no leading spaces, no trailing spaces:

```text
<name>: <power_level>
```

For example, the character `Goku` with `power_level` `100` is printed as:

```text
Goku: 100
```

## Constraints

- `powerLevel` is a whole number.
- The roster does not change while the report runs.
- Use the supplied dataset; do not modify `DEFAULT_CHARACTERS`.
- No file handling, no JSON, and no classes other than `Anime`.

## Example

```python
report = Anime()
report.show_characters(90)
report.show_characters(101)
```

Output

```text
Naruto Uzumaki: 95
Goku: 100
```

## Explanation

The default roster, in order, is:

| Character | power_level |
|---|---|
| Naruto Uzumaki | 95 |
| Sailor Moon | 75 |
| Goku | 100 |

The first call uses the threshold `90`. Naruto Uzumaki (`95`) and Goku (`100`)
are at or above `90`, so both are printed, in roster order. Sailor Moon (`75`)
is below `90`, so she is not printed.

The second call uses the threshold `101`. No character reaches `101`, so
nothing is printed — not even a blank line.

A character exactly at the threshold counts: the threshold `75` includes
Sailor Moon, because `75 >= 75`.

## Hint

1. Give `Anime` an `__init__` that builds `self.characters` from
   `DEFAULT_CHARACTERS`, copying every record so each object owns its own.
2. In `show_characters`, walk through `self.characters` one record at a time.
3. Print the line only when the record's `power_level` meets the threshold.
