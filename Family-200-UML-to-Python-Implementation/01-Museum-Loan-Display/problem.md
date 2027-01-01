# Museum Loan Display

## Story

A campus museum's registrar catalogues valuable artworks independently of the
temporary displays that borrow them. One artwork can be loaned to two displays
at once, and it stays a complete, usable catalogue object when a display
returns it. A display holds references to artworks; it never manufactures or
copies them.

## Task

Write the `Artwork` class and the `Display` class from the UML class diagram
below — their names, their attributes and data types, their constructors and
the order of their parameters, their methods, and the relationship between
them.

The diagram is the authoritative source for the required class structure. The
`Class Specification`, `Required Methods`, and `Contract Legend` publish the
behavior and relationship rules. Write your classes in the editor as
submitted; the submitted file is the whole submission.

In Python, implement each constructor using the special `__init__` method.
The constructor names and parameter order shown in the UML diagram specify
the required initialization contract.

## Class Specification

### Artwork

One catalogued artwork with a code, a title, and an insured value. An artwork
is usable on its own, with no display present.

### Display

One temporary display. It records its name and holds references to the
artworks loaned to it. Each display starts with its own fresh empty `artworks`
list.

## Required Methods

### Artwork.label()

Returns `f"{code}: {title}"`, for example `"A-101: Starry Study"`.

### Artwork.value_in_currency(rate)

Returns `insured_value * rate` as an `int`. It changes nothing and prints
nothing.

### Display.add_artwork(artwork)

Appends the exact `artwork` object to `artworks` in insertion order and
returns `None`. No copy is made.

### Display.remove_artwork(code)

Removes the **first** artwork whose `code` equals `code` and returns `True`.
If none matches, returns `False` and leaves `artworks` unchanged.

### Display.list_codes()

Returns a new `list` of the `code` strings of currently held artworks in
insertion order (empty display → `[]`).

### Display.total_insured_value()

Returns the sum of `insured_value` of currently held artworks (`0` for an
empty display). It changes nothing and prints nothing.

## UML Class Diagram

```mermaid
classDiagram
    class Artwork {
        +String code
        +String title
        +int insured_value
        Artwork(code, title, insured_value)
        +label() String
        +value_in_currency(rate) int
    }
    class Display {
        +String name
        +list~Artwork~ artworks
        Display(name)
        +add_artwork(artwork) void
        +remove_artwork(code) Boolean
        +list_codes() list
        +total_insured_value() int
    }
    Display "0..*" o-- "0..*" Artwork : artworks
```

## Contract Legend

- Relationship: `Display "0..*" o-- "0..*" Artwork : artworks` —
  **aggregation**. One `Display` holds zero or more `Artwork` objects; each
  `Artwork` may belong to zero or more `Display`s at the same time
  (multiplicity `0..*` at both ends is what makes shared loan membership
  legal). `Display` receives already-created `Artwork` objects and never
  constructs or copies them; the stored reference is the exact object passed
  in (`is` identity). Removing an `Artwork` from one `Display` does not change
  any other `Display` or the `Artwork` itself.
- Visibility: `+` = public (`self.code`, `self.title`,
  `self.insured_value`, `self.name`, `self.artworks`); no private or protected
  attributes in this assessment.
- Data types: `String` → `str`, `int` → `int`, `list~Artwork~` → Python `list`
  of `Artwork` references (no type hints in code), `Boolean` → `bool`.
- Constructors (exact positional order): `Artwork(code, title,
  insured_value)` → `def __init__(self, code, title, insured_value)`;
  `Display(name)` → `def __init__(self, name)`. Each `Display` starts with its
  own fresh empty `artworks` list.
- `Artwork.label()` returns `f"{code}: {title}"`.
- `Artwork.value_in_currency(rate)` returns `insured_value * rate` as an `int`;
  changes nothing and prints nothing.
- `Display.add_artwork(artwork)` appends the exact `artwork` object to
  `artworks` in insertion order and returns `None`.
- `Display.remove_artwork(code)` removes the **first** artwork whose `code`
  equals `code` and returns `True`; if none matches, returns `False` and
  leaves `artworks` unchanged.
- `Display.list_codes()` returns a new `list` of the `code` strings of
  currently held artworks in insertion order (empty `Display` → `[]`).
- `Display.total_insured_value()` returns the sum of `insured_value` of
  currently held artworks (`0` for an empty `Display`); changes nothing and
  prints nothing.
- Constraints / assumptions: `code` and `title` are non-empty strings,
  `insured_value` is a non-negative `int`, `rate` is a positive `int`; exactly
  two classes, no imports, no file handling, no printing, the submitted file
  is the whole submission.

## Constraints

- Exactly two classes: `Artwork` and `Display`. No third class and no imports.
- Do not rename, add, or drop anything the diagram publishes.
- `add_artwork` stores the object it is given; building a copy of an artwork is
  a different design and is not what the diagram says.
- Each display starts with its own empty `artworks` list — no two displays may
  share one list.
- No file handling, no external data files, no printing from the classes.
- Write your classes in the editor as submitted; the submitted file is the
  whole submission.

## Example

```python
starry = Artwork("A-101", "Starry Study", 400)
harbour = Artwork("A-102", "Harbour Sketch", 250)
east = Display("East Wing")
west = Display("West Wing")

east.add_artwork(starry)
east.add_artwork(harbour)
west.add_artwork(starry)

print(starry.label())
print(east.list_codes())
print(east.total_insured_value())
print(east.remove_artwork("A-101"))
print(east.list_codes())
print(west.list_codes())
```

Output

```text
A-101: Starry Study
['A-101', 'A-102']
650
True
['A-102']
['A-101']
```

## Explanation

`starry` is created once and loaned to both `east` and `west` by identity.
`east` holds `starry` and `harbour`, so its codes are `['A-101', 'A-102']` and
its insured total is `400 + 250 = 650`. Removing `"A-101"` from `east` leaves
`['A-102']` there but does not touch `west`, whose `list_codes()` is still
`['A-101']`. `starry.label()` remains usable throughout because the artwork
exists independently of every display.

## Hint

1. Read the diagram first: two classes, five attributes, two constructors,
   six methods, one `o--` aggregation with `0..*` at both ends.
2. Each `__init__` stores what its parameters say, in the order the diagram
   gives them, and `Display.__init__` also creates a fresh empty list.
3. `add_artwork` appends the object it receives — `append`, not a new
   `Artwork(...)`.
4. `remove_artwork` searches by `code` and returns a `bool`, not the list.
5. `list_codes` builds a fresh list of strings; `total_insured_value` starts
   at `0` and adds each stored artwork's `insured_value` once.
