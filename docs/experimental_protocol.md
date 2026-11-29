# Experimental Protocol

## Research Question

How do chunk size and retrieval method affect answer
correctness and unsupported answers when answering
questions about a German examination regulation?

## Models

- LLM: qwen2.5:7b-instruct
- Embedding model: intfloat/multilingual-e5-base

## Chunk Sizes

- 100 words
- 250 words
- 500 wordss

## Retrieval Methods

- BM25
- Dense retrieval
- Hybrid retrieval

## Evaluation Dataset

- 18 answerable questions
- 6 unanswerable questions
- 6 tricky questions

## Generation Parameters

- Temperature: 0
- Seed: 42

## Evaluation

- Retrieval Hit@k
- Answer correctness
- Unsupported claims
- Unanswerable question behavior
- Tricky question behavior


## Retrieval Evaluation

Evaluation Metrics

The retrieval system was evaluated using the following metrics:

* Precision@k: Measures the proportion of retrieved chunks that are relevant within the top-k results.
* Recall@k: Measures the proportion of all relevant chunks that are retrieved within the top-k results.
* Mean Reciprocal Rank (MRR): Measures how highly the first relevant chunk is ranked across queries.

The evaluation was performed using k values of 1, 3, 5, and 10.

Baseline Retrieval Method

A lexical retrieval baseline was implemented using word overlap between the query and chunk text. Both texts were normalized to lowercase and punctuation was removed. The score was calculated based on the number of shared words between the query and a chunk.

Only the user query was used for ranking chunks. Expected answers were excluded from the retrieval process to prevent information leakage and ensure that the evaluation reflects a realistic retrieval scenario.

The chunks were ranked in descending order according to their lexical overlap score. The resulting ranking was compared against the manually labeled relevant chunk IDs.

Baseline Results

Metric	Result
Precision@1	0.3684
Recall@1	0.3553
Precision@3	0.2281
Recall@3	0.6184
Precision@5	0.1526
Recall@5	0.6842
Precision@10	0.0895
Recall@10	0.8158
MRR	0.5402

Interpretation

The baseline demonstrates that lexical matching can retrieve relevant chunks, particularly when considering a larger retrieval set. Recall increases with the number of retrieved chunks, reaching 0.8158 at k=10.

However, the relatively lower Precision@k values indicate that retrieved chunks may also include irrelevant content. This provides a baseline against which more advanced retrieval methods, such as semantic retrieval using embedding models, can subsequently be compared.


