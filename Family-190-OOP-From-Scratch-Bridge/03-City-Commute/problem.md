# City Commute

## Story

The city's three transport services each describe their own trip in their own
way: the jeepney drives its fixed route, the tricycle weaves through the side
streets, the bicycle pedals to school. One dispatcher line must work for all
of them — the dispatcher does not care what kind of vehicle it gets, only
that the vehicle can describe its trip. The dispatcher also keeps a daily
manifest: one vehicle of each kind, reported in order.

## Task

Write the `Jeepney`, `Tricycle` and `Bicycle` classes, the `commute(vehicle)`
function, and the `main()` demonstration — all from scratch. `starter.py`
gives you no classes and no functions.

## Class Specification

### Jeepney, Tricycle, Bicycle

Three independent transport classes. They share no parent class: each one is
defined on its own. Each is created with the driver's name and describes its
own trip.

## Required Methods

### Jeepney.__init__(driver) · Tricycle.__init__(driver) · Bicycle.__init__(driver)

Parameter: `driver` — text.

Returns: nothing (a constructor).

Behavior: remembers the driver.

### Jeepney.travel() · Tricycle.travel() · Bicycle.travel()

Parameters: none besides `self`.

Returns: nothing. Each prints exactly one line and nothing else:

- Jeepney: `<driver> drives the jeepney.`
- Tricycle: `<driver> drives the tricycle.`
- Bicycle: `<driver> pedals the bicycle.`

### commute(vehicle)

Parameter: `vehicle` — any object with a `travel()` method, not only the
three classes above.

Returns: nothing.

Behavior: prints that vehicle's travel line by calling `vehicle.travel()`.
It must not check which class the object is; if the object can travel, that
is enough.

### main()

Parameters: none.

Returns: nothing.

Behavior: creates `Jeepney("Manny")`, `Tricycle("Nena")` and `Bicycle("Bok")`,
puts the three objects in a list, and calls `commute()` for each object of the
list, in that order. Nothing is printed beyond the three travel lines.

## Constraints

- The three classes share no parent class: each is defined on its own.
- `commute` works for any object that has a `travel()` method — including
  classes this problem never mentions.
- No imports, no file handling.
- Write your classes and functions in `starter.py` as submitted; the
  submitted file is the whole submission.

## Example

```python
main()
```

Output

```text
Manny drives the jeepney.
Nena drives the tricycle.
Bok pedals the bicycle.
```

## Explanation

`main()` builds the manifest — one vehicle of each kind, in the published
order — and hands every vehicle to the same `commute()` function. Each class
prints its own line, so the same call produces three different lines without
`commute()` ever asking what kind of vehicle it received.

## Hint

1. Three class definitions, each with `__init__` storing `driver` and a
   `travel()` that prints its own line.
2. `commute(vehicle)` is one line: `vehicle.travel()`.
3. `main()` builds the list first, then loops over it calling `commute`.
