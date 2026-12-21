from dataclasses import dataclass
from datetime import datetime


@dataclass
class WeatherForecast:

    location_id: int
    forecast_time: datetime
    temperature_2m: float | None = None
    relative_humidity_2m: int | None = None
    precipitation: float | None = None
    wind_speed_10m: float | None = None