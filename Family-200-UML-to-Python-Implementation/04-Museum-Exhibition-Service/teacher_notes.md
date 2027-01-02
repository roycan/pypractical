# Teacher Notes — Museum Exhibition Service

> Family 200 · UML-to-Python Implementation · Assessment 04 · Band 4 ·
> Difficulty 4/5 · ~50 minutes · 14 tests / 14 points

## Learning Objective

Implement a multi-class UML system in which **inheritance, aggregation,
composition, and dependency interact in one workflow**, with no supplied class
implementations.

Band 4 capability; supplied UML design is Band 2-style design-to-code
(neither demotes nor elevates; `OOP_ASSESSMENT_PROGRESSION.md` §3). `4/5`
from Band 4's own row in §4 (high collaboration breadth, collection
state, medium reading load, design given as UML).

## What Is Supplied vs What the Student Writes

Supplied in `problem.md`: the Mermaid `classDiagram`, the Contract Legend,
Class Specification, Required Methods, Constraints, and worked Example.

Supplied in `starter.py`: a module docstring and one-line pointer comment.

Written by the student: all eight classes, eight constructors, ~17 methods,
and everything else in the submitted file.

## Expected Behavior and Values

- `Painting("P-101", "Harbour Dawn", 3, "oil").summary()` →
  `"P-101 | Harbour Dawn | condition 3"`; `detail()` →
  `"P-101 | Harbour Dawn | condition 3 | oil"`.
- `Sculpture("S-201", "Stone Heron", 4, 12).detail()` →
  `"S-201 | Stone Heron | condition 4 | 12kg"`.
- `Painting.summary is CollectionItem.summary` and
  `Sculpture.summary is CollectionItem.summary`.
- `ThresholdPolicy(5).is_display_ready(painting)` → `False`;
  `ThresholdPolicy(2).is_display_ready(painting)` → `True`.
- `Curator("Ada").stage(...)` with strict `ThresholdPolicy(4)` → `False`,
  no state change; with lenient `ThresholdPolicy(2)` → `True`,
  `staged_count == 1`, `gallery.case_codes(0) == ["P-101"]`,
  `gallery.cases[0].items[0] is painting`, and
  `exhibition.find("P-101") is painting`.
- All values verified against CPython `solution.py` and the Gate P
  worked-example lint.

## The fourteen tests (equal weight)

1. `test_all_eight_classes_exist`
2. `test_inheritance_hierarchy_and_inherited_summary`
3. `test_child_detail_methods_use_inherited_state`
4. `test_aggregation_exhibition_holds_identical_external_items`
5. `test_same_item_shared_between_two_exhibitions`
6. `test_gallery_creates_its_own_cases_with_no_shared_state`
7. `test_display_case_capacity_and_identity`
8. `test_policy_is_used_and_changes_decision`
9. `test_policy_not_stored_as_permanent_relationship`
10. `test_stage_full_integration_success_path`
11. `test_stage_rejected_by_policy_leaves_gallery_untouched`
12. `test_stage_missing_code_or_full_case_returns_false`
13. `test_two_curators_and_two_galleries_are_independent`
14. `test_shared_item_remains_usable_after_staging_in_another_exhibition`

All assertions use published structure and behavior; one `unittest.TestCase`
class for K-Upp runner compatibility; no source introspection. Test 7 also
mutates the list returned by `DisplayCase.codes()` and confirms `case.items`
and later `codes()` calls are untouched.

**Why test 9 inspects `curator.__dict__`:** the problem statement explicitly
publishes the object-state requirement "No reference to `policy`, `gallery`,
`exhibition`, or `item` is stored on `self`". After two `Curator.stage(...)`
calls with different `ThresholdPolicy` instances, test 9 checks identity
(`is`) of the policy, gallery, exhibition and item against every value in
`curator.__dict__.values()` — verifying the published `Curator` object state
directly, without source introspection. It makes no storage assertions about
`Gallery` or `Exhibition`: non-storage of policies on those classes is not a
published requirement.

## Relationship mistakes caught

| Mutation | Expected failing tests |
|---|---|
| `drop_inheritance` (`class Painting():`) | 2, 3 |
| `drop_super` (no `super().__init__`) | 2, 3, 8 |
| `aggregation_to_composition` (`Exhibition` copies items) | 4, 5, 10, 14 |
| `composition_to_aggregation` (`Gallery` takes cases) | 6 |
| `shared_case_state` (class-level `items` list) | 6, 7, 13 |
| `dependency_stored` (`curator.policy = policy`) | 9, 10, 11 |
| `policy_ignored` (no `is_display_ready` call) | 8, 10, 11 |
| `capacity_ignored` (`accept` always appends) | 7, 12 |
| `staged_count_not_incremented` | 10, 14 |

## Common Student Mistakes

- Dropping inheritance or forgetting `super().__init__`, breaking inherited
  `_code`/`_title`/`_condition` and `summary()`.
- Using `__code` instead of the published single-underscore `_code`.
- Copying or constructing items inside `Exhibition` (aggregation →
  composition) and breaking identity across exhibitions and cases.
- Sharing one class-level `items` list among cases or galleries.
- Passing `DisplayCase` objects into `Gallery` instead of creating them.
- Storing `self.policy` on `Curator` (dependency → association).
- Ignoring the policy or calling the wrong method.
- Ignoring `capacity` in `DisplayCase.accept`, or incrementing `staged_count`
  when `stage` refuses or fails to place.
- Printing instead of returning.

## Assessment Type and Placement

Band 4 (Implement multiple interacting objects) is the **intended
capability**: eight interacting classes with the student owning every class
and their wiring. The UML design is supplied as a **Band 2-style
design-to-code contract**; supplying that design does **not** reduce the
assessment to Band 2 nor make it Band 6 (the student does not own the design
decisions). `4/5`, equal-weight automated `unittest`, 14 tests / 14 points
(score banner is a staging-time decision matching `points_possible`). The
capability-band framework is unchanged.

## Provenance

All scenario details, class names, UML relationships, method behavior, tests
and expected values are a **Proposed PyPractical extension**. SG 9
(Inheritance_V2) and SG 15 (SDLC) are bibliographic/pedagogical references
only; no institutional text, diagram, or study-guide material is reproduced.

## Evidence and Status

`classroom_tested: false`. Draft for teacher review; no classroom run or
logged-in LMS activity has been performed. Difficulty and timing are
provisional. Mutation matrix: 9 named relationship mutations from blueprint
§6.2 plus the targeted `stage-skip-policy-call` case = 10 of the 26
repository-wide mutation cases (2027-01-02 reconciliation in
`08-CHANGELOG.md`); the unfilled starter 0/14 check is tested separately,
not counted as a relationship mutation.
