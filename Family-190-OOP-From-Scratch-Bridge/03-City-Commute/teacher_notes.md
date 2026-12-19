# Teacher Notes — City Commute

> Family 190 · OOP From-Scratch Bridge Practices · Assessment 03 · Difficulty 3/5 · ~20 minutes

## Learning Objective

Students write **three unrelated classes and the shared caller from
scratch**. The single primary objective is **polymorphism by duck typing**:
the same `commute()` call produces each class's own behavior, and the caller
never checks the object's class. Formative bridge practice, not a band
assessment.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| Nothing but a module docstring and a pointer comment | All three class definitions with constructors |
| The contract, exact lines, and example in `problem.md` | All three `travel()` bodies |
| | `commute(vehicle)` |
| | `main()` with its list and loop |

Contrast with Family 070, where both item classes are provided complete and
only the `Cart` loop is written: here the classes that differ are the
student's work.

## Expected Behavior

- Each class prints exactly its own line through `commute()`.
- `commute()` works for any object with `travel()` — graded with a
  test-defined `Scooter` that the problem never mentions.
- `main()` prints exactly the three published lines in order and returns
  nothing.
- The three classes share no parent class (`__bases__` == `(object,)`) —
  published in the statement, probe-verified in the vendored Brython runtime
  (standalone browser probe, 2026-12-19).

The eight equal-weight tests cover: one per supplied class through
`commute`, `main()`'s exact output, `main()` returning nothing, the
duck-typed extra object, the published no-shared-parent structure, and a
hidden second driver (anti-hardcode).

## Grading Limitation (accepted, published requirement)

The `main()` output test **cannot prove** that `main()` used a list and a
loop rather than three explicit `commute()` calls: both print the same three
lines, and no test in this bank parses source. The list-and-loop requirement
stays published in the statement; `commute()` is graded independently with
the three supplied classes and with the test-defined `Scooter`, so the
contract itself — not the loop syntax — carries the score. Documented here
per the approved plan.

## Provenance (SG 11)

Source: `references/SG 11 Polymorphism_V2 (Final).md` — module objective
line 38 ("Create a simple program applying polymorphism in a real-life
scenario"), the duck-typing section (lines 106–113), and Activities 2, 3 and
4 (lines 116, 134, 138 — each 15 minutes: three classes with one shared
method, one shared function, a list, and a loop).

**PyPractical extensions:** the city-transport scenario (the guide's
Car/Boat/Drone, Warrior/Mage/Archer and potion stories are the scaffolded
LMS fill-in twins and are deliberately not reused), the driver name carried
into each line (anti-hardcode), the extra-compatible-object requirement, and
grading `main()`'s output.

## Common Student Mistakes

- `commute()` branching with `isinstance` or hardcoding one class's call —
  the Scooter test fails.
- `travel()` returning instead of printing — the per-class tests fail.
- A shared parent class (`class Jeepney(Vehicle):`) — the structure test
  fails.
- Leaving the driver out of the line — the second-driver test fails.
- `main()` printing the lines directly instead of calling `commute` —
  behaviorally identical here (see limitation), but it breaks the published
  requirement; ask students to show the loop.

## Status

`classroom_tested: false` — no logged-in LMS or classroom use yet.
