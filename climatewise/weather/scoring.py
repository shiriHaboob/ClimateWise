"""C owns weather, scenario generation and the scoring contract."""
from math import floor
from statistics import mean
from climatewise.config import CFG

def resilience(utilities, risk=CFG.risk, tail=CFG.tail):
    """Empirical lower-tail mean, with fractional mass at the cutoff."""
    values = sorted(utilities)
    if not values or any(not 0 <= x <= 1 for x in values):
        raise ValueError("Expected nonempty utilities in [0,1].")
    if not 0 <= risk <= 1 or not 0 < tail <= 1:
        raise ValueError("Invalid risk or tail parameter.")
    mass = tail * len(values)
    k = floor(mass)
    remainder = (mass-k) * values[k] if k < len(values) else 0
    worst = (sum(values[:k]) + remainder) / mass
    return 100 * ((1-risk)*mean(values) + risk*worst)
