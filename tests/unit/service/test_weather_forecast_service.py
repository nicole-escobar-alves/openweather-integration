
from unittest.mock import AsyncMock, patch

import pytest
from fastapi import HTTPException

from app.api.schemas.forecast_request import ForecastRequest
from app.domain.model.geocoding import Location
from app.infra.database.entity.forecast_entity import WeatherForecastEntity
from app.service.forecast_service import WeatherForecastService


@pytest.fixture
def forecast_repository():
    return AsyncMock()


@pytest.fixture
def geocoding_repository():
    return AsyncMock()


@pytest.fixture
def service(forecast_repository, geocoding_repository):
    return WeatherForecastService(
        forecast_repository,
        geocoding_repository,
    )


@pytest.fixture
def location():
    return Location(
        external_id=123,
        name="Curitiba",
        latitude=-25.43,
        longitude=-49.27,
    )


@pytest.fixture
def external_forecast():
    return {
        "latitude": -25.43,
        "longitude": -49.27,
        "timezone": "America/Sao_Paulo",
        "hourly": {
            "time": [
                "2026-12-21T10:00",
                "2026-12-21T11:00",
            ],
            "temperature_2m": [22.5, 23.0],
            "relative_humidity_2m": [70, 68],
            "precipitation": [0.0, 0.2],
            "wind_speed_10m": [10.0, 12.0],
        },
    }


@pytest.mark.asyncio
async def test_get_weather_forecast_returns_saved_forecasts(
    service,
    forecast_repository,
    geocoding_repository,
    location,
    external_forecast,
):
    request = ForecastRequest(location_id=123, days=1)

    geocoding_repository.get_by_geocoding_id.return_value = location

    saved_forecasts = [
        WeatherForecastEntity(
            location_id=123,
            forecast_time="2026-12-21T10:00",
            temperature_2m=22.5,
            relative_humidity_2m=70,
            precipitation=0.0,
            wind_speed_10m=10.0,
        )
    ]

    forecast_repository.create_weather_forecast.return_value = saved_forecasts

    with patch(
        "app.service.forecast_service.get_forecast",
        new_callable=AsyncMock,
        return_value=external_forecast,
    ) as external_call:

        result = await service.get_weather_forecast(request)

    geocoding_repository.get_by_geocoding_id.assert_awaited_once_with(123)
    external_call.assert_awaited_once()
    forecast_repository.create_weather_forecast.assert_awaited_once()

    assert result == saved_forecasts


@pytest.mark.asyncio
async def test_get_weather_forecast_raises_404_when_location_not_found(
    service,
    geocoding_repository,
    forecast_repository,
):
    request = ForecastRequest(location_id=999, days=1)

    geocoding_repository.get_by_geocoding_id.return_value = None

    with pytest.raises(HTTPException) as exc_info:
        await service.get_weather_forecast(request)

    assert exc_info.value.status_code == 404

    forecast_repository.create_weather_forecast.assert_not_awaited()
