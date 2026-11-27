"""
LegalLens AI - Document Processing Module
=========================================
Handles multi-PDF ingestion, validation, page-level text extraction,
and chunking using recursive character text splitters.
Preserves page numbers, source filenames, and clean textual hierarchy.
"""

import os
import io
from typing import List, Dict, Any, Optional
from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config.settings import CHUNK_SIZE, CHUNK_OVERLAP
from utils.helpers import sanitize_text, validate_pdf_file


class DocumentProcessor:
    """
    Processes legal PDF documents for RAG.
    Extracts text page-by-page to retain legal citation context (Document Name, Page #).
    """

    def __init__(self, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        # Legal documents often have structured sections, clause numbers, and paragraphs.
        # Custom separators preserve clause numbering and bullet points where possible.
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=["\n\nSection ", "\n\nClause ", "\n\nArticle ", "\n\n", "\n", ". ", " ", ""],
            length_function=len,
        )

    def extract_text_from_pdf(self, file_path_or_bytes, filename: str) -> List[Document]:
        """
        Extract text from a PDF, preserving exact page numbers and document source.
        Returns a list of LangChain Document objects (one per non-empty page).
        """
        # Validate file
        validation = validate_pdf_file(file_path_or_bytes, filename)
        if not validation["is_valid"]:
            raise ValueError(validation["error"])

        if isinstance(file_path_or_bytes, (bytes, bytearray)):
            stream = io.BytesIO(file_path_or_bytes)
        elif hasattr(file_path_or_bytes, "read"):
            if hasattr(file_path_or_bytes, "seek"):
                file_path_or_bytes.seek(0)
            stream = file_path_or_bytes
        else:
            stream = file_path_or_bytes

        reader = PdfReader(stream)
        total_pages = len(reader.pages)

        if total_pages == 0:
            raise ValueError(f"'{filename}' has 0 pages.")

        page_documents: List[Document] = []
        total_chars = 0

        for page_idx, page in enumerate(reader.pages):
            page_num = page_idx + 1
            try:
                raw_text = page.extract_text() or ""
            except Exception as e:
                raw_text = ""

            cleaned_text = sanitize_text(raw_text)
            total_chars += len(cleaned_text)

            if cleaned_text:
                doc = Document(
                    page_content=cleaned_text,
                    metadata={
                        "source": filename,
                        "page": page_num,
                        "total_pages": total_pages,
                    }
                )
                page_documents.append(doc)

        # Safety check: Scanned PDFs without OCR will have virtually no extractable text
        if total_chars < 50:
            raise ValueError(
                f"'{filename}' appears to be a scanned image or empty PDF. "
                f"Only {total_chars} text characters could be extracted. "
                "Please provide a text-based searchable PDF."
            )

        return page_documents

    def process_documents(self, documents: List[Document]) -> List[Document]:
        """
        Splits extracted page documents into semantically coherent chunks for embedding.
        Each chunk inherits the source filename and page number from its parent page.
        """
        if not documents:
            return []

        chunks = self.text_splitter.split_documents(documents)
        # Add chunk index within metadata for fine-grained debugging
        for idx, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = idx
        return chunks

    def process_pdf_file(self, file_path_or_bytes, filename: str) -> Dict[str, Any]:
        """
        Convenience end-to-end pipeline for a single PDF.
        Extracts pages, chunks them, and returns comprehensive document statistics.
        """
        page_docs = self.extract_text_from_pdf(file_path_or_bytes, filename)
        chunks = self.process_documents(page_docs)

        full_text = "\n\n".join([doc.page_content for doc in page_docs])

        stats = {
            "filename": filename,
            "total_pages": page_docs[0].metadata["total_pages"] if page_docs else 0,
            "extracted_pages": len(page_docs),
            "total_chunks": len(chunks),
            "total_words": len(full_text.split()),
            "total_characters": len(full_text),
        }

        return {
            "filename": filename,
            "page_docs": page_docs,
            "chunks": chunks,
            "full_text": full_text,
            "stats": stats,
        }
