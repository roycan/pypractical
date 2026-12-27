# Family 160 — Class-Based Collection Grouping

> Band 3 · Difficulty 3/5 · ~25 min

## Overview

Students write a class from a published specification: the class owns a
collection of structured records, one method groups those records by a
published key and computes published aggregate values for each group, and the
result is returned as a nested dictionary. The dataset and the class contract
are given; the class, the constructor, and the grouping-and-aggregation flow
are the student's.

## Primary Learning Objective

Implement a class that owns a collection of structured records, groups them
by a specified key, and computes specified aggregate values for each group.

## Scope

This family is deliberately narrow. It covers **class-based collection
grouping and aggregation** only.

In scope: a single class whose state holds a collection of records, a
constructor that gives each object its own copy of that collection, grouping
the records by one published attribute, computing the published aggregate
values for each group, and returning the grouped result with a published key
order.

Not in this family, and not implied by it: whole-dataset descriptive
statistics (count/total/mean/median/min/max over the entire collection),
filtering as an objective, data cleaning and deduplication, JSON or file
persistence, sorting as an objective, interpretation or decision-making, and
arbitrary data processing. Each of those is a different learning objective
and belongs to a different assessment or family.

**This is data grouping, not UML aggregation.** Family 120 — Relationships:
Aggregation uses "aggregation" in the object-relationship sense (a whole holds
parts created elsewhere). This family uses it in the data-analysis sense
(partition records into buckets and sum them). The two are unrelated; a
relationship assessment never belongs here, and a grouping assessment never
belongs in Family 120.

**Variants must grade the same capability.** A new assessment joins this
family only if its primary objective is still "group by a published key and
compute published aggregates for each group". A different key or a different
set of aggregates may be a variant; a different capability (statistics,
filtering, cleaning, persistence) is not — it gets its own family.

## Concepts Reinforced

- Defining a class
- Writing a constructor (`__init__`)
- Instance variables (state) with `self`
- Lists and dictionaries as records
- Building a dictionary of lists while looping
- `setdefault`-style first-sight key creation (or the equivalent)
- Arithmetic accumulation and `round()`
- Objects are independent (each holds its own collection)

These support the learning objective rather than compete with it.

## Prerequisites

- Family 140 — Class-Based Collection Filtering (Band 3): classes written
  from a textual contract, instance-owned collections
- Family 150 — Class-Based Collection Cleaning (Band 3): the same contract
  shape with a different operation
- Lists of dictionaries, `for` loops, conditionals, `dict` keys and values

## Estimated Classroom Time

- Reading the problem: 3–5 minutes
- Planning the grouping pass: 5 minutes
- Coding: 10–15 minutes
- Testing and debugging: 5 minutes

Total: approximately **25–30 minutes** (provisional; not classroom-tested)

## Difficulty

Intermediate (recorded as `3/5` in metadata — provisional pending classroom
testing).

## Assessment Type

Independent Practical.

## Assessment Philosophy

The scaffolding stays dropped: students receive a contract and a dataset, not
a completed class. Grouping is the third operation on a class-owned
collection: Family 140 selects records, Family 150 removes records, and this
family **summarizes** them — each one adds exactly one concept, and none of
them widens another family's claim.

## Assessment Variants

| # | Problem | Story | Grouping key | Aggregates | Status |
|---|---|---|---|---|---|
| 01 | 01-Cafe-Sales-By-Category | The Daily Grind Cafe weekly sales log | `category` | items sold, total revenue, average unit price | Complete |

## Learning Progression

- Previous: Family 150 — Class-Based Collection Cleaning
- Current: Family 160 — Class-Based Collection Grouping
- Next: Family 090 — Relationships: Association

Band 3 of
[`OOP_ASSESSMENT_PROGRESSION.md`](../OOP_ASSESSMENT_PROGRESSION.md) covers
class-owned collections and their processing: Family 140 filters, Family 150
removes, Family 160 groups and aggregates. All three sit before the
multi-object designs of Family 090 / Family 100.

## Common Student Mistakes

- Assigning `self.sales = DEFAULT_SALES`, so every object shares one list.
- Copying the list but not the records, so the dictionaries are still shared.
- Returning `category -> list[records]` instead of the three aggregates.
- Averaging revenue ÷ units sold instead of the unweighted mean of
  `unit_price`.
- Dividing by the whole dataset's record count instead of the group's.
- Sorting the categories alphabetically instead of first-appearance order.
- Mutating the seed (writing `total_revenue` into records).
- Printing the table instead of returning the dictionary.
- Dropping one of the three aggregates.
- Keying on `day` or `item`, or forgetting `{}` for an empty collection.
- Renaming the published attribute or method.

These notes will evolve through classroom experience.

## Teaching Notes

- Read the class contract and the aggregation contract aloud first, including
  the words "unweighted" and "first-appearance".
- Trace one grouping pass by hand over the 20 records; the five Water records
  are deliberately scattered.
- Put Coffee's two averages side by side — `18.30 / 5 = 3.66` versus
  `858 / 235 = 3.65` — and make the difference the point of the lesson.
- Ask what an empty sales list returns before anyone types.
- Have students read the failing assertion, not just the pass count.

## Automatic Assessment

- All grading uses Python `unittest`; each test has equal weight.
- One hidden test evaluates an unpublished input (an empty collection).
- Tests assert the **returned** dictionary; the method must print nothing.
- Correct observable behavior is graded; loop structure, grouping technique,
  and coding style are not.
- A student's score is the percentage of passing tests.

## Future Extensions

Ideas that are **separate learning objectives**, not part of this family's
claim:

- Whole-dataset descriptive statistics (count, total, mean, median, min, max)
  — the excluded half of SG 19 Activity 2, candidate for its own assessment
- A different grouping key (for example `day`, seven groups) — a variant here
  only if the objective stays "group by a published key"
- Learning Resource 2's canteen `Store` scenario (5 records, Beverage/Food)
  as a second scenario from the same guide
- A "top group by value" query — interpretation, a different objective
- Persistence (file or JSON round-trip) — only when the runtime and the
  single-file submission rules support it

## Revision History

| Version | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-17 | Initial release: Band 3 grouping family, first assessment 01-Cafe-Sales-By-Category (SG 19 Activity 2, category key, three aggregates). |