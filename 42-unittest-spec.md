# Unit Test Specification

**Document ID:** SPEC-004

**Status:** Draft

**Applies To:** All Python `unittest` files in PyPractical

---

# Purpose

This specification defines the required structure for all automated unit tests used by PyPractical assessments.

Unit tests exist to verify student solutions fairly, consistently, and automatically.

Every assessment published in PyPractical must include a unit test suite that complies with this specification.

---

# Guiding Principles

Every unit test should be:

* fair
* deterministic
* readable
* maintainable
* independent
* beginner-friendly

The goal is to evaluate **observable behavior**, not implementation details.

Students should be free to write different correct solutions.

---

# Testing Philosophy

PyPractical evaluates **what the student's program does**, not **how it is written**.

Correct solutions should pass regardless of whether they use:

* loops
* helper functions
* different variable names
* different control structures

Unless a lesson explicitly requires a specific programming construct, implementation choices should not affect grading.

---

# File Structure

Every unit test file should follow this structure.

```text
Imports

Student Solution Import

Test Class

Individual Test Methods

Main Guard
```

The order should remain consistent across every assessment.

---

# Required Imports

Every unit test should import:

```python
import unittest
```

and the student's solution.

Example

```python
try:
    from solution import calculate_daily_revenue
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass
```

The `try/except` guard lets the same suite run in two places: a serverless
runner injects the student's code into the test module's namespace (the names
are already defined and `solution.py` is absent), while local `unittest`
imports `solution.py` directly.

Avoid unnecessary imports.

---

# Test Class

Every assessment contains one primary test class.

Example

```python
class TestParkingGarage(unittest.TestCase):
```

The class name should clearly identify the assessment.

---

# Test Method Naming

Every test method begins with

```text
test_
```

Examples

```python
test_single_customer()

test_empty_list()

test_large_values()

test_mixed_case()
```

Method names should describe the behavior being verified.

---

# One Behavior Per Test

Each test should verify one observable behavior.

Good

```python
test_single_customer()
```

Poor

```python
test_everything()
```

Small tests are easier to understand and debug.

---

# Assertion Style

Preferred

```python
self.assertEqual(actual, expected)
```

Use the simplest appropriate assertion.

Examples

```python
self.assertTrue(...)

self.assertFalse(...)

self.assertIsNone(...)
```

Avoid unnecessarily complex assertions.

---

# Test Categories

Every assessment should include a balanced collection of tests.

---

## Basic Tests

Simple examples.

Purpose

Verify that students understand the core requirement.

---

## Boundary Tests

Minimum and maximum valid inputs.

Examples

* smallest list
* largest values
* one element
* many elements

---

## Typical Tests

Representative classroom scenarios.

These should resemble the examples students are likely to solve manually.

---

## Mixed Tests

Combine multiple situations in one input.

Mixed tests frequently reveal logical mistakes.

---

## Hidden Tests

Hidden tests verify that students solved the published problem rather than memorized sample inputs.

Hidden tests must never introduce new requirements.

If a hidden test depends on undocumented behavior, the assessment should be corrected.

---

# OOP Test Categories

Class-based assessments (SPEC-005) add categories on top of the basic,
boundary, typical, mixed, and hidden tests above. Include only the categories
the assessment's learning objective actually needs — a fill-in class problem
does not need every row.

## Construction

```python
recorder = Recorder()
self.assertEqual(recorder.available_at, 0)
```

Verifies that objects can be created and that the constructor establishes the
published initial state.

## Attributes

```python
program = Program(1, 4, 2)
self.assertEqual(program.channel, 2)
```

Assert public attributes directly. Assert a protected attribute only when the
statement documents it.

## Inheritance

```python
self.assertTrue(issubclass(Book, Publication))
self.assertIsInstance(book, Publication)
```

Fair only when inheritance is published in the statement, the UML, or the
starter.

## Abstract class behavior

Scoring rule: an abstract-instantiation test belongs to the student score **only
when students are responsible for implementing the ABC**. For a supplied ABC
scaffold, this behavior belongs to assessment validation and is never scored
against students.

```python
# only when students wrote the ABC themselves
self.assertIn("area", Shape.__abstractmethods__)
self.assertRaises(TypeError, Shape)
```

See the `assertRaises` caveat below before writing either form.

## Method behavior

Return values, filtered lists, computed dictionaries — the method's observable
effect, whatever the internal algorithm.

## Property validation, when specified

```python
book = Book("Empty", "J. Doe", 0)          # construction-time rule
self.assertEqual(book.number_of_pages, 0)
book.number_of_pages = -5                   # post-construction rule
self.assertEqual(book.number_of_pages, 0)
```

Only for properties the statement publishes, including the validation rule
itself. When the published behavior is a warning string, capture stdout (below)
rather than asserting on internal state.

## State changes

```python
recorder.record(program)
self.assertEqual(recorder.available_at, 8)
```

Assert the observable difference an action makes, before and after.

## Object relationships

```python
self.assertEqual(len(library.books), 2)
self.assertIs(library.books[0], book)
```

Collections of objects, identity, and published multiplicities. A multiplicity
may be asserted only after the statement publishes it — in the UML or in the
textual class contract (SPEC-005 §2a).

## Object collaboration

```python
library.add_book(book)
self.assertTrue(book.available)   # one object's call changes another's state
```

The effect one object's method has on another object.

## Integration

A provided helper function returning the correct result while using the
student's classes. Still published behavior only; it introduces no new
requirements.

# stdout Capture

When — and only when — the published specification says the program prints,
capture stdout instead of parsing the console:

```python
import contextlib
import io

buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    recorder.record(program)
self.assertIn("8", buffer.getvalue())
```

Follow the published behavioral specification. Prefer return values for new
methods when printing is not part of the learning objective. Existing practice:
`Family-055-Encapsulation-Inheritance/01-Library-Book/tests.py`.

# The `assertRaises` Caveat (Brython runtime)

Never write the call form with `msg=`:

```python
self.assertRaises(TypeError, Cls, msg="...")   # WRONG — do not publish
```

In the call form, `msg` is forwarded to the **callable**, so Python evaluates
`Cls(msg="...")`. Any class that takes no arguments raises `TypeError` for that
call, and the assertion passes against a wrong solution — it grades nothing.

Use one of these instead:

```python
self.assertRaises(TypeError, Cls)                    # call form, no msg
with self.assertRaises(TypeError):                   # context-manager form
    Cls()
```

The context-manager form accepts `msg=` as an assertion message and is safe.

Runtime note (verified against the LMS's vendored Brython): the abstract-class
message reads "Can't instantiate abstract class interface with abstract method
…" — the class name is not included. Do not publish expected error wording that
names the class, and do not assert on that message text.

# Test Isolation (Persistence)

A test that reads or writes data must prepare its own fixture and leave no
state behind:

* use its own file name (or its own in-memory seed), never one another test
  created,
* never depend on a file left by another test or by a manual run,
* write, read, and (where the spec requires it) clean up within the same test.

The browser runtime has a virtual filesystem only — no uploaded or on-disk data
files — so the fixture is created by the test or supplied as a constant.

# Equal Weight Philosophy

Every test contributes equally whenever practical.

Reasons

* simple grading
* transparent scoring
* encourages complete solutions
* avoids subjective weighting

Each passing test represents one demonstrated behavior.

---

# Independence

Tests must not depend on previous tests.

Avoid

```python
shared_list.append(...)
```

inside one test that affects another.

Each test should create its own input data.

---

# Expected Values

Every expected value must be verified independently.

Recommended methods

* manual calculation
* teacher reference solution
* independent implementation
* peer review

Never publish an expected value that has not been verified.

---

# Randomness

Do not use random inputs.

Tests must produce identical results every time they are executed.

If randomized testing is desired during development, it should not appear in the published assessment.

---

# Performance

Performance testing is optional.

Only include performance tests when algorithmic efficiency is a published learning objective.

Most Grade 9 assessments prioritize correctness over optimization.

---

# Error Messages

Assertion failures should help teachers identify the failing behavior.

Prefer

```python
self.assertEqual(actual, expected)
```

inside a clearly named test

rather than writing custom messages for every assertion.

Good method names already communicate intent.

---

# Hidden Teacher Tests

Additional hidden tests may be used during grading.

Hidden tests should

* follow this specification
* remain deterministic
* evaluate only documented behavior

Students should never fail because of undisclosed expectations.

---

# Common Testing Mistakes

Avoid

* duplicated tests
* incorrect expected values
* implementation-specific checks
* hidden requirements
* inconsistent naming
* overly large test methods

Simple tests are easier to trust and maintain.

---

# Main Guard

By convention the main guard is included but **commented out**, because some
learning-management systems run the suite their own way:

```python

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
```

The canonical way to run a suite is, from inside the problem folder:

```bash
python3 -m unittest tests
```

---

# Validation Checklist

Before publishing, verify

* □ Imports are correct
* □ Student solution imports successfully
* □ One primary test class
* □ Test methods follow naming convention
* □ Tests are independent
* □ Expected values verified
* □ Basic tests included
* □ Boundary tests included
* □ Mixed tests included
* □ Hidden tests documented
* □ No random behavior
* □ Tests pass using the teacher solution
* □ (class-based) Only published structure is asserted
* □ (class-based) Abstract-instantiation tests scored only when students write the ABC
* □ (class-based) No `assertRaises(..., msg=...)` call form
* □ (class-based) Printed behavior captured with `redirect_stdout` only where published
* □ (class-based) Persistence tests prepare their own fixtures and are isolated

---

# Compliance

A unit test suite is **SPEC-004 compliant** only if it satisfies every structural and behavioral requirement defined in this specification.

Unit tests are part of the assessment.

They deserve the same level of review, documentation, and craftsmanship as the problem statement itself.
