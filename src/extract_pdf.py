import pymupdf
from pathlib import Path

# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Define file paths
PDF_PATH = PROJECT_ROOT / "data" / "raw" / "po.pdf"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "extracted_text.txt"

# Open the PDF
doc = pymupdf.open(PDF_PATH)

# Create output directory if necessary
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# Extract text page by page
with OUTPUT_PATH.open("w", encoding="utf-8") as output_file:

    for page_number, page in enumerate(doc, start=1):

        text = page.get_text("text")

        output_file.write(
            f"\n\n===== PAGE {page_number} =====\n\n"
        )

        output_file.write(text)

print("Text extraction completed.")
print(f"Pages processed: {len(doc)}")
print(f"Saved to: {OUTPUT_PATH}")