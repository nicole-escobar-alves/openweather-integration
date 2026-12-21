
from http.client import HTTPException

from app.api.schemas.forecast_request import ForecastRequest

from app.domain.mapper.forecast_mapper import ForecastMapper

from app.infra.database.entity.forecast_entity import WeatherForecastEntity
from app.infra.database.repository.forecast_repository import WeatherForecastRepository
from app.infra.database.repository.geocoding_repository import GeocodingRepository

from app.infra.external.model.forecast_request import OpenMeteoForecastRequest
from app.infra.external.model.forecast_response import ForecastResponse
from app.infra.external.open_meteo_client import get_forecast


class WeatherForecastService:

    def __init__(
        self,
        repository: WeatherForecastRepository,
        geocoding_repository: GeocodingRepository
    ):
        self.repository = repository
        self.geocoding_repository = geocoding_repository

    async def get_weather_forecast(
        self,
        forecast: ForecastRequest
    ) -> list[WeatherForecastEntity]:

        # Database location research
        location = await self.geocoding_repository.get_by_geocoding_id(
            forecast.location_id
        )

        if location is None:
            raise HTTPException(
                status_code=404,
                detail="Location not found"
            )

        open_meteo_request = ForecastMapper.to_open_meteo_forecast_request(location, forecast)

        # External API research
        external_results = await get_forecast(open_meteo_request)

        forecast_response = ForecastResponse.model_validate(
            external_results
        )

        forecasts_entities = ForecastMapper.to_entity(
            forecast_response,
            location_id=location.external_id
        )

        # Persistir no banco
        return await self.repository.create_weather_forecast(forecasts_entities)
