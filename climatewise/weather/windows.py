"""Reference calendar check for a single station after data quality filtering."""
from datetime import timedelta
from climatewise.config import CFG

def valid_dates(dates, nights, split):
    """Check contiguous, complete blocks within one partition, including year ends."""
    limits = {"development": CFG.development, "validation": CFG.validation, "test": CFG.test}
    lo, hi = limits[split]
    return (1 <= nights <= CFG.max_nights and len(dates) == nights
            and all(lo <= d.year <= hi for d in dates)
            and all(b-a == timedelta(days=1) for a, b in zip(dates, dates[1:])))
