import pytest
from pydantic import ValidationError

from app.api.schemas.forecast_request import ForecastRequest
from app.api.schemas.geocoding_request import GeocodingRequest


def test_forecast_request_accepts_maximum_supported_days():
    request = ForecastRequest(location_id=1, days=16)

    assert request.days == 16


@pytest.mark.parametrize(
    "values",
    [
        {"location_id": 0},
        {"location_id": 1, "days": 0},
        {"location_id": 1, "days": 17},
    ],
)
def test_forecast_request_rejects_out_of_range_values(values):
    with pytest.raises(ValidationError):
        ForecastRequest(**values)


def test_geocoding_request_applies_defaults_and_rejects_invalid_count():
    request = GeocodingRequest(name="Curitiba")

    assert request.language == "pt"
    assert request.count == 10
    assert request.country_code == "BR"

    with pytest.raises(ValidationError):
        GeocodingRequest(name="Curitiba", count=101)
