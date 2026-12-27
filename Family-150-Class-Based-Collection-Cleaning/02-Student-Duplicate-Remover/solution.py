"""Student Duplicate Remover -- Family 150, Assessment 02 (teacher solution)."""

# The default grade sheet. Do NOT modify it.
# Records 1-4 are the original SG 18 Activity 2 records (kept in their
# original order, including the exact duplicate Alex Rivera record).
# Records 5-7 are the PyPractical additions introduced in Assessment 01.
# Schema: id (whole number), name (text), math (whole number or None),
#         science (whole number or None)
# A grade of None is an ordinary value here: records are compared field by
# field, and a missing grade is not a reason to remove anything.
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
    """Represents a class grade sheet held as a collection of student records."""

    def __init__(self):
        """Initialize the grade sheet with a copy of the default students.

        Every Students object owns its own list and its own dictionaries, so
        one object can never change another object's grade sheet.
        """
        self.students = [dict(record) for record in DEFAULT_STUDENTS]

    def remove_duplicates(self):
        """Remove later exact duplicates and report each removal.

        Two records are duplicates only when all four fields -- id, name,
        math and science -- are equal. The first occurrence is kept, every
        later exact occurrence is removed and printed once as
        "<id> <name> <math> <science>" in encounter order. Survivors keep
        their original relative order. A grade of None is an ordinary value,
        so incomplete records are not removed. Nothing is printed when there
        are no duplicates.

        Returns:
            None: This method only prints.
        """
        retained = []
        for student in self.students:
            if student in retained:
                print(f"{student['id']} {student['name']} "
                      f"{student['math']} {student['science']}")
            else:
                retained.append(student)
        self.students = retained


if __name__ == "__main__":
    sheet = Students()
    sheet.remove_duplicates()
    sheet.remove_duplicates()