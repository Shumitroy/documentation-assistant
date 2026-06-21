"""
Configuration module for the Documentation Assistant.
"""

import os
from dotenv import load_dotenv


load_dotenv()


class Settings:
    """
    Store application settings loaded from the .env file.
    """

    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "mock")

    GROQ_API_KEY: str | None = os.getenv("GROQ_API_KEY")
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    ANTHROPIC_API_KEY: str | None = os.getenv("ANTHROPIC_API_KEY")
    ANTHROPIC_MODEL: str = os.getenv(
        "ANTHROPIC_MODEL",
        "claude-3-5-sonnet-latest"
    )


settings = Settings()