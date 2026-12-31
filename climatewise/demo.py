"""Fictional examples shared by the independent engine and the two clients."""
from datetime import date
from climatewise.contracts import Listing, Query, Venue


def example_query(budget=200, backups=True):
    """Two nights and two requests in an imaginary city."""
    return Query("Example City", date(2027, 1, 1), date(2027, 1, 3), budget,
                 (("nature",), ("nature",)), ("nature",) if backups else (), 1)

def examples():
    """Create examples in memory. Never replace this function with private rows."""
    for key, price, count in (("A", 80, 1), ("B", 95, 2), ("C", 120, 2)):
        venues = [Venue(f"{key}-park-{i}", "nature", False, 1) for i in range(2)]
        venues.extend(Venue(f"{key}-hall-{i}", "nature", True, 2) for i in range(count))
        yield Listing(key, "Example City", price, "EX"), venues
