import pandas as pd
import re
import subprocess

CHUNK_FILE = "data/processed/chunks/fixed_500.csv"
TOP_K = 3
MODEL = "mistral"


def normalize(text):
    text = str(text).lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return set(text.split())


def retrieve(question, chunks):
    question_words = normalize(question)

    scores = []

    for _, chunk in chunks.iterrows():
        chunk_words = normalize(chunk["text"])

        score = len(question_words & chunk_words)

        scores.append({
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
            "score": score
        })

    scores.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scores[:TOP_K]


def generate_answer(question, retrieved_chunks):
    context = "\n\n".join(
        chunk["text"]
        for chunk in retrieved_chunks
    )

    prompt = f"""You are answering questions about the examination regulations of Hochschule Mainz.

Answer the question using only the provided context.
If the context does not contain sufficient information, explicitly state that the information is not available in the provided context.
Do not invent information.

Context:
{context}

Question:
{question}

Answer:"""

    result = subprocess.run(
        ["ollama", "run", MODEL],
        input=prompt,
        capture_output=True,
        text=True
    )

    return result.stdout.strip()


def main():
    chunks = pd.read_csv(CHUNK_FILE)

    print("=" * 60)
    print("LOCAL RAG QUESTION ANSWERING")
    print("=" * 60)

    while True:
        question = input("\nQuestion (or 'exit'): ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        retrieved = retrieve(question, chunks)

        print("\nRetrieved chunks:")
        for chunk in retrieved:
            print(f"\nChunk {chunk['chunk_id']} (score: {chunk['score']})")
            print(chunk["text"])
            print("-" * 80)
        answer = generate_answer(question, retrieved)

        print("\nAnswer:")
        print(answer)


if __name__ == "__main__":
    main()