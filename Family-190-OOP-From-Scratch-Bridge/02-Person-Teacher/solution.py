"""Person and Teacher -- Family 190, Assessment 02 (solution)."""


class Person:
    """Represents one person with a name and an age."""

    def __init__(self, name, age):
        """Initialize a person.

        Args:
            name (str): The person's name.
            age (int): The person's age.
        """
        self.name = name
        self.age = age

    def introduce(self):
        """Return the person's own introduction.

        Returns:
            str: "Hi, I'm <name>, age <age>."
        """
        return f"Hi, I'm {self.name}, age {self.age}."


class Teacher(Person):
    """A person who also teaches a subject."""

    def __init__(self, name, age, subject):
        """Initialize a teacher through the person constructor.

        Args:
            name (str): The teacher's name.
            age (int): The teacher's age.
            subject (str): The subject the teacher teaches.
        """
        super().__init__(name, age)
        self.subject = subject

    def teach(self):
        """Return what this teacher teaches.

        Returns:
            str: "<name> teaches <subject>."
        """
        return f"{self.name} teaches {self.subject}."


if __name__ == "__main__":
    rizal = Person("Rizal", 24)
    print(rizal.introduce())

    ada = Teacher("Ada", 30, "Math")
    print(ada.introduce())
    print(ada.teach())
