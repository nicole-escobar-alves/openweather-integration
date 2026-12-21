
from unittest.mock import AsyncMock, patch

import pytest

from app.api.schemas.geocoding_request import GeocodingRequest
from app.domain.model.geocoding import Location
from app.infra.external.model.geocoding_response import (
    OpenMeteoGeocodingResponse,
)
from app.service.geocoding_service import GeocodingService


@pytest.fixture
def repository():
    return AsyncMock()


@pytest.fixture
def service(repository):
    return GeocodingService(repository)


@pytest.fixture
def external_location():
    return OpenMeteoGeocodingResponse(
        id=123,
        name="Curitiba",
        latitude=-25.43,
        longitude=-49.27,
        elevation=934.0,
        country_id=76,
        country="Brazil",
    )


@pytest.fixture
def location():
    return Location(
        external_id=123,
        name="Curitiba",
        latitude=-25.43,
        longitude=-49.27,
        elevation=934.0,
        country_id=76,
        country="Brazil",
    )


@pytest.mark.asyncio
async def test_get_geocoding_calls_external_api_and_saves_locations(
    service,
    repository,
    external_location,
    location,
):
    request = GeocodingRequest(name="Curitiba")

    repository.save_or_update.return_value = [location]

    with patch(
        "app.service.geocoding_service.get_city_or_postal_code",
        new_callable=AsyncMock,
        return_value=[external_location],
    ) as external_call:

        result = await service.get_geocoding(request)

    external_call.assert_awaited_once_with(request)
    repository.save_or_update.assert_awaited_once()

    assert result == [location]


@pytest.mark.asyncio
async def test_get_geocoding_returns_empty_list(
    service,
    repository,
):
    request = GeocodingRequest(name="Unknown City")

    repository.save_or_update.return_value = []

    with patch(
        "app.service.geocoding_service.get_city_or_postal_code",
        new_callable=AsyncMock,
        return_value=[],
    ):

        result = await service.get_geocoding(request)

    repository.save_or_update.assert_awaited_once_with([])

    assert result == []


@pytest.mark.asyncio
async def test_get_geocoding_by_id_returns_location(
    service,
    repository,
    location,
):
    repository.get_by_geocoding_id.return_value = location

    result = await service.get_geocoding_by_id(123)

    repository.get_by_geocoding_id.assert_awaited_once_with(123)

    assert result == location


@pytest.mark.asyncio
async def test_get_geocoding_by_id_returns_none_when_not_found(
    service,
    repository,
):
    repository.get_by_geocoding_id.return_value = None

    result = await service.get_geocoding_by_id(999)

    repository.get_by_geocoding_id.assert_awaited_once_with(999)

    assert result is None
