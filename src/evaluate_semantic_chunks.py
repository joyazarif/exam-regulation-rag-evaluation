import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

QUERY_FILE = "data/evaluation_queries.csv"

CHUNK_FILES = {
    100: "data/processed/chunks/fixed_100.csv",
    250: "data/processed/chunks/fixed_250.csv",
    500: "data/processed/chunks/fixed_500.csv",
}

EMBEDDING_FILES = {
    100: "data/processed/chunk_embeddings_100.npy",
    250: "data/processed/chunk_embeddings_250.npy",
    500: "data/processed/chunk_embeddings_500.npy",
}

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

    model = SentenceTransformer(MODEL_NAME)

    all_metrics = []

    for chunk_size in CHUNK_FILES:

        print(f"\nEvaluating {chunk_size}-word chunks...")

        chunks = pd.read_csv(CHUNK_FILES[chunk_size])
        chunk_embeddings = np.load(
            EMBEDDING_FILES[chunk_size]
        )

        results = []

        for _, query in queries.iterrows():

            relevant_ids = parse_relevant_ids(
                query["relevant_chunk_ids"]
            )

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
                "query_id": query["query_id"]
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

        # Save per-query results
        results_df.to_csv(
            f"data/semantic_results_{chunk_size}.csv",
            index=False
        )

        # Calculate averages
        metrics = {}

        for k in K_VALUES:

            metrics[f"Precision@{k}"] = (
                results_df[f"precision@{k}"].mean()
            )

            metrics[f"Recall@{k}"] = (
                results_df[f"recall@{k}"].mean()
            )

        metrics["MRR"] = results_df["MRR"].mean()

        metrics["Chunk_Size"] = chunk_size

        all_metrics.append(metrics)

    # Save combined results
    metrics_df = pd.DataFrame(all_metrics)

    metrics_df.to_csv(
        "data/semantic_chunk_comparison.csv",
        index=False
    )

    print("\n" + "=" * 60)
    print("SEMANTIC CHUNK SIZE COMPARISON")
    print("=" * 60)

    print(
        metrics_df.to_string(index=False)
    )

    print("\nSaved:")
    print("- data/semantic_chunk_comparison.csv")


if __name__ == "__main__":
    main()