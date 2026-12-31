"""B owns plans and substitution. Example uses exact families and rain only."""
from climatewise.config import CFG

def plan_trip(query, venues):
    """Fix the requested slots before weather and preserve missing slots."""
    ordered = sorted((v for v in venues if 0 <= v.km <= CFG.venue_km),
                     key=lambda v: (v.km, v.key))
    reserved, plan = set(), []
    for day, requests in enumerate(query.requests):
        for family in requests:
            pick = next((v for v in ordered if v.family == family
                         and not v.indoor and v.key not in reserved), None)
            if pick is not None:
                reserved.add(pick.key)
            plan.append((day, family, pick))
    return plan

def replay(query, plan, venues, rainfall):
    """Return fulfilled count and used backup IDs for a single example path."""
    if len(rainfall) != query.nights:
        raise ValueError("One value per day is required.")
    reserved = {v.key for _, _, v in plan if v}
    backups, kept = [], 0
    for day, family, original in plan:
        if original is None:
            continue
        if rainfall[day] <= query.rain_limit_mm:
            kept += 1
            continue
        candidates = (v for v in venues if v.indoor and v.family == family
                      and v.family in query.allowed_backups and 0 <= v.km <= CFG.venue_km
                      and v.key not in reserved)
        pick = min(candidates, key=lambda v: (v.km, v.key), default=None)
        if pick:
            backups.append(pick.key)
            reserved.add(pick.key)
            kept += 1
    return kept, tuple(backups)
