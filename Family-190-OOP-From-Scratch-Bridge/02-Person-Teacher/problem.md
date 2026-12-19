# Person and Teacher

## Story

A school records its people in code. Every person has a name and an age and
can introduce themselves. A teacher is a person who also teaches a subject.
The school wants a teacher to behave exactly like a person — the same
introduction, said once, in one place — while adding what makes a teacher a
teacher. Nothing about a person's name or age should be written twice.

## Task

Write the `Person` class and the `Teacher` class from scratch. `starter.py`
gives you no classes and no method signatures.

## Class Specification

### Person

A `Person` object represents one person: who they are and how old they are.

### Teacher

A `Teacher` object is a `Person` who also teaches a subject.

## Required Methods

### Person.__init__(name, age)

Parameters:

- `name` — text.
- `age` — a whole number.

Returns: nothing (a constructor).

Behavior: creates the person so that `introduce()` can report both values.

### Person.introduce()

Parameters: none besides `self`.

Returns: exactly

```text
Hi, I'm <name>, age <age>.
```

built from the person's own name and age.

### Teacher.__init__(name, age, subject)

Parameters:

- `name` — text.
- `age` — a whole number.
- `subject` — text.

Returns: nothing (a constructor).

Behavior: builds the person part of the teacher by calling

```python
super().__init__(name, age)
```

— exactly that call, with the name first — and then remembers the subject.

### Teacher.teach()

Parameters: none besides `self`.

Returns: exactly

```text
<name> teaches <subject>.
```

built from the teacher's inherited name and the teacher's own subject.

## Constraints

- `Teacher` must inherit from `Person`: `class Teacher(Person):`.
- `Teacher` must **not** define its own `introduce`; it inherits
  `Person.introduce` unchanged.
- `Teacher.__init__` must build the person part with
  `super().__init__(name, age)` — not by copying the assignments.
- All methods return strings; nothing prints.
- No other classes, no imports, no file handling.
- Write your classes in `starter.py` as submitted; the submitted file is the
  whole submission.

## Example

```python
rizal = Person("Rizal", 24)
print(rizal.introduce())

ada = Teacher("Ada", 30, "Math")
print(ada.introduce())
print(ada.teach())
```

Output

```text
Hi, I'm Rizal, age 24.
Hi, I'm Ada, age 30.
Ada teaches Math.
```

## Explanation

`rizal` is a plain person, so `introduce()` reports Rizal's own name and age.
`ada` is a teacher: `introduce()` still comes from `Person` and reports Ada's
name and age exactly as it would for any person, because the teacher never
rewrote it. `teach()` is the teacher's own method and combines the inherited
name with the teacher's own subject.

## Hint

1. Start with `class Person:` — `__init__` stores `name` and `age`, and
   `introduce()` returns one f-string built from them.
2. Then `class Teacher(Person):` — its `__init__` calls
   `super().__init__(name, age)` first, then stores `subject`.
3. `Teacher` needs only `__init__` and `teach()`; leave `introduce` alone.
