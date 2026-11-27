"""
LegalLens AI - Utility Helpers
==============================
Common utility functions for document handling, PDF validation,
formatting, citations, and Ollama server health checks.
"""

import os
import re
from typing import List, Dict, Any, Optional
import urllib.request
import json
from pathlib import Path


def format_file_size(size_in_bytes: int) -> str:
    """Format file size in bytes to human-readable string (KB, MB)."""
    if size_in_bytes < 1024:
        return f"{size_in_bytes} B"
    elif size_in_bytes < 1024 * 1024:
        return f"{size_in_bytes / 1024:.1f} KB"
    else:
        return f"{size_in_bytes / (1024 * 1024):.2f} MB"


def sanitize_text(text: str) -> str:
    """Clean extra whitespaces, normalize newlines, and strip control characters."""
    if not text:
        return ""
    # Normalize unicode spaces and hyphens
    text = re.sub(r"\r\n|\r", "\n", text)
    # Remove consecutive spaces but preserve paragraph breaks
    text = re.sub(r"[ \t]+", " ", text)
    # Condense 3+ newlines to 2
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def validate_pdf_file(file_path_or_bytes, filename: str = "") -> Dict[str, Any]:
    """
    Validate that an uploaded file is a genuine, readable PDF.
    Supports file paths (str/Path), raw bytes, and file-like objects (BytesIO / Streamlit UploadedFile).
    Returns a dict with 'is_valid': bool and 'error': str.
    """
    if filename and not filename.lower().endswith(".pdf"):
        return {"is_valid": False, "error": f"'{filename}' is not a PDF file. Please upload a .pdf document."}

    try:
        if isinstance(file_path_or_bytes, (str, Path)):
            with open(file_path_or_bytes, "rb") as f:
                header = f.read(5)
                size = os.path.getsize(file_path_or_bytes)
        elif isinstance(file_path_or_bytes, (bytes, bytearray)):
            size = len(file_path_or_bytes)
            header = file_path_or_bytes[:5]
        else:
            # File-like object (BytesIO, Streamlit UploadedFile)
            file_path_or_bytes.seek(0)
            header = file_path_or_bytes.read(5)
            file_path_or_bytes.seek(0, os.SEEK_END)
            size = file_path_or_bytes.tell()
            file_path_or_bytes.seek(0)

        if size == 0:
            return {"is_valid": False, "error": f"'{filename}' is completely empty (0 bytes)."}

        if not header.startswith(b"%PDF-"):
            return {"is_valid": False, "error": f"'{filename}' has an invalid PDF header. It may be corrupted or not a real PDF."}

        return {"is_valid": True, "size": size, "error": None}

    except Exception as e:
        return {"is_valid": False, "error": f"Error inspecting '{filename}': {str(e)}"}


def check_ollama_status(base_url: str = "http://localhost:11434") -> Dict[str, Any]:
    """
    Check if the local Ollama daemon is reachable and retrieve available models.
    """
    url = f"{base_url.rstrip('/')}/api/tags"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "LegalLens-AI"})
        with urllib.request.urlopen(req, timeout=2.5) as response:
            if response.status == 200:
                data = json.loads(response.read().decode("utf-8"))
                models = [m.get("name", "") for m in data.get("models", [])]
                return {
                    "running": True,
                    "models": models,
                    "error": None
                }
    except Exception as e:
        return {
            "running": False,
            "models": [],
            "error": str(e)
        }
    return {"running": False, "models": [], "error": "Unknown connection error."}


def format_source_citations(sources: List[Dict[str, Any]]) -> str:
    """
    Build clean Markdown citations for UI display showing Document Name, Page, and snippet.
    """
    if not sources:
        return "_No specific source page citations retrieved for this answer._"

    lines = ["### \U0001F4DA Verified Source Citations\n"]
    seen = set()

    for i, s in enumerate(sources, 1):
        doc = s.get("source", "Unknown Document")
        page = s.get("page", 1)
        text = s.get("content", "").strip()

        key = (doc, page)
        if key in seen:
            continue
        seen.add(key)

        snippet = text[:280] + ("..." if len(text) > 280 else "")
        # Clean up snippet
        snippet = snippet.replace("\n", " ")

        lines.append(f"**[{i}] {doc}** — *Page {page}*")
        lines.append(f"> \"{snippet}\"\n")

    return "\n".join(lines)


# Convenience alias
format_citation_source = format_source_citations
