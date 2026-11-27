import pymupdf
from pathlib import Path

PDF_PATH = Path("data/raw/po.pdf")

doc = pymupdf.open(PDF_PATH)

print("=" * 60)
print("DOCUMENT INSPECTION")
print("=" * 60)

print(f"File: {PDF_PATH}")
print(f"Number of pages: {len(doc)}")
print(f"Metadata: {doc.metadata}")

total_chars = 0

for page_number, page in enumerate(doc, start=1):
    text = page.get_text("text")
    chars = len(text)
    total_chars += chars

    print(f"Page {page_number}: {chars} characters")

print("-" * 60)
print(f"Total extracted characters: {total_chars}")