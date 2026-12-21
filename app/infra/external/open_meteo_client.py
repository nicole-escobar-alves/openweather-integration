import httpx
from app.domain.model.forecast import Forecast
from app.domain.model.geocoding import Location 
from app.infra.external.model.geocoding_response import OpenMeteoGeocodingResponse


from app.infra.external.config import (
    FORECAST_BASE_URL,
    GEOCODING_BASE_URL,
)

async def get_forecast() -> dict:
    
    params = Forecast(
        latitude=-23.55,
        longitude=-46.63
    )
  
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(FORECAST_BASE_URL, params=params.model_dump(exclude_none=True))
        response.raise_for_status()

        return response.json()

async def get_city_or_postal_code(geo: Location) -> list[OpenMeteoGeocodingResponse]:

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

