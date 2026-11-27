"""
Unit Tests for LegalLens AI - Document Processing
=================================================
"""

import unittest
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from backend.document_processor import DocumentProcessor
from utils.helpers import validate_pdf_file


class TestDocumentProcessor(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.processor = DocumentProcessor(chunk_size=500, chunk_overlap=100)
        cls.sample_pdf = PROJECT_ROOT / "data" / "sample_contracts" / "Residential_Tenancy_Agreement.pdf"

    def test_sample_pdf_exists(self):
        self.assertTrue(self.sample_pdf.exists(), f"Sample contract {self.sample_pdf} must exist")

    def test_pdf_validation(self):
        validation = validate_pdf_file(self.sample_pdf, "Residential_Tenancy_Agreement.pdf")
        self.assertTrue(validation["is_valid"])
        self.assertGreater(validation["size"], 1000)

    def test_invalid_pdf_validation(self):
        invalid_bytes = b"This is not a PDF file header."
        validation = validate_pdf_file(invalid_bytes, "fake.pdf")
        self.assertFalse(validation["is_valid"])

    def test_text_extraction_and_pages(self):
        result = self.processor.process_pdf_file(str(self.sample_pdf), "Residential_Tenancy_Agreement.pdf")
        self.assertEqual(result["stats"]["total_pages"], 3)
        self.assertGreater(result["stats"]["total_chunks"], 3)
        self.assertIn("Rajesh Kumar Sharma", result["full_text"])
        self.assertIn("Arjun Verma", result["full_text"])

    def test_chunk_metadata_preservation(self):
        result = self.processor.process_pdf_file(str(self.sample_pdf), "Residential_Tenancy_Agreement.pdf")
        for chunk in result["chunks"]:
            self.assertIn("source", chunk.metadata)
            self.assertIn("page", chunk.metadata)
            self.assertIn("chunk_id", chunk.metadata)
            self.assertEqual(chunk.metadata["source"], "Residential_Tenancy_Agreement.pdf")


if __name__ == "__main__":
    unittest.main()
