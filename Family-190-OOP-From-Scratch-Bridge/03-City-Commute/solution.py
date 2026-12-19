"""City Commute -- Family 190, Assessment 03 (solution)."""


class Jeepney:
    """A jeepney driven by a driver."""

    def __init__(self, driver):
        """Initialize a jeepney with its driver.

        Args:
            driver (str): The driver's name.
        """
        self.driver = driver

    def travel(self):
        """Print this jeepney's trip line."""
        print(f"{self.driver} drives the jeepney.")


class Tricycle:
    """A tricycle driven by a driver."""

    def __init__(self, driver):
        """Initialize a tricycle with its driver.

        Args:
            driver (str): The driver's name.
        """
        self.driver = driver

    def travel(self):
        """Print this tricycle's trip line."""
        print(f"{self.driver} drives the tricycle.")


class Bicycle:
    """A bicycle ridden by a rider."""

    def __init__(self, driver):
        """Initialize a bicycle with its rider.

        Args:
            driver (str): The rider's name.
        """
        self.driver = driver

    def travel(self):
        """Print this bicycle's trip line."""
        print(f"{self.driver} pedals the bicycle.")


def commute(vehicle):
    """Print the trip line of any vehicle that can travel.

    Args:
        vehicle: Any object with a travel() method.
    """
    vehicle.travel()


def main():
    """Print the daily manifest: one trip line per vehicle, in order."""
    vehicles = [Jeepney("Manny"), Tricycle("Nena"), Bicycle("Bok")]
    for vehicle in vehicles:
        commute(vehicle)


if __name__ == "__main__":
    main()
