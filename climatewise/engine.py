"""C owns the recommendation API. The starter runs on in-memory fixtures only."""
from climatewise.contracts import Result
from climatewise.demo import examples
from climatewise.listings.filters import eligible
from climatewise.activities.planner import plan_trip, replay
from climatewise.weather.scoring import resilience
from climatewise.evaluation.metrics import retention
from climatewise.config import CFG


def recommend(query, limit=CFG.default_limit):
    """Rain-only smoke test with binary activity utility. No real prediction."""
    if query.nights != 2 or type(limit) is not int or limit < 1:
        raise ValueError("The fixture supports two nights and a positive limit.")
    by_stay = dict(examples())
    results = []
    for listing, cost in eligible(query, by_stay):
        venues = by_stay[listing]
        plan = plan_trip(query, venues)
        dry, _ = replay(query, plan, venues, (0, 0))
        wet, used = replay(query, plan, venues, (5, 6))
        scores = [retention(n, len(plan)) for n in (dry, wet)]
        results.append(Result(listing.key, cost, resilience(scores), used,
                              f"Illustration only. Wet days: {wet}/{len(plan)} requests kept."))
    return sorted(results, key=lambda x: (-x.score, x.cost_usd, x.listing_id))[:limit]
