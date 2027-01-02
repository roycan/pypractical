"""Family 200, Assessment 02 (solution).

Greenhouse Sensor Bay: a bay creates and owns its sensors, implemented from
the UML class diagram published in problem.md.
"""


class Bay:
    """One greenhouse bay that creates and owns its sensors."""

    def __init__(self, name, sensor_count, interval):
        """Store the name and create sensor_count distinct Sensor objects."""
        self.name = name
        self.sensors = []
        for index in range(sensor_count):
            self.sensors.append(Sensor(interval))

    def record(self, slot, reading):
        """Delegate a reading to the sensor at the given slot."""
        self.sensors[slot].add_reading(reading)

    def average(self, slot):
        """Return the integer floor average of the sensor at the given slot."""
        return self.sensors[slot].mean()

    def total_readings(self):
        """Return the total count of readings across all sensors."""
        count = 0
        for sensor in self.sensors:
            count = count + len(sensor.readings)
        return count


class Sensor:
    """One owned temperature sensor with its own readings list."""

    def __init__(self, interval):
        """Store the interval and start with its own empty readings list."""
        self.interval = interval
        self.readings = []

    def add_reading(self, reading):
        """Append one reading to this sensor's readings list."""
        self.readings.append(reading)

    def mean(self):
        """Return the integer floor average, or 0 when there are no readings."""
        if len(self.readings) == 0:
            return 0
        return sum(self.readings) // len(self.readings)


if __name__ == "__main__":
    bay = Bay("North", 2, 5)
    bay.record(0, 6)
    bay.record(0, 7)
    bay.record(1, 10)

    print(bay.average(0))
    print(bay.total_readings())
    print(bay.sensors[0].interval)
