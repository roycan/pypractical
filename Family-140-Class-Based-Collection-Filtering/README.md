# Family 140 — Class-Based Collection Filtering

> Band 3 · Difficulty 3/5 · ~20 min

## Overview

Students write a class from a published specification: the class owns a
collection of structured records, and one method filters that collection by a
criterion. The dataset and the class contract are given; the class, the
constructor, and the data flow are the student's.

## Primary Learning Objective

Implement a class that owns a collection of structured records and filters
those records according to a specified criterion.

## Scope

This family is deliberately narrow. It covers **class-based collection
filtering** only.

In scope: a single class whose state holds a collection of records, a
constructor that gives each object its own copy of that collection, and a
method that selects records against a published criterion and reports them.

Not in this family, and not implied by it: grouping, aggregation, statistics,
data cleaning, deduplication, sorting as an objective, persistence or file
handling, JSON/CSV processing, record insertion as an assessed capability,
and arbitrary collection manipulation. Each of those is a different learning
objective and belongs to a different assessment — see Future Extensions.

## Concepts Reinforced

- Defining a class
- Writing a constructor (`__init__`)
- Instance variables (state) with `self`
- Lists and dictionaries as records
- Loops and conditionals
- Methods that read instance state
- Objects are independent (each holds its own collection)

These support the learning objective rather than compete with it.

## Prerequisites

- Family 030 — Classes and Objects (Band 1–2): classes, constructors,
  attributes, methods
- Lists of dictionaries, `for` loops, `if` conditions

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

The scaffolding drops at this band: students no longer receive a completed
class to fill in, they build the class from a contract and own its data flow.
Repeating that shape across different record stories lets students recognize
the pattern — state that is a collection, plus the processing that goes with
it — instead of memorizing one solution.

## Assessment Variants

| # | Problem | Story | Status |
|---|---|---|---|
| 01 | 01-Anime-Character-Report | Anime character roster | Complete |
| 02 | 02-Product-Stock-Filter | School supply shop stock list | Complete |

Variants are isomorphic: same objective and difficulty, different stories,
for fairness across class sections.

## Learning Progression

- Previous: Family 030 — Classes and Objects
- Current: Family 140 — Class-Based Collection Filtering
- Next: Family 090 — Relationships: Association

Band 3 of
[`OOP_ASSESSMENT_PROGRESSION.md`](../OOP_ASSESSMENT_PROGRESSION.md) sits
between the class-design work of Family 030 and the multi-object designs of
Family 090 / Family 100.

## Common Student Mistakes

- Assigning `self.characters = DEFAULT_CHARACTERS`, so every object shares one
  list (and one record).
- Copying the list but not the records, so the dictionaries are still shared.
- Using `>` instead of `>=` and dropping the character exactly at the
  threshold.
- Printing the whole record instead of the published line format.
- Sorting by the criterion value instead of preserving collection order.
- Printing a header, a count, or a blank line when nothing matches.
- Renaming the published attribute or parameter.

These notes will evolve through classroom experience.

## Teaching Notes

- Read the class contract aloud first and have students restate it: one
  attribute, two methods, one ownership rule.
- Trace one filtered call by hand before anyone types.
- Draw two objects and ask where the records live — that is where the
  shared-collection mistake is made or avoided.
- Ask what the method prints when nothing matches, to fix the "no output"
  rule.
- Have students read the failing assertion, not just the pass count.

## Automatic Assessment

- All grading uses Python `unittest`; each test has equal weight.
- One hidden test evaluates an unpublished input.
- Correct observable behavior is graded; loop structure, copying expression,
  and coding style are not.
- A student's score is the percentage of passing tests.

## Future Extensions

Ideas that are **separate learning objectives**, not part of this family's
claim:

- Record insertion (`add_character`) as its own assessment
- Grouping, aggregation, or statistical summaries on a class-owned collection
- Data cleaning / deduplication
- Persistence (file or JSON round-trip) — only when the runtime and the
  single-file submission rules support it
- Replacing dictionaries with objects, or adding a second collaborating class

## Revision History

| Version | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-14 | Initial release: Band 3 family, first assessment 01-Anime-Character-Report. |
| 1.1 | 2026-12-16 | Added assessment 02-Product-Stock-Filter (SG 19 Activity 1, filtering only; statistics excluded). |
