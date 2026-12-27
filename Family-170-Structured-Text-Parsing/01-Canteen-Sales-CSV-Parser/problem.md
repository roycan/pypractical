# Canteen Sales CSV Parser

## Story

The school canteen records every sale as one line of CSV text. The first line
names the columns, and every line after it is one sale.

```text
item,quantity,price
Water,4,15
Sandwich,3,35
Banana,5,12
```

The canteen manager keeps the records in a single string of text called
`DEFAULT_CSV_TEXT`. That string already holds all 20 sales of the day, in the
order they were recorded. Repeated items are normal: Water was sold four
separate times.

Your job is to turn that text into data Python can work with.

## Task

Write a function named `parse_sales(csv_text)`.

The function receives one string of CSV text and returns one dictionary per
record, in the order the records appear in the text. It converts the numbers
to real numbers as it goes, so the caller never has to convert them again.

## Function Specification

### Parameters

- `csv_text` (string)
  - A block of CSV text. The first line is the header
    `item,quantity,price`. Every line after it is one record.

### Returns

- Returns a list of dictionaries.
  - One dictionary per record, in input order.
  - Each dictionary has exactly three fields, in this order:
    `item` (string), `quantity` (whole number), `price` (number with a
    decimal point).
  - Returns an empty list when the text holds nothing but a header line.

## Constraints

- The header line is always `item,quantity,price`.
- Every record line holds three values separated by commas.
- An `item` may be wrapped in double quotes when it contains a comma, for
  example `"Chocolate Bar, large"`. The quotes are not part of the value.
- Blank lines are ignored. They are not records.
- The data is otherwise well formed: no record is missing a value and no
  record has an extra one, so you do not need to handle those cases.
- No field contains a line break.
- Return the list. Do not print it.
- Do not add up quantities or prices. Totals and averages are not part of
  this task.
- Do not open files and do not use any data other than the text you are
  given.

## Example

```python
csv_text = "item,quantity,price\nWater,4,15\nBanana,5,12"

print(parse_sales(csv_text))
```

Output

```text
[{'item': 'Water', 'quantity': 4, 'price': 15.0}, {'item': 'Banana', 'quantity': 5, 'price': 12.0}]
```

## Explanation

The first line of the text is the header, so it names the three fields of
every record: `item`, `quantity`, and `price`. It is not a record itself.

Each line after the header becomes one dictionary. The text `"4"` becomes
the whole number `4`, and the text `"15"` becomes the number `15.0`, because
`price` keeps a decimal point even when the money is whole.

The dictionaries come back in the same order as the lines: Water first,
Banana second. Nothing is sorted, merged, or removed, so the four Water
records would all stay.

## Hint

Work through the text one line at a time:

1. Skip the header line.
2. Skip any blank line.
3. Split the remaining line into its three values.
4. Convert `quantity` to a whole number and `price` to a number with a
   decimal point.
5. Build the dictionary and add it to the list you will return.
