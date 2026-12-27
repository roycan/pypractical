"""Student Duplicate Remover -- Family 150, Assessment 02 (starter).

Write the Students class yourself: its constructor __init__(self) and
remove_duplicates(). Do NOT modify DEFAULT_STUDENTS.
"""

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

# TODO: Write the Students class here, following the class specification in
#       problem.md.