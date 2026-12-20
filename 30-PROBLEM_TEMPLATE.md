# Problem Template

Every programming practical in PyPractical should be created using this template.

The template is designed to ensure that every assessment is complete, consistent, automatically gradable, and ready for classroom use.

Each section exists for a reason.

Please do not remove sections without careful consideration.

---

# 1. Problem Information

## Title

Provide a short, descriptive title.

Good examples:

* Parking Garage Daily Report
* Library Book Returns
* TV Recorder Scheduler

The title should describe the scenario rather than the programming concept.

---

## Family

State the assessment family.

Example:

> Family 010 – Minimum Cost Decisions

---

## Learning Objective

State one primary learning objective.

Example:

Students will use conditional statements to choose the lower of two calculated costs.

Avoid introducing multiple major concepts in the same assessment.

---

## Difficulty

Choose one.

* Beginner
* Beginner+
* Intermediate
* Advanced

---

## Estimated Time

Specify realistic classroom expectations.

Example:

15 minutes

25 minutes

30 minutes

Remember that estimates should come from classroom experience whenever possible.

---

# 2. Student Problem Statement

## Story

Provide an authentic scenario.

Students should understand why the software is being written.

Stories should feel realistic and relatable.

---

## Task

Describe exactly what students must accomplish.

Avoid unnecessary detail.

Students should know:

* what to calculate
* what inputs they receive
* what output they should produce

---

## Parameters

Describe every function parameter.

Example:

```text
customers

A list containing the parking duration for each customer.
```

Include:

* name
* type
* meaning

---

## Return Value

Describe the expected return value.

Example:

Return the total revenue collected for the day.

---

## Constraints

Document any assumptions.

Example:

* Parking hours are positive integers.
* Hourly rate is positive.
* Fixed rate is positive.

Constraints should help students understand the problem without revealing the algorithm.

---

## Example

Include one or more worked examples.

Examples should demonstrate the intended behavior without covering every possible case.

---

## Explanation

Explain why the example produces the given answer.

Students often learn more from the explanation than from the example itself.

---

## Hints

Hints should encourage thinking rather than provide complete solutions.

Prefer incremental hints.

Example:

1. Process one customer at a time.
2. Compute both possible costs.
3. Choose the smaller cost.
4. Add it to the running total.

---

# 2B. Class-Based Variant (OOP problems — SPEC-005)

For a problem whose unit of work is a class or a small set of related classes,
sections 1, 4, 6, 7, and 8 stay exactly as written above. Inside section 2, only
the *Parameters and Return Value* block is replaced — by the Class Specification
below; every other part of section 2 is unchanged. Class-specific rules live in
SPEC-005, [`43-oop-class-spec.md`](43-oop-class-spec.md):

## Class Specification (replaces Parameters and Return Value)

One `###` subsection per class stating its purpose and the instance variables
it stores, including their visibility (public, `_protected`, `__private`) and
data types.

**§2b practice alternative:** for an OOP From-Scratch Bridge Practice
(SPEC-005 §2b), each `###` subsection states the class's purpose only and does
not list instance variables — attribute names and visibility stay with the
student. What the statement publishes instead is specified in SPEC-005 §2b:
every class name, the construction calls shown in the Example, every required
method or function name with its call form and observable behavior, and the
structural requirement essential to the target concept.

## Required Methods

One `###` subsection per method the student must write: signature, parameters,
return value, and required behavior.

## UML Class Diagram (only when the assessment specifies design)

A Mermaid `classDiagram` fence in the problem statement, stating class names,
attributes and visibility, data types, constructor parameter order, method
signatures, return types, abstract methods, inheritance, associations and
multiplicities, and property behavior where relevant.

* The UML, problem statement, starter code, teacher solution, and unit tests
  must agree.
* The full diagram is **not** duplicated in `starter.py`; a one-line pointer
  comment is the most a starter may carry.
* Omit this subsection for fill-in problems whose classes are fully supplied.
* **Textual alternative:** when the structure is simple and a diagram would add
  no meaningful relationship or structural information, publish a precise
  textual class contract instead of this subsection (SPEC-005 §2a). It must
  state the class name, every attribute with visibility and data type, the
  constructor signature, every method signature the student must write, and
  the required observable behavior — and it carries the same agreement rule
  with starter, solution, and tests. UML stays required where inheritance,
  associations, multiplicities, composition, or multiple interacting classes
  carry information.

## Difficulty (class-based)

Record the single `difficulty` value required by section 7, chosen with the
multidimensional model in [`OOP_ASSESSMENT_PROGRESSION.md`](OOP_ASSESSMENT_PROGRESSION.md)
§4: design ownership, scaffolding, state and data complexity, collaboration
breadth, abstraction depth, and specification reading load.

---

# 3. Starter Code

Provide starter code that includes:

* function signature
* parameter documentation
* return documentation
* TODO comments

Starter code should reduce setup time while preserving the student's opportunity to solve the problem independently.

For a class-based problem, the equivalent items are: class skeletons with
docstrings, method signatures with docstrings, TODO comments at each body the
student writes, any supplied ABC or helper class marked `DO NOT MODIFY`, and at
most a one-line pointer to the UML diagram (SPEC-005 §2–§3).

For a §2b practice problem there is no skeleton at all (SPEC-005 §2b): the
starter carries a module docstring, any supplied data constants, and at most a
one-line pointer comment — no `class`, no `def`, no TODO bodies, no
placeholders. This exception covers the empty starter only: classes and methods
the student writes in a completed submission still carry the class and method
docstrings required by SPEC-005 §3. General applicable style requirements
(module docstring, no type hints, no `pass`, provided-helper rules) remain.

---

# 4. Teacher Solution

Include a complete reference solution.

The reference solution should:

* prioritize readability
* use beginner-friendly Python
* follow the style guide
* avoid unnecessary optimization

Students should be able to understand the solution after classroom discussion.

---

# 5. Unit Tests

Every assessment must include a comprehensive unittest suite.

Recommended categories:

* Basic cases
* Boundary cases
* Typical cases
* Mixed cases
* Hidden cases

For a class-based problem, add the OOP categories the objective needs —
construction, attributes, inheritance, abstract class behavior, method
behavior, property validation, state changes, object relationships, object
collaboration, integration — per SPEC-004.

Hidden tests should verify the published specification—not introduce new requirements.

Every expected value must be independently verified.

---

# 6. Teacher Notes

Teacher notes should include:

## Learning Objectives

What should students learn?

---

## Concepts Reinforced

Which previous concepts naturally appear?

---

## Common Mistakes

Document mistakes observed in real classrooms.

Examples:

* incorrect comparison
* forgetting accumulation
* returning too early
* modifying the input list

---

## Suggested Teaching Strategy

Examples:

* Solve one example together.
* Encourage students to trace variables.
* Discuss alternative correct solutions.
* Demonstrate debugging techniques.

Teacher notes should support instruction rather than simply provide answers.

---

# 7. Assessment Metadata

Include the following metadata.

| Item                | Example                     |
| ------------------- | --------------------------- |
| Family              | Minimum Cost Decisions      |
| Difficulty          | Beginner                    |
| Estimated Time      | 15 minutes                  |
| Assessment Type     | Diagnostic                  |
| Primary Concept     | Conditional Statements      |
| Concepts Reinforced | Variables, Loops, Functions |
| Python Topics       | if/else, for loop           |
| Automatic Grading   | Python unittest             |

Metadata helps teachers quickly determine whether an assessment fits their lesson.

---

# 8. Revision History

Maintain a brief history of important changes.

Example:

| Version | Summary                          |
| ------- | -------------------------------- |
| 1.0     | Initial classroom version        |
| 1.1     | Improved wording                 |
| 1.2     | Corrected unit test expectations |
| 1.3     | Added teacher hints              |

Educational resources improve through iteration.

Version history preserves that progress.

---

# Final Checklist

Before publishing, confirm that:

* □ One primary learning objective
* □ Authentic story
* □ Clear task description
* □ Complete parameter documentation
* □ Realistic examples
* □ Helpful explanations
* □ Progressive hints
* □ Complete starter code
* □ Readable teacher solution
* □ Passing unit tests
* □ Independently verified expected outputs
* □ Complete teacher notes
* □ Metadata included
* □ Revision history updated
* □ (class-based) Design contract (UML or textual class contract), statement, starter, solution, and tests agree
* □ (class-based) Every visibility and property decision is published
* □ (class-based) ABC used only where the problem naturally needs one
* □ (§2b practice) Starter has no class, def, TODO body, or placeholder; the statement publishes every class name, construction call, required call form, observable behavior, and the concept-essential structural requirement
* □ (§2b practice) Tests assert only published structure — never the absence of unpublished structure — and never inspect source

If every box can be checked with confidence, the assessment is ready for classroom use.

---

# Remember

Students experience only one assessment.

Teachers may use dozens.

Contributors may create hundreds.

A consistent template helps every assessment feel familiar, allowing everyone to focus on what matters most: learning through programming.
1