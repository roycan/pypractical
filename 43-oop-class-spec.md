# SPEC-005 — Class-Based (OOP) Problem Specification

> Addendum to SPEC-001 ([`40-problem-markdown-spec.md`](40-problem-markdown-spec.md))
> and SPEC-002 ([`41-python-template-spec.md`](41-python-template-spec.md)).
> Applies when the assessment's unit of work is a **class** (or a small set of
> related classes) instead of a single function.
>
> Companion document: [`OOP_ASSESSMENT_PROGRESSION.md`](OOP_ASSESSMENT_PROGRESSION.md)
> (capability bands, difficulty model, assessment order).

## When this spec applies

Use SPEC-005 for any OOP assessment: classes, attributes, methods, encapsulation,
inheritance, polymorphism, abstraction, and object relationships. For
single-function assessments, use SPEC-001 / SPEC-002 unchanged.

## 1. Problem markdown — class-based section order

```text
# Title
## Story
## Task
## Class Specification
### ClassName            (one ### per class: purpose + attributes)
## Required Methods
### ClassName.method(...)  (signature, parameters, return, behavior)
## UML Class Diagram       (only when the assessment specifies design;
                           may be replaced by a textual class contract — §2a)
## Constraints
## Example
## Explanation
## Hint
```

Differences from SPEC-001:

- `## Function Specification` becomes `## Class Specification`, with one `###`
  subsection per class stating its purpose and the instance variables it stores.
- A new `## Required Methods` section lists every method the student must write.
  Each method is a `###` heading showing its signature, then its parameters,
  return value, and required behavior.
- `## UML Class Diagram` appears **only** when the assessment publishes a
  design contract as a diagram. It is omitted for fill-in problems whose
  classes are fully supplied, and it may be replaced by a textual class
  contract (§2a) when a diagram would add no structural information.

Everything else (Story, Task, Constraints **before** Example, Example,
Explanation, Hint) follows SPEC-001 exactly.

## 2. UML as the design contract

When `## UML Class Diagram` is present, the diagram is the contract for the
problem. It must state, where applicable:

- class names
- attributes and visibility (public, `_protected`, `__private`)
- data types
- constructors and parameter order
- method names and signatures
- return types
- abstract methods
- inheritance
- associations and multiplicities
- property behavior where relevant

Rules:

- **Canonical form** is a Mermaid `classDiagram` fence inside `problem.md`:

  ```mermaid
  classDiagram
      class Library {
          +String name
          -list~Book~ books
          +add_book(Book) void
      }
      class Book {
          +String title
          +Boolean available
          +borrow() void
      }
      Library "1" o-- "*" Book : books
  ```

- The **full diagram is not duplicated in `starter.py`**. A starter may carry at
  most a one-line pointer comment (for example `# Class design: see the UML
  diagram in problem.md.`).
- **Agreement is mandatory:** UML, problem statement, starter code, teacher
  solution, and unit tests must describe the same design. If any of the five
  disagrees, the problem is not publishable.
- **Multiplicities and relationships are published behavior.** Tests may assert
  them only after the statement and the UML publish them.
- Mermaid renders in `material_markdown` activities today but **not** in the
  `code_py` instructions interface; see
  [`OOP_ASSESSMENT_PROGRESSION.md`](OOP_ASSESSMENT_PROGRESSION.md) §5.4 for the
  verified status, the fallbacks, and the live check that is still required.

## 2a. Textual class contract (alternative to UML)

A problem may publish its design as prose instead of a diagram when **all
three** conditions hold:

- the class structure is simple — one class, or a few unrelated classes, with
  no inheritance, association, composition, aggregation, or multiplicity to
  convey;
- a diagram would add no meaningful relationship or structural information;
- the textual specification fully defines the required interface and behavior.

The textual contract lives in `## Class Specification` and `## Required
Methods`, and must state unambiguously:

- the class name;
- every attribute with its name, visibility (public, `_protected`,
  `__private`), and data type;
- the constructor signature exactly as the student must write it — parameter
  names, their order, and default values where the design has them (for
  example `def __init__(self, name, age=18):`) — or, when it takes none, an
  explicit statement that it takes no parameters besides `self`;
- every method signature the student must write, with parameter names and
  return behavior;
- the required observable behavior, including the exact printed output when
  the program prints.

Rules, identical to §2's:

- **Agreement is mandatory:** the textual contract, the problem statement, the
  starter code, the teacher solution, and the unit tests must describe the
  same design. If any of the five disagrees, the problem is not publishable.
- The contract is **not duplicated in `starter.py`**; a starter carries at most
  a one-line pointer comment.
- Structure the statement publishes is fair game for tests (§4).

UML remains the right choice — and stays required — when inheritance,
associations, multiplicities, composition, or multiple interacting classes
carry information that prose would bury. The textual contract is an
alternative for simple structures, never a blanket replacement for the
diagram.

## 2b. Practice problems — behavior-led, structure-derived

Applies only to problems designated as OOP From-Scratch Bridge Practices:
short, low-stakes formative activities. They are not band assessments, and
this section changes no band definition.

Difficulty: these problems still carry `difficulty: N/5` in `metadata.yml` as
SPEC-003 requires. The value is chosen with the multidimensional difficulty
model in [`OOP_ASSESSMENT_PROGRESSION.md`](OOP_ASSESSMENT_PROGRESSION.md) §4 —
design ownership, scaffolding, state and data complexity, collaboration
breadth, abstraction depth, specification reading load — and no capability band
is assigned, so the band-to-difficulty table does not apply. The four existing
Family-190 practices remain at a provisional `3/5` pending classroom evidence.

### Starter code

- starter.py contains no class skeleton and no method signatures: no `class`
  statement, no `def`, no TODO bodies. At most a module docstring, supplied
  data constants, and a one-line pointer comment.
- The practice starter never declares the target classes in any form.

### What the statement must publish

- Every class name the tests import or instantiate.
- Construction calls, shown in the Example section exactly as tests make them.
- Every required method or function name — including a required demonstration
  function such as `main()` — and its call form (including property reads
  such as `thermostat.temperature`), with observable behavior: exact printed
  text where the program prints, exact return values otherwise.
- Values the required demonstration must use (driver names, thresholds) are
  published in the Example section.
- Every structural requirement essential to the target concept, named
  explicitly — an inheritance relationship ("Teacher is a Person"), an
  abstract method ("send() is declared with @abstractmethod"), a read-only
  property ("assigning to thermostat.temperature raises AttributeError"),
  independence of classes ("the three classes share no parent"). Only such
  published structural requirements may be asserted structurally.
- Input assumptions and constraints (for example, "temperatures are whole
  numbers").

### What stays with the student

- Whether and how the object stores anything beyond what behavior forces;
  attribute names and visibility; constructor bodies beyond the published
  call; method bodies; and every internal detail the statement does not name.
- The Class Specification section states each class's purpose and does not
  list instance variables. This is the single deliberate deviation from §1
  and applies only to §2b problems.

### Test rules (additions to §4; SPEC-004 otherwise unchanged)

- Tests may not assert, require, or enumerate attribute names, visibility
  markers, or any other structure the statement does not publish — including
  asserting the absence of such structure.
- Structural tests (issubclass, `__abstractmethods__`, method identity such
  as `Teacher.introduce is Person.introduce`, `__bases__`) are permitted only
  for requirements published above and only where the assertion carries the
  target concept.
- A required demonstration function is part of the published interface: tests
  may call it and assert its published output.
- Tests must not read submitted source files as text or inspect or parse them
  using mechanisms such as `inspect`, `ast`, `tokenize`, or `getsource` to
  enforce implementation choices. Tests may import and execute student code
  normally. Grading is limited to published behavior and explicitly published
  structural requirements.
- Agreement is mandatory across statement, starter, solution and tests, as
  in §2 and §2a. Everything else follows SPEC-001/003/004 unchanged.

## 3. Starter code — class-based rules

All SPEC-002 rules apply unless overridden here:

- The **unit of work** is the class (or related classes) defined in the problem,
  not "exactly one public function."
- A **module docstring** identifies the Family and Assessment.
- A **class docstring** gives a one-line purpose for each class.
- A **method docstring** gives purpose, parameters, and return for each method.
- **No type hints.**
- **No `pass`.** Use the placeholder table below.
- A **provided helper function** (when used) is included verbatim with a
  `DO NOT MODIFY` docstring; students never change it.
- **Attribute visibility** follows
  [`60-python-style-std.md`](60-python-style-std.md): public by default,
  `_protected` when subclasses need inherited state, `__private` only for a
  stated reason. The starter shows the visibility the problem statement
  documents; it never hides an attribute that the tests read.
- **`@property` / `@<name>.setter`** are used when the published behavior needs
  validation, a computed attribute, a read-only attribute, or an object
  invariant — not mechanically on every attribute. The getter and any setter
  each carry a docstring like any other method. When a property setter is the
  published validation mechanism, the constructor assigns through that setter
  so validation lives in one place (the Family-055 pattern). When the statement
  instead publishes an explicit mutator as the validation mechanism — for
  example Thermostat's `set_temperature` — the constructor initializes through
  that mutator, setting any published default first, and no property setter is
  required. The statement must name which mechanism the design uses. (The
  Family-055 exam variants use properties to expose a protected attribute
  through a validating setter.)

- **§2b overrides this section for the empty practice starter only.** For a
  problem under §2b, the class-skeleton requirements (including the class and
  method docstrings that presuppose a supplied class), method-signature, TODO,
  and placeholder requirements above do not apply to the starter — the §2b
  starter rules govern it. General applicable Python style requirements
  remain, including the module docstring, no type hints, no unnecessary
  `pass`, and the applicable visibility and property rules. The
  provided-helper `DO NOT MODIFY` rule applies only when a helper is supplied
  through a mechanism explicitly permitted by the applicable specification. It
  does not authorize adding helper-function definitions to a §2b starter,
  which must contain no `def`. The empty-starter exception stays separate from
  the documentation requirements for completed submissions: classes and
  methods written by the student remain subject to the applicable class and
  method docstring standards (§3's class- and method-docstring requirements
  above).

### Abstract Base Class scaffolds

An ABC is permitted only when the problem naturally has a shared interface
([`OOP_ASSESSMENT_PROGRESSION.md`](OOP_ASSESSMENT_PROGRESSION.md) §5.1). Never
add an ABC to a problem that does not need one, and never require a procedural
assessment to become an ABC assessment.

Two shapes:

1. **Supplied scaffold** — the starter declares the ABC; students write the
   concrete subclasses.

   ```python
   from abc import ABC, abstractmethod

   class ReportAnalyzer(ABC):
       """Common interface for every report analyzer."""

       @abstractmethod
       def analyze(self, records):
           """Return a summary dictionary for the given records."""
           pass
   ```

   `pass` inside a *provided abstract method* is the single exception to
   SPEC-002's "no `pass`" rule: that method is never called. A concrete method
   the student writes must still use the placeholder table below.
2. **Student-declared** — the problem statement requires the student to write
   the ABC; when a UML diagram is supplied, it must agree with the statement.
   Only this shape puts abstract-instantiation tests in the student score
   (SPEC-004).

An ABC scaffold is a **supplied** artifact: it is validated during assessment
review — it imports, it refuses instantiation, and the tests pass against it —
independently of student scoring.

### Placeholder table (replaces SPEC-002's single return rule)

| Method kind | Placeholder |
|---|---|
| `__init__` | bare `return` |
| returns `bool` | `return False` |
| returns `int` | `return 0` |
| returns `list` | `return []` |
| returns `str` | `return ""` |
| returns an object / `None` | `return None` |
| void / mutator (no return value) | bare `return` |
| provided abstract method (ABC scaffold) | `pass` |

Rationale: a bare `return` is a valid body that lets the object or method be
constructed without leaking the required logic, so tests fail cleanly until the
student solves it instead of raising a `SyntaxError`.

## 4. Unit tests — class-based rules

SPEC-004 ([`42-unittest-spec.md`](42-unittest-spec.md)) applies fully, including
its OOP test categories. Add only:

- Build objects (`recorder = Recorder()`), call methods, and assert **observable
  behavior**: attribute values, return values, and list contents.
- **Structure tests are allowed only for published structure.** `issubclass`,
  `isinstance`, `hasattr(obj, "_attr")`, and `__abstractmethods__` checks are
  fair only when the statement, the UML, or the starter publishes that
  structure.
- **Abstract-instantiation tests** (`self.assertRaises(TypeError, Cls)`) are
  scored only when students are responsible for implementing the ABC. For a
  supplied ABC scaffold they belong to assessment validation, not to student
  scoring. Never write `msg=` in the call form — see SPEC-004.
- **Printed behavior** is asserted with `contextlib.redirect_stdout` and
  `io.StringIO` only when the published spec says the program prints. Prefer
  returned values when printing is not part of the learning objective.
- **Persistence:** a test that reads or writes data prepares its own fixture
  (its own file name or its own in-memory seed) and is isolated from every
  other test. No test may depend on a file created by another test or by a
  manual run.
- A provided helper function enables integration-level tests (for example, a
  scheduler returning the correct count). These still test documented behavior
  only and introduce no new requirements.

## 5. Reference example

The upgraded TV Recorder problem (`Family-030-Classes-and-Objects/01-TV-Recorder/`) is the
canonical class-based reference built to this spec. The property-and-stdout test
style is `Family-055-Encapsulation-Inheritance/01-Library-Book/`. The
textual-class-contract reference (§2a) is
`Family-140-Class-Based-Collection-Filtering/01-Anime-Character-Report/`.

## Revision history

| Version | Summary |
|---|---|
| 1.0 | Initial class-based addendum (Round 1 foundation). |
| 1.1 | Added UML-as-contract (§2), ABC scaffold rules, attribute visibility, purposeful property usage, relationship/multiplicity rules, and OOP test expectations (structure, abstract behavior, stdout capture, persistence isolation). |
| 1.2 | Added the textual class contract (§2a): a prose design contract permitted for simple structures where a diagram adds no information. UML is retained wherever relationships, multiplicities, or multiple interacting classes carry meaning. |
| 1.3 | Added §2b practice-problem shape (behavior-led, structure-derived) for the OOP From-Scratch Bridge Practices; §1, §2, §2a, §3, §4 unchanged. |
| 1.4 | Corrective pass: §2a constructor signatures may carry parameters and defaults; §3 states the §2b starter override; student-declared ABC requires the statement (UML agrees if supplied); property initialization follows the published mechanism; §2b gains an explicit source-inspection ban, a difficulty rule for unbanded practice, and proper subsection headings. |
