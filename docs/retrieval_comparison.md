Lexical vs. Semantic Retrieval Comparison

Objective

The objective of this experiment was to compare lexical retrieval and semantic retrieval on the same document corpus and evaluation dataset.

Both methods were evaluated using the 500-word chunk configuration, the same evaluation queries, manually labeled relevant chunks, and the same metrics.

Methods

Lexical Retrieval

Lexical retrieval ranks chunks based on word overlap between the query and the chunk text. Text is normalized to lowercase and punctuation is removed before calculating overlap.

Semantic Retrieval

Semantic retrieval uses the all-MiniLM-L6-v2 embedding model. Queries and chunks are represented as vectors, and cosine similarity is used to rank chunks.

Expected answers were excluded from both retrieval methods to prevent information leakage.

Results

Metric	Lexical	Semantic
Precision@1	0.3684	0.1316
Recall@1	0.3553	0.1053
Precision@3	0.2281	0.1053
Recall@3	0.6184	0.2763
Precision@5	0.1526	0.0789
Recall@5	0.6842	0.3553
Precision@10	0.0895	0.0632
Recall@10	0.8158	0.5921
MRR	0.5402	0.2763

Interpretation

Lexical retrieval achieved higher values across all evaluated metrics compared with semantic retrieval.

The largest difference was observed in Recall@3. Lexical retrieval achieved 0.6184, whereas semantic retrieval achieved 0.2763.

The results suggest that direct word matching may be particularly effective for the current document and evaluation queries. The specialized terminology and precise references in the document may contribute to this performance pattern.

However, the results are specific to the current experimental setup. They do not establish that lexical retrieval is generally superior to semantic retrieval.

Conclusion

In the current experiment, lexical retrieval outperformed the tested semantic retrieval method across all metrics.

The lexical approach therefore represents the stronger retrieval baseline for the current dataset. Further experiments could investigate alternative embedding models, chunking strategies, or hybrid retrieval methods.



## Lexical Evaluator Validation

To verify the reproducibility of the lexical retrieval results, the lexical evaluation script was reconstructed as a separate Python script (src/evaluate_lexical.py). The evaluator uses a simple word-overlap scoring method, comparing the normalized words of each question against the words contained in each document chunk. Chunks are ranked according to the number of shared words.

The evaluation uses the manually assigned relevant chunk IDs from the evaluation dataset and the fixed 500-word chunk dataset. Expected answers are not used during retrieval or ranking.

The reconstructed evaluator reproduced the previously recorded lexical evaluation metrics exactly, confirming the reproducibility of the reported results.

The retrieval method is classified as lexical word-overlap retrieval rather than BM25, since the implemented scoring mechanism is based on word overlap counts and does not implement the BM25 algorithm.

The evaluation metrics were saved to data/evaluation_metrics.csv, and per-query results were saved to data/lexical_evaluation_results.csv.