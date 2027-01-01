# PyPractical

**Open, classroom-tested Python programming assessments for teachers.**

PyPractical is an open educational resource that provides authentic programming practicals for introductory Python and Object-Oriented Programming courses.

Every assessment is designed to be:

* 📖 Easy for teachers to adopt
* 💻 Authentic and engaging for students
* ✅ Automatically graded using Python `unittest`
* 🏫 Suitable for real classrooms
* 🌱 Open for continuous improvement by the teaching community

Our goal is simple:

> **Help teachers spend less time grading and more time teaching.**
> **Help students spend less time memorizing and more time creating.**

---

# Why PyPractical?

Programming is learned by writing programs—not by memorizing syntax.

Unfortunately, creating high-quality practical assessments requires significant time and effort. Teachers often need to:

* write authentic programming problems
* prepare starter code
* create reliable unit tests
* manually verify expected outputs
* grade hundreds of student submissions
* create equivalent assessments for multiple class sections

PyPractical exists to reduce that workload while improving the learning experience for students.

Every practical is designed as a complete assessment package rather than a single programming question.

---

# What Every Problem Includes

Each assessment contains:

* 📄 Markdown problem statement
* 🐍 Python starter template
* ✅ Python `unittest` suite
* 👨‍🏫 Teacher reference solution
* 📝 Teacher notes
* 📋 Metadata describing learning objectives and difficulty

This allows teachers to adopt an assessment with minimal preparation.

---

# Design Philosophy

PyPractical is guided by a few simple principles.

* One primary learning objective per assessment
* Authentic programming stories
* Clear instructions
* Progressive difficulty
* Automatic, objective grading
* Classroom-tested improvements
* Respect for both student and teacher time

Assessment should measure understanding—not memorization.

Programming should feel purposeful, approachable, and enjoyable.

---

# Repository Structure

```text
PyPractical/
├── README.md
├── inceptions/context.md          # the project "second brain"
├── plans/                         # round plans + outcomes
├── 00-PROJECT_VISION.md ...       # philosophy, specs, and standards
├── examples/                      # legacy pre-spec snippets
│
├── Family-010-Minimum-Cost/              (functions reference)
├── Family-020-Intro-OOP/                 (SG 3 — Introduction to OOP)
├── Family-030-Classes-and-Objects/       (SG 4-5)
├── Family-040-Encapsulation/             (SG 8)
├── Family-050-Inheritance/               (SG 9)
├── Family-055-Encapsulation-Inheritance/ (SG 8+9 — integration exam)
├── Family-060-Method-Overriding/         (SG 10)
├── Family-070-Polymorphism/              (SG 11)
├── Family-080-Abstraction/               (SG 12)
├── Family-090-Relationships-Association/ (SG 6)
├── Family-100-Relationships-Composition/ (SG 7)
├── Family-110-Relationships-Dependency/  (SG 7)
├── Family-120-Relationships-Aggregation/ (SG 7)
├── Family-130-SOLID-Single-Responsibility/ (SG 27)
├── Family-140-Class-Based-Collection-Filtering/ (SG 18 + SG 19 — Band 3)
├── Family-150-Class-Based-Collection-Cleaning/ (SG 18 — Band 3)
├── Family-160-Class-Based-Collection-Grouping/ (SG 19 — Band 3)
├── Family-170-Structured-Text-Parsing/ (SG 20 — Band 3)
├── Family-180-UML-Based-Class-Implementation/ (SG 15 — Band 2)
├── Family-190-OOP-From-Scratch-Bridge/ (from-scratch formative practice)
└── Family-200-UML-to-Python-Implementation/ (Q4 — Bands 2 and 4; non-isomorphic)
```

Each family groups equivalent practical assessments (same concept and
difficulty, different stories) for fairness across class sections. Every problem
ships six files: `problem.md`, `starter.py`, `solution.py`, `tests.py`,
`teacher_notes.md`, and `metadata.yml`.

---

# Current Roadmap

## Round 1 — Foundation (complete)

Two canonical, spec-compliant reference problems plus the class-based spec
(SPEC-005):

* **Family-010-Minimum-Cost/01-Parking-Garage** — the function-based reference
* **Family-030-Classes-and-Objects/01-TV-Recorder** — the class-based (OOP) reference

## Round 2 — OOP Families (complete)

A full, auto-gradable Object-Oriented Programming curriculum built in dependency
order (SG 3 -> 4-5 -> 8 -> 9 -> 10 -> 11 -> 12 -> 6 -> 7 -> 27).
**11 families, 40 problems, 473 tests — all passing.**

| Family | Topic |
|---|---|
| Family-020-Intro-OOP | Introduction to OOP |
| Family-030-Classes-and-Objects | Classes and Objects |
| Family-040-Encapsulation | Encapsulation |
| Family-050-Inheritance | Inheritance |
| Family-055-Encapsulation-Inheritance | Encapsulation and Inheritance (Integration) |
| Family-060-Method-Overriding | Method Overriding |
| Family-070-Polymorphism | Polymorphism |
| Family-080-Abstraction | Abstraction |
| Family-090-Relationships-Association | Relationships I |
| Family-100-Relationships-Composition | Relationships II |
| Family-130-SOLID-Single-Responsibility | SOLID: Single Responsibility |

Run any suite with `python3 -m unittest tests` from inside the problem folder.

## Round 3 — Data Handling (planned)

Reading and writing data (SG 18 text files -> 19 analysis -> 20 JSON).

**Started 2026-12-14:** `Family-140-Class-Based-Collection-Filtering` — Band 3,
class-based collection filtering; assessments `01-Anime-Character-Report`
(SG 18 Activity 1) and `02-Product-Stock-Filter` (SG 19 Activity 1). Data is
in-memory (single-file submission), so file/JSON persistence and the remaining
SG 18–20 activities are still planned.

**Started 2026-12-17:** `Family-150-Class-Based-Collection-Cleaning` — Band 3,
class-based collection cleaning; assessments `01-Student-Data-Cleaner`
(SG 18 Activity 2, missing-grade criterion) and `02-Student-Duplicate-Remover`
(SG 18 Activities 2 and 3, exact-record criterion). Related but not isomorphic:
same cleaning structure, different removal criteria.

**Started 2026-12-17:** `Family-160-Class-Based-Collection-Grouping` — Band 3,
class-based collection grouping; assessment `01-Cafe-Sales-By-Category`
(SG 19 Activity 2, `category` key, three aggregates). SG 19 Activity 1 maps to
Family 140 Problem 02 (filtering) and Activity 2 to this family — same guide,
different objectives, not equivalent assessments. Whole-dataset descriptive
statistics remain excluded.

**Started 2026-12-17:** `Family-170-Structured-Text-Parsing` — Band 3,
**function-based** structured-text parsing; assessment
`01-Canteen-Sales-CSV-Parser` (SG 20 §3, CSV). CSV is the first format even
though the syllabus recommends JSON — a deliberate sequencing decision, not a
source fact. Summation and averaging are deferred to a separate objective, JSON
and TXT are possible future Family 170 problems, and XML is deferred because
the vendored Brython runtime has no `xml` module.

## Round 4 — Band 2: Design to Code (started)

**Started 2026-12-18:** `Family-180-UML-Based-Class-Implementation` — Band 2,
implementing classes from a **published UML class diagram**; assessment
`01-Cookie-Order` (SG 15 Annex C adapted): two related classes, one
association, structure stated only in the diagram, behavior only in the
statement, and no class skeleton in the starter. SG 15 Annex C's own
diagram-drawing task stays a human-reviewed design activity — this family
grades the code instead. No inheritance, visibility, or multiplicity: the
guide mentions none of them.

## Round 5 — OOP From-Scratch Bridge Practices (started)

**Started 2026-12-19:** `Family-190-OOP-From-Scratch-Bridge` — four
non-isomorphic **formative practice** problems that bridge scaffolded
fill-in exercises and independent OOP implementation: `01-Thermostat`
(encapsulation), `02-Person-Teacher` (inheritance), `03-City-Commute`
(duck-typing polymorphism) and `04-Notifications` (abstraction). Each
publishes class names, construction calls and observable behavior only —
the starter carries no class and no signatures — under the new SPEC-005 §2b
practice-problem shape. These are practice activities, not band
assessments: no capability band is assigned, no band definition changes,
and no existing family changes. 30 tests total (8 / 7 / 8 / 7).

## Round 6 — Q4 UML-to-Python Implementation (started)

**Started 2027-01-01:** `Family-200-UML-to-Python-Implementation` — four
**non-isomorphic** assessments in a single UML-contract capability (the
Family 150 / Family 190 explicit exception to the equivalent-assessments
convention): `01-Museum-Loan-Display` (Band 2, aggregation, 8 tests),
`02-Greenhouse-Sensor-Bay` (Band 2, composition, 10 tests),
`03-Field-Trip-Fare-Audit` (Band 2, dependency, 10 tests) and
`04-Museum-Exhibition-Service` (Band 4, inheritance + aggregation +
composition + dependency, 14 tests) — 42 tests / 42 points total. Each
`problem.md` publishes a Mermaid `classDiagram` plus a self-sufficient
plain-text Contract Legend; starters carry no class or function stub.
Drafts for teacher review (`classroom_tested: false`); SG 9 and SG 15 are
bibliographic/pedagogical references only.

---

# Who Is This For?

PyPractical is designed for:

* High school Computer Science teachers
* Introductory Python instructors
* Beginning Object-Oriented Programming courses
* Teachers who want automatic grading
* Schools teaching multiple class sections

---

# Contributing

PyPractical is an open educational project.

Teachers are encouraged to:

* improve existing assessments
* contribute new assessment families
* report issues
* suggest classroom improvements
* share teaching experiences

Real classroom feedback is one of the most valuable contributions to the project.

---

# Quality Standards

Every assessment published in PyPractical should:

* have a clearly defined learning objective
* include complete teacher resources
* contain verified expected outputs
* pass all published unit tests
* follow the project's design principles
* be suitable for immediate classroom use

We believe educational resources deserve the same care and quality as well-engineered software.

---

# Our Promise

> Every assessment in PyPractical should be good enough that its authors would be happy to use it in their own classroom tomorrow.

That promise guides every contribution to this project.

If an assessment is not ready for our own students, it is not yet ready for yours.

---

# License

PyPractical is intended to be an open educational resource that grows through collaboration among teachers.

We hope it becomes a community of educators who believe that authentic programming experiences can inspire the next generation of software creators.
