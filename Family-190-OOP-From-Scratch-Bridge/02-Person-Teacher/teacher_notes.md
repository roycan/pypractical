# Teacher Notes — Person and Teacher

> Family 190 · OOP From-Scratch Bridge Practices · Assessment 02 · Difficulty 3/5 · ~20 minutes

## Learning Objective

Students write **both classes from scratch**: the parent and the child. The
single primary objective is **inheritance** — a subclass reuses its parent's
constructor through `super().__init__(name, age)` and adds its own behavior,
with `introduce()` inherited rather than rewritten. Formative bridge practice,
not a band assessment.

## What Is Supplied vs What the Student Writes

| Supplied in `starter.py` | Written by the student |
|---|---|
| Nothing but a module docstring and a pointer comment | `class Person:` with `__init__` and `introduce` |
| The contract and example in `problem.md` | `class Teacher(Person):` — the inheritance declaration |
| The published names, call form, and exact strings | `Teacher.__init__` including `super().__init__(name, age)` |
| | `Teacher.teach()` |

Contrast with Family 050, where the parent class is provided complete and the
child skeleton carries the signatures: here nothing is provided.

## Expected Behavior

- `Person("Rizal", 24).introduce()` → `Hi, I'm Rizal, age 24.`
- `Teacher` is a `Person` (`issubclass`).
- `Teacher.introduce is Person.introduce` — the child inherits the method.
- A teacher's `introduce()` reports the constructed name and age (the
  inherited method reading parent state).
- `teach()` → `<name> teaches <subject>.` combining inherited and own state.

The seven equal-weight tests cover: the parent alone, the is-a relationship,
method identity (no redefinition), the inherited introduction on a child, the
child's own method, a hidden second teacher (anti-hardcode), and a hidden
second person.

## Grading Limitation (accepted, published requirement)

Behavior-only tests **cannot prove** that `Teacher.__init__` called
`super().__init__(name, age)` rather than assigning `self.name` and
`self.age` itself: both produce identical observable behavior, and no test in
this bank parses source. The call requirement is published in the statement
and graded through its consequences (the inherited method works on child
instances); the identity test catches redefinition, which is the failure mode
students actually hit. Documented here per the approved plan.

## Provenance (SG 9)

Source: `references/SG 9 Inheritance_V2 (Final).md` — module objective line
43 ("Demonstrate inheritance through the creation of parent and child
classes"), Example 2 Person→Employee→Manager with `super().__init__` and the
"prevents code duplication" explanation (lines 115–146), and FA1 (line 208,
40 minutes, graded) as the guide's own from-scratch inheritance task.

**PyPractical extensions:** the Person→Teacher pair (the guide's Employee and
Manager stories are taken by Family 050; `Person` also appears in Family
090/06 with a different shape, consistent with the bank's reuse precedent —
`Book` in three families, `Vehicle` in three), the exact published strings,
and the 10–20 minute compression of FA1's 40-minute Library task.

## Common Student Mistakes

- Not inheriting (`class Teacher:`) — the is-a test fails.
- Redefining `introduce` in the child — the identity test fails.
- Forgetting `super().__init__(name, age)` so `introduce` on a teacher
  breaks or reports nothing — the inherited-state tests fail.
- Swapping the super arguments — the introduction reports the wrong values.
- `teach()` using only the subject, or hardcoding a name — the hidden
  teacher test fails.

## Status

`classroom_tested: false` — no logged-in LMS or classroom use yet.
