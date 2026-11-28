Hybrid Retrieval Weighting Experiment

Objective

The experiment investigates how the weighting between lexical and semantic retrieval influences retrieval performance.

Method

Hybrid retrieval combines normalized lexical scores and semantic similarity scores.

The combined score is calculated as:

Hybrid Score = α × Semantic Score + (1 − α) × Lexical Score

Four weighting configurations were evaluated:

* α = 0.2
* α = 0.4
* α = 0.6
* α = 0.8

The same evaluation queries, relevance labels, embedding model, and 500-word chunks were used.

The semantic component uses the all-MiniLM-L6-v2 model.

Results

α	Precision@1	Recall@3	Recall@5	Recall@10	MRR
0.2	0.2105	0.5132	0.6579	0.7895	0.4071
0.4	0.2368	0.4868	0.5789	0.7632	0.4163
0.6	0.2105	0.3947	0.4868	0.7105	0.3624
0.8	0.1579	0.3289	0.3816	0.6447	0.3078

Interpretation

The results indicate that hybrid retrieval performance was sensitive to the weighting of lexical and semantic scores.

The configuration with α = 0.2 achieved the highest Recall@3, Recall@5, and Recall@10 among the tested hybrid configurations. The configuration with α = 0.4 achieved the highest Precision@1 and MRR.

Increasing the semantic weighting beyond 0.4 resulted in progressively weaker performance across the evaluated metrics.

The results suggest that lexical matching contributed more strongly to retrieval performance than semantic similarity in this dataset and experimental setup.

Limitations

Only four weighting configurations were tested. The findings are specific to the dataset, relevance labels, chunking strategy, and retrieval implementation used in the experiment.

The results should therefore be interpreted as exploratory rather than as evidence of general superiority of a particular weighting configuration.