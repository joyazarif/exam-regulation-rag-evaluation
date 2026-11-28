Semantic Chunk Size Experiment

Objective

The objective of this experiment was to investigate how chunk size affects semantic retrieval performance.

Three chunk configurations were tested: 100, 250, and 500 words. The same embedding model, all-MiniLM-L6-v2, was used for all configurations.

Method

Chunks were generated using the previously implemented chunking strategy. Each chunk was converted into an embedding using Sentence Transformers.

Queries were also converted into embeddings. Retrieval was performed using cosine similarity between query and chunk embeddings.

The evaluation used the same query dataset, manually labeled relevant chunks, and evaluation metrics across all configurations.

Results

Metric	100 words	250 words	500 words
Precision@1	0.0000	0.0000	0.1316
Recall@1	0.0000	0.0000	0.1053
Precision@3	0.0000	0.0439	0.1053
Recall@3	0.0000	0.1316	0.2763
Precision@5	0.0000	0.0526	0.0789
Recall@5	0.0000	0.2632	0.3553
Precision@10	0.0026	0.0368	0.0632
Recall@10	0.0263	0.3421	0.5921
MRR	0.0313	0.1228	0.2763

Interpretation

The 500-word chunk configuration achieved the highest performance across all evaluated metrics.

The 250-word configuration performed better than the 100-word configuration, while the 100-word configuration produced very low retrieval scores.

These results suggest that larger chunks may provide more contextual information for semantic retrieval in the current document.

However, the results are specific to the selected document, query dataset, chunking strategy, and embedding model. Further experiments would be required to establish whether this pattern generalizes.

Conclusion

Among the three chunk sizes tested with semantic retrieval, 500-word chunks performed best.

Therefore, the 500-word configuration will be retained as the current best-performing semantic chunk configuration for subsequent experiments.