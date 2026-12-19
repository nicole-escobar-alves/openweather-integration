
from pydantic import BaseModel, Field

class Forecast(BaseModel):
    #latitude between -90 and 90
    latitude: float = Field(..., ge=-90, le=90)
    #longitude between -180 and 180
    longitude: float = Field(..., ge=-180, le=180)
    #With default paramaters: Temperature, Precipitation Probability, Rain and Relative Humidity
    hourly: list[str] = Field(default_factory=lambda: ["temperature_2m", 
                                                       "precipitation_probability", 
                                                       "rain", "relative_humidity_2m"])
    timezone: str = "auto"