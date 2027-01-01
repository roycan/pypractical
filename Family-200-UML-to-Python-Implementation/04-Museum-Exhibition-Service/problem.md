# Museum Exhibition Service

## Story

The campus museum now runs a complete exhibition service. Curators keep a
catalogue of paintings and sculptures that share inherited catalogue data.
Exhibitions borrow those items from outside and may loan the same item to
more than one exhibition. Each gallery builds its own display cases with
independent capacity and contents. A curator stages an item into a case only
when a display-readiness policy passed for that single decision approves it.
One `Curator.stage(...)` call brings all four relationships together.

## Task

Write all eight classes from the UML class diagram below — their names, their
attributes and visibility, their constructors and the order of their
parameters, their methods, and the relationships between them.

The diagram is the authoritative source for the required class structure. The
`Class Specification`, `Required Methods`, and `Contract Legend` publish the
behavior and relationship rules. Write your classes in the editor as
submitted; the submitted file is the whole submission.

In Python, implement each constructor using the special `__init__` method.
The constructor names and parameter order shown in the UML diagram specify
the required initialization contract.

## Class Specification

### CollectionItem

The shared parent for catalogued items. It holds the protected `_code`,
`_title`, and `_condition` and publishes `summary()`.

### Painting

A `CollectionItem` with a protected `_medium` and its own `detail()`.

### Sculpture

A `CollectionItem` with a protected `_weight_kg` and its own `detail()`.

### Exhibition

An exhibition that borrows externally created `CollectionItem` objects. It
never constructs or copies them, and the same item may belong to more than
one exhibition.

### DisplayCase

One display case with a fixed `capacity` and its own `items` list.

### Gallery

A gallery that creates its own `case_count` `DisplayCase` objects, each with
the given `capacity`.

### ThresholdPolicy

A display-readiness policy with a `threshold` on an item's condition.

### Curator

A curator who finds an item in an exhibition, asks a policy whether it is
display-ready, and places it into a gallery's case. The curator keeps a
`staged_count` but no reference to the policy, gallery, exhibition, or item.

## Required Methods

### CollectionItem.summary()

Returns `f"{_code} | {_title} | condition {_condition}"`, for example
`"P-101 | Harbour Dawn | condition 3"`.

### Painting.detail()

Returns `self.summary() + " | " + self._medium`.

### Sculpture.detail()

Returns `self.summary() + " | " + str(self._weight_kg) + "kg"`.

### Exhibition.add_item(item)

Appends the **exact** item to `items` in insertion order; returns `None`.

### Exhibition.find(code)

Returns the first item whose `_code == code`, or `None` if absent.

### DisplayCase.accept(item)

Appends the **exact** item if `len(items) < capacity` and returns `True`;
otherwise leaves `items` unchanged and returns `False`.

### DisplayCase.codes()

Returns a new list of `_code` strings of currently held items in insertion
order.

### Gallery.place(case_index, item)

Returns `self.cases[case_index].accept(item)`.

### Gallery.case_codes(case_index)

Returns `self.cases[case_index].codes()`.

### ThresholdPolicy.is_display_ready(item)

Returns `item._condition >= self.threshold` (`bool`).

### Curator.stage(gallery, case_index, exhibition, code, policy)

1. `item = exhibition.find(code)`; if `item is None`, return `False` with no
   state change.
2. If `not policy.is_display_ready(item)`, return `False` with no state
   change (`staged_count` unchanged, case untouched).
3. `placed = gallery.place(case_index, item)`; if `placed`, increment
   `self.staged_count` by 1 and return `True`; else return `False` with
   `staged_count` unchanged.

No reference to `policy`, `gallery`, `exhibition`, or `item` is stored on
`self`. No method prints.

## UML Class Diagram

```mermaid
classDiagram
    class CollectionItem {
        #String _code
        #String _title
        #int _condition
        CollectionItem(code, title, condition)
        +summary() String
    }
    class Painting {
        #String _medium
        Painting(code, title, condition, medium)
        +detail() String
    }
    class Sculpture {
        #int _weight_kg
        Sculpture(code, title, condition, weight_kg)
        +detail() String
    }
    class Exhibition {
        +String name
        +list~CollectionItem~ items
        Exhibition(name)
        +add_item(item) void
        +find(code) CollectionItem
    }
    class DisplayCase {
        +int capacity
        +list~CollectionItem~ items
        DisplayCase(capacity)
        +accept(item) Boolean
        +codes() list
    }
    class Gallery {
        +String name
        +list~DisplayCase~ cases
        Gallery(name, case_count, capacity)
        +place(case_index, item) Boolean
        +case_codes(case_index) list
    }
    class Curator {
        +String name
        +int staged_count
        Curator(name)
        +stage(gallery, case_index, exhibition, code, policy) Boolean
    }
    class ThresholdPolicy {
        +int threshold
        ThresholdPolicy(threshold)
        +is_display_ready(item) Boolean
    }
    CollectionItem <|-- Painting
    CollectionItem <|-- Sculpture
    Exhibition "0..*" o-- "0..*" CollectionItem : items
    Gallery "1" *-- "1..*" DisplayCase : cases
    Curator "1" ..> "1" ThresholdPolicy : is_display_ready()
```

## Contract Legend

- **Inheritance** `CollectionItem <|-- Painting` and
  `CollectionItem <|-- Sculpture`: `Painting` and `Sculpture` are subclasses
  of `CollectionItem`. Both call `super().__init__(code, title, condition)`
  and inherit `_code`, `_title`, `_condition`, and `summary()` unchanged;
  neither redeclares `summary`. `issubclass(Painting, CollectionItem)` and
  `issubclass(Sculpture, CollectionItem)` are published requirements;
  `Painting.summary is CollectionItem.summary` and
  `Sculpture.summary is CollectionItem.summary`.
- **Visibility:** `#` = protected, spelled with a **single leading
  underscore** in Python (`self._code`, `self._title`, `self._condition`,
  `self._medium`, `self._weight_kg`); `+` = public (`self.name`,
  `self.items`, `self.capacity`, `self.cases`, `self.staged_count`,
  `self.threshold`). Tests may read published protected attributes; no `__`
  name mangling.
- **Data types:** `String` → `str`, `int` → `int`, `Boolean` → `bool`,
  `list~...~` → Python `list` (no type hints in code).
- **Aggregation** `Exhibition "0..*" o-- "0..*" CollectionItem : items`:
  one `Exhibition` holds zero or more **externally created** `CollectionItem`
  objects by identity (`assertIs`), never constructing or copying them;
  `0..*` at the `Exhibition` end publishes that the same item may belong to
  more than one `Exhibition` and remains usable independently after staging
  in a `Gallery`.
- **Composition** `Gallery "1" *-- "1..*" DisplayCase : cases`: one `Gallery`
  creates its own `case_count` `DisplayCase(capacity)` objects in `__init__`
  (`case_count >= 1`, `capacity >= 1`); no `DisplayCase` is passed in; two
  `Gallery`s built identically have distinct `DisplayCase` objects and
  distinct per-case `items` lists with no shared mutable state.
- **Dependency** `Curator "1" ..> "1" ThresholdPolicy : is_display_ready()`:
  each `Curator.stage(...)` call receives one policy collaborator as a
  parameter, calls `policy.is_display_ready(item)`, and stores **no**
  reference to that policy (multiplicity `0` stored). Different policy
  instances or any duck-typed object with `is_display_ready(item)` may be
  passed on successive calls.
- **Constructors (exact positional order):**
  - `CollectionItem(code, title, condition)` → sets `_code`, `_title`,
    `_condition`.
  - `Painting(code, title, condition, medium)` → `super().__init__(code,
    title, condition)`, sets `_medium`.
  - `Sculpture(code, title, condition, weight_kg)` → `super().__init__(code,
    title, condition)`, sets `_weight_kg`.
  - `Exhibition(name)` → sets `name`, fresh empty `items` list.
  - `DisplayCase(capacity)` → sets `capacity`, fresh empty `items` list.
  - `Gallery(name, case_count, capacity)` → sets `name`, creates
    `case_count` distinct `DisplayCase(capacity)` objects in its own fresh
    `cases` list.
  - `Curator(name)` → sets `name`, `staged_count = 0`.
  - `ThresholdPolicy(threshold)` → sets `threshold`.
- **Method returns (no method prints):** as published in `Required Methods`
  above, including the three-step `Curator.stage(...)` workflow.
- **Constraints / assumptions:** `code` and `title` are non-empty strings,
  `1 <= condition <= 5`, `medium` is a non-empty string, `weight_kg > 0`,
  `case_count >= 1`, `capacity >= 1`, `1 <= threshold <= 5`, `0 <=
  case_index < case_count`; exactly eight classes, no imports, no file
  handling, no printing, the submitted file is the whole submission.

## Constraints

- Exactly eight classes, no third-party or standard-library imports.
- Do not rename, add, or drop anything the diagram publishes.
- Use a single leading underscore for every protected attribute; no `__`
  name mangling.
- `Exhibition` holds external items by identity; `Gallery` creates its own
  cases; `Curator` uses a policy per call and stores no reference to it.
- No file handling, no external data files, no printing from the classes.
- Write your classes in the editor as submitted; the submitted file is the
  whole submission.

## Example

```python
painting = Painting("P-101", "Harbour Dawn", 3, "oil")
sculpture = Sculpture("S-201", "Stone Heron", 4, 12)
exhibition = Exhibition("Spring")
exhibition.add_item(painting)
exhibition.add_item(sculpture)
gallery = Gallery("Main Hall", 1, 2)
curator = Curator("Ada")

print(painting.summary())
print(sculpture.detail())
print(curator.stage(gallery, 0, exhibition, "P-101", ThresholdPolicy(4)))
print(curator.stage(gallery, 0, exhibition, "P-101", ThresholdPolicy(2)))
print(gallery.case_codes(0))
```

Output

```text
P-101 | Harbour Dawn | condition 3
S-201 | Stone Heron | condition 4 | 12kg
False
True
['P-101']
```

## Explanation

`painting` has condition `3`. The strict `ThresholdPolicy(4)` refuses it, so
`stage` returns `False` and neither the case nor `staged_count` changes. The
lenient `ThresholdPolicy(2)` approves it, so `Gallery.place` delegates to
`DisplayCase.accept`, storing that very `Painting` object in the case and
incrementing `staged_count` to `1`. `summary()` and `detail()` reuse the
parent's inherited catalogue data, and `exhibition` still holds the same item.

## Hint

1. Read all five relationship lines in the diagram: two inheritance arrows,
   one `o--`, one `*--`, and one `..>`.
2. Call `super().__init__(code, title, condition)` in both child constructors
   and let them inherit `summary()` unchanged.
3. Give every container its own fresh list inside `__init__` — a class-level
   list would leak state between instances.
4. Implement `Curator.stage` in the published order: find, ask the policy,
   place, then increment `staged_count` only on success.
5. Do not assign `policy`, `gallery`, `exhibition`, or `item` to `self` in
   `Curator`.
