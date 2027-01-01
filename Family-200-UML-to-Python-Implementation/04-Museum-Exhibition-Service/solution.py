"""Family 200, Assessment 04 (solution).

Museum Exhibition Service: inheritance, aggregation, composition and
dependency working together, implemented from the UML class diagram in
problem.md.
"""


class CollectionItem:
    """Shared catalogue data for every item in the museum collection."""

    def __init__(self, code, title, condition):
        """Store the protected code, title and condition."""
        self._code = code
        self._title = title
        self._condition = condition

    def summary(self):
        """Return the shared catalogue summary line."""
        return (self._code + " | " + self._title + " | condition "
                + str(self._condition))


class Painting(CollectionItem):
    """A painted collection item with a medium."""

    def __init__(self, code, title, condition, medium):
        """Store the parent's catalogue data and this painting's medium."""
        super().__init__(code, title, condition)
        self._medium = medium

    def detail(self):
        """Return the shared summary followed by the medium."""
        return self.summary() + " | " + self._medium


class Sculpture(CollectionItem):
    """A sculpted collection item with a weight in kilograms."""

    def __init__(self, code, title, condition, weight_kg):
        """Store the parent's catalogue data and this sculpture's weight."""
        super().__init__(code, title, condition)
        self._weight_kg = weight_kg

    def detail(self):
        """Return the shared summary followed by the weight."""
        return self.summary() + " | " + str(self._weight_kg) + "kg"


class Exhibition:
    """An exhibition that borrows externally created collection items."""

    def __init__(self, name):
        """Store the exhibition name and start with its own empty items list."""
        self.name = name
        self.items = []

    def add_item(self, item):
        """Append the exact item object in insertion order."""
        self.items.append(item)

    def find(self, code):
        """Return the first item with the given code, or None if absent."""
        for item in self.items:
            if item._code == code:
                return item
        return None


class DisplayCase:
    """One whole-owned display case with a fixed capacity."""

    def __init__(self, capacity):
        """Store the capacity and start with its own empty items list."""
        self.capacity = capacity
        self.items = []

    def accept(self, item):
        """Store the exact item if there is room; return a bool."""
        if len(self.items) < self.capacity:
            self.items.append(item)
            return True
        return False

    def codes(self):
        """Return a new list of the codes of currently held items."""
        codes = []
        for item in self.items:
            codes.append(item._code)
        return codes


class Gallery:
    """A gallery that creates its own display cases."""

    def __init__(self, name, case_count, capacity):
        """Store the name and create case_count distinct DisplayCase objects."""
        self.name = name
        self.cases = []
        for index in range(case_count):
            self.cases.append(DisplayCase(capacity))

    def place(self, case_index, item):
        """Delegate placement to the selected case."""
        return self.cases[case_index].accept(item)

    def case_codes(self, case_index):
        """Return the codes currently held in the selected case."""
        return self.cases[case_index].codes()


class ThresholdPolicy:
    """A per-call display-readiness policy based on condition."""

    def __init__(self, threshold):
        """Store the minimum acceptable condition."""
        self.threshold = threshold

    def is_display_ready(self, item):
        """Return whether the item's condition meets the threshold."""
        return item._condition >= self.threshold


class Curator:
    """A curator who stages items using a collaborator policy per call."""

    def __init__(self, name):
        """Store the curator name and start staged_count at zero."""
        self.name = name
        self.staged_count = 0

    def stage(self, gallery, case_index, exhibition, code, policy):
        """Find, check with the policy, and place one item into a case."""
        item = exhibition.find(code)
        if item is None:
            return False
        if not policy.is_display_ready(item):
            return False
        placed = gallery.place(case_index, item)
        if placed:
            self.staged_count = self.staged_count + 1
            return True
        return False


if __name__ == "__main__":
    painting = Painting("P-101", "Harbour Dawn", 3, "oil")
    sculpture = Sculpture("S-201", "Stone Heron", 4, 12)
    exhibition = Exhibition("Spring")
    exhibition.add_item(painting)
    exhibition.add_item(sculpture)
    gallery = Gallery("Main Hall", 1, 2)
    curator = Curator("Ada")

    print(painting.summary())
    print(sculpture.detail())
    print(curator.stage(gallery, 0, exhibition, "P-101", ThresholdPolicy(4)))
    print(curator.stage(gallery, 0, exhibition, "P-101", ThresholdPolicy(2)))
    print(gallery.case_codes(0))
