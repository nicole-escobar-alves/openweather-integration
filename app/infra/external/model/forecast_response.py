from pydantic import BaseModel


class HourlyForecastResponse(BaseModel):

    time: list[str]
    temperature_2m: list[float | None]
    relative_humidity_2m: list[int | None]
    precipitation: list[float | None]
    wind_speed_10m: list[float | None]


class ForecastResponse(BaseModel):

    latitude: float
    longitude: float
    timezone: str
    hourly: HourlyForecastResponse