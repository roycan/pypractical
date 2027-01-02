"""Unit tests for Museum Loan Display -- Family 200, Assessment 01."""

import unittest

try:
    from solution import Artwork, Display
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


class TestMuseumLoanDisplay(unittest.TestCase):

    def test_both_required_classes_exist(self):
        self.assertTrue(isinstance(Artwork, type))
        self.assertTrue(isinstance(Display, type))

    def test_positional_construction_and_attribute_types(self):
        artwork = Artwork("A-101", "Starry Study", 400)
        display = Display("East Wing")

        self.assertEqual(artwork.code, "A-101")
        self.assertEqual(artwork.title, "Starry Study")
        self.assertEqual(artwork.insured_value, 400)
        self.assertIsInstance(artwork.code, str)
        self.assertIsInstance(artwork.title, str)
        self.assertIsInstance(artwork.insured_value, int)
        self.assertEqual(display.name, "East Wing")
        self.assertIsInstance(display.name, str)
        self.assertEqual(display.artworks, [])
        self.assertIsInstance(display.artworks, list)

    def test_artwork_label_and_currency_conversion(self):
        artwork = Artwork("A-101", "Starry Study", 400)

        self.assertEqual(artwork.label(), "A-101: Starry Study")
        self.assertIsInstance(artwork.label(), str)
        self.assertEqual(artwork.value_in_currency(3), 1200)
        self.assertIsInstance(artwork.value_in_currency(3), int)
        self.assertEqual(artwork.insured_value, 400)

    def test_add_artwork_stores_identical_objects_in_order(self):
        display = Display("East Wing")
        first = Artwork("A-101", "Starry Study", 400)
        second = Artwork("A-102", "Harbour Sketch", 250)

        self.assertIsNone(display.add_artwork(first))
        display.add_artwork(second)

        self.assertEqual(len(display.artworks), 2)
        self.assertIs(display.artworks[0], first)
        self.assertIs(display.artworks[1], second)

    def test_remove_artwork_by_code_and_absent_code(self):
        display = Display("East Wing")
        first = Artwork("A-101", "Starry Study", 400)
        second = Artwork("A-102", "Harbour Sketch", 250)
        duplicate = Artwork("A-101", "Starry Copy", 100)
        display.add_artwork(first)
        display.add_artwork(second)
        display.add_artwork(duplicate)

        self.assertTrue(display.remove_artwork("A-101"))
        self.assertEqual(len(display.artworks), 2)
        self.assertIs(display.artworks[0], second)
        self.assertIs(display.artworks[1], duplicate)
        self.assertIsNot(display.artworks[0], first)
        self.assertFalse(display.remove_artwork("ZZZ"))
        self.assertEqual(len(display.artworks), 2)

    def test_list_codes_and_total_insured_value(self):
        display = Display("East Wing")
        self.assertEqual(display.list_codes(), [])
        self.assertEqual(display.total_insured_value(), 0)

        first = Artwork("A-101", "Starry Study", 400)
        second = Artwork("A-102", "Harbour Sketch", 250)
        third = Artwork("A-103", "Clay Vase", 150)
        display.add_artwork(first)
        display.add_artwork(second)
        display.add_artwork(third)

        self.assertEqual(display.list_codes(), ["A-101", "A-102", "A-103"])
        codes = display.list_codes()
        codes.append("FORGED")
        self.assertEqual(display.list_codes(), ["A-101", "A-102", "A-103"])
        self.assertEqual(len(display.artworks), 3)
        self.assertEqual(display.total_insured_value(), 800)
        self.assertTrue(display.remove_artwork("A-102"))
        self.assertEqual(display.list_codes(), ["A-101", "A-103"])
        self.assertEqual(display.total_insured_value(), 550)

    def test_same_artwork_shared_by_two_displays(self):
        first = Display("East Wing")
        second = Display("West Wing")
        shared = Artwork("A-101", "Starry Study", 400)

        first.add_artwork(shared)
        second.add_artwork(shared)

        self.assertIs(first.artworks[0], second.artworks[0])
        self.assertTrue(first.remove_artwork("A-101"))
        self.assertEqual(first.list_codes(), [])
        self.assertEqual(second.list_codes(), ["A-101"])
        self.assertIs(second.artworks[0], shared)

    def test_artwork_stays_usable_after_removal_and_displays_are_independent(self):
        first = Display("East Wing")
        second = Display("West Wing")
        artwork = Artwork("A-101", "Starry Study", 400)

        first.add_artwork(artwork)
        second.add_artwork(artwork)
        self.assertTrue(first.remove_artwork("A-101"))

        self.assertEqual(artwork.label(), "A-101: Starry Study")
        self.assertEqual(artwork.value_in_currency(2), 800)
        self.assertEqual(first.list_codes(), [])
        self.assertEqual(second.list_codes(), ["A-101"])
        self.assertIs(second.artworks[0], artwork)
        self.assertIsNot(first.artworks, second.artworks)

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
