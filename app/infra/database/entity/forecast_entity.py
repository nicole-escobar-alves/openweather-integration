
from datetime import datetime

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
    Integer,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infra.database.base import Base


class WeatherForecastEntity(Base):

    __tablename__ = "weather_forecasts"

    __table_args__ = (
        UniqueConstraint(
            "location_id",
            "forecast_time",
            name="uq_location_forecast_time"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    location_id: Mapped[int] = mapped_column(
        ForeignKey("locations.external_id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    forecast_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    temperature_2m: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    relative_humidity_2m: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    precipitation: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    wind_speed_10m: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    location: Mapped["GeocodingEntity"] = relationship(
        back_populates="forecasts"
    )
