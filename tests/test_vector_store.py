"""
Unit Tests for LegalLens AI - Vector Store & FAISS
==================================================
"""

import unittest
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from backend.document_processor import DocumentProcessor
from backend.embeddings import get_embedding_model
from backend.vector_store import VectorStoreManager


class TestVectorStore(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.processor = DocumentProcessor(chunk_size=500, chunk_overlap=100)
        cls.sample_pdf = PROJECT_ROOT / "data" / "sample_contracts" / "Residential_Tenancy_Agreement.pdf"
        cls.doc_data = cls.processor.process_pdf_file(str(cls.sample_pdf), "Residential_Tenancy_Agreement.pdf")
        cls.emb = get_embedding_model()
        cls.vm = VectorStoreManager(cls.emb)

    def test_faiss_creation(self):
        vs = self.vm.create_from_documents(self.doc_data["chunks"])
        self.assertIsNotNone(vs)

    def test_similarity_search(self):
        query = "What is the monthly rent?"
        chunks = self.vm.get_relevant_chunks(query, k=2)
        self.assertEqual(len(chunks), 2)
        first_chunk = chunks[0]
        self.assertIn("content", first_chunk)
        self.assertIn("source", first_chunk)
        self.assertIn("page", first_chunk)
        self.assertEqual(first_chunk["source"], "Residential_Tenancy_Agreement.pdf")

    def test_save_and_load(self):
        save_path = self.vm.save("test_faiss_index")
        self.assertTrue((save_path / "index.faiss").exists())

        loaded_vm = VectorStoreManager(self.emb)
        loaded_vm.load("test_faiss_index")
        chunks = loaded_vm.get_relevant_chunks("security deposit", k=1)
        self.assertEqual(len(chunks), 1)


if __name__ == "__main__":
    unittest.main()
