"""Amadeus API client for modern flight search."""
from datetime import datetime
from typing import Optional, Any
import aiohttp
from loguru import logger
from app.config import settings


class AmadeusClient:
    """Client for Amadeus Flight API with async support."""

    def __init__(self) -> None:
        """Initialize Amadeus client."""
        self.api_key = settings.amadeus_api_key
        self.api_secret = settings.amadeus_api_secret
        self.base_url = settings.amadeus_api_endpoint
        self.access_token: Optional[str] = None
        self.token_expires_at: Optional[datetime] = None

    async def _get_access_token(self) -> str:
        """Get or refresh OAuth access token."""
        # Check if token is still valid
        if self.access_token and self.token_expires_at:
            if datetime.utcnow() < self.token_expires_at:
                return self.access_token

        # Request new token
        async with aiohttp.ClientSession() as session:
            url = f"{self.base_url}/v1/security/oauth2/token"
            data = {
                "grant_type": "client_credentials",
                "client_id": self.api_key,
                "client_secret": self.api_secret,
            }
            headers = {"Content-Type": "application/x-www-form-urlencoded"}

            try:
                async with session.post(url, data=data, headers=headers) as response:
                    response.raise_for_status()
                    result = await response.json()

                    self.access_token = result["access_token"]
                    expires_in = result.get("expires_in", 1800)  # Default 30 minutes

                    # Set expiration to 5 minutes before actual expiration
                    from datetime import timedelta
                    self.token_expires_at = datetime.utcnow() + timedelta(seconds=expires_in - 300)

                    logger.info("Successfully obtained Amadeus access token")
                    return self.access_token

            except aiohttp.ClientError as e:
                logger.error(f"Failed to get Amadeus access token: {e}")
                raise Exception("Failed to authenticate with Amadeus API") from e

    async def search_flight_offers(
        self,
        origin: str,
        destination: str,
        departure_date: str,
        return_date: Optional[str] = None,
        adults: int = 1,
        children: int = 0,
        direct_only: bool = False,
        max_results: int = 50,
        currency: str = "USD",
    ) -> list[dict[str, Any]]:
        """
        Search for flight offers using Amadeus API.

        Args:
            origin: Origin airport IATA code
            destination: Destination airport IATA code
            departure_date: Departure date (YYYY-MM-DD)
            return_date: Return date (YYYY-MM-DD) for round-trip
            adults: Number of adult passengers
            children: Number of child passengers
            direct_only: Whether to search only direct flights
            max_results: Maximum number of results to return
            currency: Currency code for prices

        Returns:
            List of flight offer dictionaries
        """
        token = await self._get_access_token()

        async with aiohttp.ClientSession() as session:
            url = f"{self.base_url}/v2/shopping/flight-offers"

            params: dict[str, Any] = {
                "originLocationCode": origin.upper(),
                "destinationLocationCode": destination.upper(),
                "departureDate": departure_date,
                "adults": adults,
                "currencyCode": currency,
                "max": max_results,
            }

            if return_date:
                params["returnDate"] = return_date

            if children > 0:
                params["children"] = children

            if direct_only:
                params["nonStop"] = "true"

            headers = {"Authorization": f"Bearer {token}"}

            try:
                logger.info(
                    f"Searching flights: {origin} -> {destination} "
                    f"on {departure_date} (return: {return_date})"
                )

                async with session.get(url, params=params, headers=headers) as response:
                    if response.status == 200:
                        result = await response.json()
                        offers = result.get("data", [])
                        logger.info(f"Found {len(offers)} flight offers")
                        return offers
                    else:
                        error_text = await response.text()
                        logger.error(
                            f"Amadeus API error (status {response.status}): {error_text}"
                        )
                        return []

            except aiohttp.ClientError as e:
                logger.error(f"Failed to search flights: {e}")
                return []
            except Exception as e:
                logger.error(f"Unexpected error during flight search: {e}")
                return []

    def parse_flight_offer(self, offer: dict[str, Any]) -> dict[str, Any]:
        """
        Parse Amadeus flight offer into simplified format.

        Args:
            offer: Raw Amadeus flight offer dictionary

        Returns:
            Simplified flight offer dictionary
        """
        try:
            # Extract price
            price_info = offer.get("price", {})
            total_price = float(price_info.get("total", 0))
            currency = price_info.get("currency", "USD")

            # Extract itinerary information
            itineraries = offer.get("itineraries", [])
            if not itineraries:
                return {}

            # Get outbound flight info
            outbound = itineraries[0]
            outbound_segments = outbound.get("segments", [])

            if not outbound_segments:
                return {}

            first_segment = outbound_segments[0]
            last_segment = outbound_segments[-1]

            origin = first_segment.get("departure", {}).get("iataCode", "")
            destination = last_segment.get("arrival", {}).get("iataCode", "")
            departure_date_str = first_segment.get("departure", {}).get("at", "")
            carrier_code = first_segment.get("carrierCode", "")

            # Calculate total duration
            duration_str = outbound.get("duration", "PT0H")
            duration_minutes = self._parse_duration(duration_str)

            # Check if direct flight
            is_direct = len(outbound_segments) == 1

            # Handle return flight if exists
            return_date_str = None
            inbound_carrier = None
            if len(itineraries) > 1:
                inbound = itineraries[1]
                inbound_segments = inbound.get("segments", [])
                if inbound_segments:
                    return_date_str = inbound_segments[0].get("departure", {}).get("at", "")
                    inbound_carrier = inbound_segments[0].get("carrierCode", "")

            return {
                "origin": origin,
                "destination": destination,
                "departure_date": departure_date_str,
                "return_date": return_date_str,
                "price": total_price,
                "currency": currency,
                "outbound_carrier": carrier_code,
                "inbound_carrier": inbound_carrier,
                "is_direct": is_direct,
                "duration_minutes": duration_minutes,
                "flight_data": offer,  # Store full offer for reference
            }

        except Exception as e:
            logger.error(f"Failed to parse flight offer: {e}")
            return {}

    @staticmethod
    def _parse_duration(duration_str: str) -> int:
        """
        Parse ISO 8601 duration string to minutes.

        Args:
            duration_str: ISO 8601 duration string (e.g., 'PT2H30M')

        Returns:
            Total duration in minutes
        """
        import re

        hours = 0
        minutes = 0

        hours_match = re.search(r"(\d+)H", duration_str)
        if hours_match:
            hours = int(hours_match.group(1))

        minutes_match = re.search(r"(\d+)M", duration_str)
        if minutes_match:
            minutes = int(minutes_match.group(1))

        return hours * 60 + minutes
