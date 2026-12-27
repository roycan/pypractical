"""Anime Character Report -- Family 030, Assessment 05 (teacher solution)."""

# The default roster. Do NOT modify it.
DEFAULT_CHARACTERS = [
    {"name": "Naruto Uzumaki", "series": "Naruto", "power_level": 95,
     "special_move": "Shadow Clone Jutsu"},
    {"name": "Sailor Moon", "series": "Sailor Moon", "power_level": 75,
     "special_move": "Moon Tiara Magic"},
    {"name": "Goku", "series": "Dragon Ball Z", "power_level": 100,
     "special_move": "Kamehameha"},
]


class Anime:
    """Represents a roster of anime characters."""

    def __init__(self):
        """Initialize the roster with a copy of the default characters.

        Every Anime object owns its own list and its own dictionaries, so one
        object can never change another object's roster.
        """
        self.characters = [dict(record) for record in DEFAULT_CHARACTERS]

    # Provided method. Do NOT modify it.
    def add_character(self, name, series, power_level, special_move):
        """Add one character to this roster.

        Args:
            name (str): The character's name.
            series (str): The series the character belongs to.
            power_level (int): The character's power level.
            special_move (str): The character's signature move.
        """
        self.characters.append({
            "name": name,
            "series": series,
            "power_level": power_level,
            "special_move": special_move,
        })

    def show_characters(self, powerLevel):
        """Print every character whose power_level is at least powerLevel.

        Characters are printed in roster order, one per line, as
        "<name>: <power_level>". Nothing is printed when no character meets
        the threshold.

        Args:
            powerLevel (int): The minimum power level to print.

        Returns:
            None: This method only prints.
        """
        for character in self.characters:
            if character["power_level"] >= powerLevel:
                print(f"{character['name']}: {character['power_level']}")


if __name__ == "__main__":
    report = Anime()
    report.show_characters(90)
    report.show_characters(101)
