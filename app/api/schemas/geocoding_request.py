from pydantic import BaseModel, Field


class GeocodingRequest(BaseModel):

    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Name of the city."
    )

    language: str = Field(
        default="pt",
        description="Response language."
    )

    count: int = Field(
        default=10,
        ge=1,
        le=100
    )

    country_code: str | None = Field(
        default="BR",
        min_length=2,
        max_length=2
    )