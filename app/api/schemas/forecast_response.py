from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ForecastResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    location_id: int
    forecast_time: datetime
    temperature_2m: float | None = None
    relative_humidity_2m: int | None = None
    precipitation: float | None = None
    wind_speed_10m: float | None = None