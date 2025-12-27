"""
Application settings and configuration.
"""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""

    # Flask settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "fallback-secret-key-for-dev")
    FLASK_ENV: str = os.getenv("FLASK_ENV", "development")

    # Database settings
    DB_NAME: str = os.getenv("DB_NAME", "contract_db")
    DB_USER: str = os.getenv("DB_USER", "root")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: int = int(os.getenv("DB_PORT", "3306"))

    # OpenSearch settings
    OPENSEARCH_HOST: str = os.getenv("OPENSEARCH_HOST", "localhost")
    OPENSEARCH_PORT: int = int(os.getenv("OPENSEARCH_PORT", "9200"))
    OPENSEARCH_USER: Optional[str] = os.getenv("OPENSEARCH_USER")
    OPENSEARCH_PASSWORD: Optional[str] = os.getenv("OPENSEARCH_PASSWORD")

    # LLM API keys
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    # Application settings
    DEFAULT_USER_ID: str = os.getenv("DEFAULT_USER_ID", "1")
    UPLOAD_FOLDER: str = os.getenv("UPLOAD_FOLDER", "PDFS")
    MAX_FILE_SIZE: int = int(os.getenv("MAX_FILE_SIZE", "10485760"))  # 10MB
    MAX_TOKEN_LENGTH: int = int(os.getenv("MAX_TOKEN_LENGTH", "100000"))

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    @property
    def database_url(self) -> str:
        """MySQL database connection URL."""
        return f"mysql+mysqlconnector://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def opensearch_url(self) -> str:
        """OpenSearch connection URL."""
        auth = ""
        if self.OPENSEARCH_USER and self.OPENSEARCH_PASSWORD:
            auth = f"{self.OPENSEARCH_USER}:{self.OPENSEARCH_PASSWORD}@"
        return f"http://{auth}{self.OPENSEARCH_HOST}:{self.OPENSEARCH_PORT}"


# Validate required settings
def validate_settings(settings: Settings) -> None:
    """Validate that required settings are present."""
    required = ["GOOGLE_API_KEY", "OPENAI_API_KEY", "SECRET_KEY"]
    missing = [key for key in required if not getattr(settings, key)]
    if missing:
        raise ValueError(f"Missing required environment variables: {', '.join(missing)}")


# Validate settings on import
settings = Settings()
validate_settings(settings)
