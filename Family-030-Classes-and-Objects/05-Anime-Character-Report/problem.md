# Anime Character Report

## Story

A local anime fan club runs a small website that tracks the club's favorite
characters. The site already has a class that stores the roster.

The club wants a short report: given a minimum power level, print every
character who reaches it.

## Task

Complete the `show_characters(powerLevel)` method of the `Anime` class.

Your method must print one line for every character whose `power_level` is
greater than or equal to `powerLevel`, in the order the characters appear in
the roster.

Everything else in `starter.py` is already written for you. Do not modify it.

## Class Specification

### Anime

An `Anime` object holds the club's roster of characters.

Each `Anime` object stores:

- `characters` — a list of dictionaries. Each dictionary has four fields:
  `name` (text), `series` (text), `power_level` (whole number), and
  `special_move` (text).

The starter builds the default roster for you, and every `Anime` object owns
its own copy of that roster.

## Required Methods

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
- Print nothing other than those lines.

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
- Do not modify any other part of `starter.py`.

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

A character exactly at the threshold counts: the threshold `75` would include
Sailor Moon, because `75 >= 75`.

## Hint

1. Walk through `self.characters` one character at a time.
2. Read the `power_level` of each character.
3. Print the line only when that power level meets the threshold.
