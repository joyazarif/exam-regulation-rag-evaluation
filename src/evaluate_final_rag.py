import pandas as pd
import ast
import re

RESULTS_FILE = "data/rag_bm25_answers.csv"
QUESTIONS_FILE = "data/evaluation_queries.csv"


def parse_chunk_ids(value):
    matches = re.findall(r"np\.int64\((\d+)\)", str(value))
    if matches:
        return [int(x) for x in matches]
    return [int(x) for x in re.findall(r"\d+", str(value))]

def parse_relevant_ids(value):
    return [int(x.strip()) for x in str(value).split(",")]

def calculate_recall_at_k(retrieved, relevant, k):
    retrieved_at_k = retrieved[:k]
    hits = len(set(retrieved_at_k) & set(relevant))
    return hits / len(relevant) if relevant else 0

def calculate_precision_at_k(retrieved, relevant, k):
    retrieved_at_k = retrieved[:k]
    hits = len(set(retrieved_at_k) & set(relevant))
    return hits / k if k > 0 else 0

def main():
    results = pd.read_csv(RESULTS_FILE)
    questions = pd.read_csv(QUESTIONS_FILE)

    results["retrieved_chunk_ids"] = results["retrieved_chunk_ids"].apply(
        parse_chunk_ids
    )

    merged = results.merge(
        questions[["query_id", "relevant_chunk_ids"]],
        on="query_id"
    )

    merged["relevant_chunk_ids"] = merged["relevant_chunk_ids"].apply(
        parse_relevant_ids
    )

    for k in [1, 2, 5]:
        merged[f"recall@{k}"] = merged.apply(
            lambda row: calculate_recall_at_k(
                row["retrieved_chunk_ids"],
                row["relevant_chunk_ids"],
                k
            ),
            axis=1
        )
        
    for k in [1, 2, 5]:
        merged[f"precision@{k}"] = merged.apply(
            lambda row: calculate_precision_at_k(
                row["retrieved_chunk_ids"],
                row["relevant_chunk_ids"],
                k
            ),
            axis=1
        )

    print("\nAverage Retrieval Metrics:")
    print(merged[[
        "recall@1", "recall@2", "recall@5",
        "precision@1", "precision@2", "precision@5"
    ]].mean())
    
    metrics = merged[[
        "recall@1", "recall@2", "recall@5",
        "precision@1", "precision@2", "precision@5"
    ]].mean()

    metrics.to_csv("data/final_retrieval_metrics.csv", header=["score"])

    print("\nMetrics saved to data/final_retrieval_metrics.csv")


if __name__ == "__main__":
    main()