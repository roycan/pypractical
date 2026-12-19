# Teacher Notes — Thermostat

> Family 190 · OOP From-Scratch Bridge Practices · Assessment 01 · Difficulty 3/5 · ~12 minutes

## Learning Objective

Students write **one class from scratch** against a behavior-only statement:
the constructor, a read-only `@property`, and a validating mutator. The single
primary objective is **encapsulation** — protected state validated at every
write point. This is formative bridge practice, not a band assessment.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| Nothing but a module docstring and a pointer comment | `class Thermostat:` and its class docstring |
| The contract and example in `problem.md` | `__init__(self, location, temperature)` |
| The published names, ranges, and exact message text | The protected backing attribute and its name |
| | The `@property` temperature getter (no setter) |
| | `set_temperature(self, value)` with the range rule |
| | Routing the constructor through the same rule |

## Expected Behavior

- Valid range 10 to 35, both inclusive; default 22.
- Construction with an out-of-range value lands on 22 and prints
  `Invalid temperature <value>. Staying at 22.`
- `set_temperature` accepts in-range values silently (returns nothing,
  prints nothing); out-of-range values are refused with
  `Invalid temperature <value>. Staying at <current>.` where `<current>` is
  the value kept.
- `thermostat.temperature` is a read-only property: assigning to it raises
  `AttributeError` and leaves the value unchanged.
- `location` is public and stored exactly as given.

The eight equal-weight tests cover: valid construction, invalid construction
with the default and message, a valid set (silent), both boundaries (10 and
35), refusal below and above the range with exact messages, a hidden case
where the message must name the current (non-default) value, and the
read-only property.

## Provenance (SG 8)

Source: `references/SG 8 Encapsulation_V3 (Final).md` — module objective
line 41 (access modifiers plus getter/setter methods for at least two class
variables) and Activity 3, line 175 (25 minutes: create a class with private
attributes, setters that ignore invalid values and warn, `@property` getters).

**Retained from SG 8:** private backing attribute; validation that refuses
and warns instead of raising; `@property` for the read side and a `set_`
method for the write side; the constructor obeying the same validation rule.

**PyPractical extensions:** the Thermostat scenario (SG 8 Activity 3 uses a
`BankAccount`, whose story is already taken by Family 040 and by the LMS
fill-in plan), the published range 10–35 with default 22, the exact message
wording, and the read-only-`AttributeError` requirement.

## Common Student Mistakes

- A public `temperature` attribute — the read-only test fails.
- Validation in `set_temperature` only, constructor stores blindly — the
  invalid-construction test fails.
- Exclusive bounds (`10 < value < 35`) — the boundary test fails.
- Message naming the default instead of the current value — the hidden
  warning test fails.
- Printing on valid sets — the silent-success test fails.

## Grading Limitations

None specific to this problem. The read-only `AttributeError` assertion and
the property behavior were probe-verified in the vendored Brython runtime
(standalone browser probe, 2026-12-19); the whole-run injected-runner probe
is recorded in `08-CHANGELOG.md` Version 0.6.0.

## Status

`classroom_tested: false` — no logged-in LMS or classroom use yet.
