# Thermostat

## Story

The science room has one digital thermostat. It keeps the room comfortable,
but it only accepts temperatures it can actually hold: anything outside its
range is refused out loud. The temperature can be read at any moment, but it
can only be changed through the thermostat's own method — nobody can write to
it directly.

## Task

Write the `Thermostat` class from scratch. `starter.py` gives you no class and
no method signatures: the contract below and the example are all you get.

## Class Specification

### Thermostat

A `Thermostat` object represents one room thermostat. It reports where it is
installed — `hall.location` returns the location it was built with — and it
holds a temperature that stays inside the range the device can actually use.

## Required Methods

### Thermostat.__init__(location, temperature)

Parameters:

- `location` — text.
- `temperature` — a whole number.

Returns: nothing (a constructor).

Behavior: the thermostat starts at its location. A starting temperature from
10 to 35, both included, is kept. Anything else is refused: the thermostat
starts at 22 and prints exactly

```text
Invalid temperature <value>. Staying at 22.
```

where `<value>` is the starting temperature that was refused. Construction
prints nothing when the starting temperature is valid.

### Thermostat.temperature

A read-only property. Reading `hall.temperature` returns the current
temperature as a whole number. Assigning `hall.temperature = 30` raises
`AttributeError`: the property has no setter. There is no way to change the
temperature except `set_temperature`.

### Thermostat.set_temperature(value)

Parameters:

- `value` — a whole number.

Returns: nothing.

Behavior: if `value` is from 10 to 35, both included, it becomes the new
temperature. Otherwise the temperature stays exactly as it was and the
thermostat prints exactly

```text
Invalid temperature <value>. Staying at <current>.
```

where `<value>` is the refused number and `<current>` is the temperature the
thermostat holds after the refusal. Nothing else is printed.

## Constraints

- The valid range is 10 to 35, both included. The default is 22.
- Temperature values are whole numbers; you do not need to handle other types.
- The temperature is protected: a private backing attribute, read through the
  `temperature` property, changed only through `set_temperature`.
- No file handling, no imports, no other classes.
- Write your class in `starter.py` as submitted; the submitted file is the
  whole submission.

## Example

```python
hall = Thermostat("Hall", 20)
print(hall.location)
print(hall.temperature)

hall.set_temperature(30)
print(hall.temperature)

hall.set_temperature(9)
print(hall.temperature)

guest = Thermostat("Guest Room", 99)
print(guest.temperature)
```

Output

```text
Hall
20
30
Invalid temperature 9. Staying at 30.
30
Invalid temperature 99. Staying at 22.
22
```

## Explanation

The thermostat is built at `Hall` with 20, both inside the range, so nothing
is printed while it is created. Setting 30 is accepted, so the temperature
becomes 30. Setting 9 is below the range: the temperature stays at 30 and the
thermostat says so, naming the temperature it kept. The guest-room thermostat
is built with 99, which is refused: it starts at the default 22 and prints the
same kind of message, naming 22.

## Hint

1. `starter.py` has no class: begin with `class Thermostat:` and an
   `__init__(self, location, temperature)`.
2. Store `location` directly — it needs no protection.
3. Keep the temperature in a protected attribute (a leading underscore) and
   expose it with `@property`. Give the property no setter, so direct
   assignment fails.
4. Put the range rule in `set_temperature`. `__init__` can set the default 22
   and then call `set_temperature(temperature)`, so both write points obey one
   rule.
