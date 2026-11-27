from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TEXT_PATH = PROJECT_ROOT / "data" / "processed" / "extracted_text.txt"

text = TEXT_PATH.read_text(encoding="utf-8")

pages = text.split("===== PAGE ")

print(f"Detected page blocks: {len(pages) - 1}")

for page_block in pages[1:]:

    page_number = page_block.split(" =====")[0]

    page_text = page_block.split(" =====\n", 1)[-1]

    print("=" * 60)
    print(f"PAGE {page_number}")
    print("=" * 60)

    print(page_text[:1500])