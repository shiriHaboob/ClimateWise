"""A owns validation, cost and eligibility. Add Spark readers in this folder."""
from math import isfinite
from climatewise.config import CFG

def eligible(query, listings):
    """Return feasible (listing, estimated USD) pairs for the small contract."""
    if not query.destination.strip() or not 1 <= query.nights <= CFG.max_nights:
        raise ValueError("Choose a destination and a valid stay length.")
    if not isfinite(query.budget_usd) or query.budget_usd <= 0:
        raise ValueError("A positive budget is required.")
    if len(query.requests) != query.nights or not all(query.requests):
        raise ValueError("The example expects at least one request per night.")
    for stay in listings:
        cost = query.nights * stay.nightly_usd
        if stay.destination == query.destination and 0 < cost <= query.budget_usd:
            yield stay, cost
