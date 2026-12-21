from datetime import datetime

from app.api.schemas.forecast_request import ForecastRequest
from app.domain.mapper.forecast_mapper import ForecastMapper
from app.domain.model.geocoding import Location
from app.infra.database.entity.forecast_entity import WeatherForecastEntity
from app.infra.external.model.forecast_response import ForecastResponse


def test_to_open_meteo_forecast_request_uses_location_and_requested_days():
    location = Location(
        external_id=123,
        name="Curitiba",
        latitude=-25.43,
        longitude=-49.27,
    )
    request = ForecastRequest(location_id=123, days=7)

    result = ForecastMapper.to_open_meteo_forecast_request(location, request)

    assert result.latitude == -25.43
    assert result.longitude == -49.27
    assert result.forecast_days == 7


def test_to_entity_maps_hourly_values_and_preserves_nulls():
    response = ForecastResponse.model_validate(
        {
            "latitude": -25.43,
            "longitude": -49.27,
            "timezone": "America/Sao_Paulo",
            "hourly": {
                "time": ["2026-12-21T10:00", "2026-12-21T11:00"],
                "temperature_2m": [22.5, None],
                "relative_humidity_2m": [65, None],
                "precipitation": [0.0, None],
                "wind_speed_10m": [12.3, None],
            },
        }
    )

    result = ForecastMapper.to_entity(response, location_id=123)

    assert len(result) == 2
    assert all(isinstance(item, WeatherForecastEntity) for item in result)
    assert result[0].location_id == 123
    assert result[0].forecast_time == datetime.fromisoformat("2026-12-21T10:00")
    assert result[0].temperature_2m == 22.5
    assert result[0].relative_humidity_2m == 65
    assert result[0].precipitation == 0.0
    assert result[0].wind_speed_10m == 12.3
    assert result[1].temperature_2m is None
    assert result[1].relative_humidity_2m is None
    assert result[1].precipitation is None
    assert result[1].wind_speed_10m is None


def test_to_insert_values_maps_forecasts_to_repository_fields():
    forecast = WeatherForecastEntity(
        location_id=123,
        forecast_time=datetime.fromisoformat("2026-12-21T10:00"),
        temperature_2m=22.5,
        relative_humidity_2m=65,
        precipitation=0.0,
        wind_speed_10m=12.3,
    )

    result = ForecastMapper.to_insert_values([forecast])

    assert result == [
        {
            "location_id": 123,
            "forecast_time": datetime.fromisoformat("2026-12-21T10:00"),
            "temperature_2m": 22.5,
            "relative_humidity_2m": 65,
            "precipitation": 0.0,
            "wind_speed_10m": 12.3,
        }
    ]
