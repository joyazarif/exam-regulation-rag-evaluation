import pandas as pd

INPUT_FILE = "data/answer_quality_evaluation.csv"
OUTPUT_FILE = "data/answer_quality_metrics.csv"


def main():
    data = pd.read_csv(INPUT_FILE)

    metrics = {
        "metric": [
            "Average Correctness",
            "Average Faithfulness",
            "Average Completeness",
            "Hallucination Rate (%)",
        ],
        "value": [
            data["correctness"].astype(float).mean(),
            data["faithfulness"].astype(float).mean(),
            data["completeness"].astype(float).mean(),
            (data["hallucination"].str.strip().str.lower() == "yes").mean() * 100,
        ],
    }

    results = pd.DataFrame(metrics)
    results.to_csv(OUTPUT_FILE, index=False)

    print("\nAnswer Quality Metrics")
    print(results.to_string(index=False))
    print(f"\nMetrics saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()