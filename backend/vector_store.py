"""
LegalLens AI - Vector Store Module (FAISS)
==========================================
Encapsulates FAISS (Facebook AI Similarity Search) index creation, persistence,
retrieval, and similarity search. Provides semantic indexing over document chunks.
"""

import os
import logging
from typing import List, Dict, Any, Tuple, Optional
from pathlib import Path

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from config.settings import VECTOR_STORE_DIR, DEFAULT_TOP_K

logger = logging.getLogger(__name__)


class VectorStoreManager:
    """
    Manages FAISS vector store operations: index creation, persistence,
    loading from disk, and similarity searches.
    """

    def __init__(self, embedding_model: HuggingFaceEmbeddings, store_dir: Path = VECTOR_STORE_DIR):
        self.embedding_model = embedding_model
        self.store_dir = store_dir
        self.vector_store: Optional[FAISS] = None

    def create_from_documents(self, documents: List[Document]) -> FAISS:
        """
        Builds a new FAISS index from document chunks using the embedding model.
        """
        if not documents:
            raise ValueError("Cannot create a vector index from an empty list of documents.")

        logger.info(f"Creating FAISS vector index for {len(documents)} document chunks...")
        self.vector_store = FAISS.from_documents(
            documents=documents,
            embedding=self.embedding_model
        )
        return self.vector_store

    def add_documents(self, documents: List[Document]) -> None:
        """
        Adds new document chunks to an existing FAISS index.
        """
        if not self.vector_store:
            self.create_from_documents(documents)
        else:
            self.vector_store.add_documents(documents)

    def save(self, index_name: str = "legal_faiss_index") -> Path:
        """
        Persists the FAISS index to the local filesystem.
        """
        if not self.vector_store:
            raise ValueError("No active vector store to save.")

        save_path = self.store_dir / index_name
        save_path.mkdir(parents=True, exist_ok=True)
        self.vector_store.save_local(str(save_path))
        logger.info(f"Saved FAISS index to: {save_path}")
        return save_path

    def load(self, index_name: str = "legal_faiss_index") -> FAISS:
        """
        Loads an existing FAISS index from disk.
        """
        load_path = self.store_dir / index_name
        if not (load_path / "index.faiss").exists():
            raise FileNotFoundError(f"FAISS index file not found at {load_path}")

        logger.info(f"Loading FAISS index from: {load_path}")
        self.vector_store = FAISS.load_local(
            folder_path=str(load_path),
            embeddings=self.embedding_model,
            allow_dangerous_deserialization=True  # Safe for local user data
        )
        return self.vector_store

    def similarity_search_with_score(
        self,
        query: str,
        k: int = DEFAULT_TOP_K
    ) -> List[Tuple[Document, float]]:
        """
        Searches the FAISS index for top-k semantically relevant chunks with similarity scores.
        In FAISS, smaller L2 distance indicates higher similarity; for cosine-normalized embeddings,
        scores can be converted to similarity percentages.
        """
        if not self.vector_store:
            raise ValueError("Vector store is not initialized or loaded.")

        results = self.vector_store.similarity_search_with_score(query, k=k)
        return results

    def get_relevant_chunks(
        self,
        query: str,
        k: int = DEFAULT_TOP_K
    ) -> List[Dict[str, Any]]:
        """
        Performs semantic search and formats results into clean, serializable dictionaries
        with document names, page numbers, and snippet content.
        """
        results_with_score = self.similarity_search_with_score(query, k=k)
        formatted_chunks = []

        for doc, score in results_with_score:
            formatted_chunks.append({
                "content": doc.page_content,
                "source": doc.metadata.get("source", "Unknown Document"),
                "page": doc.metadata.get("page", 1),
                "total_pages": doc.metadata.get("total_pages", 1),
                "chunk_id": doc.metadata.get("chunk_id", 0),
                "similarity_score": float(score),
            })

        return formatted_chunks
