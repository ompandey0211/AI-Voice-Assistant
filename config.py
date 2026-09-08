"""Application configuration loaded from environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()

APP_TITLE = "PINKAI — Business AI Assistant"
APP_TAGLINE = "Secure AI support for operations, support, and knowledge work."
COMPANY_NAME = os.getenv("COMPANY_NAME", "Your Company")
BUSINESS_USE_CASE = os.getenv("BUSINESS_USE_CASE", "internal knowledge and operations assistant")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
PREFERRED_PROVIDER = os.getenv("AI_PROVIDER", "groq").strip().lower()
MODEL_NAME = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
IMAGE_GENERATION_ENABLED = os.getenv("ENABLE_IMAGE_GENERATION", "true").strip().lower() in {"1", "true", "yes", "on"}
SUPPORTED_PROVIDERS = ("groq", "openai", "gemini")


def normalize_provider(value: str | None) -> str:
    """Normalize a configured provider name."""
    provider = (value or PREFERRED_PROVIDER or "groq").strip().lower()
    return provider if provider in SUPPORTED_PROVIDERS else "groq"


def list_supported_providers() -> list[str]:
    return list(SUPPORTED_PROVIDERS)


def require_key(name: str, value: str) -> str:
    """Return an API key or a clear, safe setup message."""
    if not value:
        raise RuntimeError(f"{name} is not configured. Add it to your .env file and restart the app.")
    return value


def require_key_for_provider(provider: str) -> str:
    """Ensure the selected provider has a valid key configured."""
    provider = normalize_provider(provider)
    if provider == "groq":
        return require_key("GROQ_API_KEY", GROQ_API_KEY)
    if provider == "openai":
        return require_key("OPENAI_API_KEY", OPENAI_API_KEY)
    if provider == "gemini":
        return require_key("GEMINI_API_KEY", GEMINI_API_KEY)
    raise ValueError(f"Unsupported provider: {provider}")


def validate_environment() -> dict:
    """Return the startup state for the configured AI features."""
    return {
        "groq_configured": bool(GROQ_API_KEY),
        "openai_configured": bool(OPENAI_API_KEY),
        "gemini_configured": bool(GEMINI_API_KEY),
        "image_generation_enabled": IMAGE_GENERATION_ENABLED and bool(OPENAI_API_KEY),
        "company_name": COMPANY_NAME,
        "business_use_case": BUSINESS_USE_CASE,
        "preferred_provider": normalize_provider(PREFERRED_PROVIDER),
    }
