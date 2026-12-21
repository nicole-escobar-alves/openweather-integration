
import httpx
import pytest
import respx

from app.api.schemas.geocoding_request import GeocodingRequest
from app.infra.external.config import (
    FORECAST_BASE_URL,
    GEOCODING_BASE_URL,
)
from app.infra.external.model.forecast_request import OpenMeteoForecastRequest
from app.infra.external.open_meteo_client import (
    get_city_or_postal_code,
    get_forecast,
)


@pytest.mark.asyncio
@respx.mock
async def test_get_city_or_postal_code_returns_results():

    respx.get(GEOCODING_BASE_URL).mock(
        return_value=httpx.Response(
            200,
            json={
                "results": [
                    {
                        "id": 123,
                        "name": "Curitiba",
                        "latitude": -25.43,
                        "longitude": -49.27,
                        "elevation": 934.0,
                        "country_id": 76,
                        "country": "Brazil",
                    }
                ]
            },
        )
    )

    request = GeocodingRequest(name="Curitiba")

    result = await get_city_or_postal_code(request)

    assert len(result) == 1
    assert result[0].name == "Curitiba"
    assert result[0].id == 123


@pytest.mark.asyncio
@respx.mock
async def test_get_city_or_postal_code_returns_empty_list():

    respx.get(GEOCODING_BASE_URL).mock(
        return_value=httpx.Response(
            200,
            json={"results": []},
        )
    )

    request = GeocodingRequest(name="Unknown City")

    result = await get_city_or_postal_code(request)

    assert result == []


@pytest.mark.asyncio
@respx.mock
async def test_get_city_or_postal_code_raises_http_error():

    respx.get(GEOCODING_BASE_URL).mock(
        return_value=httpx.Response(500)
    )

    request = GeocodingRequest(name="Curitiba")

    with pytest.raises(httpx.HTTPStatusError):
        await get_city_or_postal_code(request)


@pytest.mark.asyncio
@respx.mock
async def test_get_forecast_returns_response():

    response_data = {
        "latitude": -25.43,
        "longitude": -49.27,
        "timezone": "America/Sao_Paulo",
        "hourly": {
            "time": ["2026-12-21T10:00"],
            "temperature_2m": [22.5],
            "relative_humidity_2m": [70],
            "precipitation": [0.0],
            "wind_speed_10m": [10.0],
        },
    }

    respx.get(FORECAST_BASE_URL).mock(
        return_value=httpx.Response(
            200,
            json=response_data,
        )
    )

    request = OpenMeteoForecastRequest(
        latitude=-25.43,
        longitude=-49.27,
        forecast_days=1,
    )

    result = await get_forecast(request)

    assert result == response_data


@pytest.mark.asyncio
@respx.mock
async def test_get_forecast_raises_http_error():

    respx.get(FORECAST_BASE_URL).mock(
        return_value=httpx.Response(500)
    )

    request = OpenMeteoForecastRequest(
        latitude=-25.43,
        longitude=-49.27,
        forecast_days=1,
    )

    with pytest.raises(httpx.HTTPStatusError):
        await get_forecast(request)
