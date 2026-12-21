from pydantic import BaseModel, ConfigDict


class GeocodingResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    external_id: int
    name: str
    latitude: float
    longitude: float
    elevation: float | None = None
    country_id: int | None = None
    country: str | None = None