# Final Retrieval Analysis

## Objective

Consolidate the retrieval evaluation results to identify the most suitable retrieval method for the final RAG system.

## Experimental Setup

The retrieval methods were evaluated using the same evaluation dataset and ground-truth chunk labels. The retrieval experiments used fixed-size chunks of 500 words for the main comparison.

The evaluated methods were:
- Lexical retrieval (word-overlap baseline)
- Semantic retrieval
- Hybrid retrieval
- BM25

Evaluation metrics included Precision@k, Recall@k, and Mean Reciprocal Rank (MRR).

## Results

| Metric | Lexical | Semantic | Hybrid (α=0.5) | BM25 |
|---|---:|---:|---:|---:|
| Precision@1 | 0.3684 | 0.1316 | 0.2105 | 0.3750 |
| Recall@1 | 0.3553 | 0.1053 | 0.1842 | 0.3500 |
| Precision@3 | 0.2281 | 0.1053 | 0.1842 | 0.2333 |
| Recall@3 | 0.6184 | 0.2763 | 0.4868 | 0.6375 |
| Precision@5 | 0.1526 | 0.0789 | 0.1263 | 0.1550 |
| Recall@5 | 0.6842 | 0.3553 | 0.5658 | 0.7125 |
| Precision@10 | 0.0895 | 0.0632 | 0.0816 | 0.0900 |
| Recall@10 | 0.8158 | 0.5921 | 0.7368 | 0.8250 |
| MRR | 0.5402 | 0.2763 | 0.3881 | 0.5527 |

## Analysis

### Lexical Retrieval

The lexical baseline achieved relatively strong retrieval performance. It substantially outperformed semantic retrieval and performed competitively across all evaluated metrics.

### Semantic Retrieval

Semantic retrieval performed considerably worse than the lexical baseline across all metrics. The results indicate that semantic similarity alone was less effective for retrieving relevant passages in this dataset and experimental setup.

### Hybrid Retrieval

The hybrid approach combined lexical and semantic retrieval scores. At α = 0.5, its performance was lower than that of the lexical baseline and BM25 across the evaluated metrics.

Previous experiments varying α showed that different weighting configurations produced different results. However, hybrid retrieval did not consistently outperform BM25.

### BM25

BM25 achieved the best overall retrieval performance in the main comparison.

It achieved the highest Precision@1, Precision@3, Precision@5, Precision@10, Recall@3, Recall@5, Recall@10, and MRR among the four methods presented here.

Its performance improvement over the lexical baseline was relatively modest, but it was consistently better on most metrics.

## Decision

BM25 is selected as the preferred retrieval method for the next stage of the project.

This decision is based on its overall retrieval performance across Precision@k, Recall@k, and MRR in the current evaluation setup.

The retrieval method will be used as the basis for the final RAG pipeline and subsequent answer-quality evaluation.

## Limitations

The results reflect the specific evaluation dataset, document, chunking strategy, and experimental setup used in this project.

The differences between BM25 and the lexical baseline are relatively small. Therefore, the results should not be interpreted as evidence that BM25 is universally superior.

The evaluation focuses on retrieval performance and does not, by itself, establish the quality or factual accuracy of generated answers.



## Final RAG Retrieval Evaluation

The final BM25-based RAG pipeline was evaluated using the 40-query evaluation dataset. The pipeline retrieved two chunks per query.

| Metric | Score |
|---|---:|
| Recall@1 | 0.3500 |
| Recall@2 | 0.5625 |
| Precision@1 | 0.3750 |
| Precision@2 | 0.3125 |

Recall@2 was higher than Recall@1, indicating that retrieving a second chunk increased the proportion of relevant chunks retrieved. Precision decreased at the second retrieval position, indicating that the additional retrieval results were not consistently relevant.

The results suggest that retrieving two chunks provides a trade-off between retrieving relevant information and limiting less relevant context.

These metrics evaluate retrieval performance only. They do not assess the factual accuracy, completeness, or quality of the generated answers.



## Answer Quality Evaluation

The final RAG pipeline was evaluated on 40 queries using a manual answer-quality assessment. Each answer was assessed for correctness, faithfulness to the retrieved context, completeness, and hallucination.

### Results

| Metric | Score |
|---|---:|
| Average Correctness | 2.350 / 3 |
| Average Faithfulness | 2.375 / 3 |
| Average Completeness | 2.350 / 3 |
| Hallucination Rate | 15.0% |

### Analysis

The generated answers achieved average scores of 2.35 for correctness and completeness and 2.375 for faithfulness on a three-point scale. These results suggest that the system generally produced relevant and reasonably grounded answers, although some answers contained inaccuracies or omitted important information.

The hallucination rate was 15%, meaning that 6 of the 40 evaluated answers were marked as containing hallucinations.

### Limitations

The answer-quality evaluation was based on manually assigned scores. The results therefore depend on the consistency and reliability of the evaluation judgments.

The evaluation was conducted on a single document and a dataset of 40 queries. Consequently, the results should not be interpreted as generalizable performance across different documents or domains.