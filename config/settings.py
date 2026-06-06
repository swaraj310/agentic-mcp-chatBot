"""
Application settings and environment configuration.
"""

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()


class Settings:
    """
    Centralized application settings.
    """

    # -------------------------
    # LLM Configuration
    # -------------------------
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    GROQ_MODEL = os.getenv(
        "GROQ_MODEL",
        "llama-3.3-70b-versatile"
    )

    TEMPERATURE = float(
        os.getenv("TEMPERATURE", "0")
    )

    MAX_TOKENS = int(
        os.getenv("MAX_TOKENS", "2048")
    )

    # -------------------------
    # Application
    # -------------------------
    APP_TITLE = os.getenv(
        "APP_TITLE",
        "🧰 MCP Chat"
    )

    APP_ICON = os.getenv(
        "APP_ICON",
        "🧰"
    )

    # -------------------------
    # Memory
    # -------------------------
    MEMORY_FILE = os.getenv(
        "MEMORY_FILE",
        "data/memory.json"
    )

    MAX_SESSION_MESSAGES = int(
        os.getenv(
            "MAX_SESSION_MESSAGES",
            "100"
        )
    )

    # -------------------------
    # Streamlit
    # -------------------------
    PAGE_LAYOUT = os.getenv(
        "PAGE_LAYOUT",
        "centered"
    )

    # -------------------------
    # MCP
    # -------------------------
    MCP_TIMEOUT = int(
        os.getenv(
            "MCP_TIMEOUT",
            "60"
        )
    )

    # -------------------------
    # Validation
    # -------------------------
    @classmethod
    def validate(cls):
        """
        Validate required settings.
        """

        if cls.LLM_PROVIDER == "groq":
            if not cls.GROQ_API_KEY:
                raise ValueError(
                    "GROQ_API_KEY is missing in .env"
                )

    @classmethod
    def get_model_name(cls):
        return cls.GROQ_MODEL