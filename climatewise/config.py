"""Shared configuration. Values for the artificial example are provisional."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    max_nights: int = 14
    venue_km: float = 3.0
    station_km: float = 30.0
    places_confidence: float = 0.7
    tail: float = 0.1
    risk: float = 0.5
    activities_weight: float = 0.8
    seed: int = 42
    default_limit: int = 5
    development: tuple = (2015, 2021)
    validation: tuple = (2022, 2022)
    test: tuple = (2023, 2024)

CFG = Settings()
