# Field Trip Fare Audit

## Story

A school trips office audits the cost of each field trip. The auditor keeps
its own office name, service fee, and running audit count, but the fare
computation is supplied afresh for each audit. The office may switch between
a standard fare table and a group-discount fare table without the auditor
keeping a permanent link to either one.

## Task

Write the `Trip`, `RegularFare`, `GroupFare`, and `Auditor` classes from the
UML class diagram below — their names, their attributes and data types, their
constructors and the order of their parameters, their methods, and the
dependency relationships between them.

The diagram is the authoritative source for the required class structure. The
`Class Specification`, `Required Methods`, and `Contract Legend` publish the
behavior and relationship rules. Write your classes in the editor as
submitted; the submitted file is the whole submission.

In Python, implement each constructor using the special `__init__` method.
The constructor names and parameter order shown in the UML diagram specify
the required initialization contract.

## Class Specification

### Trip

One field trip with a distance in kilometres and a passenger count. `Trip` is
read by the fare policies and the auditor, never modified or stored by the
auditor.

### RegularFare

The standard fare table. It has the published `label` `"regular"` and one
method, `quote(trip)`.

### GroupFare

A group-discount fare table. It has the published `label` `"group"`, a
`discount`, and one method, `quote(trip)`. It does not inherit from
`RegularFare`.

### Auditor

One trips-office auditor. It keeps its own `name`, `fee`, `audit_count`, and
`last_total`, but no reference to any trip or fare policy.

## Required Methods

### RegularFare.quote(trip)

Returns `trip.distance_km * 5 * trip.passengers` as an `int`.

### GroupFare.quote(trip)

Returns `trip.distance_km * (5 - discount) * trip.passengers` as an `int`.

### Auditor.audit(trip, policy)

Calls `policy.quote(trip)` **once** with the exact `trip` object, adds
`self.fee`, assigns the total to `self.last_total`, increments
`self.audit_count` by 1, and returns the total (`int`). It does not store
`trip` or `policy` anywhere on `self`, and prints nothing.

## UML Class Diagram

```mermaid
classDiagram
    class Trip {
        +int distance_km
        +int passengers
        Trip(distance_km, passengers)
    }
    class RegularFare {
        +String label
        RegularFare()
        +quote(trip) int
    }
    class GroupFare {
        +String label
        +int discount
        GroupFare(discount)
        +quote(trip) int
    }
    class Auditor {
        +String name
        +int fee
        +int audit_count
        +int last_total
        Auditor(name, fee)
        +audit(trip, policy) int
    }
    Auditor "1" ..> "1" RegularFare : quote()
    Auditor "1" ..> "1" GroupFare : quote()
```

## Contract Legend

- Relationships: `Auditor "1" ..> "1" RegularFare : quote()` and
  `Auditor "1" ..> "1" GroupFare : quote()` — **dependency (uses-a)**,
  dashed arrow with multiplicity `1` collaborator **per `audit()` call** and
  `0` policy references stored between calls. `Auditor` does **not** own,
  store, or cache `policy`; it invokes `policy.quote(trip)` during the call.
  Any object with a `quote(trip)` method works, including `RegularFare`,
  `GroupFare`, or a test double — no inheritance or shared parent among the
  fare classes. `Trip` is read, never modified or stored by `Auditor`.
- Visibility: `+` = public (`name`, `fee`, `audit_count`, `last_total`,
  `distance_km`, `passengers`, `label`, `discount`); no protected/private
  attributes.
- Data types: `String` → `str`, `int` → `int`.
- Constructors (exact positional order): `Trip(distance_km, passengers)`;
  `RegularFare()` (no parameters beyond `self`, sets `label = "regular"`);
  `GroupFare(discount)` (sets `label = "group"`, `discount = discount`);
  `Auditor(name, fee)` (sets `name`, `fee`, `audit_count = 0`,
  `last_total = 0`).
- `RegularFare.quote(trip)` returns `trip.distance_km * 5 * trip.passengers`
  as an `int`.
- `GroupFare.quote(trip)` returns
  `trip.distance_km * (5 - discount) * trip.passengers` as an `int`.
- `Auditor.audit(trip, policy)` calls `policy.quote(trip)` **once** with the
  exact `trip` object, adds `self.fee`, assigns the total to `self.last_total`,
  increments `self.audit_count` by 1, and returns the total (`int`). It does
  not store `trip` or `policy` anywhere on `self`, and prints nothing.
- Constraints / assumptions: `name` and `label` are non-empty strings,
  `distance_km > 0`, `passengers > 0`, `fee >= 0`, `0 <= discount <= 4` (all
  whole numbers); exactly four classes, no imports, no file handling, no
  printing, the submitted file is the whole submission.

## Constraints

- Exactly four classes: `Trip`, `RegularFare`, `GroupFare`, `Auditor`. No
  imports and no shared fare parent class.
- Do not rename, add, or drop anything the diagram publishes.
- `Auditor.audit` must call `policy.quote(trip)` with the exact trip object
  and must not store either `trip` or `policy`.
- No file handling, no external data files, no printing from the classes.
- Write your classes in the editor as submitted; the submitted file is the
  whole submission.

## Example

```python
trip = Trip(20, 30)
auditor = Auditor("Trips Office", 100)

print(auditor.audit(trip, RegularFare()))
print(auditor.audit(trip, GroupFare(2)))
print(auditor.audit_count)
```

Output

```text
3100
1900
2
```

## Explanation

The same `Auditor` and the same `Trip` are used twice with different policy
collaborators. `RegularFare` gives `20 * 5 * 30 = 3000`, plus fee `100` →
`3100`. `GroupFare(2)` gives `20 * (5 - 2) * 30 = 1800`, plus fee `100` →
`1900`. `audit_count` reaches `2`, while neither policy is kept as auditor
state.

## Hint

1. Read the diagram first: four classes, eight attributes, four constructors,
   four methods, and two `..>` dependency arrows.
2. `RegularFare()` takes no parameters beyond `self`; `GroupFare(discount)`
   and `Auditor(name, fee)` take the published positional arguments.
3. Both fare classes implement `quote(trip)` using only the trip's
   `distance_km` and `passengers`.
4. In `audit`, call `policy.quote(trip)` and add `self.fee`; update
   `last_total` and `audit_count`, then return the total.
5. Do not assign `policy` or `trip` to `self` — the dependency lasts only for
   the duration of one call.
