"""Database models for flight data."""
from datetime import datetime
from typing import Optional
from sqlalchemy import String, Integer, Float, Boolean, DateTime, JSON, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class FlightSearch(Base):
    """Model for storing flight search requests."""

    __tablename__ = "flight_searches"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    origin: Mapped[str] = mapped_column(String(10), nullable=False, index=True)
    destination: Mapped[str] = mapped_column(String(10), nullable=False, index=True)
    departure_date: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    return_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    adults: Mapped[int] = mapped_column(Integer, default=1)
    children: Mapped[int] = mapped_column(Integer, default=0)
    direct_only: Mapped[bool] = mapped_column(Boolean, default=False)
    max_price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    currency: Mapped[str] = mapped_column(String(3), default="USD")
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
    user_email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)


class FlightOffer(Base):
    """Model for storing flight offers/results."""

    __tablename__ = "flight_offers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    search_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True, index=True)

    # Flight details
    origin: Mapped[str] = mapped_column(String(10), nullable=False)
    destination: Mapped[str] = mapped_column(String(10), nullable=False)
    departure_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    return_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    # Pricing
    price: Mapped[float] = mapped_column(Float, nullable=False, index=True)
    currency: Mapped[str] = mapped_column(String(3), default="USD")

    # Carrier info
    outbound_carrier: Mapped[str] = mapped_column(String(100), nullable=False)
    inbound_carrier: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    # Flight characteristics
    is_direct: Mapped[bool] = mapped_column(Boolean, default=False)
    duration_minutes: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    # Detailed flight data (JSON)
    flight_data: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)

    # Metadata
    api_provider: Mapped[str] = mapped_column(String(50), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False, index=True
    )
    booking_link: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class SavedFlight(Base):
    """Model for user-saved favorite flights."""

    __tablename__ = "saved_flights"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    offer_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    user_email: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    saved_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
