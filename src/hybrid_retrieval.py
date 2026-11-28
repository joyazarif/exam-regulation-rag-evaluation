import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

QUERY_FILE = "data/evaluation_queries.csv"
CHUNK_FILE = "data/processed/chunks/fixed_500.csv"
EMBEDDINGS_FILE = "data/processed/chunk_embeddings_500.npy"

MODEL_NAME = "all-MiniLM-L6-v2"

K_VALUES = [1, 3, 5, 10]

ALPHAS = [0.2, 0.4, 0.6, 0.8]


def normalize_scores(scores):
    min_score = scores.min()
    max_score = scores.max()

    if max_score == min_score:
        return np.zeros_like(scores)

    return (scores - min_score) / (max_score - min_score)


def lexical_score(question, chunk_text):
    question_words = set(question.lower().split())
    chunk_words = set(chunk_text.lower().split())

    return len(question_words & chunk_words)


def parse_relevant_ids(value):
    if pd.isna(value) or not str(value).strip():
        return set()

    return {
        int(x.strip())
        for x in str(value).split(",")
        if x.strip()
    }


def main():
    queries = pd.read_csv(QUERY_FILE)
    chunks = pd.read_csv(CHUNK_FILE)
    chunk_embeddings = np.load(EMBEDDINGS_FILE)

    model = SentenceTransformer(MODEL_NAME)

    all_results = []

    for alpha in ALPHAS:

        print(f"\nTesting ALPHA = {alpha}")

        results = []

        for _, query in queries.iterrows():

            relevant_ids = parse_relevant_ids(
                query["relevant_chunk_ids"]
            )

            if not relevant_ids:
                continue

            question = query["question"]

            query_embedding = model.encode([question])

            semantic_scores = cosine_similarity(
                query_embedding,
                chunk_embeddings
            )[0]

            lexical_scores = np.array([
                lexical_score(question, text)
                for text in chunks["text"]
            ])

            semantic_scores = normalize_scores(
                semantic_scores
            )

            lexical_scores = normalize_scores(
                lexical_scores
            )

            hybrid_scores = (
                alpha * semantic_scores
                + (1 - alpha) * lexical_scores
            )

            ranked_indices = np.argsort(
                hybrid_scores
            )[::-1]

            ranked_ids = [
                int(chunks.iloc[index]["chunk_id"])
                for index in ranked_indices
            ]

            row = {
                "query_id": query["query_id"],
                "alpha": alpha
            }

            for k in K_VALUES:

                retrieved = ranked_ids[:k]

                hits = [
                    chunk_id
                    for chunk_id in retrieved
                    if chunk_id in relevant_ids
                ]

                row[f"precision@{k}"] = len(hits) / k

                row[f"recall@{k}"] = (
                    len(hits) / len(relevant_ids)
                )

            reciprocal_rank = 0

            for rank, chunk_id in enumerate(
                ranked_ids, start=1
            ):
                if chunk_id in relevant_ids:
                    reciprocal_rank = 1 / rank
                    break

            row["MRR"] = reciprocal_rank

            results.append(row)

        results_df = pd.DataFrame(results)

        metrics = {}

        for k in K_VALUES:

            metrics[f"Precision@{k}"] = (
                results_df[f"precision@{k}"].mean()
            )

            metrics[f"Recall@{k}"] = (
                results_df[f"recall@{k}"].mean()
            )

        metrics["MRR"] = results_df["MRR"].mean()

        metrics_row = {
            "alpha": alpha,
            **metrics
        }

        all_results.append(metrics_row)

    final_df = pd.DataFrame(all_results)

    final_df.to_csv(
        "data/hybrid_alpha_comparison.csv",
        index=False
    )

    print("\n" + "=" * 60)
    print("HYBRID ALPHA COMPARISON")
    print("=" * 60)

    print(final_df.to_string(index=False))

    print("\nSaved:")
    print("- data/hybrid_alpha_comparison.csv")


if __name__ == "__main__":
    main()
