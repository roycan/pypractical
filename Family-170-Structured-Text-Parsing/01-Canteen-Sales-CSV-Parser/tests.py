"""Unit tests for Canteen Sales CSV Parser -- Family 170, Assessment 01."""

import contextlib
import io
import unittest

try:
    from solution import parse_sales, DEFAULT_CSV_TEXT
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


EXPECTED_RECORDS = [
    {"item": "Water", "quantity": 4, "price": 15.0},
    {"item": "Sandwich", "quantity": 3, "price": 35.0},
    {"item": "Banana", "quantity": 5, "price": 12.0},
    {"item": "Chocolate Bar", "quantity": 2, "price": 20.0},
    {"item": "Water", "quantity": 5, "price": 15.0},
    {"item": "Apple", "quantity": 4, "price": 15.0},
    {"item": "Banana", "quantity": 2, "price": 12.0},
    {"item": "Chocolate Bar", "quantity": 9, "price": 20.0},
    {"item": "Sandwich", "quantity": 10, "price": 35.0},
    {"item": "Muffin", "quantity": 1, "price": 30.0},
    {"item": "Water", "quantity": 2, "price": 15.0},
    {"item": "Apple", "quantity": 4, "price": 15.0},
    {"item": "Fried Rice", "quantity": 10, "price": 45.0},
    {"item": "Water", "quantity": 9, "price": 15.0},
    {"item": "Apple", "quantity": 9, "price": 15.0},
    {"item": "Muffin", "quantity": 4, "price": 30.0},
    {"item": "Biscuit", "quantity": 10, "price": 10.0},
    {"item": "Orange Juice", "quantity": 1, "price": 25.0},
    {"item": "Boiled Egg", "quantity": 3, "price": 10.0},
    {"item": "Chips", "quantity": 7, "price": 18.0},
]

# EXPECTED_RECORDS was computed from the starter's DEFAULT_CSV_TEXT with an
# independent character-by-character CSV scanner (see teacher_notes.md), not
# from solution.py.


class TestCanteenSalesCsvParser(unittest.TestCase):

    # --- Basic ---

    def test_default_dataset_returns_twenty_records(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            records = parse_sales(DEFAULT_CSV_TEXT)
        # Correct number of records: the shipped dataset has 20 of them.
        self.assertEqual(len(records), 20)
        # The contract says to return the result, not print it.
        self.assertEqual(buffer.getvalue(), "")
        # The dataset itself is left alone: header line first, 21 lines in all.
        lines = DEFAULT_CSV_TEXT.splitlines()
        self.assertEqual(lines[0], "item,quantity,price")
        self.assertEqual(len(lines), 21)

    def test_record_values_match_the_dataset(self):
        records = parse_sales(DEFAULT_CSV_TEXT)
        # Every field of all 20 records, in input order: item, quantity and
        # price of each record, against values established independently of
        # solution.py (see teacher_notes.md). Repeats are part of the table,
        # so a deduplicated or reordered answer fails here too.
        self.assertEqual(records, EXPECTED_RECORDS)

    def test_field_types_are_converted(self):
        records = parse_sales(DEFAULT_CSV_TEXT)
        self.assertTrue(records)
        for record in records:
            self.assertEqual(list(record.keys()), ["item", "quantity", "price"])
            self.assertIsInstance(record["item"], str)
            self.assertIsInstance(record["quantity"], int)
            self.assertIsInstance(record["price"], float)

    # --- Typical ---

    def test_input_order_is_preserved(self):
        records = parse_sales(DEFAULT_CSV_TEXT)
        expected_items = [
            "Water", "Sandwich", "Banana", "Chocolate Bar", "Water",
            "Apple", "Banana", "Chocolate Bar", "Sandwich", "Muffin",
            "Water", "Apple", "Fried Rice", "Water", "Apple",
            "Muffin", "Biscuit", "Orange Juice", "Boiled Egg", "Chips",
        ]
        self.assertEqual([record["item"] for record in records], expected_items)

    # --- Mixed / fixtures ---

    def test_quoted_field_with_comma_stays_one_value(self):
        csv_text = 'item,quantity,price\n"Chocolate Bar, large",2,20\nWater,4,15\n'
        records = parse_sales(csv_text)
        self.assertEqual(records, [
            {"item": "Chocolate Bar, large", "quantity": 2, "price": 20.0},
            {"item": "Water", "quantity": 4, "price": 15.0},
        ])

    def test_blank_lines_are_ignored(self):
        csv_text = "item,quantity,price\nWater,4,15\n\n\nBanana,5,12\n"
        records = parse_sales(csv_text)
        self.assertEqual(len(records), 2)
        self.assertEqual([record["item"] for record in records], ["Water", "Banana"])

    def test_text_without_trailing_newline(self):
        csv_text = "item,quantity,price\nWater,4,15\nBanana,5,12"
        records = parse_sales(csv_text)
        self.assertEqual(records, [
            {"item": "Water", "quantity": 4, "price": 15.0},
            {"item": "Banana", "quantity": 5, "price": 12.0},
        ])

    # --- Hidden ---

    def test_header_only_input_returns_empty_list(self):
        self.assertEqual(parse_sales("item,quantity,price"), [])
        self.assertEqual(parse_sales("item,quantity,price\n"), [])


# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
