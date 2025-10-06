"""
Application Configuration Management

Centralized configuration using environment variables with sensible defaults.
"""

import os
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Application
    app_name: str = Field(default="Traffic Counter Analysis API", description="Application name")
    app_version: str = Field(default="1.0.0", description="Application version")
    environment: str = Field(default="development", description="Environment (development, staging, production)")
    debug: bool = Field(default=False, description="Debug mode")
    
    # API Configuration
    api_host: str = Field(default="0.0.0.0", description="API host")
    api_port: int = Field(default=8000, description="API port")
    api_workers: int = Field(default=1, description="Number of API workers")
    
    # Logging
    log_level: str = Field(default="INFO", description="Logging level")
    log_format: str = Field(
        default="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        description="Log format"
    )
    log_file: Optional[str] = Field(default="logs/app.log", description="Log file path")
    
    # File Upload
    max_upload_size: int = Field(default=10 * 1024 * 1024, description="Max upload size in bytes (10MB)")
    allowed_extensions: list = Field(default=[".txt", ".dat", ".csv"], description="Allowed file extensions")
    
    # Analysis
    default_top_periods: int = Field(default=3, description="Default number of top periods to return")
    min_records_for_analysis: int = Field(default=3, description="Minimum records required for analysis")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached settings instance.
    
    Returns:
        Settings instance
    """
    return Settings()
