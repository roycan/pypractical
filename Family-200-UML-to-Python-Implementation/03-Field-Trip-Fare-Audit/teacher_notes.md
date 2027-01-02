# Teacher Notes — Field Trip Fare Audit

> Family 200 · UML-to-Python Implementation · Assessment 03 · Band 2 ·
> Difficulty 3/5 · ~20 minutes · 10 tests / 10 points

## Learning Objective

Implement **dependency** from a published UML class diagram: a collaborator
passed as a method parameter, actually invoked during the call, usable with
different collaborators, and **not stored** as a permanent relationship.

Band 2 (`OOP_ASSESSMENT_PROGRESSION.md` §3); `3/5` from Band 2's row in §4.
Dependency arrows in the UML carry **no multiplicity**: supplying the policy
as a method parameter, calling its exact `quote(trip)` method during that
invocation, not retaining it as a permanent association, and accepting
different collaborators on successive calls are **behavioral requirements**
published in the Contract Legend.

## What Is Supplied vs What the Student Writes

Supplied in `problem.md`: the Mermaid `classDiagram`, the Contract Legend,
Class Specification, Required Methods, Constraints, and worked Example.

Supplied in `starter.py`: a module docstring and one-line pointer comment.

Written by the student: `Trip`, `RegularFare`, `GroupFare`, `Auditor`, both
fare constructors, all four methods, and everything else submitted.

## Expected Behavior and Values

- `Trip(20, 30)` stores `distance_km = 20`, `passengers = 30`.
- `RegularFare().label == "regular"`;
  `RegularFare().quote(Trip(20, 30)) == 3000` (`20 * 5 * 30`).
- `GroupFare(1).label == "group"`;
  `GroupFare(1).quote(Trip(20, 30)) == 2400` (`20 * 4 * 30`);
  `GroupFare(0)` → `3000`; `GroupFare(3)` → `1200`.
- `Auditor("Office", 100).audit(Trip(20, 30), RegularFare()) == 3100`;
  the same auditor with `GroupFare(1)` → `2500`, `audit_count == 2`,
  `last_total == 2500`. No `policy` or `trip` reference in
  `auditor.__dict__.values()`.
- Test double with only `quote(trip)` returning `42` → total `142` and exactly
  one call receiving the identical `Trip` object.
- All expected values verified against CPython `solution.py` and the Gate P
  worked-example lint.

## The ten tests (equal weight)

1. `test_all_four_classes_exist`
2. `test_trip_and_fare_construction_and_types`
3. `test_regular_fare_quote`
4. `test_group_fare_quote_with_discount`
5. `test_auditor_audit_uses_regular_policy`
6. `test_same_auditor_uses_a_different_policy_on_next_call`
7. `test_collaborator_method_is_called_with_the_exact_trip`
8. `test_policy_and_trip_are_not_stored_as_permanent_state`
9. `test_auditors_keep_independent_counters`
10. `test_different_group_discounts_change_result_without_storing_policy`

Tests 8 and 10 check identity of stored runtime values, not private
implementation names, and no test uses `inspect`, `ast`, `tokenize`, or
`getsource`. One `unittest.TestCase` class for K-Upp compatibility.

## Relationship mistakes caught

| Mutation | Expected failing tests |
|---|---|
| `dependency_to_association` (`self.policy = policy`) | 8, 10 |
| `policy_cached_first` (uses first policy on later calls) | 6, 10 |
| `policy_ignored_hardcoded` (fare computed inside `Auditor`) | 5, 6, 7, 10 |
| `no_quote_call` (reads `policy.discount` directly) | 7 |
| `trip_stored` (`self.trip = trip`) | 8 |

## Common Student Mistakes

- Writing `self.policy = policy` in `audit`, turning a transient dependency
  into an association.
- Caching the first policy and reusing it on later calls.
- Hardcoding the fare formula in `Auditor` and ignoring `policy`.
- Reading `policy.discount` directly instead of calling `policy.quote(trip)`.
- Storing `self.trip` on `Auditor`.
- Forgetting to increment `audit_count` or sharing the counter between
  auditors.
- Printing instead of returning the total.

## Assessment Type and Placement

Band 2, equal-weight automated `unittest`, 10 tests / 10 points (score banner
is a staging-time decision matching `points_possible`). Family 200's
dependency assessment contrasts with Family 110's fill-in grade checker: all
four classes are written from scratch and policy non-storage is graded.

## Provenance

All scenario details, class names, UML relationships, method behavior, tests
and expected values are a **Proposed PyPractical extension**. SG 9 and SG 15
are bibliographic/pedagogical references only; no institutional text,
diagram, or study-guide material is reproduced.

## Evidence and Status

`classroom_tested: false`. Draft for teacher review; no classroom run or
logged-in LMS activity has been performed. Difficulty and timing are
provisional. Mutation matrix: 5 named relationship mutations from blueprint
§6.2, part of the 26 repository-wide mutation cases (2027-01-02
reconciliation in `08-CHANGELOG.md`); the unfilled starter 0/10 check is
tested separately, not counted as a relationship mutation.
