"""Main FastAPI application."""
from contextlib import asynccontextmanager
from datetime import datetime
from typing import AsyncGenerator

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from loguru import logger

from app.config import settings
from app.database import init_db
from app.logging_config import setup_logging
from app.schemas import HealthCheckResponse, ErrorResponse
from app.api.routes import flights


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan manager."""
    # Startup
    logger.info("Starting FlightFinder application...")
    setup_logging()

    # Initialize database
    await init_db()
    logger.info("Database initialized")

    # Log configuration
    logger.info(f"Debug mode: {settings.debug}")
    logger.info(f"Database: {settings.database_url}")
    logger.info(f"Amadeus API configured: {settings.has_amadeus_config}")
    logger.info(f"AviationStack API configured: {settings.has_aviationstack_config}")
    logger.info(f"RapidAPI configured: {settings.has_rapidapi_config}")

    yield

    # Shutdown
    logger.info("Shutting down FlightFinder application...")


# Create FastAPI app
app = FastAPI(
    title="FlightFinder API",
    description="Modern flight search and comparison API with multiple provider support",
    version="2.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle uncaught exceptions."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            error="Internal server error",
            detail=str(exc) if settings.debug else "An unexpected error occurred",
            timestamp=datetime.utcnow(),
        ).model_dump(mode="json"),
    )


# Include routers
app.include_router(flights.router)


@app.get("/", tags=["root"])
async def root() -> dict[str, str]:
    """Root endpoint."""
    return {
        "message": "Welcome to FlightFinder API v2.0",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", response_model=HealthCheckResponse, tags=["health"])
async def health_check() -> HealthCheckResponse:
    """Health check endpoint."""
    return HealthCheckResponse(
        status="healthy",
        timestamp=datetime.utcnow(),
        version="2.0.0",
        api_providers={
            "amadeus": settings.has_amadeus_config,
            "aviationstack": settings.has_aviationstack_config,
            "rapidapi": settings.has_rapidapi_config,
        },
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )
