import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

QUERY_FILE = "data/evaluation_queries.csv"
CHUNK_FILE = "data/processed/chunks/fixed_500.csv"
EMBEDDINGS_FILE = "data/processed/chunk_embeddings.npy"

K_VALUES = [1, 3, 5, 10]

MODEL_NAME = "all-MiniLM-L6-v2"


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

    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    results = []

    for _, query in queries.iterrows():

        relevant_ids = parse_relevant_ids(
            query["relevant_chunk_ids"]
        )

        # Skip queries without ground-truth labels
        if not relevant_ids:
            continue

        query_embedding = model.encode(
            [query["question"]]
        )

        similarities = cosine_similarity(
            query_embedding,
            chunk_embeddings
        )[0]

        ranked_indices = np.argsort(
            similarities
        )[::-1]

        ranked_ids = [
            int(chunks.iloc[index]["chunk_id"])
            for index in ranked_indices
        ]

        row = {
            "query_id": query["query_id"],
            "question": query["question"],
            "relevant_chunk_ids": ",".join(
                map(str, sorted(relevant_ids))
            )
        }

        # Precision@k and Recall@k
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

        # Reciprocal Rank
        reciprocal_rank = 0

        for rank, chunk_id in enumerate(
            ranked_ids, start=1
        ):
            if chunk_id in relevant_ids:
                reciprocal_rank = 1 / rank
                break

        row["reciprocal_rank"] = reciprocal_rank

        results.append(row)

    results_df = pd.DataFrame(results)

    if results_df.empty:
        print("No labeled queries found.")
        return

    results_df.to_csv(
        "data/semantic_evaluation_results.csv",
        index=False
    )

    metrics = {}

    for k in K_VALUES:

        metrics[f"Precision@{k}"] = (
            results_df[f"precision@{k}"].mean()
        )

        metrics[f"Recall@{k}"] = (
            results_df[f"recall@{k}"].mean()
        )

    metrics["MRR"] = results_df[
        "reciprocal_rank"
    ].mean()

    metrics_df = pd.DataFrame(
        metrics.items(),
        columns=["Metric", "Value"]
    )

    metrics_df.to_csv(
        "data/semantic_evaluation_metrics.csv",
        index=False
    )

    print("\n" + "=" * 50)
    print("SEMANTIC EVALUATION RESULTS")
    print("=" * 50)

    for metric, value in metrics.items():
        print(f"{metric}: {value:.4f}")

    print("\nFiles saved:")
    print("- data/semantic_evaluation_results.csv")
    print("- data/semantic_evaluation_metrics.csv")


if __name__ == "__main__":
    main()