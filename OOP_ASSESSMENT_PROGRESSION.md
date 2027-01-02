# OOP Assessment Progression

**Status:** Draft 1.1 — for owner review
**Applies to:** Class-based (OOP) assessments in PyPractical
**Companion to:** SPEC-005 ([`43-oop-class-spec.md`](43-oop-class-spec.md)) and
SPEC-004 ([`42-unittest-spec.md`](42-unittest-spec.md))
**Relationship to existing docs:** extends, does not replace, [`CURRICULUM.md`](CURRICULUM.md),
[`03-DESIGN_PRINCIPLES.md`](03-DESIGN_PRINCIPLES.md),
[`04-CURRICULUM_PHILOSOPHY.md`](04-CURRICULUM_PHILOSOPHY.md), and
[`05-ASSESSMENT_PHILOSOPHY.md`](05-ASSESSMENT_PHILOSOPHY.md). Where this document
and those disagree, those win.

---

## 1. Purpose

This document defines how PyPractical's OOP assessments progress from guided
fill-in work to independent object-oriented design.

The goal is not to expose students to the largest possible number of Python
features. The goal is to make students increasingly independent and capable
object-oriented programmers.

It is written for two audiences: human contributors and AI coding agents. Both
should be able to build a compliant OOP problem from this document alone.

---

## 2. Who this is for

Students have approximately six months of practical Python and OOP experience.
They have already studied:

- Classes and objects
- Constructors and instance attributes
- Methods and object interaction
- Abstract Base Classes (ABCs)
- UML class diagrams
- Dunder methods
- Properties and setters

They have also encountered advanced Python concepts through contextual exposure
and student curiosity.

**Teaching approach — spiral.**

- Advanced concepts may be introduced when they naturally support a lesson.
- Exposure is encouraged; dependence is not.
- Students are free to explore concepts beyond the immediate learning objective.
- Do not artificially restrict the Python features students may encounter.
- Do not require advanced knowledge that has not been established as a
  prerequisite.

Consequence: this progression does not send students back to beginner-level OOP
exercises they have already completed, and it does not ban a student from using
a feature they already know.

---

## 3. Capability bands, not rigid stages

The bands below describe capabilities an assessment can target. They are
ordered by expected student independence, but they are **not** mandatory stages
and **not** hard prerequisites. A class that needs a Band 4 assessment as a
diagnostic may run one. A student may skip ahead. Every band still obeys the
one-primary-learning-objective rule in [`03-DESIGN_PRINCIPLES.md`](03-DESIGN_PRINCIPLES.md).

| Band | Capability | Expected independence |
|------|-----------|------------------------|
| 1 | Complete methods in supplied classes | Skeleton given; student writes bodies |
| 2 | Create concrete classes from UML specifications | Design given; student owns whole classes |
| 3 | Prepare raw data into records; manage and process collections in a class (persistence optional) | Student owns methods, functions and data flow |
| 4 | Implement multiple interacting objects | Student owns both classes and their wiring |
| 5 | Implement ABC contracts and concrete subclasses | Contract given; implementations free |
| 6 | Apply polymorphism and design complete object-oriented systems | Student owns the design decisions |

### Band 1 — Complete methods in supplied classes

- **Learning objective:** constructors, instance state, method behavior inside a
  class that already exists.
- **Prerequisites:** classes, objects, attributes, methods.
- **Assessment type:** Fill-in Practical.
- **Study guide sources:**
  - SG 18 Activity 1, "Creating a Anime JSON File"
    (SG 18, *Introduction to Data Handling (reading and writing data from a text file) Version1*, line 115)
- **Existing analogue:** `Family-030-Classes-and-Objects/01-TV-Recorder/`.

### Band 2 — Create concrete classes from UML specifications

- **Learning objective:** read a class diagram as a contract and implement it —
  class names, attributes and visibility, data types, constructor parameter
  order, method signatures, relationships.
- **Prerequisites:** Band 1 plus prior exposure to UML class diagrams.
- **Assessment type:** Guided Practical, then Independent Practical.
- **Study guide source:** SG 15 Annex C, "Create the class diagram for the
  requirements of the app"
  (SG 15, *Fundamentals of Software Development Life Cycle (SDLC)*, line 401), with the guide's own
  rules at line 403 ("Check relationships between classes. Avoid duplication, if
  two classes have the same attributes, it could be a parent class. Do not
  forget to include the data types of the attributes.") and the rubric row at
  line 456 ("a complete and accurate class diagram showing relationships,
  attributes, and methods … Proper UML conventions are used.").
- **Status: proposed PyPractical extension.** SG 15 asks students to *draw* a
  diagram. PyPractical supplies the diagram as the starter contract and grades
  the implementation.
- **Shipped:** Family 180 — UML-Based Class Implementation, assessment
  `01-Cookie-Order` (owner decision 2026-12-18): two related classes from one
  supplied diagram, one association, and no inheritance, visibility, or
  multiplicity — SG 15 mentions none of those. SG 15 Annex C's own
  diagram-drawing task stays human-reviewed (§8).
- **Shipped (second family):** Family 200 — UML-to-Python Implementation,
  assessments `01-Museum-Loan-Display`, `02-Greenhouse-Sensor-Bay` and
  `03-Field-Trip-Fare-Audit`: relationship semantics (`o--` aggregation,
  `*--` composition, `..>` dependency), visibility (`+`), multiplicities,
  and all classes written from scratch with no supplied skeleton. These
  extend the Band 2 UML-contract capability beyond Family 180's deliberately
  narrow two-class/one-association scope without changing Family 180's claim.
- **Contract format:** the design is published as a Mermaid `classDiagram`, or
  — for a simple class with no relationships, multiplicities, or interacting
  classes to convey — as a precise textual class contract (SPEC-005 §2a). The
  band is about implementing from a published design, not about the diagram
  format; the diagram stays required wherever it carries structural meaning.

### Band 3 — Data preparation and class-based collection processing

- **Learning objective:** two related forms of data work, both in scope because
  downstream collection processing depends on correctly prepared input —
  garbage in, garbage out:
  - **Data preparation** — source-aligned parsing and conversion of raw input
    into structured Python records (typed fields, contents and order
    preserved). This form may be **function-based** when the source activity
    does not teach classes; it belongs here only as a genuine part of the
    source-aligned data workflow, not because an exercise happens to be
    written as a function.
  - **Collection management and processing** — class-based ownership and
    processing of a collection: building records, appending, updating,
    filtering, cleaning, grouping, aggregating.
  Each assessment takes **one** primary objective from that list — never all
  of them at once, and never a preparation step bundled with a processing
  step.
- **Persistence is optional and environment-dependent.** Reading and writing
  data is a *possible* capability of this band, not a required one: include it
  only when the source activity teaches it **and** the runtime and submission
  rules support it (persistence rule below).
- **Prerequisites:** lists of dictionaries and structured records — the
  foundation both forms assume. The class-based form additionally needs
  methods and the Band 1 class-completion capability; the data-preparation
  form needs neither of those, but it is not foundation-free either: it
  needs the Python skills that its published parsing contract already
  requires, since that contract is what publishes the input text, the
  target record structure and the type conversions. `json` only
  where JSON handling is the problem's explicit objective.
- **Assessment type:** Independent Practical.
- **Study guide sources:**
  - SG 18 Activity 1 (line 115) — `Anime` class with `read_json`,
    `add_character`, `save_anime`, `show_characters(powerLevel)`
  - SG 18 Activity 2, "Data Cleaning Transformation Coding" (line 157) —
    extend a given `Students` class to remove duplicates and report removals
  - SG 19 Activity 1, "Data Filtering and Statistical Computation"
    (SG 19, *Basic Data Analysis - Version 2*, line 100; 20 points;
    rubric lines 151–159) — write `filter_by_stock(self, stock)` and
    `compute_summary_stats(self)`
  - SG 19 Activity 2, "Grouping and Aggregating Cafe Sales" (line 202;
    25 points; pair programming) — complete `read_json`, fill
    `compute_summary_stats` blanks, write `aggregate_sales()`
  - SG 20 §3 "Read a CSV file" (line 317) and §4 "Read TXT and JSON files"
    (line 355) — **data must be seeded**: the guide prints every dataset inline
    (lines 51–315), so no download is required
- **Persistence rule (owner decision):** genuine JSON read/write and round-trip
  behavior is preserved **only when** the source activity teaches persistence
  *and* the environment supports it. It uses the LMS virtual filesystem, and
  tests prepare their own fixtures and are isolated. When either condition
  fails, the same learning objective is met with an in-memory module-level
  dataset that each object copies on initialization — the statement must then
  describe it as in-memory data and never as file reading or writing. No
  uploaded files, no network, no unavailable modules.
- **Single-file submission (K-Upp):** the LMS grades one Python file, so an
  assessment may not depend on a data file supplied alongside the solution.
  `json.dumps()` / `json.loads()` on in-memory strings are allowed only when
  JSON handling itself is the explicit learning objective.
- **Runtime note:** `json` and `csv` are available in the LMS runtime; there is
  no readable on-disk or uploaded file.
- **Placement (owner decision, 2026-12-18):** data preparation is a Band 3
  capability — downstream collection processing depends on correctly prepared
  input, garbage in, garbage out — so Band 3 holds **four** families, each with
  its own primary capability. They are related but **not isomorphic** and grade
  different objectives:
  - **Family 140 — Class-Based Collection Filtering** (created for this band,
    2026-12-14): a class that owns a collection of structured records and
    filters it. Scope deliberately narrow — grouping, aggregation, cleaning,
    sorting-as-an-objective and persistence are separate objectives and are
    not covered by that family's claim.
  - **Family 150 — Class-Based Collection Cleaning and duplicate removal**
    (created for this band, 2026-12-17): a class that owns a collection,
    removes records failing a published data-quality rule, reports each
    removal, and preserves survivor order — first assessment
    `01-Student-Data-Cleaner` (SG 18 Activity 2), second assessment
    `02-Student-Duplicate-Remover` (SG 18 Activities 2 and 3, exact-record
    criterion). Its two assessments are related but **not isomorphic**: they
    share the cleaning structure and grade different removal criteria.
  - **Family 160 — Class-Based Collection Grouping and Aggregation** (created
    for this band, 2026-12-17): a class that owns a collection, groups it by a
    published key, computes the published aggregates for each group, and
    returns the grouped result — first assessment `01-Cafe-Sales-By-Category`
    (SG 19 Activity 2, `category` key, three aggregates). It is **data**
    grouping, not the UML relationship aggregation of Family 120, and
    whole-dataset descriptive statistics remain outside its claim.
  - **Family 170 — Structured Text Parsing and data preparation** (created for
    this band, 2026-12-17): parse raw text in a published format into an
    ordered list of records with the required type conversions.
    Function-based because its source activity teaches no classes — the shape
    differs from Families 140/150/160 while the band placement follows the
    capability decision above.

  SG 19 traceability: Activity 1 → Family 140 Problem 02 (filtering), Activity
  2 → Family 160 Problem 01 (grouping and aggregation) — same guide,
  different objectives, not equivalent assessments.
- SG 20 traceability: §3 "Read a CSV file" (line 317) → **Family 170 Problem
  01, `01-Canteen-Sales-CSV-Parser`** (owner decision 2026-12-17), and §4
  "Read TXT and JSON files" (line 355) → possible future Family 170 problems,
  subject to separate authorization. The family grades **parsing only**:
  summation and averaging are the guide's separate module objective 3 and are
  deferred; XML (§5, line 401) is deferred because the vendored runtime has
  no `xml` module.

### Band 4 — Implement multiple interacting objects

- **Learning objective:** objects calling objects; a collection holding objects;
  collaboration between classes.
- **Prerequisites:** Bands 1–3.
- **Assessment type:** Independent Practical, then Project.
- **Study guide source:** none. SG 23 Activity 1 (line 90) was cited here
  until 2026-12-18, but it is explicitly **non-graded**, its printed example
  omits the `Book` class its main program uses, and it never asks students to
  implement it. It is a human-reviewed documentation exercise (§8) and is not
  assigned to this band.
- **Existing analogue:** `Family-090-Relationships-Association/`,
  `Family-100-Relationships-Composition/`.
- **Shipped UML-contract analogue:**
  `Family-200-UML-to-Python-Implementation/04-Museum-Exhibition-Service` —
  eight classes interlocking inheritance, aggregation, composition and
  dependency in one `Curator.stage(...)` workflow; design given as a published
  UML contract (Band 2-style design-to-code delivery), student owns every
  class and their wiring (Band 4 capability). Supplying the design does
  **not** reduce the assessment to Band 2 nor make it Band 6: the intended
  capability is Band 4 (implement multiple interacting objects).

### Band 5 — Implement ABC contracts and concrete subclasses

- **Learning objective:** declare an interface with `ABC` and `@abstractmethod`;
  implement concrete children; understand that the abstract parent cannot be
  instantiated.
- **Prerequisites:** inheritance, method overriding, prior UML exposure.
- **Assessment type:** Independent Practical.
- **Study guide sources:**
  - The ABC guide itself is SG 12
    (SG 12, *Abstraction*,
    lines 66, 124, 167, 240) — `from abc import ABC, abstractmethod`,
    "strictly prohibits Instantiation", and a "Spot the Error" TypeError
    activity.
  - Within SG 13–SG 23: SG 15 line 403 ("it could be a parent class") and
    SG 17 line 144 ("Using the Library's 'Interface' (Abstraction)") and
    line 162 ("design custom frameworks and object-oriented abstractions").
- **Status: proposed PyPractical extension.** Applying ABC to the SG 18/19/20
  data classes is new content; those guides do not ask for it.
- **Two permitted shapes:**
  1. **Supplied scaffold** — the starter declares `class X(ABC)` with
     `@abstractmethod` stubs; students write the concrete subclasses.
  2. **Student-declared** — students write the ABC themselves; this is the only
     shape in which abstract-instantiation tests belong in the student score.
- **Known gap:** `Family-080-Abstraction` currently teaches abstraction with
  `raise NotImplementedError`
  (`Family-080-Abstraction/01-Shapes/starter.py`, line 25) even though SG 12
  teaches the `abc` module. A migration plan is prepared separately for owner
  review; it is not part of this document's changes.

### Band 6 — Apply polymorphism and design complete object-oriented systems

- **Learning objective:** one interface with varying behavior across a
  collection; integrating design, persistence, and relationships.
- **Prerequisites:** object composition and polymorphism. The earlier bands
  contribute experience, not gates.
- **Assessment type:** Independent Practical, then Project.
- **Study guide sources:**
  - SG 19 line 92 — Example 2 extends the `Anime` class with
    `filter_by_series()` and `compute_summary_stats()`
  - SG 16 Annex B, line 158: a proposal must "Clearly described the
    elements(classes), their attributes and methods and they will interact with
    each other"
    (SG 16, *Project Management _ Project Proposal - Final Copy*)
- **Status:** the design-to-code step is a proposed PyPractical extension.

---

## 4. Multidimensional assessment difficulty

Difficulty in this progression is not one number. Six dimensions move
independently, and a problem can be hard on one while easy on another. Use the
dimensions to *design* the problem; record the single value the metadata
requires.

| Dimension | Easy end | Hard end |
|---|---|---|
| **Design ownership** | Whole class skeleton supplied | Student designs the classes from a UML contract |
| **Scaffolding** | Every method body has a TODO | Only signatures and docstrings are supplied |
| **State and data complexity** | Scalar attributes | Collections plus, where the environment allows it, a JSON read/write round-trip |
| **Collaboration breadth** | One class, one instance | Several objects calling each other, collections of objects |
| **Abstraction depth** | Concrete classes only | ABC contract plus polymorphic dispatch |
| **Specification reading load** | Short prose statement | Prose statement plus a UML contract that must agree with it |

### Mapping bands to difficulty

| Band | Design ownership | Scaffolding | State/data | Collaboration | Abstraction | Reading load | Typical `difficulty` |
|---|---|---|---|---|---|---|---|
| 1 | given | high | scalars | none | concrete | low | 2/5 – 3/5 |
| 2 | given (UML) | medium | scalars | low | concrete | medium | 3/5 |
| 3 | given | medium | raw input → records; collections (persistence optional) | low | concrete | medium | 3/5 – 4/5 |
| 4 | given | medium | collections | high | concrete | medium | 3/5 – 4/5 |
| 5 | given (ABC) | medium | collections | medium | ABC | medium-high | 4/5 |
| 6 | student | low | collections + persistence | high | polymorphic | high | 4/5 – 5/5 |

Rules:

- `metadata.yml` keeps `difficulty: N/5` exactly as SPEC-003 requires. The
  table above is how that number is chosen — no metadata format change.
- Family 200 01–03 record `3/5` from Band 2's own row (design given as UML,
  skeleton-free starter, 2–4 concrete classes); 04 records `4/5`, the upper
  end of Band 4's `3/5 – 4/5` row, for eight interlocked classes, collection
  state and high collaboration breadth.
- Never raise `N/5` by lengthening instructions. Reading load is a dimension,
  not a difficulty lever ([`04-CURRICULUM_PHILOSOPHY.md`](04-CURRICULUM_PHILOSOPHY.md),
  "Authentic Challenge": difficulty should come from programming, not reading).
- One primary learning objective per problem still applies. A problem that is
  high on four dimensions at once is usually two problems.

---

## 5. OOP design conventions

These conventions bind problem statements, UML, starter code, teacher
solutions, and unit tests. All five must agree.

### 5.1 Abstract Base Classes

ABCs are the preferred teaching scaffold when a problem naturally benefits from
a shared interface. They should:

- define the required interface,
- identify abstract methods,
- guide students toward proper class implementation,
- support inheritance and polymorphism.

Do not force ABCs into problems where they add artificial complexity. A single
concrete class with no siblings does not need an ABC, and no procedural
assessment is required to become an ABC assessment.

Starter shape (supplied scaffold):

```python
from abc import ABC, abstractmethod

class ReportAnalyzer(ABC):
    """Common interface for every report analyzer."""

    @abstractmethod
    def analyze(self, records):
        """Return a summary dictionary for the given records."""
        pass
```

Runtime facts (verified against the LMS's vendored Brython, not assumed):

- `abc` imports and **enforcement works**: instantiating an abstract class, or
  a subclass that never implemented the abstract method, raises `TypeError`.
- The bundled message reads
  "Can't instantiate abstract class interface with abstract method …" — the
  class name is **not** included. Do not publish expected error wording that
  names the class.
- Never write `self.assertRaises(TypeError, Cls, msg=...)`. In the call form,
  `msg` is forwarded to the callable, so `Cls(msg=...)` raises `TypeError` for
  any class that takes no arguments and the assertion passes against wrong
  solutions. Use `self.assertRaises(TypeError, Cls)` or the context-manager
  form `with self.assertRaises(TypeError):`.

### 5.2 Attribute visibility

Follow Python conventions:

- **Public** attributes when unrestricted access is appropriate.
- **Single-underscore `_attribute`** by default when subclasses need access to
  inherited state.
- **Double-underscore name-mangled `__attribute`** only when there is a
  specific reason.

Tests may assert public attributes directly. Asserting a protected attribute is
acceptable only when the problem statement documents it (existing practice:
`Family-055-Encapsulation-Inheritance/01-Library-Book/tests.py`, line 85 — the
assertion inside `test_value_stored_in_protected_attribute`, defined at line 83,
for the `_number_of_pages` attribute that `problem.md` line 34 documents).

### 5.3 Properties

Use `@property` and `@<name>.setter` purposefully:

- validation,
- computed attributes,
- read-only attributes,
- maintaining object invariants.

Do not mechanically turn every attribute into a property. When a property is
part of the published spec, the constructor must assign through the setter so
validation lives in one place, and the problem statement must state the
validation rule.

### 5.4 UML as the design contract

Where a problem specifies design, the UML class diagram is the contract. It
states, where applicable:

- class names
- attributes and visibility
- data types
- constructors and parameter order
- method names and signatures
- return types
- abstract methods
- inheritance
- associations and multiplicities
- property behavior where relevant

**The UML, problem statement, starter code, teacher solution, and unit tests
must agree.** If any of the five disagrees, the problem is not publishable.

Canonical representation: a Mermaid `classDiagram` fence inside `problem.md`.
Do **not** duplicate the full diagram in `starter.py`; a one-line pointer comment
is the most a starter may carry.

```mermaid
classDiagram
    class Library {
        +String name
        -list~Book~ books
        +add_book(Book) void
        +find_book(String) Book
    }
    class Book {
        +String title
        +Boolean available
        +borrow() void
        +return_book() void
    }
    Library "1" o-- "*" Book : books
```

> **Support status — current state, verified read-only against k-upp
> `origin/main` (Mermaid PR #1 merged at `bd00d4c`; main `a9e6167`):** Mermaid
> **renders in `code_py` instructions** on main:
> `lib/routes/activity-runner.js:110-112`, `125-131`, `146-149` and `178-181`
> call `renderMarkdown(text, { mermaid: true })`; `lib/markdown-render.js:30-63`
> rewrites `<pre><code class="language-mermaid">` into `<div class="mermaid">`
> and sets `hasMermaid`; `views/activity_code_py.ejs:64` includes
> `views/partials/mermaid.ejs`, which loads locally vendored Mermaid 11.17.2
> (no CDN, CSP `'self'`). Offline `renderMarkdown` probes on converted
> `question_text` for all four Family 200 assessments return
> `hasMermaid: true` with one `<div class="mermaid">classDiagram …</div>` each
> and 0 `<del>` in any contract line; all four corrected `classDiagram`
> fences parse with the current main vendored `mermaid.parse`. No live student
> session was claimed.
>
> **Fallback when the diagram is unavailable:** every diagram-led problem
> (all four Family 200 assessments) publishes a **self-sufficient plain-text
> Contract Legend** beside the Mermaid fence in `problem.md`: a student seeing
> only the legend has every class name, visibility, type, constructor order,
> method signature, return rule, multiplicity and relationship semantic
> needed to pass all tests. Generics `~T~` must stay inside Mermaid fences or
> backtick code spans — `~x~` in ordinary Markdown prose becomes
> strikethrough (`<del>`). No PNG/SVG companion or separate
> `material_markdown` activity is required.

### 5.5 Object relationships and multiplicities

When a problem involves more than one class, the UML and the statement must
name the relationship and its multiplicity (one-to-one, one-to-many,
many-to-many) and whether it is association, aggregation, or composition.
Multiplicities are published behavior: tests may assert them only after the
statement publishes them.

---

## 6. Automatic assessment expectations

Every OOP practical keeps the equal-weight rule from
[`66-assessment-scoring-std.md`](66-assessment-scoring-std.md): each test is one
observable behavior, and the score is the percentage of passing tests.

Tests evaluate documented public behavior, never implementation details. They
must not require a specific algorithm, variable name, or internal structure
that the problem statement does not publish.

`unittest` verifies progressively. Not every band needs every row — add rows as
the band needs them:

| Verification | Bands | Example assertion |
|---|---|---|
| Construction | 1+ | `recorder = Recorder()`; `recorder.available_at == 0` |
| Attributes | 1+ | `program.start == 1` |
| Inheritance | 4–6 | `issubclass(Book, Publication)`, `isinstance(b, Publication)` |
| Abstract class behavior | 5 | student-declared ABC only: `self.assertIn("area", Shape.__abstractmethods__)` and `self.assertRaises(TypeError, Shape)` — scoping rules below |
| Method behavior | 1+ | return values, filtered lists, computed dictionaries |
| Property validation, when specified | 3+ | assignment rejected/normalized per the published rule |
| State changes | 2+ | `recorder.record(p)` then `recorder.available_at == 8` |
| Object relationships | 4+ | `len(library.books) == 2`, identity of stored objects |
| Object collaboration | 4+ | one object's method call produces the other's observable effect |
| Integration | 3+ | a provided helper function returns the correct result using the student's classes |

Scoping rules:

- **Supplied ABC scaffold:** abstract-instantiation behavior is verified during
  assessment validation (the supplied scaffold is tested before publication).
  It is not scored against students, because students did not write the ABC.
- **Student-declared ABC:** abstract-instantiation tests belong in student
  scoring, because implementing the contract is the student's responsibility.
- **Print vs return:** follow the published behavioral specification. Use
  stdout capture with `contextlib.redirect_stdout` and `io.StringIO` when
  printing is explicitly required. Prefer return values for new methods when
  printing is not part of the learning objective.

Rules carried forward from SPEC-004:

- one primary test class; `test_` naming; one behavior per test
- tests independent of each other; each builds its own objects
- no randomness; every expected value independently verified
- hidden tests evaluate only published behavior
- the `try: from solution import ... except ModuleNotFoundError:` guard
- the commented-out main guard

Persistence-specific rule: a test that reads or writes data prepares its own
fixture (its own file name or its own in-memory seed) and leaves no state for
any other test to depend on.

### Runtime constraints (verified, not assumed)

| Available | Not available |
|---|---|
| `unittest`, `abc`, `json`, `csv`, `statistics`, `math`, `timeit`, `dataclasses`, `contextlib`, `io`, stdout capture | `matplotlib`, `pandas`, `numpy`, `pip`, any `xml*` module, outbound network access to arbitrary hosts, readable uploaded files, data files supplied beside the submission |

The browser virtual filesystem is the only filesystem. Data is seeded in-session
or embedded as a constant.

---

## 7. Recommended assessment order

Ordered by increasing student independence. This is a recommended sequence, not
a required curriculum path.

| # | Assessment | Band | Source | Why here |
|---|---|---|---|---|
| 1 | Anime JSON class (fill-in bodies) | 1 | SG 18 Activity 1 (line 115) | Skeleton given; method bodies only |
| 2 | Student data cleaning (extend a given class) | 3 | SG 18 Activity 2 (line 157) | Student chooses the algorithm inside a fixed class |
| 3 | Product filtering and statistics | 3 | SG 19 Activity 1 (line 100) | Two methods to a written spec |
| 4 | Cafe grouping and aggregation | 3 | SG 19 Activity 2 (line 202) | Algorithm given; composition and output are the student's |
| 5 | CSV/TXT/JSON handling (seeded data) | 3 | SG 20 §3–§4 (lines 317, 355) | Student owns the whole script |
| 6 | Cookie Order — UML → implement the classes (Family 180 Problem 01) | 2 | SG 15 Annex C (lines 401, 403, 456) | Design ownership begins; the diagram is supplied and the code is graded |
| 7 | Museum Loan Display — UML aggregation (Family 200 Problem 01) | 2 | Proposed PyPractical extension (SG 9 / SG 15 pedagogical reference only) | `o--`, `0..*` at both ends; shared identity and independently usable parts |
| 8 | Greenhouse Sensor Bay — UML composition (Family 200 Problem 02) | 2 | Proposed PyPractical extension | `*--`, `1` to `2..*`; whole-created stateful parts, no cross-whole leakage |
| 9 | Field Trip Fare Audit — UML dependency (Family 200 Problem 03) | 2 | Proposed PyPractical extension | `..>` (no multiplicity on dependency arrows); policy supplied as parameter, exact collaborator method called during invocation, no permanent association stored |
| 10 | Museum Exhibition Service — UML integrative capstone (Family 200 Problem 04) | 4 | Proposed PyPractical extension | Inheritance + aggregation + composition + dependency in one workflow |
| 11 | ABC contract → concrete subclasses, then students find the parent | 5 | SG 12 (lines 66, 167) + SG 15 line 403 | Interface ownership |
| 12 | Polymorphic data-analysis extension / design-to-code project | 6 | SG 19 line 92 + SG 16 line 158 | Highest independence |

Note on SG 18 Activity 1: it contributes two assessments — row 1 (Band 1, the
supplied-class fill-in in Family 030) and a Band 3 adaptation in which students
write the class from a textual contract (Family 140,
`01-Anime-Character-Report`). Both use the same output contract so they can
form a remediation ladder.

Notes on the order:

- Bands 1–2 remain available earlier as diagnostics; the sequence is a default,
  not a gate.
- The ordering respects the guides' own sequence (SG 18 → SG 19 → SG 20 →
  SG 23) and places design (SG 15) after students have built classes worth
  designing.
- SG 17 Activity 1 (Typing Face-off,
  SG 17, *Frameworks and Libraries Integration*, line 75)
  is usable as a non-OOP warm-up; SG 17 Activity 2 (line 80) is possible but its
  timing numbers will not match in-browser Brython.

### Family placement audit (Family 010 – Family 200)

All 14 families that existed when the audit was written were read before
deciding where new activities land; Family 140, Family 150, Family 160,
Family 170 and Family 180 appear in the table because this audit and its
follow-up produced them. A family
groups isomorphic problems that share **one primary learning objective**
([`20-FAMILY_TEMPLATE.md`](20-FAMILY_TEMPLATE.md)), so placement follows the
objective, not the story. Family 150 is the exception that proves the rule:
its assessments share the cleaning *structure* but not one objective, so its
README explicitly does not call them isomorphic.

| Family | Source | Problems | Primary objective | Bands it can host |
|---|---|---|---|---|
| Family 010 Minimum-Cost | Stage 1 | 2 | cheaper-of-two decisions | — (procedural) |
| Family 020 Intro-OOP | SG 3 | 4 | define a class | 1 |
| Family 030 Classes-and-Objects | SG 4-5 | 5 | design classes that collaborate | 1 |
| Family 040 Encapsulation | SG 8 | 4 | private attribute + validating setter | — (property mechanics; hosts no band) |
| Family 050 Inheritance | SG 9 | 5 | subclass inherits via `super().__init__` | 5 (input) |
| Family 055 Encapsulation-Inheritance | SG 8 + SG 9 | 5 | both in one class (exam) | 5 (input) |
| Family 060 Method-Overriding | SG 10 | 4 | override a parent method | 5, 6 |
| Family 070 Polymorphism | SG 11 | 4 | same call, different results | 6 |
| Family 080 Abstraction | SG 12 | 4 | base-class interface, subclasses implement | 5 (after the ABC migration) |
| Family 090 Association | SG 6 | 9 | one object holds another | 4 |
| Family 100 Composition | SG 7 | 5 | whole owns its parts | 4 |
| Family 110 Dependency | SG 7 | 1 | one class uses another as a parameter | 4 |
| Family 120 Aggregation | SG 7 | 1 | whole holds externally created parts | 4 |
| Family 130 SOLID-SR | SG 27 | 3 | one class, one responsibility | 6 |
| Family 140 Class-Based-Collection-Filtering | SG 18 Activity 1 + SG 19 Activity 1 (adapted) | 2 | own a collection of structured records and filter it | 3 |
| Family 150 Class-Based-Collection-Cleaning | SG 18 Activity 2 + Activity 3 (adapted) | 2 | remove records failing a published data-quality criterion, report each removal, keep survivor order | 3 |
| Family 160 Class-Based-Collection-Grouping | SG 19 Activity 2 (adapted) | 1 | group records by a specified key and compute specified aggregates for each group | 3 |
| Family 170 Structured-Text-Parsing | SG 20 §3 (adapted) | 1 | parse raw text in a published format into an ordered collection of typed records, preserving contents and order | 3 |
| Family 180 UML-Based-Class-Implementation | SG 15 Annex C (adapted) | 1 | read a published UML class diagram as the implementation contract and implement the classes it specifies | 2 |
| Family 190 OOP-From-Scratch-Bridge | — (behavior-led practice) | 4 | author class(es) from scratch against a behavior-only statement | — (formative practice) |
| Family 200 UML-to-Python-Implementation | Proposed PyPractical extension (SG 9 / SG 15 pedagogical reference only) | 4 | read a published UML class diagram with visibility, multiplicities and relationship semantics as the implementation contract and write every class from scratch | 2, 4 |

Conclusions:

- **No new family number was assumed during the audit.** Family 140 was created
  afterwards by owner decision (2026-12-14) — see the Band 3 bullet below.
- Band 1 work (SG 18 Activity 1) fits **Family 030**, whose objective is
  designing classes with attributes and methods. Band 2 (SG 15 UML → code)
  does **not**: Family 030 hands students both class skeletons with every
  signature already written and grades behavior through a provided helper, so
  it cannot grade structure the student has to derive from a diagram. Owner
  decision (2026-12-18): **Family 180 — UML-Based Class Implementation** was
  created for Band 2 (next bullet); Family 030 keeps Band 1 and its existing
  primary objective.
- Owner decision (2026-12-18): **Family 180 — UML-Based Class
  Implementation** was created for Band 2 with the objective *read a published
  UML class diagram as the implementation contract and implement the classes
  it specifies*; first assessment `01-Cookie-Order` — two related classes, one
  association, and no inheritance, visibility, or multiplicity, because SG 15
  mentions none of them. Structure comes only from the diagram, behavior only
  from the statement, and the starter carries no skeleton. SG 15 Annex C's
  own diagram-drawing task remains a human-reviewed design activity (§8);
  Family 180 grades the implementation of a diagram PyPractical supplies.
- **Family 200 — UML-to-Python Implementation** was created for the Q4
  UML-contract suite (01–03 in Band 2, 04 in Band 4) as a **non-isomorphic
  progression** within one capability: reading a published UML contract and
  writing every class from scratch. It was **not** added to Family 180 because
  Family 180's README explicitly limits that family to two classes, one plain
  association, and no visibility, multiplicity, or inheritance — adding Q4
  content would break its contract and retroactively invalidate
  `01-Cookie-Order`'s teacher notes and difficulty justification. It was not
  added to Family 190 because that family is behavior-led with no UML or
  published structure, nor to Families 090–120 because those are fill-in
  families with supplied collaborator classes.
- Band 5 fits **Family 080** once the `abc` migration lands (plan:
  [`plans/family-080-abc-migration-plan.md`](plans/family-080-abc-migration-plan.md)).
- Band 4 fits **Family 090 / Family 100**, which already hold multi-object
  designs (`01-Library`, `09-Book-Borrowing`).
- Band 3 (data preparation and class-based collection processing — SG 18
  Activity 2, SG 19 Activity 1 and 2, SG 20 §3) had **no** pre-existing
  family whose primary objective matches: every data-handling candidate above
  is about classes or relationships, not collection state or format parsing.
  Owner decision (2026-12-14): **Family
  140 — Class-Based Collection Filtering** was created for this band with a
  deliberately narrow objective (own a collection of structured records and
  filter it). Grouping, aggregation, and persistence remain outside that
  family's claim: grouping and aggregation now have their own placements
  (Family 160, below) and persistence is still undecided (open question 3).
  Owner decision (2026-12-17): **Family 150 — Class-Based Collection
  Cleaning** was
  created for the cleaning criterion (remove records that fail a published
  data-quality rule, report each removal, preserve survivor order), also
  deliberately narrow; first assessment `01-Student-Data-Cleaner` (SG 18
  Activity 2, missing-grade criterion), second assessment
  `02-Student-Duplicate-Remover` (SG 18 Activities 2 and 3, exact-record
  criterion, delivered 2026-12-17) — related but not isomorphic, because
  they grade different removal criteria. Owner decision (2026-12-17):
  **Family 160 — Class-Based Collection Grouping** was created for the
  grouping criterion (group a class-owned collection by a published key,
  compute the published aggregates per group, return the result), also
  deliberately narrow; first assessment `01-Cafe-Sales-By-Category` (SG 19
  Activity 2). Its scope names whole-dataset statistics, filtering, cleaning
  and persistence as exclusions, and the family README distinguishes data
  grouping from Family 120's UML relationship aggregation. SG 19's two
  activities are now both placed — Activity 1 filtering (Family 140 Problem
  02) and Activity 2 grouping/aggregation (Family 160 Problem 01) — as
  different objectives, not equivalent assessments.
- Owner decision (2026-12-17): **Family 170 — Structured Text Parsing** was
  created for format handling (parse raw text in a published data format into
  an ordered collection of typed records, preserving contents and order and
  applying the required type conversions); first assessment
  `01-Canteen-Sales-CSV-Parser` (SG 20 §3, CSV). It is deliberately
  **function-based** — SG 20 contains no classes and the objective is a
  transformation rather than class state — so it differs in shape from
  Families 140/150/160 while sharing their band: owner decision (2026-12-18)
  confirmed data preparation as a Band 3 capability, on the ground that
  downstream collection processing depends on correctly prepared input.
  CSV was
  chosen as the first format **despite the syllabus recommending JSON**
  (`topics.md:29`), a deliberate sequencing decision rather than a source
  fact. Summation and averaging (SG 20 module objective 3) are deferred to a
  separate future objective; JSON and TXT are possible future Family 170
  problems; XML is deferred because the vendored Brython runtime has no `xml`
  module.

---

## 8. Delivery-mode classification (study-guide activities)

No study guide is classified as out of scope. Individual activities are
classified by how they can be delivered, so a guide can contribute on more than
one front.

| Delivery mode | Meaning | Examples from the guides |
|---|---|---|
| **Automated Python** | Runs in the LMS, graded by `unittest` | SG 18 Activity 1 and Activity 2; SG 19 Activity 1 and Activity 2; SG 20 §3–§4 (seeded); SG 17 Activity 1; SG 27 Activity 2-A (line 116) |
| **Human-reviewed design** | Artifact judged against a rubric | SG 15 Annex C class diagram (line 401); SG 16 project proposal (line 80); SG 23 Activity 2 (line 95) |
| **Human-reviewed documentation** | Comments, docstrings and README prose judged by a person, never by `unittest` | SG 23 Activity 1 (line 90) — explicitly non-graded in the guide; its printed example omits the `Book` class the main program uses, and the instructions ask only for inline comments, class/attribute docstrings and a 3–5 sentence README |
| **Discussion / reflection** | Written or spoken response, no code scored | SG 22 Non-Graded Activity 22-1 (line 67); SG 14 reflection (line 90); SG 13 reflection questions (line 223) |
| **Tool-based practical** | Needs real tools the runtime does not have | SG 13 git workflow (line 106); SG 14 Collaborative GitHub Workflow (line 88); SG 17 Activity 3 (line 144, pip/matplotlib); SG 21 ILA (line 182, matplotlib + PNG) |

An activity's delivery mode can change with adaptation: SG 20 §3–§4 become
Automated Python once its datasets (printed inline at lines 51–315) are seeded
in-session. Adaptations are recorded in the provenance table below.

SG 15 Annex C's class-diagram task does **not** change mode: it stays
Human-reviewed design. The automated assessment built from it (Family 180)
grades the *implementation of a supplied diagram* — a different artifact from
the diagram the guide asks students to produce — and is recorded as an
extension in the provenance table below. Family 200 is likewise **Automated
Python** (`unittest`), extending that design-to-code delivery to visibility,
multiplicities, and all four UML relationships; SG 9 (*Inheritance_V2*) and
SG 15 are used as **bibliographic/pedagogical references only**, with no
substantial study-guide material copied.

### SG24–SG28 portfolio dispositions (owner decision 2026-12-22)

The owner approved the following portfolio for guides SG 24–SG 28. These are
retention and delivery decisions only: no family, band definition, rubric, or
`CURRICULUM.md` change accompanies them.

| Source activity | Disposition | Delivery |
|---|---|---|
| SG 24 ILA 1 — Enhancing and Refactoring Code (line 178) | **Retained — human-reviewed**; source rubric 10 pts unchanged | Each student submits individually: their own `before.py`, refactored `after.py`, test records, explanation, and their own four required feedback elements (one strength, one room for improvement, one suggested action, one expected result). The pair submits one shared peer-review report of at most half a page; the teacher normally grades from that report and inspects individual comments only when a discrepancy arises. |
| SG 27 Activity 2-A — The "Broken" Science Lab, automated component (line 116) | **Retained — automated, 8 points**, mapped only to rubric criterion 1 (Code Functionality / Correctness) | Individual `code_py` activity: single-file submission, eight equal-weight tests run in-browser, score pre-filled from test results. Entry point `run_system(sensor_reader, file_manager, notifier)`; published classes `SensorReader`, `FileManager`, `Notifier` with published constructors, methods, return values, and accessors; `FileManager` keeps a simulated in-memory log behind the published accessor (no persistent file storage). The source starter is adapted for the K-Upp runtime (no `time.sleep()`, no append-mode file writes) and the adaptation is disclosed to students. Standalone: no family is created and Family 130 is unchanged. No band is recorded — catalogue conventions attach bands to families and assessments, and §3 Band 4 explicitly declines to band a standalone human-reviewed activity (SG 23 Activity 1 precedent), so the owner's condition for recording Band 4 is not met. Runtime constraints: [`45-kupp-code-activity-spec.md`](45-kupp-code-activity-spec.md). |
| SG 26 Code Together, Build Together (line 85) | **Evidence only — no separate grading cycle** | Contribution evidence (pull-request history, change logs, meeting documentation, reflection) is incorporated into the SG 28 Final review. It supplements project review and generates no duplicate grade; individual contribution visibility is preserved. |
| SG 28 Final Project (line 209; Annexes A–D, lines 253–367) | **Retained — human-reviewed culminating project** | Approved review process: ① smoke test (application runs, principal behavior works), ② contribution check using read-only GitHub CLI queries, ③ cursory code review, ④ one teacher-authored review of at most half a page per group. The teacher retains all evaluative judgments and grades. The source rubric and annexes are preserved unchanged; the informational criteria-to-workflow mapping stays pending the owner's rubric consultation. |
| SG 25 Team Up; SG 27 Activity 1; SG 27 Activity 2-H; SG 28 Activities 1–4 | **Not retained as separate graded assessments** | They remain instructional preparation, formative practice, or supporting project work; no assessment obligation is created for them. |

Explicit exclusions recorded with this decision: no Family 190-05; Family 130
and every family objective and band definition unchanged; `CURRICULUM.md`
unchanged (the syllabus-scope decision remains open); SG 27 Activity 2-H is
not implemented as a separate assessment; no separate graded activities for
SG 25, SG 27 Activity 1, or SG 28 Activities 1–4.

---

## 9. Provenance: study-guide source vs proposed extension

| Content | Source | Status |
|---|---|---|
| Anime class with JSON round-trip | SG 18 Activity 1, line 115 | Study-guide content |
| Student data cleaning class | SG 18 Activity 2, line 157 | Study-guide content |
| Product filter + summary statistics | SG 19 Activity 1, line 100 | Study-guide content |
| Cafe grouping/aggregation | SG 19 Activity 2, line 202 | Study-guide content |
| CSV/TXT/JSON reading | SG 20 §3–§4, lines 317, 355 | Study-guide content (data seeded in-session) |
| Library + Book interaction | SG 23 Activity 1, line 90 | Study-guide content — the printed example uses `Book(...)` while the guide never defines `Book`; neither supplying `Book` nor implementing it is an instruction in the original documentation exercise, whose instructions ask only for inline comments, class/attribute docstrings and a 3–5 sentence README |
| Class-diagram rules and rubric | SG 15 lines 403, 456 | Study-guide content |
| `abc` module, `@abstractmethod`, TypeError | SG 12 lines 66, 124, 167, 240 | Study-guide content |
| Grading a diagram as implemented code | SG 15 Annex C | **Proposed PyPractical extension** |
| Two-class design (class names, typed attributes, constructor and method signatures, `Order` → `Cookie` association) and all method behavior | — | **Proposed PyPractical extension** — SG 15 names no class, attribute, method, or relationship; line 401 has students create the diagram |
| Four Family 200 scenarios, UML diagrams, class/method names, visibility/multiplicity contracts, behavior and tests | — | **Proposed PyPractical extension** — SG 9 / SG 15 are bibliographic/pedagogical references only; SG 15 Annex C's diagram-drawing task remains human-reviewed |
| One association in the diagram | SG 15 line 403 ("Check relationships between classes") | Study-guide content |
| ABC applied to SG 18/19/20 data classes | — | **Proposed PyPractical extension** |
| Design-to-code from a proposal | SG 16 line 158 | **Proposed PyPractical extension** |
| Seeded in-session datasets instead of downloads | SG 20 lines 49, 51–315 | **Proposed PyPractical adaptation** |
| Function-based parser as the first Family 170 problem (SG 20 contains no classes) | SG 20 §3, lines 317–353 | Study-guide content |
| CSV chosen as the first format although the syllabus recommends JSON | `topics.md:29` | **Owner decision 2026-12-17 — deliberate sequencing choice, not a source fact** |
| Data preparation counted as a Band 3 capability (function-based where the source teaches no classes) | — | **Owner decision 2026-12-18 — band-scope decision, not a source fact** |
| Multidimensional difficulty model | — | **Proposed PyPractical extension** |

Source inconsistencies are reported, never silently corrected. Known examples:
SG 18 names Activity 1 three different ways (lines 21, 52, 115); SG 19 Activity
1 task 4 says `compute__summary_statistics` while its stub is
`compute_summary_stats` (lines 124, 126); SG 20's XML sample uses
`<canteen_item>` while `read_xml.py` calls `root.findall("product")`
(lines 214, 413); and all four of SG 20's sample outputs (lines 345–353,
374–379, 394–399, 423–431) describe the **first three records only** —
12 items and 225.00 — while the datasets printed beside them hold 20 records
(104 items, 2,195.00), so no number from those outputs has entered any
assessment.

---

## 10. Quality checklist (extends [`06-WORKFLOW.md`](06-WORKFLOW.md))

Before publishing an OOP problem, confirm:

* □ One primary learning objective
* □ UML, problem statement, starter, solution, and tests agree
* □ Where a Mermaid `classDiagram` is used, its plain-text Contract Legend
  agrees with the diagram and is self-sufficient without rendered Mermaid
* □ Every public/protected/private attribute decision is published
* □ Properties appear only where the spec states a rule
* □ ABC used only where the problem naturally has a shared interface
* □ Abstract-instantiation tests are scored only when students write the ABC
* □ Structure tests only assert published structure
* □ `assertRaises` call form without `msg=`
* □ Every expected value verified independently
* □ Persistence tests prepare their own fixtures and are isolated
* □ Suite runs in the browser runtime (no unavailable imports, no disk files)
* □ Equal weight per test preserved

---

## 11. Open questions

1. Migration of `Family-080-Abstraction` from `NotImplementedError` to the
   `abc` module — plan prepared separately for owner review; not started.
2. Mermaid in `code_py` instructions — **resolved and merged on k-upp
   `origin/main` (Mermaid PR #1 merged at `bd00d4c`, main `a9e6167`; verified by
   read-only source inspection and offline `renderMarkdown` + vendored
   Mermaid 11.17.2 `parse` probes)** (§5.4): main renders `classDiagram`
   fences in `code_py` instructions (`hasMermaid: true`, no CDN). Decision
   for diagram-led Family 200 stands: ship a Mermaid fence **plus** a
   self-sufficient plain-text Contract Legend in every `problem.md` as a
   fallback whenever the diagram is unavailable; keep `~T~` generics inside
   fences or backticks to avoid `<del>` strikethrough. No companion
   `material_markdown` activity or image export is required. No live student
   session claimed.
3. For Band 3, does any pilot actually need *genuine* file persistence? The
   rule now allows either form (virtual-filesystem round-trip or in-memory seed)
   chosen by environment support, and single-file submission makes the file form
   the harder one to justify — no pilot has exercised it yet.
4. Family placement — audited in §7 (Family placement audit). Band 1 →
   Family 030, Band 2 → **Family 180** (owner decision 2026-12-18) and
   **Family 200 assessments 01–03**, Band 3 →
   **Families 140, 150, 160 and 170** (owner decisions
   2026-12-14 and 2026-12-17; Band 3 scope decision 2026-12-18), Band 4 →
   Family 090 / Family 100 and **Family 200 assessment 04**, Band 5 → Family 080
   after the ABC migration.
   Band 3 initially had no matching family; the owner chose a new
   narrow family over widening an existing family's objective. Grouping,
   aggregation and cleaning now have assigned families — Family 160 (grouping
   and aggregation) and Family 150 (cleaning), both owner decisions of
   2026-12-17. Persistence-based activities remain undecided (see open question
   3 above).
5. Whether `CURRICULUM.md` should also name ABC/UML in later stages beyond the
   two bullets now added.

---

## 12. Revision History

| Version | Date | Summary |
|---|---|---|
| 0.1 | (draft) | Initial proposal for owner review: six capability bands, multidimensional difficulty, conventions, delivery-mode classification, provenance table |
| 0.2 | 2026-12-14 | Family 140 placement for Band 3 (audit row, conclusions, open question 4), textual class contract noted for Bands 2–3, audit corrections: 14 families not 13, Family 030 now 5 problems |
| 0.3 | 2026-12-17 | Family 150 — Class-Based Collection Cleaning created (audit row, Band 3 placement bullet, conclusions); first assessment `01-Student-Data-Cleaner` adapted from SG 18 Activity 2 with the missing-grade criterion; deduplication from the same activity deferred to a separate future assessment |
| 0.4 | 2026-12-17 | Second Family 150 assessment `02-Student-Duplicate-Remover` added from SG 18 Activities 2 and 3 (exact four-field equality, first occurrence kept); audit row now 2 problems / SG 18 Activity 2 + Activity 3; placement bullet and conclusions updated — deduplication delivered, both assessments related but not isomorphic |
| 0.5 | 2026-12-17 | Family 160 — Class-Based Collection Grouping created (audit row, Band 3 placement bullet, conclusions) for SG 19 Activity 2; first assessment `01-Cafe-Sales-By-Category` (category key, three aggregates); SG 19 Activity 1 → Family 140 Problem 02, Activity 2 → Family 160 Problem 01, recorded as different objectives; whole-dataset statistics excluded |
| 0.6 | 2026-12-17 | Family 170 — Structured Text Parsing created (audit row, Band 3 placement bullet, conclusions, provenance rows) for SG 20 §3; first assessment `01-Canteen-Sales-CSV-Parser` — function-based, CSV first despite the syllabus recommending JSON; summation/averaging deferred to a separate objective, JSON/TXT left as future candidates, XML deferred for lack of runtime support; SG 20's three-record sample outputs recorded as a source defect |
| 0.7 | 2026-12-18 | Band 3 scope clarified by owner decision: **data preparation** (source-aligned parsing and conversion of raw input into structured records, function-based where the source teaches no classes) added alongside class-based collection management and processing, on the ground that downstream collection processing depends on correctly prepared input; Band 3 heading, capability-table row, prerequisites, difficulty row, placement bullet (four families, each with its own capability, not isomorphic), conclusions, provenance row and open question 4 updated; Family 170 stays in Band 3; one-primary-objective rule, capability-bands-not-stages, and Families 140–170 learning objectives unchanged |
| 0.8 | 2026-12-18 | SG 23 Activity 1 reclassified (owner decision): removed from the recommended assessment order (former rows 2 and 7, rows renumbered 1–8), removed from Band 1's study-guide sources, and its Band 4 citation replaced with an explicit "not assigned to this band" note; §8 moves it out of **Automated Python** into a new **Human-reviewed documentation** row. Its objective is comments, class/attribute docstrings and README prose, the guide marks it non-graded, and the printed example omits the `Book` class its main program uses — no programming objective or `Book` behavior was invented to justify grading. SG 23 traceability retained in §8 and §9; no family, assessment or band assignment created |
| 0.9 | 2026-12-18 | Family 180 — UML-Based Class Implementation created for Band 2 (owner decision): audit heading/intro and new audit row, Band 2 "Shipped" bullet, recommended-order row 6, audit conclusions (Band 2 split from Family 030; Family 030 keeps Band 1 and its objective), Family 030 band column `1, 2` → `1`, §8 note that SG 15 Annex C stays human-reviewed, two provenance rows, open question 4, and this history. First assessment `01-Cookie-Order` — two related classes from one supplied Mermaid diagram, one association, no inheritance/visibility/multiplicity, structure only in the diagram, behavior only in the statement, skeleton-free starter |
| 1.0 | 2027-01-01 | Family 200 — UML-to-Python Implementation added as a non-isomorphic Band 2/4 suite: §3 Band 2 second shipped family and Band 4 UML-contract analogue, §4 difficulty note (`3/5`, `3/5`, `3/5`, `4/5`), §5.4 Mermaid support status updated to PR #2 HEAD with self-sufficient plain-text Contract Legend fallback, §7 recommended order rows 7–10 (previous rows 7–8 → 11–12), Family 190 audit row and Family 200 audit row plus conclusions, §8 delivery-mode note, §9 provenance row, §10 checklist line, §11 open question 2 resolved and open question 4 updated, and this history. Four draft assessments (42 tests / 42 points), `classroom_tested: false` |
| 1.1 | 2027-01-02 | Current-state correction (no framework or band reclassification): §3 Band 4 analogue clarified (Band 4 capability with Band 2-style supplied design, neither demoted to Band 2 nor raised to Band 6), §5.4 and §11 updated to k-upp `origin/main` where Mermaid PR #1 (`bd00d4c`) is merged and PR #2 (`a9e6167`) adds Brython runtime-limitations docs (offline renderer + vendored Mermaid 11.17.2 parse probes; plain-text Contract Legend retained as fallback; no live student session), §7 row 9 dependency notation corrected to plain `..>` with behavioral per-call/non-storage wording; 1.0 history row left intact as historical |
