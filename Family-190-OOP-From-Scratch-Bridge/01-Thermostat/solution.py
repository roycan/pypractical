"""Thermostat -- Family 190, Assessment 01 (solution)."""


class Thermostat:
    """Represents one room thermostat with a protected temperature."""

    def __init__(self, location, temperature):
        """Initialize the thermostat at a location and starting temperature.

        Args:
            location (str): Where the thermostat is installed.
            temperature (int): The requested starting temperature.
        """
        self.location = location
        self._temperature = 22
        self.set_temperature(temperature)

    @property
    def temperature(self):
        """Return the current temperature. This property is read-only."""
        return self._temperature

    def set_temperature(self, value):
        """Set the temperature when value is inside the valid range.

        Args:
            value (int): The requested temperature.
        """
        if 10 <= value <= 35:
            self._temperature = value
        else:
            print(f"Invalid temperature {value}. "
                  f"Staying at {self._temperature}.")


if __name__ == "__main__":
    hall = Thermostat("Hall", 20)
    print(hall.location)
    print(hall.temperature)

    hall.set_temperature(30)
    print(hall.temperature)

    hall.set_temperature(9)
    print(hall.temperature)

    guest = Thermostat("Guest Room", 99)
    print(guest.temperature)
