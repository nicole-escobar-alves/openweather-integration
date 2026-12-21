from pydantic import BaseModel, Field


class OpenMeteoForecastRequest(BaseModel):

    latitude: float
    longitude: float
    hourly: str = (
        "temperature_2m,"
        "relative_humidity_2m,"
        "precipitation,"
        "wind_speed_10m"
    )
    forecast_days: int = 1
    timezone: str = "auto"