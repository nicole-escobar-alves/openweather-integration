import httpx
from app.api.schemas.geocoding_request import GeocodingRequest
from app.domain.model.geocoding import Location 
from app.infra.external.model.geocoding_response import OpenMeteoGeocodingResponse
from app.infra.external.model.forecast_request import OpenMeteoForecastRequest


from app.infra.external.config import (
    FORECAST_BASE_URL,
    GEOCODING_BASE_URL,
)

async def get_forecast(request: OpenMeteoForecastRequest) -> dict:
  
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(FORECAST_BASE_URL, params=request.model_dump(exclude_none=True))
        response.raise_for_status()

        return response.json()

async def get_city_or_postal_code(geo: GeocodingRequest) -> list[OpenMeteoGeocodingResponse]:

    async with httpx.AsyncClient(timeout=10.0) as client:
            
        response = await client.get(
            GEOCODING_BASE_URL, 
            params=geo.model_dump(exclude_none=True)
        )
        
        response.raise_for_status()

        data = response.json()

        return [
            OpenMeteoGeocodingResponse.model_validate(result)
            for result in data.get("results", [])
        ]

