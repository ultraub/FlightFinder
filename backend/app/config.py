"""Application configuration using Pydantic settings."""
from typing import Literal
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    # Application settings
    app_host: str = Field(default="0.0.0.0", description="Application host")
    app_port: int = Field(default=8000, description="Application port")
    debug: bool = Field(default=False, description="Debug mode")
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO", description="Logging level"
    )

    # Database settings
    database_url: str = Field(
        default="sqlite:///./flightfinder.db",
        description="Database connection URL"
    )

    # CORS settings
    cors_origins: str = Field(
        default="http://localhost:3000,http://localhost:5173",
        description="Comma-separated list of allowed CORS origins"
    )

    # Amadeus API (Recommended)
    amadeus_api_key: str = Field(default="", description="Amadeus API key")
    amadeus_api_secret: str = Field(default="", description="Amadeus API secret")
    amadeus_api_endpoint: str = Field(
        default="https://test.api.amadeus.com",
        description="Amadeus API endpoint"
    )

    # AviationStack API (Alternative)
    aviationstack_api_key: str = Field(default="", description="AviationStack API key")

    # RapidAPI Skyscanner (Legacy support)
    rapidapi_key: str = Field(default="", description="RapidAPI key")
    rapidapi_host: str = Field(
        default="skyscanner-skyscanner-flight-search-v1.p.rapidapi.com",
        description="RapidAPI host"
    )

    # Email settings (Optional)
    smtp_host: str = Field(default="smtp.gmail.com", description="SMTP host")
    smtp_port: int = Field(default=587, description="SMTP port")
    smtp_user: str = Field(default="", description="SMTP username")
    smtp_password: str = Field(default="", description="SMTP password")

    @property
    def cors_origins_list(self) -> list[str]:
        """Parse CORS origins from comma-separated string."""
        return [origin.strip() for origin in self.cors_origins.split(",")]

    @property
    def has_amadeus_config(self) -> bool:
        """Check if Amadeus API is configured."""
        return bool(self.amadeus_api_key and self.amadeus_api_secret)

    @property
    def has_aviationstack_config(self) -> bool:
        """Check if AviationStack API is configured."""
        return bool(self.aviationstack_api_key)

    @property
    def has_rapidapi_config(self) -> bool:
        """Check if RapidAPI is configured."""
        return bool(self.rapidapi_key)


# Global settings instance
settings = Settings()
