"""
LegalLens AI - Configuration Package
====================================
Exposes application-wide settings, model defaults, file system directories,
and theme styling constants.
"""

from config.settings import (
    BASE_DIR,
    DATA_DIR,
    UPLOADS_DIR,
    VECTOR_STORE_DIR,
    SAMPLES_DIR,
    APP_TITLE,
    APP_ICON,
    APP_SUBTITLE,
    DEFAULT_EMBEDDING_MODEL,
    DEFAULT_OLLAMA_MODEL,
    DEFAULT_LLM_MODEL,
    SUPPORTED_OLLAMA_MODELS,
    AVAILABLE_MODELS,
    PRIMARY_COLOR,
    SECONDARY_COLOR,
    OLLAMA_BASE_URL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    DEFAULT_TOP_K,
    SIMILARITY_SCORE_THRESHOLD,
    THEME_COLORS,
    LEGAL_GLOSSARY,
)

__all__ = [
    "BASE_DIR",
    "DATA_DIR",
    "UPLOADS_DIR",
    "VECTOR_STORE_DIR",
    "SAMPLES_DIR",
    "APP_TITLE",
    "APP_ICON",
    "APP_SUBTITLE",
    "DEFAULT_EMBEDDING_MODEL",
    "DEFAULT_OLLAMA_MODEL",
    "DEFAULT_LLM_MODEL",
    "SUPPORTED_OLLAMA_MODELS",
    "AVAILABLE_MODELS",
    "PRIMARY_COLOR",
    "SECONDARY_COLOR",
    "OLLAMA_BASE_URL",
    "CHUNK_SIZE",
    "CHUNK_OVERLAP",
    "DEFAULT_TOP_K",
    "SIMILARITY_SCORE_THRESHOLD",
    "THEME_COLORS",
    "LEGAL_GLOSSARY",
]
