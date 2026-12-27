"""Canteen Sales CSV Parser -- Family 170, Assessment 01 (solution)."""

import csv
import io

# The canteen sales dataset as CSV text: one header line, then one line per
# record. Fields: item (text), quantity (whole number), price (cost of one unit).
DEFAULT_CSV_TEXT = """item,quantity,price
Water,4,15
Sandwich,3,35
Banana,5,12
Chocolate Bar,2,20
Water,5,15
Apple,4,15
Banana,2,12
Chocolate Bar,9,20
Sandwich,10,35
Muffin,1,30
Water,2,15
Apple,4,15
Fried Rice,10,45
Water,9,15
Apple,9,15
Muffin,4,30
Biscuit,10,10
Orange Juice,1,25
Boiled Egg,3,10
Chips,7,18"""


def parse_sales(csv_text):
    """Parse CSV text into a list of typed sale records.

    Args:
        csv_text (str): CSV text whose first line is the header
            item,quantity,price.

    Returns:
        list[dict]: One dictionary per record, in input order, with the
            fields item (str), quantity (int) and price (float).
    """
    records = []
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        records.append({
            "item": row["item"],
            "quantity": int(row["quantity"]),
            "price": float(row["price"]),
        })
    return records


if __name__ == "__main__":
    sample = "item,quantity,price\nWater,4,15\nBanana,5,12"
    print(parse_sales(sample))
