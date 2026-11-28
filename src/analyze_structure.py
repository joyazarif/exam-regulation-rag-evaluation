import re
from pathlib import Path

INPUT_FILE = Path("data/processed/extracted_text.txt")


def main():
    text = INPUT_FILE.read_text(encoding="utf-8")

    # --------------------------------------------------
    # 1. Remove the table of contents
    # --------------------------------------------------

    occurrences = [
        match.start()
        for match in re.finditer(
            re.escape("§ 1 Geltungsbereich"),
            text
        )
    ]

    if len(occurrences) < 2:
        raise ValueError(
            "Could not locate the regulation body after the table of contents."
        )

    text = text[occurrences[1]:]

    # --------------------------------------------------
    # 2. Detect section headings
    # --------------------------------------------------

    # Detect section numbers 1-31.
    # This avoids false positives such as references to § 37.
    
    heading_pattern = re.compile(
    r"^\s*§\s*(\d{1,2})\s*$"
    r"|"
    r"^\s*§\s*(\d{1,2})\s+([^\n]+)$",
    re.MULTILINE
    )

    matches = list(heading_pattern.finditer(text))

    headings = []

    for match in matches:

        # Determine the section number
        number = match.group(1) or match.group(2)

        if number is None:
            continue

        number = int(number)

        # Keep only valid section numbers
        if 1 <= number <= 31:

            # Avoid treating references to other laws as headings
            matched_text = match.group().strip()

            if "Abs." in matched_text or "Satz" in matched_text:
                continue

            headings.append(match)

    # --------------------------------------------------
    # 3. Print detected headings
    # --------------------------------------------------

    print("\nDetected headings:\n")

    for heading in headings:
        print(heading.group().strip())

    # --------------------------------------------------
    # 4. Extract sections
    # --------------------------------------------------

    sections = []

    for i, heading in enumerate(headings):

        start = heading.start()

        end = (
            headings[i + 1].start()
            if i + 1 < len(headings)
            else len(text)
        )

        section_text = text[start:end]

        title = heading.group().strip()

        word_count = len(section_text.split())

        # Detect numbered lists
        numbered_lists = bool(
            re.search(r"(?m)^\s*\d+\.\s+", section_text)
        )

        # Detect lettered lists
        lettered_lists = bool(
            re.search(r"(?m)^\s*[a-z]\)\s+", section_text)
        )

        sections.append({
            "title": title,
            "word_count": word_count,
            "numbered_lists": numbered_lists,
            "lettered_lists": lettered_lists,
        })

    # --------------------------------------------------
    # 5. Report section count
    # --------------------------------------------------

    print(f"\nDetected sections: {len(sections)}\n")

    # --------------------------------------------------
    # 6. Categorize section lengths
    # --------------------------------------------------

    for section in sections:

        if section["word_count"] < 150:
            category = "Short"

        elif section["word_count"] < 400:
            category = "Medium"

        else:
            category = "Long"

        section["category"] = category

    print("Length distribution:")

    for category in ["Short", "Medium", "Long"]:

        count = sum(
            1
            for section in sections
            if section["category"] == category
        )

        print(f"{category}: {count}")

    # --------------------------------------------------
    # 7. Analyze list structures
    # --------------------------------------------------

    numbered_count = sum(
        1
        for section in sections
        if section["numbered_lists"]
    )

    lettered_count = sum(
        1
        for section in sections
        if section["lettered_lists"]
    )

    print(
        f"\nSections containing numbered lists: "
        f"{numbered_count}"
    )

    print(
        f"Sections containing lettered lists: "
        f"{lettered_count}"
    )

    # --------------------------------------------------
    # 8. Identify longest sections
    # --------------------------------------------------

    print("\nTop 10 longest sections:\n")

    longest = sorted(
        sections,
        key=lambda section: section["word_count"],
        reverse=True
    )[:10]

    for section in longest:

        print(
            f"{section['word_count']:>5} words | "
            f"{section['category']:<6} | "
            f"{section['title']}"
        )


if __name__ == "__main__":
    main()