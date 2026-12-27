"""Unit tests for Cafe Sales by Category -- Family 160, Assessment 01."""

import contextlib
import io
import unittest

try:
    from solution import Cafe, DEFAULT_SALES
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


class TestCafeSalesByCategory(unittest.TestCase):

    def test_each_instance_owns_its_collection(self):
        first = Cafe()
        second = Cafe()

        self.assertIsNot(first.sales, second.sales)
        self.assertEqual(len(first.sales), len(second.sales))
        for own_record, other_record in zip(first.sales, second.sales):
            self.assertIsNot(own_record, other_record)

        self.assertIsNot(first.sales, DEFAULT_SALES)
        self.assertIsNot(second.sales, DEFAULT_SALES)
        for own_record, default_record in zip(first.sales, DEFAULT_SALES):
            self.assertIsNot(own_record, default_record)

        self.assertEqual(first.sales, DEFAULT_SALES)
        self.assertEqual(second.sales, DEFAULT_SALES)

        # The published seed itself must survive untouched: 20 records in
        # their original order, each with exactly the six published fields.
        # Aggregation is not allowed to write into DEFAULT_SALES.
        self.assertEqual(len(DEFAULT_SALES), 20)
        self.assertEqual([record["id"] for record in DEFAULT_SALES],
                         list(range(201, 221)))
        for record in DEFAULT_SALES:
            self.assertEqual(sorted(record),
                             ["category", "day", "id", "item",
                              "quantity_sold", "unit_price"])

    def test_all_four_categories_are_present(self):
        report = Cafe()
        self.assertEqual(sorted(report.aggregate_sales().keys()),
                         ["Coffee", "Juice", "Milk Tea", "Water"])

    def test_items_sold_per_category(self):
        result = Cafe().aggregate_sales()
        self.assertEqual({cat: data["items_sold"] for cat, data in result.items()},
                         {"Coffee": 235, "Milk Tea": 270, "Juice": 160, "Water": 350})

    def test_total_revenue_per_category(self):
        result = Cafe().aggregate_sales()
        self.assertEqual({cat: data["total_revenue"] for cat, data in result.items()},
                         {"Coffee": 858.0, "Milk Tea": 1172.0,
                          "Juice": 490.0, "Water": 372.5})

    def test_avg_unit_price_per_category(self):
        result = Cafe().aggregate_sales()
        self.assertEqual({cat: data["avg_unit_price"] for cat, data in result.items()},
                         {"Coffee": 3.66, "Milk Tea": 4.28,
                          "Juice": 3.06, "Water": 1.1})

    def test_category_order_follows_first_appearance(self):
        result = Cafe().aggregate_sales()
        self.assertEqual(list(result.keys()),
                         ["Coffee", "Milk Tea", "Juice", "Water"])

    def test_single_record_category_produces_correct_aggregates(self):
        report = Cafe()
        report.sales = [
            {"id": 901, "day": "Monday", "item": "Espresso", "category": "Coffee",
             "unit_price": 2.50, "quantity_sold": 12},
            {"id": 902, "day": "Monday", "item": "Tap Water", "category": "Water",
             "unit_price": 0.50, "quantity_sold": 3},
            {"id": 903, "day": "Tuesday", "item": "Latte", "category": "Coffee",
             "unit_price": 3.00, "quantity_sold": 7},
        ]
        before = [dict(record) for record in report.sales]
        result = report.aggregate_sales()
        self.assertEqual(result["Water"],
                         {"items_sold": 3, "total_revenue": 1.5, "avg_unit_price": 0.5})
        self.assertEqual(result["Coffee"],
                         {"items_sold": 19, "total_revenue": 51.0, "avg_unit_price": 2.75})
        self.assertEqual(report.sales, before)

    def test_empty_collection_returns_empty_dict(self):
        report = Cafe()
        report.sales = []
        self.assertEqual(report.aggregate_sales(), {})

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()