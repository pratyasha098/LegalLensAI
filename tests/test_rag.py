"""
Test Script for LegalLens AI RAG Pipeline
"""
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from backend.document_processor import DocumentProcessor
from backend.embeddings import get_embedding_model
from backend.vector_store import VectorStoreManager
from backend.rag_pipeline import RAGPipeline

print("1. Initializing DocumentProcessor...", flush=True)
dp = DocumentProcessor()
pdf_path = Path("data/sample_contracts/Residential_Tenancy_Agreement.pdf")
res = dp.process_pdf_file(str(pdf_path), "Residential_Tenancy_Agreement.pdf")
print(f"Extracted {len(res['page_docs'])} pages and {len(res['chunks'])} chunks.", flush=True)

print("2. Loading Embedding Model...", flush=True)
emb = get_embedding_model()
print("Embedding model loaded.", flush=True)

print("3. Building FAISS Vector Index...", flush=True)
vm = VectorStoreManager(emb)
vm.create_from_documents(res["chunks"])
print("FAISS Index created successfully.", flush=True)

print("4. Executing RAG Question Answering...", flush=True)
rag = RAGPipeline(vm)
question = "What is the security deposit amount and when will it be refunded?"
result = rag.answer_question(question)
print("\n=== ANSWER ===", flush=True)
print(result["answer"], flush=True)
print("\n=== SOURCES ===", flush=True)
for s in result["sources"]:
    print(f"- {s['source']} (Page {s['page']}): {s['content'][:100]}...", flush=True)
