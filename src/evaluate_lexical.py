import pandas as pd
import re

QUERY_FILE = "data/evaluation_queries.csv"
CHUNK_FILE = "data/processed/chunks/fixed_500.csv"

K_VALUES = [1, 3, 5, 10]


def normalize(text):
    text = str(text).lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return set(text.split())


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

    results = []

    for _, query in queries.iterrows():

        relevant_ids = parse_relevant_ids(
            query["relevant_chunk_ids"]
        )

        if not relevant_ids:
            continue

        question_words = normalize(query["question"])

        scores = []

        for _, chunk in chunks.iterrows():

            chunk_words = normalize(chunk["text"])

            score = len(question_words & chunk_words)

            scores.append({
                "chunk_id": int(chunk["chunk_id"]),
                "score": score
            })

        scores = sorted(
            scores,
            key=lambda x: x["score"],
            reverse=True
        )

        ranked_ids = [
            item["chunk_id"]
            for item in scores
        ]

        row = {
            "query_id": query["query_id"],
            "question": query["question"],
            "relevant_chunk_ids": ",".join(
                map(str, sorted(relevant_ids))
            )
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

        row["reciprocal_rank"] = reciprocal_rank

        results.append(row)

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        "data/lexical_evaluation_results.csv",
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
        "data/evaluation_metrics.csv",
        index=False
    )

    print("\n" + "=" * 50)
    print("LEXICAL EVALUATION RESULTS")
    print("=" * 50)

    for metric, value in metrics.items():
        print(f"{metric}: {value:.4f}")

    print("\nFiles saved:")
    print("- data/lexical_evaluation_results.csv")
    print("- data/evaluation_metrics.csv")


if __name__ == "__main__":
    main()