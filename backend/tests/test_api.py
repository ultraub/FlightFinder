"""Tests for API endpoints."""
import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_health_check() -> None:
    """Test health check endpoint."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data
        assert "api_providers" in data


@pytest.mark.asyncio
async def test_root_endpoint() -> None:
    """Test root endpoint."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "docs" in data


@pytest.mark.asyncio
async def test_search_flights_missing_required_fields() -> None:
    """Test flight search with missing required fields."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/flights/search", json={})
        assert response.status_code == 422  # Validation error
