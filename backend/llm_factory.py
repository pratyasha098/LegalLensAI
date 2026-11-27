"""
LegalLens AI - LLM Factory
==========================
Dynamically provisions local Ollama LLMs when running on a local desktop,
or falls back seamlessly to free cloud LLMs (Groq Llama 3.3 / Qwen 2.5)
when deployed on Streamlit Community Cloud.
"""

import os
import logging
from typing import Any, Optional

try:
    import streamlit as st
except ImportError:
    st = None

from langchain_ollama import ChatOllama
from config.settings import DEFAULT_OLLAMA_MODEL, OLLAMA_BASE_URL
from utils.helpers import check_ollama_status

logger = logging.getLogger(__name__)


def get_configured_api_key() -> Optional[str]:
    """Retrieve Groq API key from environment, Streamlit secrets, or session state."""
    key = os.getenv("GROQ_API_KEY")
    if key:
        return key.strip()

    if st is not None:
        try:
            if "GROQ_API_KEY" in st.secrets:
                return st.secrets["GROQ_API_KEY"].strip()
        except Exception:
            pass

        if hasattr(st, "session_state") and st.session_state.get("custom_groq_key"):
            return st.session_state.custom_groq_key.strip()

    return None


def get_llm(
    model_name: str = DEFAULT_OLLAMA_MODEL,
    temperature: float = 0.1,
    num_ctx: int = 2048,
    base_url: str = OLLAMA_BASE_URL,
) -> Any:
    """
    Returns an LLM client:
    1. Local ChatOllama if Ollama daemon is running.
    2. Cloud ChatGroq if Ollama is unreachable and a Groq API key is present.
    3. Raises informative error guiding the user on local or cloud setup.
    """
    ollama_status = check_ollama_status(base_url)

    if ollama_status["running"]:
        return ChatOllama(
            model=model_name,
            base_url=base_url,
            temperature=temperature,
            num_ctx=num_ctx,
        )

    # Ollama is not active; attempt cloud fallback
    groq_key = get_configured_api_key()
    if groq_key:
        try:
            from langchain_groq import ChatGroq
            # Map Ollama models to powerful free cloud models
            cloud_model = "llama-3.3-70b-versatile"
            logger.info(f"Using Cloud Groq LLM ({cloud_model})")
            return ChatGroq(
                model_name=cloud_model,
                groq_api_key=groq_key,
                temperature=temperature,
            )
        except Exception as e:
            logger.warning(f"Failed to initialize ChatGroq: {e}")

    # Neither Ollama nor Groq is configured
    raise ConnectionError(
        "No active AI engine detected!\n\n"
        "• If running locally: Start Ollama by opening the Ollama desktop app or running `ollama serve`.\n"
        "• If accessing on Streamlit Cloud: Enter a free Groq API key in the sidebar (or add GROQ_API_KEY to Streamlit Secrets at https://share.streamlit.io)."
    )
