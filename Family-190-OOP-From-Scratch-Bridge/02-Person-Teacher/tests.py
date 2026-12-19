"""Unit tests for Person and Teacher -- Family 190, Assessment 02."""

import unittest

try:
    from solution import Person, Teacher
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


class TestPersonAndTeacher(unittest.TestCase):

    # --- Basic ---

    def test_person_introduces_itself(self):
        rizal = Person("Rizal", 24)

        self.assertEqual(rizal.introduce(), "Hi, I'm Rizal, age 24.")

    def test_teacher_is_a_person(self):
        ada = Teacher("Ada", 30, "Math")

        self.assertTrue(issubclass(Teacher, Person))
        self.assertIsInstance(ada, Person)

    # --- Typical ---

    def test_teacher_inherits_introduce(self):
        # Teacher must not redefine introduce; it is Person's method.
        self.assertIs(Teacher.introduce, Person.introduce)

    def test_teacher_introduce_reports_person_state(self):
        ada = Teacher("Ada", 30, "Math")

        self.assertEqual(ada.introduce(), "Hi, I'm Ada, age 30.")

    def test_teacher_teaches_its_subject(self):
        ada = Teacher("Ada", 30, "Math")

        self.assertEqual(ada.teach(), "Ada teaches Math.")

    # --- Hidden ---

    def test_teach_combines_inherited_and_own_state(self):
        bo = Teacher("Bo", 40, "Science")

        self.assertEqual(bo.teach(), "Bo teaches Science.")

    def test_person_with_other_values(self):
        bonifacio = Person("Bonifacio", 30)

        self.assertEqual(bonifacio.introduce(),
                         "Hi, I'm Bonifacio, age 30.")


# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
