# Cookie Order

## Story

The campus event is a week away, and the Cookie Ordering App lets buyers
inside the campus browse cookie flavors, add cookies to an order, and check
out. The app's owner wants to see every order and who placed it.

This assessment covers one small piece of that app: a buyer's order and the
cookies inside it.

## Task

Write the `Cookie` class and the `Order` class from the class diagram below —
their names, their attributes and data types, their constructors and the
order of their parameters, their methods, and the relationship between them.

`starter.py` gives you nothing but a pointer to the diagram. Both classes,
both constructors, and all three methods are yours to write.

In Python, implement each constructor using the special `__init__` method.
The constructor names and parameter order shown in the UML diagram specify
the required initialization contract.

The UML diagram is the authoritative source for the required class structure:
class names, attributes, data types, and constructor parameter order. Other
prose references describe the scenario and required behavior without
introducing additional structural requirements. The `Required Methods`
section specifies **behavior** only — what each method does and what it
returns.

## Class Specification

### Cookie

One cookie on the app's menu: the flavor a buyer picks and the price the
buyer pays for it.

### Order

One buyer's order. It records who placed the order and holds the cookies
that buyer added to it.

## Required Methods

### Cookie.describe()

Returns a label for the cookie: the flavor, then the text ` costs `, then
the price exactly as Python shows the number.

`Cookie("Choco Chip", 12.5).describe()` returns `Choco Chip costs 12.5`.

### Order.add_cookie(cookie)

Appends the cookie that was passed in to the order, in the order it was
added, and returns nothing.

The **very object** that was passed in is the one that gets stored: an order
holds the cookies it was given and never builds a copy of them.

### Order.total()

Returns the sum of the `price` of every cookie currently in the order, as a
number. An order with no cookies totals `0.0`.

The method changes nothing and prints nothing.

## UML Class Diagram

```mermaid
classDiagram
    class Cookie {
        Cookie(flavor, price)
        String flavor
        Float price
        describe() String
    }
    class Order {
        Order(buyer)
        String buyer
        list~Cookie~ cookies
        add_cookie(cookie) void
        total() Float
    }
    Order --> Cookie
```

Everything the diagram publishes is a requirement: the two class names, the
four attribute names and their data types, both constructors with their
parameter order, the three method signatures, and the relationship from
`Order` to `Cookie`. Nothing else in this statement repeats them.

## Constraints

- Exactly two classes: `Cookie` and `Order`. No third class and no imports.
- Do not rename, add, or drop anything the diagram publishes.
- `add_cookie` stores the object it is given; building a copy of a cookie is
  a different design and is not what the diagram says.
- Each order starts with its own empty cookie list — no two orders may share
  one list.
- No file handling, no JSON, no printing, no external data files.
- Write your classes in `starter.py` as submitted; the submitted file is the
  whole submission.

## Example

```python
first = Cookie("Choco Chip", 12.5)
second = Cookie("Oatmeal Raisin", 10.0)
order = Order("Ada")

order.add_cookie(first)
order.add_cookie(second)

print(first.describe())
print(order.total())
```

Output

```text
Choco Chip costs 12.5
22.5
```

## Explanation

`describe()` is called on the first cookie, so the label comes from that
cookie's own flavor and price: `12.5` is shown the way Python shows the
number, with no fixed number of decimal places.

`total()` adds the price of every cookie the order holds — `12.5 + 10.0` —
and returns `22.5`. The order printed its total, and the cookie objects were
left exactly as they were.

## Hint

1. Read the diagram first: two classes, four attributes, two constructors,
   three methods, one relationship.
2. Each `__init__` stores what its parameters say, in the order the diagram
   gives them, and `Order.__init__` also creates a fresh empty list for
   `cookies`.
3. `add_cookie` appends the object it receives — `append`, not a new
   `Cookie(...)`.
4. `total` starts at `0.0` and adds each cookie's `price` once.
5. `describe` joins three pieces with `+`: the flavor, ` costs `, and
   `str(price)`.
