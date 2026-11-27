"""
Integration Tests for LegalLens AI - LLM Features & Multi-Turn QA
==================================================================
"""

import unittest
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from backend.document_processor import DocumentProcessor
from backend.embeddings import get_embedding_model
from backend.vector_store import VectorStoreManager
from backend.rag_pipeline import RAGPipeline
from backend.conversation import ConversationManager
from backend.summarizer import DocumentSummarizer
from backend.clause_detector import ClauseDetector
from backend.risk_analyzer import RiskAnalyzer
from backend.contract_comparator import ContractComparator


class TestLLMFeatures(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.processor = DocumentProcessor(chunk_size=800, chunk_overlap=150)
        cls.doc1_path = PROJECT_ROOT / "data" / "sample_contracts" / "Residential_Tenancy_Agreement.pdf"
        cls.doc2_path = PROJECT_ROOT / "data" / "sample_contracts" / "Commercial_Lease_Agreement_V2.pdf"

        cls.doc1_data = cls.processor.process_pdf_file(str(cls.doc1_path), "Residential_Tenancy_Agreement.pdf")
        cls.doc2_data = cls.processor.process_pdf_file(str(cls.doc2_path), "Commercial_Lease_Agreement_V2.pdf")

        cls.emb = get_embedding_model()
        cls.vm = VectorStoreManager(cls.emb)
        cls.vm.create_from_documents(cls.doc1_data["chunks"])

    def test_conversational_rag_with_followup(self):
        """Test multi-turn QA where the follow-up question uses pronoun 'it'."""
        rag = RAGPipeline(self.vm)
        conv = ConversationManager()

        # Turn 1
        q1 = "What is the security deposit amount?"
        conv.add_user_message(q1)
        res1 = rag.answer_question(q1, conv.get_formatted_history())
        conv.add_assistant_message(res1["answer"], res1["sources"])

        self.assertIn("70000", res1["answer"].replace(",", ""))
        self.assertGreater(len(res1["sources"]), 0)

        # Turn 2: Follow-up using 'it'
        q2 = "When will I get it back?"
        conv.add_user_message(q2)
        res2 = rag.answer_question(q2, conv.get_formatted_history())

        # Should recognize 'it' refers to the security deposit and cite 15 business days
        self.assertTrue(
            "15" in res2["answer"] or "refund" in res2["answer"].lower() or "deposit" in res2["answer"].lower(),
            f"Expected refund terms in answer: {res2['answer']}"
        )

    def test_clause_detection(self):
        detector = ClauseDetector()
        res = detector.detect_clauses(self.doc1_data["full_text"])
        self.assertIn("analysis", res)
        self.assertGreater(len(res["analysis"]), 100)

    def test_risk_analysis(self):
        analyzer = RiskAnalyzer()
        res = analyzer.analyze_risks(self.doc1_data["full_text"])
        self.assertIn("risk_report", res)
        self.assertGreater(len(res["risk_report"]), 100)

    def test_contract_comparison(self):
        comparator = ContractComparator()
        res = comparator.compare_contracts(
            "Tenancy V1",
            self.doc1_data["full_text"],
            "Commercial Lease V2",
            self.doc2_data["full_text"]
        )
        self.assertIn("comparison", res)
        self.assertGreater(len(res["comparison"]), 100)


if __name__ == "__main__":
    unittest.main()
