
from fastapi import Query
from pydantic import BaseModel, Field

class Geocoding(BaseModel):
  
    name: str = Field(..., min_length=1, max_length=100, description="Name of the city.")
    language: str = Field("Portuguese", min_length=1, max_length=100, description="Return translated results.")
    count: int = Field(
        default=10,
        ge=1,
        le=100,
        description="The number of search results to return."
    )
    countryCode: str = Field("Brazil", min_length=1, max_length=100, description="Country code, which the results will be filtered for.")
   