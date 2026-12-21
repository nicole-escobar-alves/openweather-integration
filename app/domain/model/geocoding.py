
from dataclasses import dataclass


@dataclass
class Location:

    external_id: int
    name: str
    latitude: float
    longitude: float
    elevation: float | None = None
    country_id: int | None = None
    country: str | None = None