# Cafe Sales by Category

## Story

"The Daily Grind Cafe" operates near a high school campus and sells four
beverage categories: Coffee, Milk Tea, Juice, and Water. The cafe manager
logged 20 transaction records across the week (Monday through Sunday), and
each record holds the `id` of the sale, the `day`, the `item` sold, its
`category`, the `unit_price`, and the `quantity_sold`.

The cafe's data analyst wants one number per category: how many drinks were
sold, how much money those drinks brought in, and what the average listed
price of a drink in that category is. Those three figures tell the manager
which categories to stock and promote.

The data model has been written as a specification — you write the class.

## Task

Write the `Cafe` class from the class specification below, including its
constructor `__init__(self)` and its `aggregate_sales()` method.

`starter.py` gives you the dataset and its schema. It does not give you the
class.

## Class Specification

### Cafe

A `Cafe` object holds one week of the cafe's sales records.

**Class name:** `Cafe`

**Attributes:**

- `sales` — **public** (default visibility, no leading underscore). A list of
  dictionaries. Each dictionary has exactly six fields:

| Field | Type | Meaning |
|---|---|---|
| `id` | whole number | transaction id (201–220) |
| `day` | text | day of the week |
| `item` | text | drink sold |
| `category` | text | `Coffee`, `Milk Tea`, `Juice`, or `Water` |
| `unit_price` | number | price of one drink |
| `quantity_sold` | whole number | drinks sold in that transaction |

**Constructor:** `__init__(self)` — no parameters other than `self`.

- It sets `self.sales` from the module-level `DEFAULT_SALES` that `starter.py`
  supplies.
- Each `Cafe` object must own a **fresh list containing fresh dictionary
  copies**. No two instances may share the list, and no instance may share a
  dictionary with `DEFAULT_SALES`.
- Any implementation that produces that result is acceptable; the exact
  copying expression is not graded.

`DEFAULT_SALES` is supplied and must not be modified.

## The Aggregation Contract

`aggregate_sales()` groups the records by `category` and computes three
values for each category.

**Grouping key:** `category`. Every record belongs to exactly one group.

**The three values:**

- `items_sold` — the sum of `quantity_sold` over that category's records.
- `total_revenue` — the sum of `unit_price * quantity_sold` over that
  category's records, **rounded to two decimal places**.
- `avg_unit_price` — the arithmetic mean of `unit_price` across that
  category's records, **rounded to two decimal places**.

The average is **unweighted**: it is the mean of the listed prices, one vote
per record. It is **not** total revenue divided by units sold.

**Return structure** — a nested dictionary, `category` mapped to a dictionary
with exactly these three field names:

```text
{ "<category>": {"items_sold": <whole number>,
                 "total_revenue": <number>,
                 "avg_unit_price": <number>}, ... }
```

**Category order:** the categories appear in **first-appearance order** in
`DEFAULT_SALES` — `Coffee`, `Milk Tea`, `Juice`, `Water`.

**Empty input:** if `sales` holds no records, return `{}`.

**Nothing else happens:** the method returns the dictionary, prints nothing,
does not change `self.sales`, and does not change `DEFAULT_SALES`.

## Required Methods

### Cafe.`__init__(self)`

Initialize the sales log.

Parameters: none besides `self`.

Returns: nothing (a constructor).

Behavior: sets `sales` to a fresh list of fresh copies of the records in
`DEFAULT_SALES`, in their original order.

### Cafe.aggregate_sales()

Group the records by category and compute the three aggregates.

Parameters: none besides `self`.

Returns: the nested dictionary described above. The method prints nothing.

Behavior:

- Walk the records in their current order and collect them into one group per
  `category`.
- For each group compute `items_sold`, `total_revenue` and `avg_unit_price`
  exactly as defined above, rounding the two money values to two decimals.
- Return the groups in first-appearance order.
- Return `{}` when there are no records.
- Never modify a record, `self.sales`, or `DEFAULT_SALES`.
- Print nothing at all: no table, no header, no labels, no blank lines.

## Constraints

- Only `category` decides group membership.
- All three aggregates are required — grouping alone is not the answer.
- The average is the unweighted mean of `unit_price`, never revenue divided
  by units sold.
- Use the supplied dataset; do not modify `DEFAULT_SALES`.
- No file handling, no JSON, no external data files, no statistics over the
  whole dataset, and no classes other than `Cafe`.
- No presentation table is required: the cafe manager's report is produced
  elsewhere, from the dictionary you return.

## Example

```python
report = Cafe()
print(report.aggregate_sales())
```

Output

```text
{'Coffee': {'items_sold': 235, 'total_revenue': 858.0, 'avg_unit_price': 3.66}, 'Milk Tea': {'items_sold': 270, 'total_revenue': 1172.0, 'avg_unit_price': 4.28}, 'Juice': {'items_sold': 160, 'total_revenue': 490.0, 'avg_unit_price': 3.06}, 'Water': {'items_sold': 350, 'total_revenue': 372.5, 'avg_unit_price': 1.1}}
```

## Explanation

The line above is Python's own representation of the returned dictionary —
this assessment grades what the method returns, not how a report is printed.

| Category | Records | Items sold | Total revenue | Average unit price |
|---|---:|---:|---:|---:|
| Coffee | 5 | 235 | 858.00 | 3.66 |
| Milk Tea | 5 | 270 | 1172.00 | 4.28 |
| Juice | 5 | 160 | 490.00 | 3.06 |
| Water | 5 | 350 | 372.50 | 1.10 |

The five Water records are not next to each other in the dataset (ids 204,
208, 215, 219, 220), so grouping has to collect them from wherever they
appear — the categories come out in the order they are first met: Coffee,
Milk Tea, Juice, Water.

Coffee's average is `(3.50 + 2.80 + 4.00 + 3.80 + 4.20) / 5 = 18.30 / 5 =
3.66`. Dividing revenue by units would give `858 / 235 = 3.65`, which is a
different number and a different question — the average here is unweighted.

Water's average is `1.10` even though four of its five records are priced at
`1.00`, because the fifth record costs `1.50`.

Nothing is printed by the method itself, and the sales records are left
exactly as they were.

## Hint

1. Give `Cafe` an `__init__` that builds `self.sales` from `DEFAULT_SALES`,
   copying every record so each object owns its own.
2. In `aggregate_sales`, first build a dictionary that maps each `category`
   to the list of records in that category — a `dict` entry created on first
   sight of the key keeps the first-appearance order for free.
3. Then walk that dictionary once and build the result dictionary with the
   three field names exactly as published.
4. Round only `total_revenue` and `avg_unit_price`, and only after the sums
   and the division are done.
5. Return the result dictionary; do not print it.