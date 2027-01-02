# Teacher Notes — Greenhouse Sensor Bay

> Family 200 · UML-to-Python Implementation · Assessment 02 · Band 2 ·
> Difficulty 3/5 · ~25 minutes · 10 tests / 10 points

## Learning Objective

Implement **composition** from a published UML class diagram: whole-created
owned components with multiplicity `1` to `2..*`, no externally supplied
parts, no shared mutable state between wholes, and delegation from whole to
part.

Band 2 (`OOP_ASSESSMENT_PROGRESSION.md` §3); `3/5` from Band 2's row in §4.

## What Is Supplied vs What the Student Writes

Supplied in `problem.md`: the Mermaid `classDiagram`, the Contract Legend,
Class Specification, Required Methods, Constraints, and worked Example.

Supplied in `starter.py`: a module docstring and one-line pointer comment.

Written by the student: `Bay` and `Sensor`, both constructors, all five
methods, and everything else in the submitted file.

## Expected Behavior and Values

- `Bay("North", 2, 5)` creates two distinct `Sensor(5)` objects, each with its
  own empty `readings` list. Exactly three positional arguments; no sensor is
  passed in.
- `Sensor.mean()`: `[]` → `0`; `[4, 7]` → `5`;
  `[4, 7, 10]` → `7`; `[7, 8, 10]` → `8`. Always `int`, never `float`.
- `Bay.record(slot, reading)` delegates to that slot's `Sensor.add_reading`
  and returns `None`; `Bay.average(slot)` delegates to `Sensor.mean()`;
  `Bay.total_readings()` counts readings across all sensors (`3` for 2 in
  slot 0 and 1 in slot 1, not `23`).
- Example: `average(0) == 6`, `total_readings() == 3`,
  `sensors[0].interval == 5`. All values verified against CPython
  `solution.py` and the Gate P worked-example lint.

## The ten tests (equal weight)

1. `test_bay_creates_its_own_sensor_objects`
2. `test_no_sensor_is_passed_into_constructor` — behavior/arity only, using
   the three published positional arguments; no `co_argcount`, `inspect`,
   `ast`, `tokenize`, or `getsource`.
3. `test_record_delegates_to_the_target_slot_only`
4. `test_sensor_mean_uses_integer_floor_and_empty_is_zero`
5. `test_bay_average_delegates_to_sensor`
6. `test_total_readings_counts_readings_across_all_sensors`
7. `test_two_identically_built_bays_have_distinct_parts`
8. `test_mutation_in_one_bay_does_not_affect_another`
9. `test_published_visibility_and_types`
10. `test_sensor_add_reading_and_mean_work_independently`

One `unittest.TestCase` class for K-Upp runner compatibility. The
Class Specification now states explicitly that although a `Sensor` can be
created and used independently, each `Bay` creates and owns its own `Sensor`
objects.

## Relationship mistakes caught

| Mutation | Expected failing tests |
|---|---|
| `composition_to_aggregation` (accept `Sensor` objects / wrong arity) | 1, 2 |
| `shared_readings_list` (class-level `readings` / `sensors`) | 7, 8 |
| `record_not_delegated` (all slots / bypasses `Sensor`) | 3, 5 |
| `float_mean` (`/` instead of `//`) | 4, 5 |
| `total_readings_sums_values` | 6 |

## Common Student Mistakes

- Accepting a list of `Sensor` objects in the `Bay` constructor (aggregation
  instead of composition).
- Writing `readings = []` or `sensors = []` at class level, so every bay or
  sensor shares one mutable list.
- Recording into all slots or storing readings on `Bay` instead of delegating.
- Using `/` instead of `//` in `mean()`, returning `6.5` instead of `6`.
- Summing reading values in `total_readings()` instead of counting them.
- Returning a value from `record` or `add_reading` instead of `None`.

## Assessment Type and Placement

Band 2, equal-weight automated `unittest`, 10 tests / 10 points (score banner
is a staging-time decision matching `points_possible`). Family 200's
composition assessment contrasts deliberately with Assessment 01's
aggregation: parts are created by the whole, owned, and stateful.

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
