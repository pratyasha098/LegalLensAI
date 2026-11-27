"""
LegalLens AI - Embeddings Module
================================
Manages dense vector embeddings using Hugging Face's Sentence Transformers.
Defaults to 'sentence-transformers/all-MiniLM-L6-v2', a 384-dimensional
embedding model known for excellent balance between speed and legal/semantic accuracy.
Runs locally with zero external API calls.
"""

import os
import logging
from typing import Optional
from pathlib import Path

# Check if model is already cached locally; if so, enforce offline mode BEFORE importing HF libraries
# to eliminate 50+ second DNS retry timeouts on offline systems/sandboxes.
_hf_cache = Path.home() / ".cache" / "huggingface" / "hub"
_default_cache = _hf_cache / "models--sentence-transformers--all-MiniLM-L6-v2"
if _default_cache.exists():
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"

os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")

import torch
from langchain_huggingface import HuggingFaceEmbeddings

from config.settings import DEFAULT_EMBEDDING_MODEL

logger = logging.getLogger(__name__)

# Global singleton cache for embedding model
_EMBEDDING_INSTANCE: Optional[HuggingFaceEmbeddings] = None
_CURRENT_MODEL_NAME: Optional[str] = None


def get_embedding_model(model_name: str = DEFAULT_EMBEDDING_MODEL) -> HuggingFaceEmbeddings:
    """
    Returns a cached HuggingFaceEmbeddings instance.
    Automatically detects CUDA availability for hardware acceleration,
    falling back seamlessly to CPU with optimized multi-threading.
    """
    global _EMBEDDING_INSTANCE, _CURRENT_MODEL_NAME

    if _EMBEDDING_INSTANCE is not None and _CURRENT_MODEL_NAME == model_name:
        return _EMBEDDING_INSTANCE

    is_cuda = torch.cuda.is_available()
    device = "cuda" if is_cuda else "cpu"

    if not is_cuda:
        # Optimize CPU threads for SentenceTransformers on Windows
        num_threads = min(4, os.cpu_count() or 4)
        torch.set_num_threads(num_threads)

    logger.info(f"Loading embedding model '{model_name}' on device: {device}")

    model_kwargs = {"device": device}
    encode_kwargs = {
        "normalize_embeddings": True,  # Cosine similarity optimization
        "batch_size": 32,
    }

    try:
        embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs=model_kwargs,
            encode_kwargs=encode_kwargs,
        )
        _EMBEDDING_INSTANCE = embeddings
        _CURRENT_MODEL_NAME = model_name
        return _EMBEDDING_INSTANCE
    except Exception as e:
        logger.warning(f"Offline loading with device '{device}' failed ({e}), retrying CPU fallback...")
        embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )
        _EMBEDDING_INSTANCE = embeddings
        _CURRENT_MODEL_NAME = model_name
        return _EMBEDDING_INSTANCE
