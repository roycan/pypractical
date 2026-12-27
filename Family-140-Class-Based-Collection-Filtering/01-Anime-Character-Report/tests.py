"""Unit tests for Anime Character Report -- Family 140, Assessment 01."""

import contextlib
import io
import unittest

try:
    from solution import Anime, DEFAULT_CHARACTERS
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


def _report_output(anime, power_level):
    """Run anime.show_characters(power_level) while capturing stdout.

    Args:
        anime (Anime): The roster to report on.
        power_level (int): The threshold passed to the method.

    Returns:
        str: Everything the method printed, exactly as printed.
    """
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        anime.show_characters(power_level)
    return buffer.getvalue()


class TestAnimeCharacterReport(unittest.TestCase):

    # --- Collection ownership ---

    def test_each_instance_owns_its_collection(self):
        first = Anime()
        second = Anime()

        # The two instances must not share the list.
        self.assertIsNot(first.characters, second.characters)

        # ... nor any individual record.
        self.assertEqual(len(first.characters), len(second.characters))
        for own_record, other_record in zip(first.characters,
                                            second.characters):
            self.assertIsNot(own_record, other_record)

        # ... nor a record or the list held by the module-level defaults.
        self.assertIsNot(first.characters, DEFAULT_CHARACTERS)
        self.assertIsNot(second.characters, DEFAULT_CHARACTERS)
        for own_record, default_record in zip(first.characters,
                                              DEFAULT_CHARACTERS):
            self.assertIsNot(own_record, default_record)

        # Both rosters still hold the full default collection, in order.
        self.assertEqual(first.characters, DEFAULT_CHARACTERS)
        self.assertEqual(second.characters, DEFAULT_CHARACTERS)

    # --- Characters at or above the threshold ---

    def test_above_threshold_are_displayed(self):
        anime = Anime()
        expected = "Naruto Uzumaki: 95\nGoku: 100\n"
        self.assertEqual(_report_output(anime, 90), expected)

    def test_at_threshold_is_displayed(self):
        anime = Anime()
        output = _report_output(anime, 75)
        self.assertIn("Sailor Moon: 75\n", output)

    def test_only_matching_character_is_printed(self):
        anime = Anime()
        expected = "Goku: 100\n"
        self.assertEqual(_report_output(anime, 100), expected)

    # --- Characters below the threshold ---

    def test_below_threshold_is_not_displayed(self):
        anime = Anime()
        output = _report_output(anime, 76)
        self.assertNotIn("Sailor Moon", output)

    # --- Order ---

    def test_order_matches_roster_order(self):
        anime = Anime()
        expected = "Naruto Uzumaki: 95\nSailor Moon: 75\nGoku: 100\n"
        self.assertEqual(_report_output(anime, 75), expected)

    # --- No match ---

    def test_no_matching_character_prints_nothing(self):
        anime = Anime()
        self.assertEqual(_report_output(anime, 101), "")

    # --- Hidden ---

    def test_threshold_between_characters(self):
        anime = Anime()
        expected = "Goku: 100\n"
        self.assertEqual(_report_output(anime, 96), expected)

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
