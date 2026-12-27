"""Unit tests for Cookie Order -- Family 180, Assessment 01."""

import unittest

try:
    from solution import Cookie, Order
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


class TestCookieOrder(unittest.TestCase):

    def test_both_required_classes_exist(self):
        self.assertTrue(isinstance(Cookie, type))
        self.assertTrue(isinstance(Order, type))

    def test_positional_construction_matches_the_diagram(self):
        cookie = Cookie("Choco Chip", 12.5)
        order = Order("Ada")

        self.assertEqual(cookie.flavor, "Choco Chip")
        self.assertEqual(cookie.price, 12.5)
        self.assertEqual(order.buyer, "Ada")

    def test_attributes_start_with_the_published_values(self):
        cookie = Cookie("Oatmeal Raisin", 10.0)
        first = Order("Ada")
        second = Order("Bea")

        self.assertEqual(cookie.flavor, "Oatmeal Raisin")
        self.assertEqual(cookie.price, 10.0)
        self.assertEqual(first.cookies, [])
        self.assertEqual(second.cookies, [])
        self.assertIsNot(first.cookies, second.cookies)

    def test_attribute_value_types_match_the_diagram(self):
        cookie = Cookie("Choco Chip", 12.5)
        order = Order("Ada")

        self.assertIsInstance(cookie.flavor, str)
        self.assertIsInstance(cookie.price, float)
        self.assertIsInstance(order.buyer, str)
        self.assertIsInstance(order.cookies, list)

    def test_required_methods_exist_and_accept_their_arguments(self):
        cookie = Cookie("Choco Chip", 12.5)
        order = Order("Ada")

        self.assertTrue(hasattr(cookie, "describe"))
        self.assertTrue(callable(cookie.describe))
        self.assertTrue(hasattr(order, "add_cookie"))
        self.assertTrue(callable(order.add_cookie))
        self.assertTrue(hasattr(order, "total"))
        self.assertTrue(callable(order.total))

        self.assertEqual(order.total(), 0.0)
        self.assertIsNone(order.add_cookie(cookie))
        self.assertIsInstance(cookie.describe(), str)

    def test_describe_returns_the_published_label(self):
        self.assertEqual(Cookie("Choco Chip", 12.5).describe(),
                         "Choco Chip costs 12.5")
        self.assertEqual(Cookie("Oatmeal Raisin", 10.0).describe(),
                         "Oatmeal Raisin costs 10.0")
        self.assertEqual(Cookie("Sugar Cookie", 8.0).describe(),
                         "Sugar Cookie costs 8.0")

    def test_add_cookie_stores_the_same_cookie_object(self):
        order = Order("Ada")
        first = Cookie("Choco Chip", 12.5)
        second = Cookie("Oatmeal Raisin", 10.0)

        order.add_cookie(first)
        order.add_cookie(second)

        self.assertEqual(len(order.cookies), 2)
        self.assertIs(order.cookies[0], first)
        self.assertIs(order.cookies[1], second)

    def test_total_sums_every_cookie_in_the_order(self):
        order = Order("Ada")
        order.add_cookie(Cookie("Choco Chip", 12.5))
        order.add_cookie(Cookie("Oatmeal Raisin", 10.0))
        order.add_cookie(Cookie("Sugar Cookie", 8.0))

        self.assertEqual(order.total(), 30.5)

        # Published rule, unpublished input: an order nobody added to.
        empty = Order("Bea")
        self.assertEqual(empty.total(), 0.0)

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
