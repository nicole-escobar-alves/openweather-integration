from app.domain.mapper.geocoding_mapper import GeocodingMapper
from app.domain.model.geocoding import Location
from app.infra.external.model.geocoding_response import OpenMeteoGeocodingResponse


def test_from_external_maps_location_and_optional_country_fields():
    response = OpenMeteoGeocodingResponse(
        id=123,
        name="Curitiba",
        latitude=-25.43,
        longitude=-49.27,
        elevation=934.0,
        country_id=76,
        country="Brazil",
    )

    result = GeocodingMapper.from_external(response)

    assert result == Location(
        external_id=123,
        name="Curitiba",
        latitude=-25.43,
        longitude=-49.27,
        elevation=934.0,
        country_id=76,
        country="Brazil",
    )


def test_location_entity_round_trip_preserves_optional_values():
    location = Location(
        external_id=123,
        name="Curitiba",
        latitude=-25.43,
        longitude=-49.27,
    )

    entity = GeocodingMapper.to_entity(location)
    result = GeocodingMapper.from_entity(entity)

    assert result == location
