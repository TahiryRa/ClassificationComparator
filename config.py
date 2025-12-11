"""
Configuration management for ClassificationComparator.
Handles environment-specific settings and provides centralized configuration.
"""
import os
from typing import Any, Dict, Optional
from pathlib import Path
import logging


class Config:
    """Base configuration class with defaults."""

    # Application
    APP_ENV: str = os.getenv("APP_ENV", "development")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    # Paths
    BASE_DIR: Path = Path(__file__).parent
    DATA_DIR: Path = BASE_DIR / "data"
    CACHE_DIR: Path = Path(os.getenv("CACHE_DIR", ".cache"))
    LOG_DIR: Path = BASE_DIR / "logs"

    # Server (Streamlit)
    STREAMLIT_SERVER_PORT: int = int(os.getenv("STREAMLIT_SERVER_PORT", "8501"))
    STREAMLIT_SERVER_ADDRESS: str = os.getenv("STREAMLIT_SERVER_ADDRESS", "localhost")
    STREAMLIT_SERVER_HEADLESS: bool = (
        os.getenv("STREAMLIT_SERVER_HEADLESS", "false").lower() == "true"
    )

    # Model defaults
    DEFAULT_TEST_SIZE: float = float(os.getenv("DEFAULT_TEST_SIZE", "0.2"))
    DEFAULT_RANDOM_STATE: int = int(os.getenv("DEFAULT_RANDOM_STATE", "42"))
    DEFAULT_MISSING_STRATEGY: str = os.getenv("DEFAULT_MISSING_STRATEGY", "mean")
    DEFAULT_SCALING: str = os.getenv("DEFAULT_SCALING", "standard")

    # Performance
    ENABLE_CACHE: bool = os.getenv("ENABLE_CACHE", "true").lower() == "true"
    MAX_UPLOAD_SIZE_MB: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", "100"))

    # Logging
    LOG_FILE: str = os.getenv("LOG_FILE", "app.log")
    LOG_FORMAT: str = os.getenv("LOG_FORMAT", "text")
    LOG_ROTATION: str = os.getenv("LOG_ROTATION", "1d")

    # Security
    ALLOWED_ORIGINS: str = os.getenv("ALLOWED_ORIGINS", "*")
    RATE_LIMIT_ENABLED: bool = os.getenv("RATE_LIMIT_ENABLED", "false").lower() == "true"
    RATE_LIMIT_PER_MINUTE: int = int(os.getenv("RATE_LIMIT_PER_MINUTE", "60"))

    # Monitoring
    ENABLE_METRICS: bool = os.getenv("ENABLE_METRICS", "false").lower() == "true"
    METRICS_PORT: int = int(os.getenv("METRICS_PORT", "9090"))

    @classmethod
    def ensure_directories(cls) -> None:
        """Create necessary directories if they don't exist."""
        for directory in [cls.DATA_DIR, cls.CACHE_DIR, cls.LOG_DIR]:
            directory.mkdir(parents=True, exist_ok=True)

    @classmethod
    def get_config(cls) -> Dict[str, Any]:
        """Return all configuration as a dictionary."""
        return {
            key: getattr(cls, key)
            for key in dir(cls)
            if not key.startswith("_") and key.isupper()
        }

    @classmethod
    def is_production(cls) -> bool:
        """Check if running in production environment."""
        return cls.APP_ENV.lower() == "production"

    @classmethod
    def is_development(cls) -> bool:
        """Check if running in development environment."""
        return cls.APP_ENV.lower() == "development"

    @classmethod
    def setup_logging(cls) -> logging.Logger:
        """Configure and return logger instance."""
        cls.ensure_directories()

        # Create logger
        logger = logging.getLogger("classification_comparator")
        logger.setLevel(getattr(logging, cls.LOG_LEVEL.upper()))

        # Remove existing handlers
        logger.handlers.clear()

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, cls.LOG_LEVEL.upper()))

        # File handler
        log_file_path = cls.LOG_DIR / cls.LOG_FILE
        file_handler = logging.FileHandler(log_file_path)
        file_handler.setLevel(getattr(logging, cls.LOG_LEVEL.upper()))

        # Formatter
        if cls.LOG_FORMAT == "json":
            formatter = logging.Formatter(
                '{"time": "%(asctime)s", "level": "%(levelname)s", '
                '"module": "%(module)s", "message": "%(message)s"}'
            )
        else:
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )

        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        return logger


class DevelopmentConfig(Config):
    """Development-specific configuration."""

    DEBUG = True
    LOG_LEVEL = "DEBUG"


class ProductionConfig(Config):
    """Production-specific configuration."""

    DEBUG = False
    LOG_LEVEL = "WARNING"
    STREAMLIT_SERVER_HEADLESS = True


class TestingConfig(Config):
    """Testing-specific configuration."""

    DEBUG = True
    LOG_LEVEL = "DEBUG"
    ENABLE_CACHE = False


def get_config() -> Config:
    """Get configuration based on APP_ENV environment variable."""
    env = os.getenv("APP_ENV", "development").lower()

    config_map = {
        "development": DevelopmentConfig,
        "production": ProductionConfig,
        "testing": TestingConfig,
    }

    config_class = config_map.get(env, DevelopmentConfig)
    config_class.ensure_directories()

    return config_class


# Initialize configuration
config = get_config()
logger = config.setup_logging()
