"""Unit tests for Student Duplicate Remover -- Family 150, Assessment 02."""

import contextlib
import io
import unittest

try:
    from solution import Students, DEFAULT_STUDENTS
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


def _dedup_output(students):
    """Run students.remove_duplicates() while capturing stdout.

    Args:
        students (Students): The grade sheet to deduplicate.

    Returns:
        str: Everything the method printed, exactly as printed.
    """
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        students.remove_duplicates()
    return buffer.getvalue()


class TestStudentDuplicateRemover(unittest.TestCase):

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

    # --- Exact duplicate removal ---

    def test_duplicate_record_is_removed_and_reported(self):
        report = Students()
        self.assertEqual(_dedup_output(report), "1 Alex Rivera 88 92\n")

        # A second pass finds nothing left to remove and changes nothing.
        before = [dict(record) for record in report.students]
        self.assertEqual(_dedup_output(report), "")
        self.assertEqual(report.students, before)

    def test_first_occurrence_is_retained(self):
        report = Students()
        _dedup_output(report)
        self.assertEqual(len(report.students), 6)
        self.assertEqual(report.students[0],
                         {"id": 1, "name": "Alex Rivera",
                          "math": 88, "science": 92})
        self.assertEqual([student["name"] for student in report.students
                          if student["id"] == 1], ["Alex Rivera"])

    def test_each_later_occurrence_is_reported_once(self):
        report = Students()
        report.students = [
            {"id": 30, "name": "Mika Santos", "math": 77, "science": 81},
            {"id": 31, "name": "Noel Bautista", "math": 64, "science": 70},
            {"id": 30, "name": "Mika Santos", "math": 77, "science": 81},
            {"id": 32, "name": "Omar Dizon", "math": 55, "science": 66},
            {"id": 30, "name": "Mika Santos", "math": 77, "science": 81},
        ]
        output = _dedup_output(report)
        self.assertEqual(output, "30 Mika Santos 77 81\n" * 2)
        self.assertEqual([student["id"] for student in report.students],
                         [30, 31, 32])

    # --- Survivors ---

    def test_survivor_order_is_preserved(self):
        report = Students()
        _dedup_output(report)
        self.assertEqual([student["id"] for student in report.students],
                         [1, 2, 4, 5, 6, 7])
        self.assertEqual([student["name"] for student in report.students],
                         ["Alex Rivera", "Bianca Cruz", "Carlos Tan",
                          "Dina Reyes", "Enzo Lim", "Faye Ocampo"])

    # --- Nothing to remove ---

    def test_no_duplicates_prints_nothing_and_changes_nothing(self):
        report = Students()
        report.students = [
            {"id": 70, "name": "Vera Lim", "math": 71, "science": 78},
            {"id": 60, "name": "Wally Cruz", "math": None, "science": 64},
            {"id": 50, "name": "Xander Yu", "math": 88, "science": 90},
            {"id": 40, "name": "Yuri Santos", "math": None, "science": None},
            {"id": 30, "name": "Zia Reyes", "math": 0, "science": 0},
        ]
        before = [dict(record) for record in report.students]
        self.assertEqual(_dedup_output(report), "")
        self.assertEqual(report.students, before)
        self.assertEqual([student["id"] for student in report.students],
                         [70, 60, 50, 40, 30])

    def test_single_duplicate_pair_prints_one_line(self):
        report = Students()
        report.students = [
            {"id": 90, "name": "Kara Dizon", "math": 66, "science": 72},
            {"id": 91, "name": "Luis Bautista", "math": 74, "science": 69},
            {"id": 90, "name": "Kara Dizon", "math": 66, "science": 72},
            {"id": 92, "name": "Mia Ocampo", "math": 83, "science": 88},
        ]
        output = _dedup_output(report)
        self.assertEqual(len(output.splitlines()), 1)
        self.assertEqual(output, "90 Kara Dizon 66 72\n")
        self.assertEqual([student["id"] for student in report.students],
                         [90, 91, 92])

    # --- Hidden ---

    def test_same_id_records_with_different_fields_are_kept(self):
        report = Students()
        report.students = [
            {"id": 40, "name": "Paolo Reyes", "math": 90, "science": 95},
            {"id": 40, "name": "Paolo Reyes", "math": 91, "science": 95},
            {"id": 40, "name": "Paolo Cruz", "math": 90, "science": 95},
        ]
        self.assertEqual(_dedup_output(report), "")
        self.assertEqual(len(report.students), 3)
        self.assertEqual([student["math"] for student in report.students],
                         [90, 91, 90])

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()