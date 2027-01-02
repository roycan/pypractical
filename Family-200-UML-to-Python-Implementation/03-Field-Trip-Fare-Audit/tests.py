"""Unit tests for Field Trip Fare Audit -- Family 200, Assessment 03."""

import unittest

try:
    from solution import Auditor, GroupFare, RegularFare, Trip
except ModuleNotFoundError:
    # Serverless runner injects student code into this namespace, so the
    # imported names are already defined; local unittest still imports solution.py.
    pass


class TestFieldTripFareAudit(unittest.TestCase):

    def test_all_four_classes_exist(self):
        self.assertTrue(isinstance(Trip, type))
        self.assertTrue(isinstance(RegularFare, type))
        self.assertTrue(isinstance(GroupFare, type))
        self.assertTrue(isinstance(Auditor, type))

    def test_trip_and_fare_construction_and_types(self):
        trip = Trip(20, 30)
        regular = RegularFare()
        group = GroupFare(1)
        auditor = Auditor("Office", 100)

        self.assertEqual(trip.distance_km, 20)
        self.assertEqual(trip.passengers, 30)
        self.assertIsInstance(trip.distance_km, int)
        self.assertIsInstance(trip.passengers, int)
        self.assertEqual(regular.label, "regular")
        self.assertIsInstance(regular.label, str)
        self.assertEqual(group.label, "group")
        self.assertEqual(group.discount, 1)
        self.assertIsInstance(group.discount, int)
        self.assertEqual(auditor.name, "Office")
        self.assertEqual(auditor.fee, 100)
        self.assertEqual(auditor.audit_count, 0)
        self.assertEqual(auditor.last_total, 0)
        self.assertIsInstance(auditor.audit_count, int)
        self.assertIsInstance(auditor.last_total, int)

    def test_regular_fare_quote(self):
        policy = RegularFare()
        self.assertEqual(policy.quote(Trip(20, 30)), 3000)
        self.assertEqual(policy.label, "regular")

    def test_group_fare_quote_with_discount(self):
        self.assertEqual(GroupFare(1).quote(Trip(20, 30)), 2400)
        self.assertEqual(GroupFare(0).quote(Trip(20, 30)), 3000)
        self.assertEqual(GroupFare(3).quote(Trip(20, 30)), 1200)

    def test_auditor_audit_uses_regular_policy(self):
        auditor = Auditor("Office", 100)
        self.assertEqual(auditor.audit(Trip(20, 30), RegularFare()), 3100)
        self.assertEqual(auditor.audit_count, 1)
        self.assertEqual(auditor.last_total, 3100)
        self.assertIsInstance(auditor.last_total, int)

    def test_same_auditor_uses_a_different_policy_on_next_call(self):
        auditor = Auditor("Office", 100)
        trip = Trip(20, 30)
        self.assertEqual(auditor.audit(trip, RegularFare()), 3100)
        self.assertEqual(auditor.audit(trip, GroupFare(1)), 2500)
        self.assertEqual(auditor.audit_count, 2)
        self.assertEqual(auditor.last_total, 2500)

    def test_collaborator_method_is_called_with_the_exact_trip(self):
        class QuoteDouble:
            def __init__(self):
                self.calls = []

            def quote(self, trip):
                self.calls.append(trip)
                return 42

        double = QuoteDouble()
        trip = Trip(20, 30)
        auditor = Auditor("Office", 100)

        self.assertEqual(auditor.audit(trip, double), 142)
        self.assertEqual(len(double.calls), 1)
        self.assertIs(double.calls[0], trip)

    def test_policy_and_trip_are_not_stored_as_permanent_state(self):
        auditor = Auditor("Office", 100)
        trip = Trip(20, 30)
        first = RegularFare()
        second = GroupFare(1)

        auditor.audit(trip, first)
        auditor.audit(trip, second)

        self.assertFalse(any(v is first or v is second or v is trip
                             for v in auditor.__dict__.values()))

    def test_auditors_keep_independent_counters(self):
        first = Auditor("North", 50)
        second = Auditor("South", 200)
        trip = Trip(10, 4)

        self.assertEqual(first.audit(trip, RegularFare()), 250)
        self.assertEqual(second.audit(trip, GroupFare(1)), 360)
        self.assertEqual(first.audit_count, 1)
        self.assertEqual(first.last_total, 250)
        self.assertEqual(second.audit_count, 1)
        self.assertEqual(second.last_total, 360)

    def test_different_group_discounts_change_result_without_storing_policy(self):
        auditor = Auditor("Office", 0)
        trip = Trip(20, 30)
        small = GroupFare(1)
        large = GroupFare(3)

        self.assertEqual(auditor.audit(trip, small), 2400)
        self.assertEqual(auditor.audit(trip, large), 1200)
        self.assertEqual(auditor.audit_count, 2)
        self.assertFalse(any(v is small or v is large
                             for v in auditor.__dict__.values()))

# Run locally with:  python3 -m unittest tests
# if __name__ == "__main__":
#     unittest.main()
