"""Family 200, Assessment 01 (solution).

Museum Loan Display: artworks loaned independently to displays, implemented
from the UML class diagram published in problem.md.
"""


class Artwork:
    """One catalogue artwork, usable with or without any display."""

    def __init__(self, code, title, insured_value):
        """Store the code, title and insured value in published order."""
        self.code = code
        self.title = title
        self.insured_value = insured_value

    def label(self):
        """Return the published code-and-title label."""
        return self.code + ": " + self.title

    def value_in_currency(self, rate):
        """Return the insured value converted at the given integer rate."""
        return self.insured_value * rate


class Display:
    """One temporary display holding references to externally created artworks."""

    def __init__(self, name):
        """Store the display name and start with its own empty artworks list."""
        self.name = name
        self.artworks = []

    def add_artwork(self, artwork):
        """Append the exact artwork object in insertion order."""
        self.artworks.append(artwork)

    def remove_artwork(self, code):
        """Remove the first artwork with the given code; return a bool."""
        for index in range(len(self.artworks)):
            if self.artworks[index].code == code:
                self.artworks.pop(index)
                return True
        return False

    def list_codes(self):
        """Return a new list of codes of currently held artworks."""
        codes = []
        for artwork in self.artworks:
            codes.append(artwork.code)
        return codes

    def total_insured_value(self):
        """Return the sum of insured values of currently held artworks."""
        total = 0
        for artwork in self.artworks:
            total = total + artwork.insured_value
        return total


if __name__ == "__main__":
    starry = Artwork("A-101", "Starry Study", 400)
    harbour = Artwork("A-102", "Harbour Sketch", 250)
    east = Display("East Wing")
    west = Display("West Wing")

    east.add_artwork(starry)
    east.add_artwork(harbour)
    west.add_artwork(starry)

    print(starry.label())
    print(east.list_codes())
    print(east.total_insured_value())
    print(east.remove_artwork("A-101"))
    print(east.list_codes())
    print(west.list_codes())
