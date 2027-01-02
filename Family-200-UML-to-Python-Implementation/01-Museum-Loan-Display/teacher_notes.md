# Teacher Notes — Museum Loan Display

> Family 200 · UML-to-Python Implementation · Assessment 01 · Band 2 ·
> Difficulty 3/5 · ~20 minutes · 8 tests / 8 points

## Learning Objective

Implement **aggregation** from a published UML class diagram: externally
created objects stored by identity, `0..*` multiplicity at both ends, shared
membership across wholes, and independently usable parts.

Band 2 (`OOP_ASSESSMENT_PROGRESSION.md` §3): the design is given as a Mermaid
`classDiagram` plus a self-sufficient plain-text Contract Legend; the student
owns every class. Difficulty `3/5` comes from Band 2's own row in §4.

## What Is Supplied vs What the Student Writes

Supplied in `problem.md`: the Mermaid `classDiagram`, the Contract Legend,
Class Specification, Required Methods, Constraints, and worked Example.

Supplied in `starter.py`: a module docstring and one-line pointer comment.

Written by the student: `Artwork` and `Display`, both constructors, all six
methods, and everything else in the submitted file.

The starter carries no class or function stub, so structure comes from the
diagram and legend alone.

## Expected Behavior and Values

- `Artwork("A-101", "Starry Study", 400)`: `label()` →
  `"A-101: Starry Study"`; `value_in_currency(3)` → `1200`.
- `Display("East Wing")` starts with `artworks == []`, `list_codes() == []`,
  `total_insured_value() == 0`.
- `add_artwork` stores the exact object passed in (`assertIs`), in order, and
  returns `None`.
- `remove_artwork(code)` removes the first match by `code` and returns `True`,
  or `False` when absent.
- Example: `east` total `650`; after removing `"A-101"` from `east`,
  `east.list_codes() == ['A-102']` and `west.list_codes() == ['A-101']`.
  All expected values verified against CPython `solution.py` and the Gate P
  worked-example lint.

## The eight tests (equal weight)

1. `test_both_required_classes_exist`
2. `test_positional_construction_and_attribute_types`
3. `test_artwork_label_and_currency_conversion`
4. `test_add_artwork_stores_identical_objects_in_order`
5. `test_remove_artwork_by_code_and_absent_code`
6. `test_list_codes_and_total_insured_value`
7. `test_same_artwork_shared_by_two_displays`
8. `test_artwork_stays_usable_after_removal_and_displays_are_independent`

Test 5 also checks duplicate `code` removal with two distinct `Artwork`
objects (first removed, second remains, `True` returned); test 6 mutates the
list returned by `list_codes()` and confirms `Display.artworks` is untouched.
All assertions use published structure and behavior; no source introspection
(`inspect`, `ast`, `tokenize`, `getsource`) is used. One `unittest.TestCase`
class for K-Upp runner compatibility.

## Relationship mistakes caught

| Mutation | Expected failing tests |
|---|---|
| `aggregation_to_composition` (constructs copies) | 4, 7, 8 |
| `no_shared_artwork` (copy on `add_artwork`) | 4, 7 |
| `shared_display_list` (class-level `artworks = []`) | 7, 8 |
| `removed_artwork_broken` (no-op / returns list / breaks artwork) | variant-dependent: 5, 6 (no-op); 7, 8 (returns list); 8 (breaks artwork) |
| `constructor_param_order` (value and title swapped) | 2, 3, 6 |

## Common Student Mistakes

- Building `Artwork(artwork.code, artwork.title, artwork.insured_value)` inside
  `add_artwork` — aggregation stores identity, not copies.
- Forbidding one artwork in two displays, or sharing one class-level list
  between all displays.
- Breaking an artwork when a display returns it.
- Removing by `title` instead of `code`, or returning the list from
  `remove_artwork`.
- Swapping `insured_value` and `title` in the constructor.
- Printing from a method instead of returning its value.

## Assessment Type and Placement

Band 2 (Create concrete classes from UML specifications), equal-weight
automated `unittest`, 8 tests / 8 points (point banner is a staging-time
decision matching `points_possible`, not part of the canonical statement).
Family 200 is a separate family from Family 180 because Family 180's scope
explicitly excludes visibility, multiplicity, and a third interacting class.

## Provenance

All scenario details, class names, UML relationships, method behavior, tests
and expected values are a **Proposed PyPractical extension**. SG 9
(Inheritance_V2) and SG 15 (SDLC) are bibliographic/pedagogical references
only; no institutional text, diagram, or study-guide material is reproduced.

## Evidence and Status

`classroom_tested: false`. Draft for teacher review; no classroom run or
logged-in LMS activity has been performed. Difficulty and timing are
provisional. Mutation matrix: 5 named relationship mutations from blueprint
§6.2 plus the targeted `break-on-remove` case = 6 of the 26 repository-wide
mutation cases (2027-01-02 reconciliation in `08-CHANGELOG.md`); the unfilled
starter 0/8 check is tested separately, not counted as a relationship
mutation.
