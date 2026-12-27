"""Student Data Cleaner -- Family 150, Assessment 01 (teacher solution)."""

# The default grade sheet. Do NOT modify it.
# Records 1-4 are the original SG 18 Activity 2 records (kept in their
# original order, including the duplicate Alex Rivera record).
# Records 5-7 are PyPractical additions for boundary coverage.
# Schema: id (whole number), name (text), math (whole number or None),
#         science (whole number or None)
DEFAULT_STUDENTS = [
    {"id": 1, "name": "Alex Rivera", "math": 88, "science": 92},
    {"id": 2, "name": "Bianca Cruz", "math": None, "science": 87},
    {"id": 1, "name": "Alex Rivera", "math": 88, "science": 92},
    {"id": 4, "name": "Carlos Tan", "math": 75, "science": 75},
    {"id": 5, "name": "Dina Reyes", "math": 91, "science": None},
    {"id": 6, "name": "Enzo Lim", "math": None, "science": None},
    {"id": 7, "name": "Faye Ocampo", "math": 0, "science": 0},
]


class Students:
    """Represents a class grade sheet with required math and science grades."""

    def __init__(self):
        """Initialize the grade sheet with a copy of the default students.

        Every Students object owns its own list and its own dictionaries, so
        one object can never change another object's grade sheet.
        """
        self.students = [dict(record) for record in DEFAULT_STUDENTS]

    def clean_data(self):
        """Remove students missing math or science and report each removal.

        A missing grade is None; a grade of 0 is a real grade. Removed
        students are printed in encounter order as
        "<id> <name> <math> <science>", each exactly once. Survivors keep
        their original relative order. Nothing is printed when nothing is
        removed.

        Returns:
            None: This method only prints.
        """
        survivors = []
        for student in self.students:
            if student["math"] is None or student["science"] is None:
                print(f"{student['id']} {student['name']} "
                      f"{student['math']} {student['science']}")
            else:
                survivors.append(student)
        self.students = survivors


if __name__ == "__main__":
    report = Students()
    report.clean_data()
    report.clean_data()