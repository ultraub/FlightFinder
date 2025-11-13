"""Flight search service with business logic."""
from datetime import datetime
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from loguru import logger

from app.models import FlightSearch, FlightOffer
from app.schemas import FlightSearchRequest
from app.services.amadeus_client import AmadeusClient
from app.config import settings


class FlightService:
    """Service for handling flight search operations."""

    def __init__(self, db: AsyncSession) -> None:
        """Initialize flight service."""
        self.db = db
        self.amadeus_client: Optional[AmadeusClient] = None

        if settings.has_amadeus_config:
            self.amadeus_client = AmadeusClient()
            logger.info("Initialized Amadeus client")

    async def search_flights(
        self, search_request: FlightSearchRequest
    ) -> tuple[int, list[FlightOffer]]:
        """
        Search for flights and store results.

        Args:
            search_request: Flight search request parameters

        Returns:
            Tuple of (search_id, list of flight offers)
        """
        # Create search record
        search = FlightSearch(
            origin=search_request.origin,
            destination=search_request.destination,
            departure_date=datetime.fromisoformat(search_request.departure_date),
            return_date=datetime.fromisoformat(search_request.return_date)
            if search_request.return_date
            else None,
            adults=search_request.adults,
            children=search_request.children,
            direct_only=search_request.direct_only,
            max_price=search_request.max_price,
            currency=search_request.currency,
            user_email=search_request.user_email,
        )

        self.db.add(search)
        await self.db.flush()  # Get the ID without committing

        search_id = search.id
        offers: list[FlightOffer] = []

        try:
            # Search using available API
            if self.amadeus_client:
                offers = await self._search_with_amadeus(search_request, search_id)
            else:
                logger.warning("No flight API configured. Please configure Amadeus API.")
                return search_id, []

            # Store offers in database
            for offer in offers:
                self.db.add(offer)

            await self.db.commit()
            logger.info(f"Stored {len(offers)} flight offers for search {search_id}")

            return search_id, offers

        except Exception as e:
            await self.db.rollback()
            logger.error(f"Error during flight search: {e}")
            raise

    async def _search_with_amadeus(
        self, request: FlightSearchRequest, search_id: int
    ) -> list[FlightOffer]:
        """Search flights using Amadeus API."""
        if not self.amadeus_client:
            return []

        raw_offers = await self.amadeus_client.search_flight_offers(
            origin=request.origin,
            destination=request.destination,
            departure_date=request.departure_date,
            return_date=request.return_date,
            adults=request.adults,
            children=request.children,
            direct_only=request.direct_only,
            currency=request.currency,
        )

        offers: list[FlightOffer] = []

        for raw_offer in raw_offers:
            parsed = self.amadeus_client.parse_flight_offer(raw_offer)

            if not parsed:
                continue

            # Apply price filter if specified
            if request.max_price and parsed["price"] > request.max_price:
                continue

            offer = FlightOffer(
                search_id=search_id,
                origin=parsed["origin"],
                destination=parsed["destination"],
                departure_date=datetime.fromisoformat(parsed["departure_date"]),
                return_date=datetime.fromisoformat(parsed["return_date"])
                if parsed.get("return_date")
                else None,
                price=parsed["price"],
                currency=parsed["currency"],
                outbound_carrier=parsed["outbound_carrier"],
                inbound_carrier=parsed.get("inbound_carrier"),
                is_direct=parsed["is_direct"],
                duration_minutes=parsed.get("duration_minutes"),
                flight_data=parsed.get("flight_data"),
                api_provider="amadeus",
            )

            offers.append(offer)

        # Sort by price (cheapest first)
        offers.sort(key=lambda x: x.price)

        return offers

    async def get_search_results(
        self, search_id: int, limit: Optional[int] = None
    ) -> list[FlightOffer]:
        """
        Get stored flight offers for a search.

        Args:
            search_id: ID of the search
            limit: Optional limit on number of results

        Returns:
            List of flight offers
        """
        query = (
            select(FlightOffer)
            .where(FlightOffer.search_id == search_id)
            .order_by(FlightOffer.price)
        )

        if limit:
            query = query.limit(limit)

        result = await self.db.execute(query)
        offers = result.scalars().all()

        return list(offers)

    async def get_cheapest_flights(
        self,
        origin: str,
        destination: str,
        limit: int = 10,
        days: int = 30,
    ) -> list[FlightOffer]:
        """
        Get cheapest flights from recent searches.

        Args:
            origin: Origin airport code
            destination: Destination airport code
            limit: Maximum number of results
            days: Number of days to look back

        Returns:
            List of cheapest flight offers
        """
        from datetime import timedelta

        cutoff_date = datetime.utcnow() - timedelta(days=days)

        query = (
            select(FlightOffer)
            .where(
                FlightOffer.origin == origin.upper(),
                FlightOffer.destination == destination.upper(),
                FlightOffer.created_at >= cutoff_date,
            )
            .order_by(FlightOffer.price)
            .limit(limit)
        )

        result = await self.db.execute(query)
        offers = result.scalars().all()

        return list(offers)
