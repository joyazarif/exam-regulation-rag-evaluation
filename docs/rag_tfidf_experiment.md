# TF-IDF RAG Experiment

## Objective
Evaluate a TF-IDF-based retrieval approach within a simple RAG prototype and observe how retrieval quality affects answer generation.

## Setup
- Chunking: Fixed-size chunks of 500 words
- Retrieval method: TF-IDF with cosine similarity
- Top-k: 5
- LLM: Mistral via Ollama
- Prompt: Answer only based on the retrieved context. If the context is insufficient, abstain.

## Test Question
**Wann ist eine Prüfung bestanden?**

## Retrieval Results
| Rank | Chunk ID | Similarity | Relevance |
|---|---|---:|---|
| 1 | 8 | 0.1601 | Partially relevant |
| 2 | 21 | 0.1527 | Irrelevant |
| 3 | 7 | 0.1427 | Irrelevant |
| 4 | 13 | 0.1386 | Irrelevant |
| 5 | 10 | 0.1330 | Relevant |

Chunk 10 contains the relevant passage from § 13, which specifies the criteria for passing an examination.

## Generated Answer
> Die Prüfung ist bestanden, wenn alle Prüfungsleistungen mit mindestens "ausreichend" und alle Studienleistungen mit "bestanden" bewertet wurden (§ 13 Absatz 1).

## Observation
The relevant chunk was not retrieved within the top 3 results but appeared at rank 5. Increasing the retrieval depth from 3 to 5 allowed the RAG system to provide a correct answer.

This demonstrates that answer generation quality depends heavily on retrieval quality. The LLM was able to correctly extract the answer once the relevant information was included in the retrieved context.

However, the retrieval results also contained several irrelevant chunks, indicating that increasing top-k improves the chance of retrieving relevant information but can introduce additional noise.