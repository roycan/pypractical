# Family 150 — Class-Based Collection Cleaning

> Band 3 · Difficulty 3/5 · ~20 min

## Overview

Students write a class from a published specification: the class owns a
collection of structured records, one method removes the records that fail a
published data-quality criterion, reports each removal, and leaves the
survivors in their original order. The dataset and the class contract are
given; the class, the constructor, and the data flow are the student's.

## Primary Learning Objective

Implement a class that owns a collection of structured records, removes
records according to a specified data-quality criterion, reports each removed
record, and preserves the order of surviving records.

## Scope

This family is deliberately narrow. It covers **class-based collection
cleaning** only.

In scope: a single class whose state holds a collection of records, a
constructor that gives each object its own copy of that collection, a
published data-quality criterion that decides which records are removed, one
report line per removed record, and survivor order preserved.

Not in this family, and not implied by it: aggregation, statistics,
normalization, deduplication as an assumed side effect, persistence or file
handling, JSON/CSV processing, record insertion, sorting as an objective, and
arbitrary data processing. Each of those is a different learning objective
and belongs to a different assessment.

**Different criteria are different objectives.** The family may hold several
related assessments — one cleaning criterion each — but they share only the
collection-cleaning *structure*. They are not isomorphic to one another, and
no document should call them so: removing records with missing values and
removing duplicate records are separate concepts, tested separately, and each
one is its own primary learning objective.

## Concepts Reinforced

- Defining a class
- Writing a constructor (`__init__`)
- Instance variables (state) with `self`
- Lists and dictionaries as records
- Loops and conditionals
- Comparing a value with `None` instead of testing truthiness
- Rebuilding a collection while preserving order
- Objects are independent (each holds its own collection)

These support the learning objective rather than compete with it.

## Prerequisites

- Family 140 — Class-Based Collection Filtering (Band 3): classes written
  from a textual contract, instance-owned collections
- Lists of dictionaries, `for` loops, `if` conditions, `is None`

## Estimated Classroom Time

- Reading the problem: 3–5 minutes
- Planning: 3–5 minutes
- Coding: 10–15 minutes
- Testing and debugging: 5 minutes

Total: approximately **20–25 minutes** (provisional; not classroom-tested)

## Difficulty

Intermediate (recorded as `3/5` in metadata — provisional pending classroom
testing).

## Assessment Type

Independent Practical.

## Assessment Philosophy

The scaffolding stays dropped: students receive a contract and a dataset, not
a completed class. Cleaning is the natural next step after filtering — the
same band form (state that is a collection, plus the processing that goes with
it), with a different kind of decision: instead of reporting which records
match, the method decides which records must go and what is left behind.

## Assessment Variants

| # | Problem | Story | Cleaning criterion | Status |
|---|---|---|---|---|
| 01 | 01-Student-Data-Cleaner | Class grade sheet | required grade is `None` | Complete |
| 02 | 02-Student-Duplicate-Remover | Class grade sheet typed in twice | later record exactly equal to one already kept | Complete |

**Two assessments, two objectives.** Assessment 01 removes records with a
missing required grade; Assessment 02 removes later exact duplicate records
(all four fields equal, first occurrence kept). They are **related but not
isomorphic**: they share the collection-cleaning structure (own the
collection, apply a published removal rule, report each removal, preserve
survivor order) and they grade different removal criteria. Adding a variant
means adding a criterion, not re-skinning a story.

## Learning Progression

- Previous: Family 140 — Class-Based Collection Filtering
- Current: Family 150 — Class-Based Collection Cleaning
- Next: Family 090 — Relationships: Association

Band 3 of
[`OOP_ASSESSMENT_PROGRESSION.md`](../OOP_ASSESSMENT_PROGRESSION.md) covers
class-owned collections and their processing: Family 140 filters and reports,
Family 150 removes and reports. Both sit before the multi-object designs of
Family 090 / Family 100.

## Common Student Mistakes

- Assigning `self.students = DEFAULT_STUDENTS`, so every object shares one
  list (and one record).
- Copying the list but not the records, so the dictionaries are still shared.
- Testing truthiness (`if not student["math"]`) instead of `is None`, which
  discards a legitimate grade of `0`.
- Using `and` instead of `or`, so only students missing both grades are
  removed.
- Printing a both-missing record twice.
- Sorting the survivors instead of preserving entry order.
- Printing a header, a count, or the guide's `Data cleaned successfully!`
  status line.
- Removing duplicate records — that is a different assessment.
- Renaming the published attribute or method.

These notes will evolve through classroom experience.

## Teaching Notes

- Read the class contract and the missing-value policy aloud first and have
  students restate the policy: `None` means missing, `0` is a grade, either
  field being `None` removes the record, both-missing prints once.
- Trace one cleaning pass by hand over the seven records before anyone types.
- Ask what happens to the `0`, `0` record and to the two identical records —
  those two questions mark the boundary of this assessment.
- Draw two objects and ask where the records live — that is where the
  shared-collection mistake is made or avoided.
- Have students read the failing assertion, not just the pass count.

## Automatic Assessment

- All grading uses Python `unittest`; each test has equal weight.
- One hidden test evaluates an unpublished input (zero grades must be kept).
- Correct observable behavior is graded; loop structure, copying expression,
  and coding style are not.
- A student's score is the percentage of passing tests.

## Future Extensions

Ideas that are **separate learning objectives**, not part of this family's
claim:

- Deduplication (removing duplicate records) — **delivered as Assessment 02**
  (`02-Student-Duplicate-Remover`, exact four-field equality, first
  occurrence kept); further cleaning criteria would each be their own
  assessment and their own objective
- Aggregation or statistical summaries on a class-owned collection
- Normalization / inconsistency fixing (e.g. `QC` vs `Quezon City`)
- Persistence (file or JSON round-trip) — only when the runtime and the
  single-file submission rules support it
- Replacing dictionaries with objects, or adding a second collaborating class

## Revision History

| Version | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-17 | Initial release: Band 3 cleaning family, first assessment 01-Student-Data-Cleaner (SG 18 Activity 2, missing-grade criterion). |
| 1.1 | 2026-12-17 | Assessment 02-Student-Duplicate-Remover added (SG 18 Activities 2 and 3, exact-record criterion); variants table and future extensions updated to record that deduplication is now delivered and that the two assessments are related but not isomorphic. |