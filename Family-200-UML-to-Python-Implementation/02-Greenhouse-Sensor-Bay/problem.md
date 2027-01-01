# Greenhouse Sensor Bay

## Story

A greenhouse bay is assembled with its own temperature sensors. The bay
decides how many sensors it has and creates them itself; sensors are never
handed to the bay from outside. One bay's sensor readings must never leak into
another bay's, even when both bays are configured identically.

## Task

Write the `Bay` class and the `Sensor` class from the UML class diagram below
— their names, their attributes and data types, their constructors and the
order of their parameters, their methods, and the relationship between them.

The diagram is the authoritative source for the required class structure. The
`Class Specification`, `Required Methods`, and `Contract Legend` publish the
behavior and relationship rules. Write your classes in the editor as
submitted; the submitted file is the whole submission.

In Python, implement each constructor using the special `__init__` method.
The constructor names and parameter order shown in the UML diagram specify
the required initialization contract.

## Class Specification

### Bay

One greenhouse bay. It creates its own `sensor_count` `Sensor` objects in
index order and stores them in its own fresh `sensors` list. No `Sensor` is
passed in from outside.

### Sensor

One temperature sensor owned by a bay. It stores its `interval` and starts
with its own fresh empty `readings` list. A sensor can also be used alone.

## Required Methods

### Sensor.add_reading(reading)

Appends `reading` to that sensor's `readings` and returns `None`.

### Sensor.mean()

Returns the integer floor average of `readings`: `sum(readings) // len(readings)`;
returns `0` when `readings` is empty. Never returns a `float` and prints
nothing.

### Bay.record(slot, reading)

Delegates to `self.sensors[slot].add_reading(reading)`; returns `None`;
affects only that slot's sensor.

### Bay.average(slot)

Returns `self.sensors[slot].mean()`.

### Bay.total_readings()

Returns the **count** of readings stored across all sensors of this bay (not
the sum of reading values); `0` when none have been recorded.

## UML Class Diagram

```mermaid
classDiagram
    class Bay {
        +String name
        +list~Sensor~ sensors
        Bay(name, sensor_count, interval)
        +record(slot, reading) void
        +average(slot) int
        +total_readings() int
    }
    class Sensor {
        +int interval
        +list~int~ readings
        Sensor(interval)
        +add_reading(reading) void
        +mean() int
    }
    Bay "1" *-- "2..*" Sensor : sensors
```

## Contract Legend

- Relationship: `Bay "1" *-- "2..*" Sensor : sensors` — **composition**.
  One `Bay` owns at least two `Sensor` objects (the minimum is published by
  `2..*`; input assumption `sensor_count >= 2`). `Bay.__init__` creates the
  `Sensor` objects itself; no `Sensor` is ever passed in as a constructor
  argument. `Sensor` objects are not shared between `Bay`s, and each `Sensor`
  has its own `readings` list.
- Visibility: `+` = public (`self.name`, `self.sensors`, `self.interval`,
  `self.readings`); no protected/private attributes.
- Data types: `String` → `str`, `int` → `int`, `list~Sensor~` → Python `list`
  of `Sensor` objects, `list~int~` → Python `list` of `int`s (no type hints
  in code).
- Constructors (exact positional order): `Bay(name, sensor_count, interval)`
  → `def __init__(self, name, sensor_count, interval)`; `Sensor(interval)` →
  `def __init__(self, interval)`. `Bay` creates `sensor_count` distinct
  `Sensor(interval)` objects in index order and stores them in its own fresh
  `sensors` list. `Sensor` starts with its own fresh empty `readings` list.
- `Sensor.add_reading(reading)` appends `reading` to that sensor's `readings`
  and returns `None`.
- `Sensor.mean()` returns the integer floor average of `readings`:
  `sum(readings) // len(readings)`; returns `0` when `readings` is empty.
  Never returns a `float` and prints nothing.
- `Bay.record(slot, reading)` delegates to
  `self.sensors[slot].add_reading(reading)`; returns `None`; affects only that
  slot's sensor.
- `Bay.average(slot)` returns `self.sensors[slot].mean()`.
- `Bay.total_readings()` returns the **count** of readings stored across all
  sensors of this bay (not the sum of reading values); `0` when none have
  been recorded.
- Constraints / assumptions: `name` is a non-empty string, `sensor_count >=
  2`, `interval > 0`, `reading >= 0` (all whole numbers), `0 <= slot <
  sensor_count`; exactly two classes, no imports, no file handling, no
  printing, the submitted file is the whole submission.

## Constraints

- Exactly two classes: `Bay` and `Sensor`. No third class and no imports.
- Do not rename, add, or drop anything the diagram publishes.
- `Bay` creates its own `Sensor` objects; no `Sensor` is passed into the
  constructor.
- No two bays may share a `sensors` list, a `Sensor` object, or a `readings`
  list.
- No file handling, no external data files, no printing from the classes.
- Write your classes in the editor as submitted; the submitted file is the
  whole submission.

## Example

```python
bay = Bay("North", 2, 5)
bay.record(0, 6)
bay.record(0, 7)
bay.record(1, 10)

print(bay.average(0))
print(bay.total_readings())
print(bay.sensors[0].interval)
```

Output

```text
6
3
5
```

## Explanation

`Bay("North", 2, 5)` creates two distinct `Sensor(5)` objects. Recording `6`
and `7` in slot 0 gives `(6 + 7) // 2 = 6`; recording `10` in slot 1 leaves
slot 0 untouched. `total_readings()` counts three readings (`2 + 1`), not
their value sum `23`. Both sensors share the published interval `5`.

## Hint

1. Read the diagram first: two classes, four attributes, two constructors,
   five methods, one `*--` composition with `1` to `2..*`.
2. `Bay.__init__` takes three parameters and builds `sensor_count` fresh
   `Sensor(interval)` objects in a fresh `sensors` list.
3. Give `Sensor` its own fresh `readings = []` inside `__init__`, never as a
   class attribute.
4. Use `//` for floor division and guard the empty list with `0`.
5. `record` and `average` delegate to the sensor at the given `slot`;
   `total_readings` counts `len(sensor.readings)` over every sensor.
