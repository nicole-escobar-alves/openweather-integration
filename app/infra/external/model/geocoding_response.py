
from pydantic import BaseModel, Field

class OpenMeteoGeocodingResponse(BaseModel):

    id: int
    name: str
    latitude: float
    longitude: float
    elevation: float | None = None
    postcodes: list[str] | None = None
    country_id: int | None = None
    country: str | None = None

