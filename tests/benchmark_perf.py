import time
from backend.document_processor import DocumentProcessor
from backend.embeddings import get_embedding_model
from backend.vector_store import VectorStoreManager

def main():
    print("--- BENCHMARK START ---")
    t0 = time.time()
    proc = DocumentProcessor()
    doc_data = proc.process_pdf_file("data/sample_contracts/Residential_Tenancy_Agreement.pdf", "Residential_Tenancy_Agreement.pdf")
    t1 = time.time()
    print(f"1. PDF Parsing & Chunking: {t1 - t0:.3f}s ({len(doc_data['chunks'])} chunks)")

    t2 = time.time()
    emb = get_embedding_model()
    t3 = time.time()
    print(f"2. Embedding Model Load: {t3 - t2:.3f}s")

    t4 = time.time()
    vm = VectorStoreManager(emb)
    vm.create_from_documents(doc_data['chunks'])
    t5 = time.time()
    print(f"3. FAISS Embedding & Indexing (8 chunks): {t5 - t4:.3f}s")

    # Second run
    t6 = time.time()
    vm2 = VectorStoreManager(emb)
    vm2.create_from_documents(doc_data['chunks'])
    t7 = time.time()
    print(f"4. Second Indexing (warm): {t7 - t6:.3f}s")

if __name__ == "__main__":
    main()
