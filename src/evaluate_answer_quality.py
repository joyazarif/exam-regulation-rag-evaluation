import pandas as pd

INPUT_FILE = "data/rag_bm25_answers.csv"
QUESTIONS_FILE = "data/evaluation_queries.csv"
OUTPUT_FILE = "data/answer_quality_evaluation.csv"


def main():
    answers = pd.read_csv(INPUT_FILE)
    questions = pd.read_csv(QUESTIONS_FILE)

    base = answers[
        ["query_id", "question", "answer", "retrieved_chunk_ids"]
    ].merge(
        questions[["query_id", "expected_answer"]],
        on="query_id"
    )

    score_columns = [
        "correctness",
        "faithfulness",
        "completeness",
        "hallucination",
        "evaluation_notes",
    ]

    try:
        existing = pd.read_csv(OUTPUT_FILE)

        evaluation = base.merge(
            existing[["query_id"] + score_columns],
            on="query_id",
            how="left"
        )

    except FileNotFoundError:
        evaluation = base.copy()
        for column in score_columns:
            evaluation[column] = ""

    evaluation.to_csv(OUTPUT_FILE, index=False)
    print(f"Evaluation file updated: {OUTPUT_FILE}")
    print(f"Queries: {len(evaluation)}")


def update_scores(scores):
    evaluation = pd.read_csv(OUTPUT_FILE, dtype={"correctness": "object", "faithfulness": "object", "completeness": "object", "hallucination": "object", "evaluation_notes": "object"})

    for query_id, values in scores.items():
        mask = evaluation["query_id"] == query_id

        for column, value in values.items():
            evaluation.loc[mask, column] = value

    evaluation.to_csv(OUTPUT_FILE, index=False)
    print("Scores updated.")


if __name__ == "__main__":
    main()