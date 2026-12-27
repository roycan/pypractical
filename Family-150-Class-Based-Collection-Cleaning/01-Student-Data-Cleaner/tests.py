"""Unit tests for Student Data Cleaner -- Family 150, Assessment 01."""

import contextlib
import io
import unittest

try:
    from solution import Students, DEFAULT_STUDENTS
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


def _clean_output(students):
    """Run students.clean_data() while capturing stdout.

    Args:
        students (Students): The grade sheet to clean.

    Returns:
        str: Everything the method printed, exactly as printed.
    """
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        students.clean_data()
    return buffer.getvalue()


class TestStudentDataCleaner(unittest.TestCase):

    # --- Collection ownership ---

    def test_each_instance_owns_its_collection(self):
        first = Students()
        second = Students()

        # The two instances must not share the list.
        self.assertIsNot(first.students, second.students)

        # ... nor any individual record.
        self.assertEqual(len(first.students), len(second.students))
        for own_record, other_record in zip(first.students,
                                            second.students):
            self.assertIsNot(own_record, other_record)

        # ... nor a record or the list held by the module-level defaults.
        self.assertIsNot(first.students, DEFAULT_STUDENTS)
        self.assertIsNot(second.students, DEFAULT_STUDENTS)
        for own_record, default_record in zip(first.students,
                                              DEFAULT_STUDENTS):
            self.assertIsNot(own_record, default_record)

        # Both grade sheets still hold the full default collection, in order.
        self.assertEqual(first.students, DEFAULT_STUDENTS)
        self.assertEqual(second.students, DEFAULT_STUDENTS)

    # --- Incomplete records are removed and reported ---

    def test_all_incomplete_records_are_removed(self):
        report = Students()
        expected = ("2 Bianca Cruz None 87\n"
                    "5 Dina Reyes 91 None\n"
                    "6 Enzo Lim None None\n")
        self.assertEqual(_clean_output(report), expected)

    def test_math_only_missing_is_removed(self):
        report = Students()
        output = _clean_output(report)
        self.assertIn("2 Bianca Cruz None 87\n", output)
        self.assertNotIn(2, [student["id"] for student in report.students])

    def test_science_only_missing_is_removed(self):
        report = Students()
        output = _clean_output(report)
        self.assertIn("5 Dina Reyes 91 None\n", output)
        self.assertNotIn(5, [student["id"] for student in report.students])

    def test_both_grades_missing_is_reported_once(self):
        report = Students()
        output = _clean_output(report)
        self.assertEqual(output.count("6 Enzo Lim None None\n"), 1)
        self.assertNotIn(6, [student["id"] for student in report.students])

    # --- Survivors ---

    def test_survivor_order_is_preserved_and_duplicates_remain(self):
        report = Students()
        _clean_output(report)
        survivors = report.students
        self.assertEqual([student["id"] for student in survivors],
                         [1, 1, 4, 7])
        self.assertEqual([student["name"] for student in survivors],
                         ["Alex Rivera", "Alex Rivera",
                          "Carlos Tan", "Faye Ocampo"])

    # --- Nothing to clean ---

    def test_no_incomplete_records_prints_nothing(self):
        report = Students()
        fixture = [dict(DEFAULT_STUDENTS[0]), dict(DEFAULT_STUDENTS[3])]
        report.students = fixture
        self.assertEqual(_clean_output(report), "")
        self.assertEqual(report.students, fixture)
        self.assertEqual(len(report.students), 2)

    # --- Hidden ---

    def test_zero_grades_are_kept(self):
        report = Students()
        _clean_output(report)
        kept = [student for student in report.students
                if student["id"] == 7]
        self.assertEqual(len(kept), 1)
        self.assertEqual(kept[0]["math"], 0)
        self.assertEqual(kept[0]["science"], 0)

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()