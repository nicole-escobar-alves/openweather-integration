
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database.entity.forecast_entity import WeatherForecastEntity
from app.domain.mapper.forecast_mapper import ForecastMapper

from sqlalchemy.dialects.postgresql import insert


class WeatherForecastRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_weather_forecast(
        self,
        forecasts: list[WeatherForecastEntity]
    ) -> list[WeatherForecastEntity]:

        if not forecasts:
            return []

        values = ForecastMapper.to_insert_values(forecasts)

        statement = insert(WeatherForecastEntity).values(values)

        statement = statement.on_conflict_do_update(
            constraint="uq_location_forecast_time",
            set_={
                "temperature_2m": statement.excluded.temperature_2m,
                "relative_humidity_2m": statement.excluded.relative_humidity_2m,
                "precipitation": statement.excluded.precipitation,
                "wind_speed_10m": statement.excluded.wind_speed_10m,
            }
        ).returning(WeatherForecastEntity)

        result = await self.db.execute(statement)

        return list(result.scalars().all())
