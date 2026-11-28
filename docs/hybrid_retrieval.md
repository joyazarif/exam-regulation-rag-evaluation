## Hybrid Retrieval Experiment

Objective

The hybrid retrieval experiment combines lexical and semantic retrieval to investigate whether integrating keyword-based matching with semantic similarity improves retrieval performance.

Method

The experiment uses the same evaluation queries, relevance labels, and 500-word chunk configuration as the previous retrieval experiments.

Lexical scores are calculated based on word overlap between the query and document chunks. Semantic scores are calculated using cosine similarity between embeddings generated with the all-MiniLM-L6-v2 model.

Both score sets are normalized and combined using a weighted scoring approach:

Hybrid Score = α × Semantic Score + (1 − α) × Lexical Score

The weighting parameter α was set to 0.5, assigning equal weight to lexical and semantic retrieval.

Results

Metric	Value
Precision@1	0.2105
Recall@1	0.1842
Precision@3	0.1842
Recall@3	0.4868
Precision@5	0.1263
Recall@5	0.5658
Precision@10	0.0816
Recall@10	0.7368
MRR	0.3881

Comparison

Hybrid retrieval outperformed semantic retrieval across all evaluated metrics. However, it did not outperform the lexical baseline.

The results indicate that combining semantic and lexical retrieval signals improved performance compared with semantic retrieval alone, but lexical matching remained the strongest approach in this experimental setup.

Limitations

The hybrid experiment used an equal weighting of lexical and semantic scores (α = 0.5). Different weighting configurations may produce different results.

The findings are specific to the dataset, relevance labels, chunking strategy, and retrieval methods used in this experiment. They should not be generalized beyond this evaluation without further testing.