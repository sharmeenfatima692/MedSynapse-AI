
from pathlib import Path
from pypdf import PdfReader

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]
MEDICAL_DOCS_DIR = PROJECT_ROOT / "data" / "medical_docs"


def load_medical_pdfs():
    """Extract text from all medical PDF files."""

    documents = []

    pdf_files = list(MEDICAL_DOCS_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found in medical_docs folder.")
        return documents

    for pdf_file in pdf_files:
        print(f"Reading: {pdf_file.name}")

        reader = PdfReader(str(pdf_file))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append({
                    "source": pdf_file.name,
                    "page": page_number,
                    "text": text
                })

    print(f"\nTotal pages extracted: {len(documents)}")

    return documents


if __name__ == "__main__":
    extracted_docs = load_medical_pdfs()

    if extracted_docs:
        print("\nSample extracted text:")
        print(extracted_docs[0]["text"][:500])
