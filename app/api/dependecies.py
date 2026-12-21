from typing import Annotated

from app.service.forecast_service import WeatherForecastService
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database.connections import get_db
from app.infra.database.repository.geocoding_repository import GeocodingRepository
from app.infra.database.repository.forecast_repository import WeatherForecastRepository
from app.service.geocoding_service import GeocodingService


async def get_geocoding_service(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> GeocodingService:

    repository = GeocodingRepository(db)

    return GeocodingService(repository)

async def get_weather_forecast_service(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> WeatherForecastService:

    forecast_repository = WeatherForecastRepository(db)
    geocoding_repository = GeocodingRepository(db)

    return WeatherForecastService(
        repository=forecast_repository,
        geocoding_repository=geocoding_repository
    )