# Family 190 — OOP From-Scratch Bridge Practices

> Formative practice · Difficulty 3/5 (provisional) · 12–20 minutes per problem

## Overview

Four short, **non-isomorphic** formative practice activities that bridge
scaffolded template-filling exercises and independent OOP implementation.
Each problem publishes class names, construction calls, required method
names and observable behavior — and nothing else: `starter.py` carries no
class and no method signatures, so the student writes every class,
constructor and method from scratch and decides the internal structure
(SPEC-005 §2b, the practice-problem shape).

## Primary Learning Objective

Author class(es) from scratch against a behavior-only statement: decide the
internal structure, write the constructors, attributes and methods, and make
the published behavior hold.

One shared practice objective across the family; the four problems apply it
in four different OOP concept contexts (see the variant table — they are not
isomorphic and not interchangeable for the same objective).

## Concepts Reinforced

- Writing a whole class: class statement, constructor, attributes, methods
- Reading a behavior-only contract (interface from the example, rules from
  the statement)
- Per problem: encapsulation and properties (01), inheritance and
  `super().__init__` (02), polymorphism by duck typing (03), abstraction
  with a student-declared ABC (04)

These support the practice objective rather than compete with it.

## Prerequisites

- Class writing at Family 030 / Family 040 level (constructor and methods)
- Per problem, after its guide lesson and scaffolded family:
  - 01 — SG 8 lesson including `@property` (Activity 2), Family 040
  - 02 — SG 9 lesson (`super().__init__`), Family 050
  - 03 — SG 11 lesson (duck typing), Family 070; no inheritance required
  - 04 — SG 12 lesson **and** the scaffolded sensor-abc LMS activity
    (`k-upp_lms/plans/sensor-abc-activity.md`), plus the inheritance concept

## Estimated Classroom Time

12–20 minutes per problem (see the variant table). These are short,
low-stakes practice activities, not full assessments.

## Difficulty

3/5 for all four — provisional, pending classroom testing. SPEC-003 requires
a number; no capability band governs these practice activities, so the value
follows the multidimensional model (student-owned design, no scaffolding,
scalar state, low collaboration, concrete classes, low–medium reading load)
rather than a band row.

## Assessment Type

Formative practice (guided → independent bridge).

**These are not band assessments.** No capability band is assigned, no band
definition changes, and no existing family's band assignment changes. The
principal assessments of these objectives remain the topic families
(040/050/070/080) and the newer assessment families (140–180).

## Assessment Variants

| # | Problem | Concept | Time |
|---|---|---|---|
| 01 | 01-Thermostat | Encapsulation: read-only property + validating setter, constructor validation | 12 min |
| 02 | 02-Person-Teacher | Inheritance: parent and child from scratch, `super().__init__(name, age)`, inherited method | 20 min |
| 03 | 03-City-Commute | Polymorphism: three independent classes, duck-typed `commute()`, required `main()` | 20 min |
| 04 | 04-Notifications | Abstraction: student-declared ABC, abstract `send()`, failure-by-design tests | 20 min |

**These four are not isomorphic** (Family 150 precedent): they grade four
different OOP concepts under one shared practice objective. They are not
equivalent assessments and must not be swapped for one another as such.

## Learning Progression

- Previous: the scaffolded family for each topic (Family 040 / 050 / 070 /
  080) and the LMS fill-in activities
- Current: Family 190 — OOP From-Scratch Bridge Practices
- Next: the newer assessment families — Family 180 (whole classes from a
  published diagram) and Family 140 (a class from a textual contract)

The four activities follow the guide sequence (SG 8 → SG 9 → SG 11 → SG 12)
as a fluency ladder, not a dependency chain: 03 needs no inheritance, and 04
needs the inheritance concept plus the SG 12 lesson.

## Common Student Mistakes

- Leaving the supplied-template habit behind: waiting for signatures instead
  of writing `class ... :` and `__init__` themselves
- 01: a public temperature attribute; validation in the setter only;
  exclusive bounds; message naming the default instead of the current value
- 02: not inheriting; redefining `introduce`; forgetting or mis-ordering
  `super().__init__(name, age)`
- 03: `commute()` branching on the class; `travel()` returning instead of
  printing; a shared parent class; leaving the driver out of the line
- 04: a concrete base (no `ABC`/`@abstractmethod`); returning instead of
  printing; rewriting the constructor instead of inheriting it

## Automatic Assessment

Each problem ships a `tests.py` (equal-weight, deterministic). Run any suite
with `python3 -m unittest tests` from inside the problem folder. A student's
score is the percentage of passing tests. Family total: 30 tests
(8 / 7 / 8 / 7). Hidden tests evaluate published behavior only.

## Teaching Notes

- Sequence with the lesson, not ahead of it: each practice follows its guide
  lesson and its scaffolded family; 04 follows the scaffolded sensor-abc
  activity so students meet ABCs with support first.
- Let a failing assertion teach: the suite names the test that disagrees
  with the statement.
- Two grading limitations are published and documented in the teacher
  notes: behavior tests cannot prove `super()` was used rather than
  duplicated assignments (02), and `main()`'s output cannot prove a
  list-and-loop rather than explicit calls (03).
- Difficulty and timing are provisional until classroom evidence exists.

## Future Extensions

- Isomorphic variants per practice (fairness across sections), same concept
  and difficulty, different stories
- Difficulty retiming after classroom evidence
- A guided (partially scaffolded) first variant, if a class needs one

## Provenance

| Content | Source | Status |
|---|---|---|
| Encapsulation: private state, refuse-and-warn validation, `@property` read side, `set_` write side | SG 8, `references/SG 8 Encapsulation_V3 (Final).md`, lines 41, 167, 175 | Study-guide content |
| Inheritance: parent + child creation, `super().__init__`, reuse without duplication | SG 9, `references/SG 9 Inheritance_V2 (Final).md`, lines 43, 115–146, 208 | Study-guide content |
| Polymorphism: three classes, one shared method, one shared function, list + loop | SG 11, `references/SG 11 Polymorphism_V2 (Final).md`, lines 38, 106–113, 116, 134, 138 | Study-guide content |
| Abstraction: ABC + `@abstractmethod`, contract, failure-by-design instantiation | SG 12, `references/SG 12-roycan_ Abstraction (The _Need-to-Know_ Principle).md`, lines 66–67, 116–124, 166–196, 245 | Study-guide content |
| The four scenarios (Thermostat, Person/Teacher, city transport, Notifications), all exact strings, ranges, defaults, and the behavior-led no-skeleton shape | — | **Proposed PyPractical extension** |
| Grading `main()` output, the extra-compatible-object test, `__bases__` structure test, abstract-instantiation tests | — | **Proposed PyPractical extension** |

Source inconsistencies in the guides are flagged in the teacher notes and in
the implementation report; none was silently corrected.

## Revision History

| Version | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-19 | Initial release: four non-isomorphic formative practice problems (Thermostat, Person-Teacher, City-Commute, Notifications) under SPEC-005 §2b; registered in `tools/verify.py` (`VALID_FAMILY_NUMBERS`, `EXPECTED_FOLDERS`); root `README.md` tree + Round 5; `inceptions/context.md` file map, numbering range, Round 5 row and current totals; `08-CHANGELOG.md` Version 0.6.0 |
