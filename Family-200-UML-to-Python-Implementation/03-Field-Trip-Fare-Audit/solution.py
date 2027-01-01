"""Family 200, Assessment 03 (solution).

Field Trip Fare Audit: an auditor using a per-call fare policy, implemented
from the UML class diagram published in problem.md.
"""


class Trip:
    """One field trip with a distance and a passenger count."""

    def __init__(self, distance_km, passengers):
        """Store the distance in kilometres and the number of passengers."""
        self.distance_km = distance_km
        self.passengers = passengers


class RegularFare:
    """Standard fare table: five units per kilometre per passenger."""

    def __init__(self):
        """Set the published label."""
        self.label = "regular"

    def quote(self, trip):
        """Return the standard fare for the given trip."""
        return trip.distance_km * 5 * trip.passengers


class GroupFare:
    """Discounted fare table for group trips."""

    def __init__(self, discount):
        """Set the published label and the per-passenger discount."""
        self.label = "group"
        self.discount = discount

    def quote(self, trip):
        """Return the discounted fare for the given trip."""
        return trip.distance_km * (5 - self.discount) * trip.passengers


class Auditor:
    """One trips-office auditor with its own fee and running counters."""

    def __init__(self, name, fee):
        """Store the office name and fee, and start both counters at zero."""
        self.name = name
        self.fee = fee
        self.audit_count = 0
        self.last_total = 0

    def audit(self, trip, policy):
        """Quote the trip once with the given policy and return the total."""
        quote = policy.quote(trip)
        total = quote + self.fee
        self.last_total = total
        self.audit_count = self.audit_count + 1
        return total


if __name__ == "__main__":
    trip = Trip(20, 30)
    auditor = Auditor("Trips Office", 100)

    print(auditor.audit(trip, RegularFare()))
    print(auditor.audit(trip, GroupFare(2)))
    print(auditor.audit_count)
