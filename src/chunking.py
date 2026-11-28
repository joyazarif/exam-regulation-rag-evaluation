from pathlib import Path
import csv
import re


INPUT_FILE = Path("data/processed/body_text.txt")
OUTPUT_DIR = Path("data/processed/chunks")

CHUNK_CONFIGS = {
    100: 20,
    250: 50,
    500: 100,
}


def extract_page_segments(text):
    """
    Split the document into segments based on page markers.
    Each segment contains a page number and its text.
    """

    pattern = r"===== PAGE (\d+) ====="

    matches = list(re.finditer(pattern, text))

    segments = []

    for i, match in enumerate(matches):

        page_number = int(match.group(1))

        start = match.end()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        page_text = text[start:end].strip()

        segments.append({
            "page": page_number,
            "text": page_text
        })

    return segments


def fixed_size_chunking(segments, chunk_size, overlap):
    """
    Create fixed-size chunks while retaining page metadata.
    """

    words = []
    word_pages = []

    for segment in segments:

        segment_words = segment["text"].split()

        words.extend(segment_words)

        word_pages.extend(
            [segment["page"]] * len(segment_words)
        )

    chunks = []

    stride = chunk_size - overlap

    start = 0
    chunk_number = 1

    while start < len(words):

        end = start + chunk_size

        chunk_words = words[start:end]
        chunk_page_numbers = word_pages[start:end]

        if not chunk_words:
            break

        chunks.append({
            "chunk_id": chunk_number,
            "chunk_size": chunk_size,
            "overlap": overlap,
            "page_start": min(chunk_page_numbers),
            "page_end": max(chunk_page_numbers),
            "text": " ".join(chunk_words)
        })

        start += stride
        chunk_number += 1

    return chunks


def save_chunks(chunks, output_file):

    output_file.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "chunk_id",
        "chunk_size",
        "overlap",
        "page_start",
        "page_end",
        "text"
    ]

    with output_file.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(chunks)


def main():

    text = INPUT_FILE.read_text(encoding="utf-8")

    segments = extract_page_segments(text)

    print(f"Pages detected: {len(segments)}")

    for chunk_size, overlap in CHUNK_CONFIGS.items():

        chunks = fixed_size_chunking(
            segments,
            chunk_size=chunk_size,
            overlap=overlap
        )

        output_file = OUTPUT_DIR / f"fixed_{chunk_size}.csv"

        save_chunks(chunks, output_file)

        print(
            f"Chunk size: {chunk_size} | "
            f"Overlap: {overlap} | "
            f"Chunks: {len(chunks)} | "
            f"Saved: {output_file}"
        )


if __name__ == "__main__":
    main()