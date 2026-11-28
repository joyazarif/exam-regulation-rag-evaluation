import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer

CHUNK_FILES = {
    100: "data/processed/chunks/fixed_100.csv",
    250: "data/processed/chunks/fixed_250.csv",
    500: "data/processed/chunks/fixed_500.csv",
}

MODEL_NAME = "all-MiniLM-L6-v2"


def main():
    model = SentenceTransformer(MODEL_NAME)

    for chunk_size, file_path in CHUNK_FILES.items():

        print(f"\nProcessing {chunk_size}-word chunks...")

        chunks = pd.read_csv(file_path)

        embeddings = model.encode(
            chunks["text"].tolist(),
            show_progress_bar=True
        )

        output_file = (
            f"data/processed/chunk_embeddings_{chunk_size}.npy"
        )

        np.save(output_file, embeddings)

        print(f"Saved: {output_file}")

    print("\nAll embeddings generated successfully.")


if __name__ == "__main__":
    main()