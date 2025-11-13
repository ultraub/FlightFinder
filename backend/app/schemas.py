"""Pydantic schemas for request/response validation."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, EmailStr, field_validator


class FlightSearchRequest(BaseModel):
    """Schema for flight search request."""

    origin: str = Field(..., min_length=3, max_length=3, description="Origin airport code (IATA)")
    destination: str = Field(..., min_length=3, max_length=3, description="Destination airport code (IATA)")
    departure_date: str = Field(..., description="Departure date (YYYY-MM-DD)")
    return_date: Optional[str] = Field(None, description="Return date (YYYY-MM-DD) for round-trip")
    adults: int = Field(default=1, ge=1, le=9, description="Number of adult passengers")
    children: int = Field(default=0, ge=0, le=9, description="Number of child passengers")
    direct_only: bool = Field(default=False, description="Search for direct flights only")
    max_price: Optional[float] = Field(None, gt=0, description="Maximum price filter")
    currency: str = Field(default="USD", min_length=3, max_length=3, description="Currency code")
    user_email: Optional[EmailStr] = Field(None, description="Email for notifications")

    @field_validator("origin", "destination")
    @classmethod
    def validate_airport_code(cls, v: str) -> str:
        """Validate and uppercase airport codes."""
        return v.upper()

    @field_validator("currency")
    @classmethod
    def validate_currency(cls, v: str) -> str:
        """Validate and uppercase currency code."""
        return v.upper()


class FlightOfferResponse(BaseModel):
    """Schema for flight offer response."""

    id: int
    origin: str
    destination: str
    departure_date: datetime
    return_date: Optional[datetime]
    price: float
    currency: str
    outbound_carrier: str
    inbound_carrier: Optional[str]
    is_direct: bool
    duration_minutes: Optional[int]
    booking_link: Optional[str]
    api_provider: str

    class Config:
        from_attributes = True


class FlightSearchResponse(BaseModel):
    """Schema for flight search response."""

    search_id: int
    offers: list[FlightOfferResponse]
    total_results: int
    search_time_ms: int


class HealthCheckResponse(BaseModel):
    """Schema for health check response."""

    status: str = "healthy"
    timestamp: datetime
    version: str = "2.0.0"
    api_providers: dict[str, bool]


class ErrorResponse(BaseModel):
    """Schema for error responses."""

    error: str
    detail: Optional[str] = None
    timestamp: datetime
