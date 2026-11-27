import sys
from pathlib import Path
from backend.document_processor import DocumentProcessor
from utils.helpers import validate_pdf_file

def main():
    proc = DocumentProcessor()
    samples = list(Path("data/sample_contracts").glob("*.pdf"))
    if not samples:
        print("No samples found!")
        return 1

    for pdf_file in samples:
        print(f"Testing {pdf_file.name}...")
        val = validate_pdf_file(str(pdf_file), pdf_file.name)
        print(f"  Validation path: {val}")
        assert val["is_valid"], f"Validation failed for {pdf_file.name}: {val}"

        with open(pdf_file, "rb") as f:
            bytes_data = f.read()

        val_bytes = validate_pdf_file(bytes_data, pdf_file.name)
        print(f"  Validation bytes: {val_bytes}")
        assert val_bytes["is_valid"], f"Bytes validation failed for {pdf_file.name}: {val_bytes}"

        doc = proc.process_pdf_file(bytes_data, pdf_file.name)
        assert "filename" in doc, "Key 'filename' missing from doc_data!"
        assert doc["filename"] == pdf_file.name
        assert "stats" in doc
        assert "chunks" in doc
        assert "full_text" in doc
        print(f"  Processed OK: {doc['stats']['total_pages']} pages, {doc['stats']['total_chunks']} chunks, {doc['stats']['total_words']} words")

    print("\nALL SAMPLES PROCESSED SUCCESSFULLY!")
    return 0

if __name__ == "__main__":
    sys.exit(main())
