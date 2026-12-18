"""
config.py
----------
Central configuration for the AI Resume & Interview Assistant.

Handles Groq API configuration, model selection,
and runtime settings.
"""

import os
import streamlit as st

# ----------------------------------------------------------------------
# General App Config
# ----------------------------------------------------------------------

APP_NAME = "AI Resume & Interview Assistant"
APP_ICON = "🧠"
APP_LAYOUT = "wide"
APP_TAGLINE = "Your AI-powered career coach — resume analysis, chat & mock interviews."


# ----------------------------------------------------------------------
# Groq Model Config
# ----------------------------------------------------------------------

AVAILABLE_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant"
]

DEFAULT_MODEL = "llama-3.3-70b-versatile"

DEFAULT_TEMPERATURE = 0.7
MAX_OUTPUT_TOKENS = 2048


# ----------------------------------------------------------------------
# Limits
# ----------------------------------------------------------------------

MAX_PDF_PAGES = 50
MAX_PDF_SIZE_MB = 15
MAX_RESUME_CHARS = 20000
MAX_DOC_CHARS = 30000


# ----------------------------------------------------------------------
# Groq API Key
# ----------------------------------------------------------------------

def get_api_key() -> str:
    """
    Retrieve Groq API key in priority order:
        1. Streamlit session state
        2. Environment variable
        3. Streamlit secrets.toml
    """

    if st.session_state.get("groq_api_key"):
        return st.session_state["groq_api_key"]

    env_key = os.environ.get("GROQ_API_KEY", "")
    if env_key:
        return env_key

    try:
        return st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        return ""


def get_groq_model_name() -> str:
    """Return the selected Groq model."""
    return st.session_state.get("groq_model", DEFAULT_MODEL)


# ----------------------------------------------------------------------
# Additional LLM Providers
# ----------------------------------------------------------------------

AVAILABLE_PROVIDERS = [
    "Groq",
    "Cohere",
    "OpenRouter",
    "Hugging Face",
]

DEFAULT_PROVIDER = "Groq"

PROVIDER_MODELS = {
    "Groq": DEFAULT_MODEL,
    "Cohere": "command-a-plus-05-2026",
    "OpenRouter": "openrouter/free",
    "Hugging Face": "openai/gpt-oss-120b",
}


def get_selected_provider() -> str:
    """Return the currently selected text LLM provider."""
    return st.session_state.get("llm_provider", DEFAULT_PROVIDER)


def get_provider_api_key(provider: str) -> str:
    """Return the runtime API key for the requested text provider."""
    key_names = {
        "Groq": "groq_api_key",
        "Cohere": "cohere_api_key",
        "OpenRouter": "openrouter_api_key",
        "Hugging Face": "huggingface_api_key",
    }
    session_key = key_names.get(provider, "")
    if not session_key:
        return ""

    key = st.session_state.get(session_key, "")
    if key:
        return key

    env_names = {
        "Groq": "GROQ_API_KEY",
        "Cohere": "COHERE_API_KEY",
        "OpenRouter": "OPENROUTER_API_KEY",
        "Hugging Face": "HF_TOKEN",
    }
    env_key = os.environ.get(env_names[provider], "")
    if env_key:
        return env_key

    try:
        return st.secrets.get(env_names[provider], "")
    except Exception:
        return ""


def get_model_name(provider: str = None) -> str:
    """Return the model for the selected provider."""
    provider = provider or get_selected_provider()
    if provider == "Groq":
        return st.session_state.get("groq_model", DEFAULT_MODEL)
    return PROVIDER_MODELS.get(provider, DEFAULT_MODEL)


def is_provider_configured(provider: str = None) -> bool:
    """Check whether the selected/provider-specific API key exists."""
    return bool(get_provider_api_key(provider or get_selected_provider()))


def is_configured() -> bool:
    """
    Check whether Groq API key exists.
    """

    return bool(get_api_key())