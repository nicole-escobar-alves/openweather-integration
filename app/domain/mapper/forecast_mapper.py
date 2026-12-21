
from datetime import datetime

from app.api.schemas.forecast_request import ForecastRequest
from app.domain.model.geocoding import Location
from app.infra.database.entity.forecast_entity import WeatherForecastEntity
from app.infra.external.model.forecast_request import OpenMeteoForecastRequest
from app.infra.external.model.forecast_response import ForecastResponse


class ForecastMapper:

    #External API -> Entity
    @staticmethod
    def to_entity( 
        response: ForecastResponse,
        location_id: int
    ) -> list[WeatherForecastEntity]:

        hourly = response.hourly

        forecasts = []

        for index, forecast_time in enumerate(hourly.time):

            forecasts.append(
                WeatherForecastEntity(
                    location_id=location_id,
                    forecast_time=datetime.fromisoformat(forecast_time),
                    temperature_2m=hourly.temperature_2m[index],
                    relative_humidity_2m=hourly.relative_humidity_2m[index],
                    precipitation=hourly.precipitation[index],
                    wind_speed_10m=hourly.wind_speed_10m[index]
                )
            )

        return forecasts
    
    #Domain -> External API
    @staticmethod
    def to_open_meteo_forecast_request(
        location: Location,
        forecast: ForecastRequest
    ) -> OpenMeteoForecastRequest:

        return OpenMeteoForecastRequest(
            latitude=location.latitude,
            longitude=location.longitude,
            forecast_days=forecast.days
        )
        
    #Repository -> Dictionary
    @staticmethod
    def to_insert_values(
        forecasts: list[WeatherForecastEntity]
    ) -> list[dict]:

        return [
            {
                "location_id": forecast.location_id,
                "forecast_time": forecast.forecast_time,
                "temperature_2m": forecast.temperature_2m,
                "relative_humidity_2m": forecast.relative_humidity_2m,
                "precipitation": forecast.precipitation,
                "wind_speed_10m": forecast.wind_speed_10m,
            }
            for forecast in forecasts
        ]
