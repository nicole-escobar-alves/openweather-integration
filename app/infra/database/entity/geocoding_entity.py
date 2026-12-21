
from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.infra.database.base import Base


class GeocodingEntity(Base):

    __tablename__ = "locations"

    external_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    latitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    longitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    elevation: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    country_id: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    country: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    forecasts: Mapped[list["WeatherForecastEntity"]] = relationship(
        back_populates="location",
        cascade="all, delete-orphan"
    )
