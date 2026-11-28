# Qualitative RAG Evaluation

## Objective
Evaluate the behavior of the TF-IDF-based RAG prototype using selected questions from the examination regulations. The evaluation focuses on retrieval quality and answer accuracy.

## Setup
- Chunking: Fixed-size chunks of 500 words
- Retrieval: TF-IDF with cosine similarity
- Top-k: 5
- LLM: Mistral via Ollama

## Test Cases

### Test 1: When is an examination considered passed?

**Question:** Wann ist eine Prüfung bestanden?

**Retrieval:** The relevant passage from § 13 was retrieved in chunk 10 at rank 5.

**Generated answer:** Correct.

**Result:** Successful. Increasing top-k to 5 allowed the system to retrieve the relevant passage.

---

### Test 2: Requirements for repeating an examination

**Question:** Welche Voraussetzungen gelten für die Wiederholung einer Prüfung?

**Retrieval:** The relevant section (§ 14) was retrieved in chunk 10.

**Generated answer:** The model focused primarily on the repetition of bachelor's and master's theses, rather than the general repetition rules for examinations and study assessments.

**Result:** Unsuccessful. The relevant information was retrieved, but the model selected the wrong subsection.

---

### Test 3: Number of permitted examination attempts

**Question:** Wie oft darf eine Prüfungsleistung wiederholt werden?

**Retrieval:** Chunk 10 contained the relevant passage from § 14(1).

**Generated answer:** The model incorrectly claimed that the maximum number of attempts is three and introduced unsupported qualifications.

**Result:** Unsuccessful. Despite receiving the correct context, the model generated an incorrect answer.

## Findings

The first test demonstrated that increasing retrieval depth can improve the likelihood of retrieving relevant information.

The second and third tests demonstrated that retrieval success does not guarantee answer accuracy. The model failed to correctly interpret and select information from the retrieved context.

The observed errors included:
- Selecting the wrong subsection.
- Introducing unsupported information.
- Misinterpreting numerical rules.
- Producing confident but incorrect answers.

## Conclusion

The qualitative evaluation indicates that retrieval quality and generation quality must be evaluated separately.

A RAG system may retrieve the relevant information while still generating an incorrect answer. This is particularly problematic when working with legal or regulatory documents, where precise interpretation of subsections and numerical rules is essential.