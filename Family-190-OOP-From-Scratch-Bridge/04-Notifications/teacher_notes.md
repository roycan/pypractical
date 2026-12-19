# Teacher Notes — Notifications

> Family 190 · OOP From-Scratch Bridge Practices · Assessment 04 · Difficulty 3/5 · ~20 minutes

## Learning Objective

Students write **the abstract base class themselves**, plus both concrete
subclasses. The single primary objective is **abstraction**: a
student-declared ABC contract with `@abstractmethod` that Python enforces —
the contract cannot be instantiated, and neither can a subclass that does not
implement it. This is the student-declared ABC shape (SPEC-005 §3 shape 2),
in which abstract-instantiation tests belong to the student's score.
Formative bridge practice, not a band assessment.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| Nothing but a module docstring and a pointer comment | `from abc import ABC, abstractmethod` |
| The contract and example in `problem.md` | `class Notification(ABC):` with the concrete `__init__` |
| The published names, lines, and failure-by-design rules | The `@abstractmethod send()` declaration |
| | Both concrete subclasses and their `send()` bodies |

Contrast with Family 080, where the base class is provided complete (raising
`NotImplementedError`) and only subclass bodies are written: here the
contract itself is the student's work.

## Expected Behavior

- `Notification("x")` raises `TypeError` (published; the error wording is
  never published — Brython's literal does not name the class).
- A test-defined subclass with no `send()` raises `TypeError` on creation.
- `Notification.__abstractmethods__` contains `"send"` — the non-vacuity
  guard: `assertRaises` alone would also pass a concrete class whose
  constructor requires an argument (probe-verified: that case raises
  `TypeError: __init__() missing 1 required positional argument`).
- Both children are `Notification`s and print their own channel line for
  the message they were constructed with.

The seven equal-weight tests cover: the abstract class refusing creation, a
bare subclass refusing creation, `send` actually declared abstract, the
is-a relationship, one test per channel, and a hidden second message
(anti-hardcode).

## Grading Limitation (accepted, published guidance)

A subclass that rewrites an identical `__init__` instead of inheriting
`Notification`'s passes every behavioral test — behavior is identical, and no
test in this bank parses source. "Inherit the constructor, do not rewrite it"
is published as guidance in the statement; the graded contract is the
abstract `send()` rule. Documented here per the approved plan.

## Sequencing

Teach this AFTER the scaffolded encounter with the construct — the LMS
activity `k-upp_lms/plans/sensor-abc-activity.md` (fill-in: class names and
signatures supplied) and/or SG 12's own pattern study — so students first
meet ABCs with support and then write one independently.

## Provenance (SG 12)

Source: `references/SG 12-roycan_ Abstraction (The _Need-to-Know_ Principle).md`
— module objectives lines 66–67 ("Use the abc module in Python to create
Abstract Base Classes"; "Implement Abstract Methods to create a standard
'contract' for child classes"), the ABC section (lines 116–124, instantiation
strictly prohibited), the worked Sensor/TempSensor pattern (lines 166–196),
and Activity "The Scientist's Toolkit" (line 245, 30-minute summative: build
an ABC and two children, then the failure-by-design instantiation).

**PyPractical extensions:** the Notification scenario (SG 12's Sensor
family is the scaffolded LMS sensor-abc plan's scenario and is deliberately
not reused), the exact channel lines, and grading the abstract-instantiation
rule (the guide asks for a screenshot; here it is a test).

**Owner-side note (out of scope here):** the LMS sensor-abc plan ships a
vacuous `assertRaises(TypeError, Sensor, msg=...)` (k-upp_lms
`plans/sensor-abc-activity.md` line 493); that defect is an owner-side
correction in the k-upp_lms repository before that scaffolded activity is
used. This problem's suite never uses the `msg=` call form.

## Common Student Mistakes

- A concrete `Notification` (no `ABC`, or no `@abstractmethod`) — the
  `__abstractmethods__` test fails.
- Forgetting `@abstractmethod` (a plain `send` in the base) — both the
  abstract-declaration test and the bare-subclass test fail.
- Implementing `send` in a child but not the other — construction of that
  child fails, so its test errors.
- Returning the string instead of printing it — the channel tests fail.
- Hardcoding one message — the hidden second-message test fails.

## Status

`classroom_tested: false` — no logged-in LMS or classroom use yet.
