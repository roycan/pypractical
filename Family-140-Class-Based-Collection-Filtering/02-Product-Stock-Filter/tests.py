"""Unit tests for Product Stock Filter -- Family 140, Assessment 02."""

import contextlib
import io
import unittest

try:
    from solution import Product, DEFAULT_PRODUCTS
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


def _report_output(report, stock):
    """Run report.filter_by_stock(stock) while capturing stdout.

    Args:
        report (Product): The stock list to report on.
        stock (int): The threshold passed to the method.

    Returns:
        str: Everything the method printed, exactly as printed.
    """
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        report.filter_by_stock(stock)
    return buffer.getvalue()


class TestProductStockFilter(unittest.TestCase):

    # --- Collection ownership ---

    def test_each_instance_owns_its_collection(self):
        first = Product()
        second = Product()

        # The two instances must not share the list.
        self.assertIsNot(first.products, second.products)

        # ... nor any individual record.
        self.assertEqual(len(first.products), len(second.products))
        for own_record, other_record in zip(first.products,
                                            second.products):
            self.assertIsNot(own_record, other_record)

        # ... nor a record or the list held by the module-level defaults.
        self.assertIsNot(first.products, DEFAULT_PRODUCTS)
        self.assertIsNot(second.products, DEFAULT_PRODUCTS)
        for own_record, default_record in zip(first.products,
                                              DEFAULT_PRODUCTS):
            self.assertIsNot(own_record, default_record)

        # Both stock lists still hold the full default collection, in order.
        self.assertEqual(first.products, DEFAULT_PRODUCTS)
        self.assertEqual(second.products, DEFAULT_PRODUCTS)

    # --- Products at or below the threshold ---

    def test_at_or_below_threshold_are_displayed(self):
        report = Product()
        expected = ("A102 (Pen Set) - Stock: 8\n"
                    "A103 (Stapler) - Stock: 5\n"
                    "A105 (Calculator) - Stock: 12\n")
        self.assertEqual(_report_output(report, 15), expected)

    def test_at_threshold_is_displayed(self):
        report = Product()
        output = _report_output(report, 12)
        self.assertIn("A105 (Calculator) - Stock: 12\n", output)

    def test_only_matching_product_is_printed(self):
        report = Product()
        expected = "A103 (Stapler) - Stock: 5\n"
        self.assertEqual(_report_output(report, 5), expected)

    # --- Products above the threshold ---

    def test_above_threshold_is_not_displayed(self):
        report = Product()
        output = _report_output(report, 8)
        self.assertNotIn("Notebook", output)
        self.assertNotIn("Folder", output)

    # --- Order ---

    def test_order_matches_collection_order(self):
        report = Product()
        expected = ("A101 (Notebook) - Stock: 20\n"
                    "A102 (Pen Set) - Stock: 8\n"
                    "A103 (Stapler) - Stock: 5\n"
                    "A104 (Folder) - Stock: 50\n"
                    "A105 (Calculator) - Stock: 12\n")
        self.assertEqual(_report_output(report, 50), expected)

    # --- No match ---

    def test_no_matching_product_prints_nothing(self):
        report = Product()
        self.assertEqual(_report_output(report, 4), "")

    # --- Hidden ---

    def test_threshold_between_stock_values(self):
        report = Product()
        expected = ("A102 (Pen Set) - Stock: 8\n"
                    "A103 (Stapler) - Stock: 5\n")
        self.assertEqual(_report_output(report, 10), expected)

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()