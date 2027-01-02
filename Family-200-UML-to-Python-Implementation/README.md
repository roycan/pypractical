# Family 200 — UML-to-Python Implementation

> Bands 2 and 4 · Difficulty 3/5 (01–03) and 4/5 (04) ·
> ~20–50 min · 42 tests / 42 points

## Overview

Students implement complete multi-class Python systems from a **published
UML class diagram** and its self-sufficient plain-text Contract Legend. Class
names, attributes with visibility and data types, constructor parameter
order, method signatures, multiplicities, and relationship semantics are all
published; students write every class from scratch. The starter carries no
class or function stub, so a submission cannot be graded on structure the
student never had to write.

## Primary Learning Objective

Read a published UML class diagram as the implementation contract and
implement every class it specifies, including visibility, multiplicities,
inheritance, aggregation, composition, and dependency.

## Non-Isomorphic Progression (explicit)

**The four assessments in this family are not isomorphic.** They share one
capability — implementing a published UML contract from scratch — but grade
different relationship semantics and increasing collaboration breadth
(Family 150 and Family 190 precedent). They form a deliberate sequence:

1. `01-Museum-Loan-Display` — **aggregation** (`o--`, `0..*` at both ends),
   shared part identity across wholes, independently usable parts.
2. `02-Greenhouse-Sensor-Bay` — **composition** (`*--`, `1` to `2..*`),
   whole-created owned parts with mutable state and no cross-whole leakage.
3. `03-Field-Trip-Fare-Audit` — **dependency** (`..>`, no multiplicity on
   dependency arrows): the policy is supplied as a method parameter, the exact
   collaborator method is called during that invocation, and no permanent
   association is retained.
4. `04-Museum-Exhibition-Service` — **integrative** capstone combining
   inheritance (`<|--`), aggregation, composition, and dependency in one
   `Curator.stage(...)` workflow across eight classes.

## Scope and Exclusions

In scope: Mermaid `classDiagram` plus a plain-text Contract Legend as the
published contract; skeleton-free starter; public `+` and protected `#`
(single leading underscore) visibility; multiplicity notation; concrete
classes; `super().__init__` and inherited methods; identity-based object
relationships; automatic `unittest` grading.

Not in this family: designing or drawing a diagram (SG 15 Annex C stays a
human-reviewed design activity), ABC contracts and `@abstractmethod`, file
or JSON persistence, printing from student classes, imports in student
solutions, type hints, and student-owned design decisions (Band 6).

**Relationship to Family 180:** Family 180's published scope is exactly two
classes, one plain association, no visibility, no multiplicity, and no
inheritance. Adding Q4 relationships would break Family 180's contract and
retroactively invalidate `01-Cookie-Order`'s teacher notes; hence this
separate family. **Relationship to Family 190:** Family 190 is behavior-led
with no UML contract or published structure; this family is diagram-led.

## Concepts Reinforced

- Reading a Mermaid `classDiagram` and a plain-text contract legend
- Constructors, positional parameter order, instance state, methods
- Public `+` and protected `#` (`_name`) visibility
- Inheritance via `super().__init__` and inherited methods
- Aggregation (`o--`), composition (`*--`), dependency (`..>`), multiplicities
- Object identity (`is`), per-instance mutable state, delegation

## Prerequisites

- **Family 030 — Classes and Objects** (Band 1): classes, constructors,
  attributes, methods, lists of objects
- **Family 180 — UML-Based Class Implementation**: reading a Mermaid
  `classDiagram` and implementing classes from a diagram
- **Family 050 — Inheritance** / `super().__init__`; protected `_` attributes
  (`OOP_ASSESSMENT_PROGRESSION.md` §5.2)

## Estimated Classroom Time

| Assessment | Provisional time | Difficulty | Tests / points |
|---|---|---|---|
| 01-Museum-Loan-Display | ~20 minutes | 3/5 | 8 / 8 |
| 02-Greenhouse-Sensor-Bay | ~25 minutes | 3/5 | 10 / 10 |
| 03-Field-Trip-Fare-Audit | ~20 minutes | 3/5 | 10 / 10 |
| 04-Museum-Exhibition-Service | ~50 minutes | 4/5 | 14 / 14 |

Total: ~115 minutes. All timings provisional (`classroom_tested: false`).

## Difficulty

Assessments 01–03: Band 2's row in `OOP_ASSESSMENT_PROGRESSION.md` §4 gives
`3/5` (design given as UML, medium scaffolding, scalars/small lists, low
collaboration, concrete classes, medium reading load). Assessment 04: Band
4's row gives `3/5 – 4/5`; high collaboration breadth (8 classes, all four
relationships interlocked), collection state and medium reading load place it
at `4/5`.

## Assessment Type

Independent Practical (Band 2 for 01–03; Band 4 with a Band 2 UML delivery
contract for 04). Automated Python (`unittest`), single `TestCase` class per
suite, equal weight, one point per passing test. Point banners are a
staging-time decision matching the activity's configured `points_possible`
and do not appear in the canonical `problem.md` files.

### Band 4 clarification for Assessment 04

Assessment 04's intended capability is **Band 4 (implement multiple
interacting objects)**: eight classes interlocked in one `Curator.stage(...)`
workflow, with the student owning every class and their wiring. The UML design
is supplied as a **Band 2-style design-to-code contract**. Supplying that
design does **not** reduce the assessment to Band 2 nor make it Band 6 (the
student does not own the design decisions). The capability-band framework is
unchanged.

## Assessment Variants

| # | Problem | Relationship focus | Band | Status |
|---|---|---|---|---|
| 01 | 01-Museum-Loan-Display | Aggregation `o--`, `0..*` / `0..*` | 2 | Complete draft |
| 02 | 02-Greenhouse-Sensor-Bay | Composition `*--`, `1` / `2..*` | 2 | Complete draft |
| 03 | 03-Field-Trip-Fare-Audit | Dependency `..>`, parameter-supplied per call, no stored association | 2 | Complete draft |
| 04 | 04-Museum-Exhibition-Service | Inheritance + aggregation + composition + dependency | 4 | Complete draft |

## Learning Progression

- Previous: Family 180 — UML-Based Class Implementation (two classes, one
  association, no visibility or multiplicity)
- Current: Family 200 — UML-to-Python Implementation (four relationship
  semantics in a non-isomorphic sequence)
- Next: Band 5 (ABC contracts, Family 080 after migration) and Band 6
  (student-owned design)

## Common Student Mistakes

- Copying or constructing parts where aggregation requires identity sharing.
- Passing parts into a constructor where composition requires whole-created
  parts, or using class-level mutable lists shared across instances.
- Storing a dependency collaborator on `self` instead of using it per call.
- Dropping inheritance or forgetting `super().__init__`.
- Using `__` name mangling instead of the published single `_` prefix.
- Ignoring multiplicity or capacity rules, or printing instead of returning.

## Teaching Notes

- Have students read the Mermaid diagram and the Contract Legend together;
  the legend is self-sufficient when Mermaid is not rendered.
- Compare 01 and 02 side by side: who creates the part, and can it be shared?
- Trace `Curator.stage(...)` in 04 through all four relationships on paper.
- Keep `~T~` generics inside Mermaid fences or backticks when converting to
  K-Upp plain text: in ordinary Markdown prose `~x~` becomes strikethrough.

## Automatic Assessment

- All grading uses Python `unittest`; each test has equal weight.
- Exactly ONE `unittest.TestCase` class per suite (K-Upp runner counting
  rule, SPEC-006 §4).
- Tests assert published structure and observable behavior only; no `inspect`,
  `ast`, `tokenize`, or `getsource`; no `assertRaises(..., msg=...)`.
- `try: from solution import ... except ModuleNotFoundError: pass` guard and
  commented-out main guard for injected-browser grading.
- **Mutation verification (2027-01-02 reconciliation):** **26 mutation
  cases** = 24 named relationship mutations from the blueprint §6.2 matrix
  (01: 5, 02: 5, 03: 5, 04: 9) + 2 additional targeted cases identified in
  independent verification (`break-on-remove`, `stage-skip-policy-call`). All
  26 are caught in isolated scratch copies (0 vacuous). Unfilled-startup
  starter checks (0/8, 0/10, 0/10, 0/14) are tested **separately** and are
  **not** counted as relationship mutations. See `08-CHANGELOG.md` dated
  correction note under Version 0.8.0.
- No imports, file I/O, network, `time.sleep`, or printing in student classes;
  `solution.py` carries an `if __name__ == "__main__":` demo whose stdout
  matches `## Example`'s ```text block exactly.

## Rendering and Runtime Readiness

- **Current state (verified read-only on k-upp `origin/main`, Mermaid PR #1
  merged at `bd00d4c`, main `a9e6167`):** `lib/routes/activity-runner.js` calls
  `renderMarkdown(q.question_text || '', {mermaid: true})` for `code_py`
  instructions; `lib/markdown-render.js` rewrites `language-mermaid` fences
  into `<div class="mermaid">`, and `views/activity_code_py.ejs` includes
  `views/partials/mermaid.ejs`, which loads locally vendored Mermaid 11.17.2
  (no CDN). Offline `renderMarkdown` probes on converted `question_text` for
  all four problems return `hasMermaid: true`, 1 `<div class="mermaid">` each
  and 0 `<del>` in any contract line, and all four corrected `classDiagram`
  fences parse with the current main vendored `mermaid.parse`. No live student
  session was run. The **plain-text Contract Legend remains in all four
  assessments as a self-sufficient fallback** whenever the diagram is
  unavailable.
- Brython 3.12.3 (Python 3.12.0) runtime: no unavailable imports, no disk
  files; f-strings, `super()`, `issubclass`, `assertIs`, and `__dict__`
  identity checks are runtime-safe.

## Provenance (bibliographic references only)

SG 9 (*Inheritance_V2* — Publication → Book/Magazine hierarchy) and SG 15
(*Fundamentals of Software Development Life Cycle (SDLC)* — Annex C
class-diagram task and rubric concepts) informed the pedagogical framing of
this extension. **No institutional study-guide text, diagram, or substantial
passage is reproduced.** All four scenarios, UML diagrams, class and method
names, behavior, tests, and expected values are a **Proposed PyPractical
extension**; SG 15's own diagram-drawing task remains human-reviewed.

## Revision History

| Version | Date | Summary |
|---|---|---|
| 1.0 | 2027-01-01 | Initial draft suite: four non-isomorphic Band 2/4 UML-to-Python assessments (aggregation, composition, dependency, integrative), Mermaid + plain-text Contract Legend, skeleton-free starters, 42 equal-weight tests; `classroom_tested: false` |
| 1.1 | 2027-01-02 | Quality revision: removed submission mechanics from student-facing text; corrected dependency arrows to plain `..>` with behavioral per-call/non-storage rules in Contract Legends; narrowed 04 non-storage test to `curator.__dict__`; strengthened existing 01/04 tests and 02 Class Specification; updated current-state renderer docs to k-upp main (Mermaid PR #1 `bd00d4c`, main `a9e6167` = PR #2 docs); reconciled mutation count to 26 relationship cases plus separately tested unfilled starters; clarified Band 4 capability for 04 |
