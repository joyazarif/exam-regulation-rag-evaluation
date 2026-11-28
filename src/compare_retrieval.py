import pandas as pd

LEXICAL_FILE = "data/evaluation_metrics.csv"
SEMANTIC_FILE = "data/semantic_evaluation_metrics.csv"

OUTPUT_FILE = "data/retrieval_comparison.csv"


def main():
    lexical = pd.read_csv(LEXICAL_FILE)
    semantic = pd.read_csv(SEMANTIC_FILE)

    lexical_dict = dict(
        zip(lexical["Metric"], lexical["Value"])
    )

    semantic_dict = dict(
        zip(semantic["Metric"], semantic["Value"])
    )

    comparison = pd.DataFrame({
        "Metric": lexical_dict.keys(),
        "Lexical": lexical_dict.values(),
        "Semantic": [
            semantic_dict.get(metric, 0)
            for metric in lexical_dict.keys()
        ]
    })

    comparison["Difference"] = (
        comparison["Semantic"] - comparison["Lexical"]
    )

    comparison.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\n" + "=" * 60)
    print("LEXICAL VS SEMANTIC RETRIEVAL")
    print("=" * 60)

    print(comparison.to_string(index=False))

    print(f"\nSaved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()