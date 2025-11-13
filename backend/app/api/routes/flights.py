"""Flight search API routes."""
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from loguru import logger

from app.database import get_db
from app.schemas import (
    FlightSearchRequest,
    FlightSearchResponse,
    FlightOfferResponse,
)
from app.services import FlightService

router = APIRouter(prefix="/api/flights", tags=["flights"])


@router.post("/search", response_model=FlightSearchResponse)
async def search_flights(
    search_request: FlightSearchRequest,
    db: AsyncSession = Depends(get_db),
) -> FlightSearchResponse:
    """
    Search for flight offers.

    This endpoint searches for flights using the configured API provider
    (Amadeus recommended) and returns matching offers sorted by price.

    Args:
        search_request: Flight search parameters
        db: Database session

    Returns:
        Flight search response with offers
    """
    start_time = datetime.utcnow()

    try:
        flight_service = FlightService(db)
        search_id, offers = await flight_service.search_flights(search_request)

        # Calculate search time
        end_time = datetime.utcnow()
        search_time_ms = int((end_time - start_time).total_seconds() * 1000)

        # Convert to response models
        offer_responses = [
            FlightOfferResponse(
                id=offer.id,
                origin=offer.origin,
                destination=offer.destination,
                departure_date=offer.departure_date,
                return_date=offer.return_date,
                price=offer.price,
                currency=offer.currency,
                outbound_carrier=offer.outbound_carrier,
                inbound_carrier=offer.inbound_carrier,
                is_direct=offer.is_direct,
                duration_minutes=offer.duration_minutes,
                booking_link=offer.booking_link,
                api_provider=offer.api_provider,
            )
            for offer in offers
        ]

        logger.info(
            f"Search completed: {search_request.origin} -> {search_request.destination}, "
            f"found {len(offers)} offers in {search_time_ms}ms"
        )

        return FlightSearchResponse(
            search_id=search_id,
            offers=offer_responses,
            total_results=len(offers),
            search_time_ms=search_time_ms,
        )

    except Exception as e:
        logger.error(f"Flight search failed: {e}")
        raise HTTPException(status_code=500, detail=f"Flight search failed: {str(e)}")


@router.get("/search/{search_id}", response_model=list[FlightOfferResponse])
async def get_search_results(
    search_id: int,
    limit: Optional[int] = Query(default=None, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> list[FlightOfferResponse]:
    """
    Get results from a previous search.

    Args:
        search_id: ID of the search
        limit: Optional limit on number of results
        db: Database session

    Returns:
        List of flight offers
    """
    try:
        flight_service = FlightService(db)
        offers = await flight_service.get_search_results(search_id, limit)

        return [
            FlightOfferResponse(
                id=offer.id,
                origin=offer.origin,
                destination=offer.destination,
                departure_date=offer.departure_date,
                return_date=offer.return_date,
                price=offer.price,
                currency=offer.currency,
                outbound_carrier=offer.outbound_carrier,
                inbound_carrier=offer.inbound_carrier,
                is_direct=offer.is_direct,
                duration_minutes=offer.duration_minutes,
                booking_link=offer.booking_link,
                api_provider=offer.api_provider,
            )
            for offer in offers
        ]

    except Exception as e:
        logger.error(f"Failed to get search results: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get search results: {str(e)}")


@router.get("/cheapest", response_model=list[FlightOfferResponse])
async def get_cheapest_flights(
    origin: str = Query(..., min_length=3, max_length=3),
    destination: str = Query(..., min_length=3, max_length=3),
    limit: int = Query(default=10, ge=1, le=50),
    days: int = Query(default=30, ge=1, le=90),
    db: AsyncSession = Depends(get_db),
) -> list[FlightOfferResponse]:
    """
    Get cheapest flights from recent searches.

    Args:
        origin: Origin airport code
        destination: Destination airport code
        limit: Maximum number of results
        days: Number of days to look back
        db: Database session

    Returns:
        List of cheapest flight offers
    """
    try:
        flight_service = FlightService(db)
        offers = await flight_service.get_cheapest_flights(
            origin=origin,
            destination=destination,
            limit=limit,
            days=days,
        )

        return [
            FlightOfferResponse(
                id=offer.id,
                origin=offer.origin,
                destination=offer.destination,
                departure_date=offer.departure_date,
                return_date=offer.return_date,
                price=offer.price,
                currency=offer.currency,
                outbound_carrier=offer.outbound_carrier,
                inbound_carrier=offer.inbound_carrier,
                is_direct=offer.is_direct,
                duration_minutes=offer.duration_minutes,
                booking_link=offer.booking_link,
                api_provider=offer.api_provider,
            )
            for offer in offers
        ]

    except Exception as e:
        logger.error(f"Failed to get cheapest flights: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get cheapest flights: {str(e)}")
