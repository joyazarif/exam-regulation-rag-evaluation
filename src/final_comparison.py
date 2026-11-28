import pandas as pd

FILES = {
    "Lexical": "data/evaluation_metrics.csv",
    "Semantic": "data/semantic_evaluation_metrics.csv",
}

metrics = {}

for name, file in FILES.items():
    df = pd.read_csv(file)

    metrics[name] = dict(
        zip(df["Metric"], df["Value"])
    )

# Original hybrid configuration
df = pd.read_csv("data/hybrid_evaluation_metrics.csv")

metrics["Hybrid (0.5)"] = dict(
    zip(df["Metric"], df["Value"])
)

# Weighting experiment
alpha_df = pd.read_csv("data/hybrid_alpha_comparison.csv")

for alpha in [0.2, 0.4]:
    row = alpha_df[alpha_df["alpha"] == alpha].iloc[0]

    metrics[f"Hybrid ({alpha})"] = {
        key: row[key]
        for key in alpha_df.columns
        if key != "alpha"
    }

comparison = pd.DataFrame(metrics)

print("\n" + "=" * 70)
print("FINAL RETRIEVAL COMPARISON")
print("=" * 70)

print(comparison.to_string())

comparison.to_csv(
    "data/final_comparison.csv"
)

print("\nSaved:")
print("- data/final_comparison.csv")