"""
LegalLens AI - Backend Core Package
===================================
Contains document extraction, semantic chunking, dense vector storage (FAISS),
RAG retrieval pipelines, conversational memory, and LLM-powered legal analyzers.
"""

from backend.llm_factory import get_llm
from backend.document_processor import DocumentProcessor
from backend.embeddings import get_embedding_model
from backend.vector_store import VectorStoreManager
from backend.rag_pipeline import RAGPipeline
from backend.conversation import ConversationManager
from backend.summarizer import DocumentSummarizer
from backend.clause_detector import ClauseDetector
from backend.risk_analyzer import RiskAnalyzer
from backend.contract_comparator import ContractComparator

__all__ = [
    "get_llm",
    "DocumentProcessor",
    "get_embedding_model",
    "VectorStoreManager",
    "RAGPipeline",
    "ConversationManager",
    "DocumentSummarizer",
    "ClauseDetector",
    "RiskAnalyzer",
    "ContractComparator",
]
