import pandas as pd
import re

QUERY_FILE = "data/evaluation_queries.csv"
CHUNK_FILE = "data/processed/chunks/fixed_500.csv"

queries = pd.read_csv(QUERY_FILE)
chunks = pd.read_csv(CHUNK_FILE)

def normalize(text):
    text = str(text).lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return set(text.split())

def score_chunk(question, expected_answer, chunk_text):
    question_words = normalize(question)
    answer_words = normalize(expected_answer)
    chunk_words = normalize(chunk_text)

    question_score = len(question_words & chunk_words)
    answer_score = len(answer_words & chunk_words)

    return question_score + (2 * answer_score)

for index, query in queries.iterrows():

    question = query["question"]
    expected_answer = query["expected_answer"]

    # Skip already labeled questions
    existing = query.get("relevant_chunk_ids", "")

    if pd.notna(existing) and str(existing).strip():
        continue

    scores = []

    for _, chunk in chunks.iterrows():

        score = score_chunk(
            question,
            expected_answer,
            chunk["text"]
        )

        scores.append({
            "chunk_id": chunk["chunk_id"],
            "score": score,
            "text": chunk["text"]
        })

    scores = sorted(scores, key=lambda x: x["score"], reverse=True)

    # Select top candidates
    top_candidates = scores[:3]

    print("\n" + "=" * 100)
    print(f"Query ID: {query['query_id']}")
    print(f"Question: {question}")
    print(f"Expected answer: {expected_answer}")
    print("=" * 100)

    for candidate in top_candidates:

        print(f"\nChunk ID: {candidate['chunk_id']}")
        print(f"Score: {candidate['score']}")
        print("-" * 80)
        print(candidate["text"][:1500])
        print("-" * 80)

    print("\nOptions:")
    print("Enter chunk IDs separated by commas")
    print("Enter 's' to skip")
    print("Enter 'm' for manual selection")

    choice = input("Selection: ").strip()

    if choice.lower() == "s":
        continue

    if choice.lower() == "m":

        all_chunks = chunks[["chunk_id", "page_start", "page_end"]]

        print(all_chunks.to_string(index=False))

        choice = input("Enter chunk IDs: ").strip()

    queries.at[index, "relevant_chunk_ids"] = choice

    queries.to_csv(QUERY_FILE, index=False)

    print(f"Saved {query['query_id']}")

print("\nLabeling completed.")