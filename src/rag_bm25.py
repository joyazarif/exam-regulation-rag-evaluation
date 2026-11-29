import pandas as pd
import subprocess
import re
from rank_bm25 import BM25Okapi

CHUNK_FILE = "data/processed/chunks/fixed_500.csv"
TOP_K = 2
MODEL = "mistral"


def tokenize(text):
    return re.findall(r"\w+", str(text).lower())


def retrieve(question, chunks, bm25):
    tokenized_question = tokenize(question)
    scores = bm25.get_scores(tokenized_question)

    results = []

    for i, score in enumerate(scores):
        results.append({
            "chunk_id": chunks.iloc[i]["chunk_id"],
            "text": chunks.iloc[i]["text"],
            "score": score
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:TOP_K]


def generate_answer(question, retrieved_chunks):
    
    context = "\n\n".join(
    f"[Quelle: Chunk {chunk['chunk_id']}]\n{chunk['text']}"
    for chunk in retrieved_chunks
)


    prompt = f"""Du bist ein präziser Assistent für eine Prüfungsordnung.

    ANTWORTREGELN:
    - Beantworte ausschließlich die gestellte Frage.
    - Verwende ausschließlich Informationen aus dem bereitgestellten Kontext.
    - Gib zuerst die direkte Antwort in einem Satz.
    - Ergänze keine Vermutungen, Empfehlungen oder Informationen, die nicht im Kontext stehen.
    - Wenn die Antwort nicht eindeutig im Kontext enthalten ist, sage das ausdrücklich.
    - Halte die Antwort kurz und sachlich.

    KONTEXT:
    {context}

    FRAGE:
    {question}

    ANTWORT:
    """
    

    result = subprocess.run(
        ["ollama", "run", MODEL],
        input=prompt,
        capture_output=True,
        text=True
    )

    answer = result.stdout.strip()

    answer = answer.split("(Quelle:")[0].split("(Quelle ")[0].split("(Quelle")[0].strip()

    source_ids = [retrieved_chunks[0]["chunk_id"]]
    sources = "\n\nRetrieved sources:\n" + "\n".join(
        f"- Chunk {cid}" for cid in source_ids
    )
    return f"{answer}{sources}"


def main():
    chunks = pd.read_csv(CHUNK_FILE)

    tokenized_corpus = [
        tokenize(text) for text in chunks["text"].astype(str)
    ]

    bm25 = BM25Okapi(tokenized_corpus)

    questions = pd.read_csv("data/evaluation_queries.csv")

    results = []

    for _, row in questions.iterrows():
        question = row["question"]

        retrieved = retrieve(question, chunks, bm25)
        answer = generate_answer(question, retrieved)

        results.append({
            "query_id": row["query_id"],
            "question": question,
            "answer": answer,
            "retrieved_chunk_ids": [chunk["chunk_id"] for chunk in retrieved]
        })

        print(f"Processed {row['query_id']}")
    
    results_df = pd.DataFrame(results)
    results_df.to_csv("data/rag_bm25_answers.csv", index=False)

    print("\nEvaluation results saved to data/rag_bm25_answers.csv")


if __name__ == "__main__":
    main()