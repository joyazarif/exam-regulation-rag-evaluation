Semantic Retrieval Experiment

Method

Semantic retrieval was implemented using the Sentence Transformers model all-MiniLM-L6-v2.

The document chunks and user queries were encoded into vector representations. Retrieval was performed by calculating cosine similarity between query embeddings and chunk embeddings. Chunks were ranked according to their similarity scores.

The evaluation used the same query dataset, relevance labels, chunk corpus, and metrics as the lexical baseline. Expected answers were excluded from retrieval.

Results

Metric	Result
Precision@1	0.1316
Recall@1	0.1053
Precision@3	0.1053
Recall@3	0.2763
Precision@5	0.0789
Recall@5	0.3553
Precision@10	0.0632
Recall@10	0.5921
MRR	0.2763

Comparison with Lexical Retrieval

The semantic retrieval approach performed worse than the lexical retrieval baseline across all evaluated metrics.

The lexical baseline achieved a higher Precision@k, Recall@k, and MRR for all tested values of k.

This indicates that semantic retrieval using the selected embedding model did not improve retrieval performance on the current dataset.

Preliminary Interpretation

The results suggest that lexical matching may be particularly effective for this document and query dataset. The document contains specialized terminology and potentially precise references that may benefit from direct word matching.

However, these results should not be interpreted as evidence that semantic retrieval is inherently inferior. The performance may be influenced by the embedding model, chunking strategy, query characteristics, and domain specificity.

Further experiments are required to investigate these factors.