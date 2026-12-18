import httpx
from app.infra.external.model.forecast import Forecast

from app.infra.external.config import (
    FORECAST_BASE_URL,
    GEOCODING_BASE_URL,
)

async def Get_weather() -> dict:
    
    params = Forecast(
        latitude=-23.55,
        longitude=-46.63
    )

        
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(FORECAST_BASE_URL, params=params.model_dump(exclude_none=True))
        response.raise_for_status()



        return response.json()