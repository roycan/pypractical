"""Unit tests for City Commute -- Family 190, Assessment 03."""

import contextlib
import io
import unittest

try:
    from solution import Jeepney, Tricycle, Bicycle, commute, main
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


def _capture(action):
    """Run action while capturing everything it prints.

    Args:
        action: A zero-argument callable to run.

    Returns:
        tuple: What action returned, and everything it printed.
    """
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        result = action()
    return result, buffer.getvalue()


class TestCityCommute(unittest.TestCase):

    # --- Basic ---

    def test_jeepney_commutes(self):
        _, output = _capture(lambda: commute(Jeepney("Manny")))

        self.assertEqual(output, "Manny drives the jeepney.\n")

    def test_tricycle_commutes(self):
        _, output = _capture(lambda: commute(Tricycle("Nena")))

        self.assertEqual(output, "Nena drives the tricycle.\n")

    def test_bicycle_commutes(self):
        _, output = _capture(lambda: commute(Bicycle("Bok")))

        self.assertEqual(output, "Bok pedals the bicycle.\n")

    # --- Typical ---

    def test_main_prints_the_manifest_in_order(self):
        _, output = _capture(main)

        self.assertEqual(
            output,
            "Manny drives the jeepney.\n"
            "Nena drives the tricycle.\n"
            "Bok pedals the bicycle.\n")

    def test_main_returns_nothing(self):
        result, _ = _capture(main)

        self.assertIsNone(result)

    def test_commute_works_with_any_travel_object(self):
        # The published contract: commute() relies on travel(), not on the
        # object's class. Scooter is not one of the three supplied classes.
        class Scooter:
            def travel(self):
                print("Zed zooms the scooter.")

        _, output = _capture(lambda: commute(Scooter()))

        self.assertEqual(output, "Zed zooms the scooter.\n")

    # --- Published structure ---

    def test_the_three_classes_share_no_parent(self):
        # Published in problem.md: each class is defined on its own.
        self.assertEqual(Jeepney.__bases__, (object,))
        self.assertEqual(Tricycle.__bases__, (object,))
        self.assertEqual(Bicycle.__bases__, (object,))

    # --- Hidden ---

    def test_second_driver_gets_its_own_line(self):
        _, output = _capture(lambda: commute(Jeepney("Lito")))

        self.assertEqual(output, "Lito drives the jeepney.\n")


# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
