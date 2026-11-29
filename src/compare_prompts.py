import pandas as pd
import subprocess
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

CHUNK_FILE = "data/processed/chunks/fixed_500.csv"
TOP_K = 5
MODEL = "mistral"

PROMPTS = {
    "original": """Du bist ein Assistent für Prüfungsordnungen.
Beantworte die Frage anhand des bereitgestellten Kontextes.
Wenn die Antwort nicht im Kontext steht, sage dies.

Kontext:
{context}

Frage: {question}

Antwort:""",

    "strict": """Du bist ein präziser Assistent für Prüfungsordnungen.

Beantworte die Frage ausschließlich anhand des bereitgestellten Kontextes.

Regeln:
- Lies den Kontext sorgfältig und berücksichtige alle relevanten Absätze.
- Unterscheide genau zwischen Paragraphen und Unterabsätzen.
- Übernimm Zahlen, Fristen und Wiederholungsregelungen exakt aus dem Kontext.
- Ergänze keine Informationen, die nicht im Kontext stehen.
- Wenn die Antwort nicht eindeutig aus dem Kontext hervorgeht, sage, dass die Information nicht gefunden wurde.
- Gib eine kurze, präzise Antwort und nenne den entsprechenden Paragraphen.

Kontext:
{context}

Frage: {question}

Antwort:"""
}


def retrieve(question, chunks):
    texts = chunks["text"].astype(str).tolist()

    vectorizer = TfidfVectorizer()
    chunk_vectors = vectorizer.fit_transform(texts)
    question_vector = vectorizer.transform([question])

    similarities = cosine_similarity(
        question_vector,
        chunk_vectors
    )[0]

    results = []

    for i, score in enumerate(similarities):
        results.append({
            "chunk_id": chunks.iloc[i]["chunk_id"],
            "text": texts[i],
            "score": score
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:TOP_K]


def generate_answer(question, retrieved_chunks, prompt_template):
    context = "\n\n".join(
        chunk["text"] for chunk in retrieved_chunks
    )

    prompt = prompt_template.format(
        context=context,
        question=question
    )

    result = subprocess.run(
        ["ollama", "run", MODEL],
        input=prompt,
        capture_output=True,
        text=True
    )

    return result.stdout.strip()


def main():
    chunks = pd.read_csv(CHUNK_FILE)

    questions = [
        "Welche Voraussetzungen gelten für die Wiederholung einer Prüfung?",
        "Wie oft darf eine Prüfungsleistung wiederholt werden?",
        "Wann ist eine Prüfung bestanden?"
    ]

    for question in questions:
        retrieved = retrieve(question, chunks)

        print("\n" + "=" * 80)
        print("QUESTION:", question)
        print("=" * 80)

        for prompt_name, prompt_template in PROMPTS.items():
            answer = generate_answer(
                question,
                retrieved,
                prompt_template
            )

            print(f"\n--- {prompt_name.upper()} PROMPT ---")
            print(answer)


if __name__ == "__main__":
    main()