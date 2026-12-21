from pydantic import BaseModel, Field

class ForecastRequest(BaseModel):

    location_id: int = Field(
        ...,
        gt=0,
        description="ID da localização cadastrada"
    )

    days: int = Field(
        default=1,
        ge=1,
        le=16,
        description="Quantidade de dias da previsão"
    )