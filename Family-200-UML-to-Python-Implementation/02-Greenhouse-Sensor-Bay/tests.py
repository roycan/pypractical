"""Unit tests for Greenhouse Sensor Bay -- Family 200, Assessment 02."""

import unittest

try:
    from solution import Bay, Sensor
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


class TestGreenhouseSensorBay(unittest.TestCase):

    def test_bay_creates_its_own_sensor_objects(self):
        bay = Bay("North", 3, 5)

        self.assertEqual(len(bay.sensors), 3)
        for sensor in bay.sensors:
            self.assertIsInstance(sensor, Sensor)
            self.assertEqual(sensor.interval, 5)
        self.assertIsNot(bay.sensors[0], bay.sensors[1])
        self.assertIsNot(bay.sensors[1], bay.sensors[2])

    def test_no_sensor_is_passed_into_constructor(self):
        bay = Bay("North", 2, 5)

        self.assertEqual(len(bay.sensors), 2)
        self.assertEqual(bay.sensors[0].interval, 5)
        self.assertEqual(bay.sensors[1].interval, 5)

    def test_record_delegates_to_the_target_slot_only(self):
        bay = Bay("North", 2, 5)

        self.assertIsNone(bay.record(0, 6))
        self.assertEqual(bay.sensors[0].readings, [6])
        self.assertEqual(bay.sensors[1].readings, [])

    def test_sensor_mean_uses_integer_floor_and_empty_is_zero(self):
        sensor = Sensor(5)
        self.assertEqual(sensor.mean(), 0)

        sensor.add_reading(4)
        sensor.add_reading(7)
        self.assertEqual(sensor.mean(), 5)
        self.assertIsInstance(sensor.mean(), int)

        sensor.add_reading(10)
        self.assertEqual(sensor.mean(), 7)

    def test_bay_average_delegates_to_sensor(self):
        bay = Bay("North", 2, 5)
        bay.record(1, 7)
        bay.record(1, 8)
        bay.record(1, 10)

        self.assertEqual(bay.average(1), 8)
        self.assertIsInstance(bay.average(1), int)
        self.assertEqual(bay.average(0), 0)
        self.assertEqual(bay.sensors[0].readings, [])

    def test_total_readings_counts_readings_across_all_sensors(self):
        bay = Bay("North", 2, 5)
        self.assertEqual(bay.total_readings(), 0)

        bay.record(0, 6)
        bay.record(0, 7)
        bay.record(1, 10)
        self.assertEqual(bay.total_readings(), 3)

    def test_two_identically_built_bays_have_distinct_parts(self):
        first = Bay("North", 2, 5)
        second = Bay("South", 2, 5)

        for index in range(2):
            self.assertIsNot(first.sensors[index], second.sensors[index])
            self.assertIsNot(first.sensors[index].readings,
                             second.sensors[index].readings)

    def test_mutation_in_one_bay_does_not_affect_another(self):
        first = Bay("North", 2, 5)
        second = Bay("South", 2, 5)

        first.record(0, 40)
        self.assertEqual(first.average(0), 40)
        self.assertEqual(first.total_readings(), 1)
        self.assertEqual(second.average(0), 0)
        self.assertEqual(second.total_readings(), 0)
        self.assertEqual(second.sensors[0].readings, [])

    def test_published_visibility_and_types(self):
        bay = Bay("North", 2, 5)
        sensor = bay.sensors[0]

        self.assertIsInstance(bay.name, str)
        self.assertEqual(bay.name, "North")
        self.assertIsInstance(bay.sensors, list)
        self.assertIsInstance(sensor.interval, int)
        self.assertIsInstance(sensor.readings, list)

    def test_sensor_add_reading_and_mean_work_independently(self):
        first = Sensor(5)
        second = Sensor(10)

        self.assertIsNone(first.add_reading(8))
        self.assertEqual(first.readings, [8])
        self.assertEqual(first.mean(), 8)
        self.assertEqual(second.readings, [])
        self.assertEqual(second.mean(), 0)
        self.assertIsNot(first.readings, second.readings)

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
