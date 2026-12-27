# Product Stock Filter

## Story

A school supply shop keeps its stock as records. Every product is stored as a
record with four fields, and all of the records live in one collection.

The shopkeeper wants a short report: given a maximum stock level, print every
product that is at or below it, so the items that need reordering come out
first. The data model has been written as a specification — you write the
class.

## Task

Write the `Product` class from the class specification below, including its
constructor and its `filter_by_stock(stock)` method.

`starter.py` gives you the dataset and its schema. It does not give you the
class.

## Class Specification

### Product

A `Product` object holds the shop's stock list.

**Class name:** `Product`

**Attributes:**

- `products` — **public** (default visibility, no leading underscore). A
  list of dictionaries. Each dictionary has four fields: `inum` (text),
  `name` (text), `price` (number), and `stock` (whole number).

**Constructor:** `__init__(self)` — no parameters other than `self`.

- It sets `self.products` from the module-level `DEFAULT_PRODUCTS` that
  `starter.py` supplies.
- Each `Product` object must own a **fresh list containing fresh dictionary
  copies**. No two instances may share the list, and no instance may share a
  dictionary with `DEFAULT_PRODUCTS`.
- Any implementation that produces that result is acceptable; the exact
  copying expression is not graded.

`DEFAULT_PRODUCTS` is supplied and must not be modified.

## Required Methods

### Product.`__init__(self)`

Initialize the stock list.

Parameters: none besides `self`.

Returns: nothing (a constructor).

Behavior: sets `products` to a fresh list of fresh copies of the records in
`DEFAULT_PRODUCTS`, in their original order.

### Product.filter_by_stock(stock)

Print a report of the products that are at or below a stock threshold.

Parameters:

- `stock` — the highest `stock` quantity a product may have to be printed.

Returns: nothing. The method only prints.

Behavior:

- Print one line for every product whose `stock` is **less than or equal to**
  `stock`.
- A product exactly at the threshold is included.
- Print the matching products in the order they appear in `products`.
- Print nothing at all when no product matches.
- Print nothing other than those lines: no header, no count, no labels, no
  blank lines.

Each line has exactly this format — no leading spaces, no trailing spaces:

```text
<inum> (<name>) - Stock: <stock>
```

For example, the product `A102` named `Pen Set` with `stock` `8` is printed as:

```text
A102 (Pen Set) - Stock: 8
```

The report prints `inum`, `name`, and `stock` only. The `price` field stays in
the record but is not part of this report.

## Constraints

- `stock` is a whole number.
- The stock list does not change while the report runs.
- Use the supplied dataset; do not modify `DEFAULT_PRODUCTS`.
- No file handling, no JSON, and no classes other than `Product`.

## Example

```python
report = Product()
report.filter_by_stock(15)
report.filter_by_stock(4)
```

Output

```text
A102 (Pen Set) - Stock: 8
A103 (Stapler) - Stock: 5
A105 (Calculator) - Stock: 12
```

## Explanation

The default stock list, in order, is:

| Product | stock |
|---|---|
| A101 Notebook | 20 |
| A102 Pen Set | 8 |
| A103 Stapler | 5 |
| A104 Folder | 50 |
| A105 Calculator | 12 |

The first call uses the threshold `15`. Pen Set (`8`), Stapler (`5`), and
Calculator (`12`) are at or below `15`, so all three are printed, in collection
order — the report is not sorted by stock. Notebook (`20`) and Folder (`50`)
are above `15`, so they are not printed.

The second call uses the threshold `4`. No product is at or below `4`, so
nothing is printed — not even a blank line.

A product exactly at the threshold counts: the threshold `12` includes
Calculator, because `12 <= 12`.

## Hint

1. Give `Product` an `__init__` that builds `self.products` from
   `DEFAULT_PRODUCTS`, copying every record so each object owns its own.
2. In `filter_by_stock`, walk through `self.products` one record at a time.
3. Print the line only when the record's `stock` is at or below the threshold.