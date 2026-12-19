"""Unit tests for Thermostat -- Family 190, Assessment 01."""

import contextlib
import io
import unittest

try:
    from solution import Thermostat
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


class TestThermostat(unittest.TestCase):

    # --- Basic ---

    def test_initial_valid_construction(self):
        hall = Thermostat("Hall", 20)

        self.assertEqual(hall.location, "Hall")
        self.assertEqual(hall.temperature, 20)

    def test_initial_invalid_uses_default_and_warns(self):
        guest, output = _capture(lambda: Thermostat("Guest Room", 99))

        self.assertEqual(guest.temperature, 22)
        self.assertEqual(output,
                         "Invalid temperature 99. Staying at 22.\n")

    # --- Typical ---

    def test_set_temperature_accepts_a_valid_value(self):
        hall = Thermostat("Hall", 20)
        result, output = _capture(lambda: hall.set_temperature(30))

        self.assertIsNone(result)
        self.assertEqual(output, "")
        self.assertEqual(hall.temperature, 30)

    # --- Boundary ---

    def test_boundary_values_are_accepted(self):
        low = Thermostat("Lab", 10)
        high = Thermostat("Lab", 35)

        self.assertEqual(low.temperature, 10)
        self.assertEqual(high.temperature, 35)

        low.set_temperature(35)
        self.assertEqual(low.temperature, 35)

    def test_below_range_is_refused_with_warning(self):
        hall = Thermostat("Hall", 20)
        _, output = _capture(lambda: hall.set_temperature(9))

        self.assertEqual(hall.temperature, 20)
        self.assertEqual(output, "Invalid temperature 9. Staying at 20.\n")

    def test_above_range_is_refused_with_warning(self):
        hall = Thermostat("Hall", 20)
        _, output = _capture(lambda: hall.set_temperature(36))

        self.assertEqual(hall.temperature, 20)
        self.assertEqual(output, "Invalid temperature 36. Staying at 20.\n")

    # --- Hidden ---

    def test_warning_names_the_temperature_being_kept(self):
        hall = Thermostat("Hall", 31)
        _, output = _capture(lambda: hall.set_temperature(50))

        self.assertEqual(output, "Invalid temperature 50. Staying at 31.\n")
        self.assertEqual(hall.temperature, 31)

    def test_temperature_property_is_read_only(self):
        hall = Thermostat("Hall", 20)

        with self.assertRaises(AttributeError):
            hall.temperature = 30
        self.assertEqual(hall.temperature, 20)


# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
