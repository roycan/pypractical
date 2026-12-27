# Family 180 — UML-Based Class Implementation

> Band 2 · Difficulty 3/5 · ~25 min

## Overview

Students implement two related classes from a **published UML class
diagram**. The diagram is the only place the class names, attribute names and
data types, constructor parameter order, method signatures, and the single
association are stated. The problem statement publishes **behavior** only, and
`starter.py` holds no skeleton at all — a submission cannot be graded on
structure the student never had to write.

## Primary Learning Objective

Read a published UML class diagram as the implementation contract and
implement the classes it specifies, including class names, typed attributes,
constructor parameter order, method signatures, and the published
relationship.

## Scope

This family is deliberately narrow. It covers **implementing a design that is
given as a diagram** only.

In scope: exactly two classes from one diagram; class names; attributes with
their published data types; both constructors with their published parameter
order; the published methods and their behavior (behavior published in prose,
structure published only in the diagram); one association between the two
classes; object-identity storage of the related objects.

Not in this family, and not implied by it: **inheritance, visibility
(`+`/`-`) symbols, multiplicity notation**, drawing or judging a diagram,
designing the classes or the relationship yourself, encapsulation and
properties, ABCs, more than two classes, file or JSON persistence, and
printing. Each of those is a different learning objective or belongs to a
different band.

**This is implementation from a design, not design.** SG 15 Annex C's own
task — create the class diagram — stays a human-reviewed design activity
(`OOP_ASSESSMENT_PROGRESSION.md` §8). This family is the PyPractical
design-to-code adaptation: it supplies the diagram and grades the code.

**Variants must grade the same capability.** A new assessment joins this
family only if its primary objective is still "read the diagram and implement
exactly what it specifies". A different diagram story may be a variant; a
diagram that adds inheritance, multiplicities, or a third interacting class
is a different capability and gets its own assessment or family.

## Concepts Reinforced

- Reading a UML class diagram as a specification
- Defining a class and writing its constructor (`__init__`)
- Constructor parameter order and positional arguments
- Instance variables (state) with `self`
- Instance methods, return values, and mutators
- Lists as object references; identity versus copy
- Two objects, one holding the other through an published association

These support the learning objective rather than compete with it.

## Prerequisites

- **Family 030 — Classes and Objects** (Band 1): classes, constructors,
  instance attributes, methods, object references
- Reading UML class diagrams (`OOP_ASSESSMENT_PROGRESSION.md` §2)
- Lists, `for` loops, `str()` and string concatenation

## Estimated Classroom Time

- Reading the diagram and the behavior section: 3–5 minutes
- Planning both classes: 5 minutes
- Coding: 10–15 minutes
- Testing and debugging: 5 minutes

Total: approximately **25–30 minutes** (provisional; not classroom-tested)

## Difficulty

Intermediate (recorded as `3/5` in metadata — provisional pending classroom
testing). Band 2's row in the progression's difficulty table gives design
ownership "given (UML)", medium scaffolding, scalar state, low collaboration,
concrete classes, and medium reading load → 3/5.

## Assessment Type

Independent Practical. (Band 2's sequence is Guided Practical first, then
Independent Practical; this is the band's first shipped assessment, so a
simpler guided variant is a future option rather than a second problem.)

## Assessment Philosophy

The scaffolding stays dropped in the place that matters: the structure is not
written down anywhere the student can copy it from. The statement says what
each method *does*; the diagram says what exists. That separation is the whole
point — a student who ignores the diagram and writes a plausible class from
the prose still fails, because the prose names no classes, attributes, or
parameters.

Structure tests are fair here precisely because the diagram publishes the
structure (SPEC-005 §4): class existence, attribute names, value types, and
method presence are all asserted only where the diagram states them.

## Assessment Variants

| # | Problem | Story | Diagram | Association | Status |
|---|---|---|---|---|---|
| 01 | 01-Cookie-Order | Cookie Ordering App: one order and its cookies | two classes, four typed attributes, three methods | `Order` → `Cookie` | Complete |

## Learning Progression

- Previous: Family 030 — Classes and Objects
- Current: Family 180 — UML-Based Class Implementation
- Next: Family 090 — Relationships: Association

Band 2 of
[`OOP_ASSESSMENT_PROGRESSION.md`](../OOP_ASSESSMENT_PROGRESSION.md) is
"design given; student owns whole classes": Family 030 builds classes from a
prose contract with skeletons supplied, and this family removes the skeleton
and hands the contract over as a diagram. Family 090 follows once students
own the wiring of interacting objects (Band 4).

## Common Student Mistakes

- Swapping the constructor parameters, so the flavor holds a number.
- Renaming a published attribute (`taste` instead of `flavor`).
- Forgetting the empty `cookies` list, or sharing one list between orders.
- `add_cookie` building a **copy** of the cookie instead of storing the
  object it was given.
- Returning the list from `add_cookie` instead of nothing.
- Formatting the price to two decimals in `describe()` (`12.50`), which is
  not the published label.
- Writing their own class spec from the prose and drifting from the diagram's
  names.
- Printing from a method instead of returning the value.

These notes will evolve through classroom experience.

## Teaching Notes

- Make students read the diagram aloud before they type: two classes, four
  attributes, two constructors, three methods, one arrow.
- Ask which half of `problem.md` they are allowed to copy names from — the
  answer is "neither; only the diagram".
- Have them trace `add_cookie(first)` on paper and ask whether
  `order.cookies[0] is first`.
- Point out that `total()` starts at `0.0` so an empty order still returns a
  number.
- Let a failing assertion teach: the suite names the test that disagrees with
  the diagram.

## Automatic Assessment

- All grading uses Python `unittest`; each test has equal weight.
- One test carries an unpublished input (an order nobody added to) against a
  published rule.
- Tests assert observable behavior and the structure the diagram publishes;
  loop style, naming beyond the diagram, and coding style are not graded.
- No test reads the student's source (`inspect`, `ast`, `tokenize`,
  `getsource` are not used).
- A student's score is the percentage of passing tests.

## Future Extensions

Ideas that are **separate learning objectives**, not part of this family's
claim:

- A diagram that publishes inheritance — Band 5/6 territory, and SG 15 never
  mentions inheritance
- Multiplicity or visibility notation — absent from SG 15 (0 occurrences),
  so it would need a source or an owner decision first
- A diagram with three or more interacting classes — Band 4's capability
- Students **creating** the diagram from requirements — that is SG 15 Annex C
  itself and stays human-reviewed
- A guided (skeleton-supplied) first variant of Band 2

## Provenance (SG 15 Annex C)

Source: `references/SG 15 - Fundamentals of Software Development Life Cycle
(SDLC).md`, read in full during this authoring pass.

| Assessment element | Source | Status |
|---|---|---|
| Cookie Ordering App, buyer/owner framing (lines 147–153, 168–186) | SG 15 Annex A | Study-guide content |
| "Adding cookies to a cart and viewing totals" (line 173); "view customer order summaries" (line 250) | SG 15 Annex A/B | Study-guide content |
| Naming conventions: capitalized class names, camelBack attributes, lowercase method names, nouns/verbs, short names, attribute data types (line 403) | SG 15 | Study-guide content |
| "Check relationships between classes" (line 403) — why the diagram has one association | SG 15 | Study-guide content |
| SDLC phase 4 "Translate design into working code" (line 79) | SG 15 | Study-guide content |
| **The class diagram itself, and every name, type, signature, and the `Order --> Cookie` association in it** | — | **Proposed PyPractical extension** — SG 15 supplies no diagram, class name, attribute, method, or relationship; line 401 has students *create* them |
| **All method behavior** (`describe`, `add_cookie`, `total`, identity storage, `0.0` empty total, per-order list independence) | — | **Proposed PyPractical extension** — the guide specifies no method behavior |
| **Reversal of direction** (diagram given, code graded) | SG 15 line 401; rubric line 456 | **Proposed PyPractical extension** — the guide's graded artifact is a diagram judged by a human rubric |
| Equal-weight `unittest` scoring replacing the 4-point rubric row | SG 15 lines 456, 466 | **Proposed PyPractical extension** |
| Multiplicity, visibility, inheritance | — | **Excluded:** 0 occurrences in SG 15 (`multiplicity`, `associat*`, `inherit*`, `visibility`, `private`, `protected`); `parent class` appears once (line 403) as a deduplication hint |
| Wireframes, user stories, SDLC-model choice, group work, rubric | SG 15 lines 82, 222–256, 353–397, 409–443, 447–466 | Left as the human-reviewed design activity they are |

**SG 15 Annex C as originally assigned remains a human-reviewed design
activity.** This family is the automated adaptation of it; both are recorded
separately in `OOP_ASSESSMENT_PROGRESSION.md` (§8 and §9).

Disclosed, not investigated (owner instruction): the k-upp LMS renders Mermaid
only in `material_markdown` activities, while `code_py` instructions are
plain pre-wrap text. No presentation-feasibility investigation was performed
for this family; the owner verifies the rendered activity by hand when it is
entered.

## Revision History

| Version | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-18 | Initial release: Band 2 family (owner decision), first assessment `01-Cookie-Order` — two related classes from one supplied Mermaid diagram, one association, no inheritance/visibility/multiplicity; SG 15 Annex C retained as the human-reviewed design activity |
