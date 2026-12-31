"""Small in-memory boundary objects for interface tests, never a full dataset."""
from dataclasses import dataclass
from datetime import date
from typing import Tuple, Optional

@dataclass(frozen=True)
class Query:
    destination: str
    check_in: date
    check_out: date
    budget_usd: float
    requests: Tuple[Tuple[str, ...], ...]  # one tuple per day
    allowed_backups: Tuple[str, ...]
    rain_limit_mm: float
    min_c: float = 0
    max_c: float = 30
    max_wind_ms: float = 10

    @property
    def nights(self):
        return (self.check_out - self.check_in).days

@dataclass(frozen=True)
class Listing:
    key: str
    destination: str
    nightly_usd: float
    station: str
    ac: Optional[bool] = None
    heating: Optional[bool] = None

@dataclass(frozen=True)
class Venue:
    key: str
    family: str
    indoor: bool
    km: float

@dataclass(frozen=True)
class Result:
    listing_id: str
    cost_usd: float
    score: float
    alternatives: Tuple[str, ...]
    explanation: str
