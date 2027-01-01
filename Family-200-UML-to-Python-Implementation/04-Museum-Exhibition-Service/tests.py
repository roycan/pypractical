"""Unit tests for Museum Exhibition Service -- Family 200, Assessment 04."""

import unittest

try:
    from solution import (
        CollectionItem, Curator, DisplayCase, Exhibition,
        Gallery, Painting, Sculpture, ThresholdPolicy,
    )
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


class TestMuseumExhibitionService(unittest.TestCase):

    def test_all_eight_classes_exist(self):
        for cls in (CollectionItem, Painting, Sculpture, Exhibition,
                    DisplayCase, Gallery, Curator, ThresholdPolicy):
            self.assertTrue(isinstance(cls, type))

    def test_inheritance_hierarchy_and_inherited_summary(self):
        self.assertTrue(issubclass(Painting, CollectionItem))
        self.assertTrue(issubclass(Sculpture, CollectionItem))
        self.assertIs(Painting.summary, CollectionItem.summary)
        self.assertIs(Sculpture.summary, CollectionItem.summary)

        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        self.assertIsInstance(painting, CollectionItem)
        self.assertEqual(painting._code, "P-101")
        self.assertEqual(painting._title, "Harbour Dawn")
        self.assertEqual(painting._condition, 3)
        self.assertEqual(painting.summary(), "P-101 | Harbour Dawn | condition 3")

    def test_child_detail_methods_use_inherited_state(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        sculpture = Sculpture("S-201", "Stone Heron", 4, 12)

        self.assertEqual(painting._medium, "oil")
        self.assertEqual(sculpture._weight_kg, 12)
        self.assertEqual(painting.detail(),
                         "P-101 | Harbour Dawn | condition 3 | oil")
        self.assertEqual(sculpture.detail(),
                         "S-201 | Stone Heron | condition 4 | 12kg")

    def test_aggregation_exhibition_holds_identical_external_items(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        exhibition = Exhibition("Spring")

        self.assertEqual(exhibition.name, "Spring")
        self.assertEqual(exhibition.items, [])
        self.assertIsNone(exhibition.add_item(painting))
        self.assertEqual(len(exhibition.items), 1)
        self.assertIs(exhibition.items[0], painting)
        self.assertIs(exhibition.find("P-101"), painting)
        self.assertIsNone(exhibition.find("MISSING"))

    def test_same_item_shared_between_two_exhibitions(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        first = Exhibition("Spring")
        second = Exhibition("Summer")

        first.add_item(painting)
        second.add_item(painting)
        self.assertIs(first.items[0], second.items[0])
        self.assertIsNone(second.find("UNLISTED"))
        self.assertIs(first.find("P-101"), painting)
        self.assertIs(second.find("P-101"), painting)

    def test_gallery_creates_its_own_cases_with_no_shared_state(self):
        first = Gallery("Main Hall", 2, 3)
        second = Gallery("East Hall", 2, 3)

        self.assertEqual(first.name, "Main Hall")
        self.assertEqual(len(first.cases), 2)
        for case in first.cases:
            self.assertIsInstance(case, DisplayCase)
            self.assertEqual(case.capacity, 3)
        self.assertIsNot(first.cases[0], first.cases[1])
        for index in range(2):
            self.assertIsNot(first.cases[index], second.cases[index])
            self.assertIsNot(first.cases[index].items, second.cases[index].items)

    def test_display_case_capacity_and_identity(self):
        case = DisplayCase(1)
        first = Painting("P-101", "Harbour Dawn", 3, "oil")
        second = Sculpture("S-201", "Stone Heron", 4, 12)

        self.assertEqual(case.codes(), [])
        self.assertTrue(case.accept(first))
        self.assertEqual(len(case.items), 1)
        self.assertIs(case.items[0], first)
        self.assertEqual(case.codes(), ["P-101"])
        self.assertFalse(case.accept(second))
        self.assertEqual(case.codes(), ["P-101"])
        self.assertIs(case.items[0], first)
        self.assertIsNot(case.items, DisplayCase(1).items)

    def test_policy_is_used_and_changes_decision(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        strict = ThresholdPolicy(5)
        lenient = ThresholdPolicy(2)

        self.assertEqual(strict.threshold, 5)
        self.assertFalse(strict.is_display_ready(painting))
        self.assertTrue(lenient.is_display_ready(painting))

        class ApprovalDouble:
            def __init__(self):
                self.calls = []

            def is_display_ready(self, item):
                self.calls.append(item)
                return False

        double = ApprovalDouble()
        exhibition = Exhibition("Spring")
        exhibition.add_item(painting)
        gallery = Gallery("Main Hall", 1, 1)
        curator = Curator("Ada")

        self.assertFalse(curator.stage(gallery, 0, exhibition, "P-101", double))
        self.assertEqual(double.calls, [painting])

    def test_policy_not_stored_as_permanent_relationship(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        exhibition = Exhibition("Spring")
        exhibition.add_item(painting)
        gallery = Gallery("Main Hall", 1, 2)
        curator = Curator("Ada")
        strict = ThresholdPolicy(5)
        lenient = ThresholdPolicy(2)

        curator.stage(gallery, 0, exhibition, "P-101", strict)
        curator.stage(gallery, 0, exhibition, "P-101", lenient)

        self.assertFalse(any(v is strict or v is lenient
                             for v in curator.__dict__.values()))
        self.assertFalse(any(v is gallery or v is exhibition
                             for v in curator.__dict__.values()))
        self.assertFalse(any(v is strict or v is lenient
                             for v in gallery.__dict__.values()))
        self.assertFalse(any(v is strict or v is lenient
                             for v in exhibition.__dict__.values()))

    def test_stage_full_integration_success_path(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        exhibition = Exhibition("Spring")
        exhibition.add_item(painting)
        gallery = Gallery("Main Hall", 1, 2)
        curator = Curator("Ada")

        class ApprovalDouble:
            def __init__(self):
                self.calls = []

            def is_display_ready(self, item):
                self.calls.append(item)
                return True

        policy = ApprovalDouble()
        self.assertEqual(curator.name, "Ada")
        self.assertEqual(curator.staged_count, 0)
        self.assertTrue(curator.stage(gallery, 0, exhibition, "P-101", policy))
        self.assertEqual(policy.calls, [painting])
        self.assertEqual(curator.staged_count, 1)
        self.assertEqual(gallery.case_codes(0), ["P-101"])
        self.assertIs(gallery.cases[0].items[0], painting)
        self.assertIs(exhibition.find("P-101"), painting)
        self.assertFalse(any(v is policy for v in curator.__dict__.values()))

    def test_stage_rejected_by_policy_leaves_gallery_untouched(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        exhibition = Exhibition("Spring")
        exhibition.add_item(painting)
        gallery = Gallery("Main Hall", 1, 2)
        curator = Curator("Ada")
        strict = ThresholdPolicy(4)

        self.assertFalse(curator.stage(gallery, 0, exhibition, "P-101", strict))
        self.assertEqual(curator.staged_count, 0)
        self.assertEqual(gallery.cases[0].codes(), [])
        self.assertEqual(gallery.case_codes(0), [])
        self.assertIs(exhibition.find("P-101"), painting)
        self.assertFalse(any(v is strict for v in curator.__dict__.values()))

    def test_stage_missing_code_or_full_case_returns_false(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        exhibition = Exhibition("Spring")
        exhibition.add_item(painting)
        gallery = Gallery("Main Hall", 1, 1)
        curator = Curator("Ada")
        policy = ThresholdPolicy(2)

        self.assertFalse(curator.stage(gallery, 0, exhibition, "UNKNOWN", policy))
        self.assertEqual(curator.staged_count, 0)
        self.assertTrue(curator.stage(gallery, 0, exhibition, "P-101", policy))
        self.assertEqual(curator.staged_count, 1)
        self.assertFalse(curator.stage(gallery, 0, exhibition, "P-101", policy))
        self.assertEqual(curator.staged_count, 1)
        self.assertEqual(gallery.case_codes(0), ["P-101"])

    def test_two_curators_and_two_galleries_are_independent(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        exhibition = Exhibition("Spring")
        exhibition.add_item(painting)
        first_gallery = Gallery("Main Hall", 1, 2)
        second_gallery = Gallery("East Hall", 1, 2)
        first_curator = Curator("Ada")
        second_curator = Curator("Bea")
        policy = ThresholdPolicy(2)

        self.assertTrue(first_curator.stage(
            first_gallery, 0, exhibition, "P-101", policy))
        self.assertEqual(first_curator.staged_count, 1)
        self.assertEqual(first_gallery.case_codes(0), ["P-101"])
        self.assertEqual(second_curator.staged_count, 0)
        self.assertEqual(second_gallery.case_codes(0), [])
        self.assertEqual(second_gallery.cases[0].items, [])

    def test_shared_item_remains_usable_after_staging_in_another_exhibition(self):
        painting = Painting("P-101", "Harbour Dawn", 3, "oil")
        first_exhibition = Exhibition("Spring")
        second_exhibition = Exhibition("Summer")
        first_exhibition.add_item(painting)
        second_exhibition.add_item(painting)
        first_gallery = Gallery("Main Hall", 1, 2)
        second_gallery = Gallery("East Hall", 1, 2)
        first_curator = Curator("Ada")
        second_curator = Curator("Bea")
        policy = ThresholdPolicy(2)

        self.assertTrue(first_curator.stage(
            first_gallery, 0, first_exhibition, "P-101", policy))
        self.assertIs(second_exhibition.find("P-101"), painting)
        self.assertEqual(painting.detail(),
                         "P-101 | Harbour Dawn | condition 3 | oil")
        self.assertTrue(second_curator.stage(
            second_gallery, 0, second_exhibition, "P-101", policy))
        self.assertEqual(first_curator.staged_count, 1)
        self.assertEqual(second_curator.staged_count, 1)
        self.assertIs(first_gallery.cases[0].items[0], painting)
        self.assertIs(second_gallery.cases[0].items[0], painting)

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
