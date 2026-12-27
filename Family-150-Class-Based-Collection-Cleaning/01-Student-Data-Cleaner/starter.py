"""Student Data Cleaner -- Family 150, Assessment 01 (starter).

Write the Students class yourself: its constructor __init__(self) and
clean_data(). Do NOT modify DEFAULT_STUDENTS.
"""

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

# TODO: Write the Students class here, following the class specification in
#       problem.md.