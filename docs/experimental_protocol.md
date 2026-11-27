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