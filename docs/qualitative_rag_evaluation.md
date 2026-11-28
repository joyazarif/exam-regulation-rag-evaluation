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


## Prompt Engineering Experiment

A stricter German prompt was introduced to test whether improved instructions could reduce generation errors. The prompt emphasized precise subsection interpretation, exact reproduction of numerical rules, exclusion of unsupported information, and abstention when the context was insufficient.

The retrieval method, chunk size, top-k value, and LLM remained unchanged to isolate the effect of prompt modification.

### Results

**Test 2: Requirements for repeating an examination**

The model continued to focus on the repetition of bachelor's and master's theses and included an unrelated recognition rule. The stricter prompt did not resolve the subsection-selection problem.

**Test 3: Number of permitted examination attempts**

The model incorrectly attributed the repetition rule to § 14(2) rather than § 14(1) and introduced unsupported additional claims. The stricter prompt did not prevent the factual error.

### Findings

The prompt modification did not produce a noticeable improvement in the tested cases. The model continued to misinterpret subsections and introduce unsupported information despite explicit instructions to avoid these errors.

### Conclusion

Prompt tightening alone was insufficient to reliably improve answer accuracy in these test cases. The results suggest that generation errors cannot necessarily be resolved through prompt instructions alone, even when the correct information is present in the retrieved context.



---

## Controlled Prompt Comparison

A systematic comparison between the original prompt and the stricter prompt was conducted using three questions. The retrieval method, retrieved chunks (top 5), chunk size, and LLM remained unchanged. Only the prompt was varied.

### Results

| Question | Original Prompt | Strict Prompt |
|---|---|---|
| Requirements for repeating an examination | Incorrectly focuses on thesis repetition and includes unrelated recognition rules. | Still focuses on thesis repetition, but removes some irrelevant content. |
| Number of permitted examination attempts | Incorrectly claims a three-attempt limit and introduces unsupported exceptions. | Gives incorrect repetition rules and introduces unsupported deadlines. |
| Conditions for passing an examination | Correct answer based on § 13 Abs. 1. | Correct answer, but without explicitly citing the subsection. |

### Findings

The strict prompt reduced some irrelevant content in the first question but did not resolve the underlying retrieval-context interpretation problem.

For the second question, neither prompt produced a correct answer. Both generated unsupported information, although the specific hallucinated claims differed.

For the third question, both prompts produced a correct answer.

### Conclusion

The stricter prompt did not consistently improve factual correctness across the three questions. It showed a limited improvement in answer focus for one question, but the results indicate that prompt engineering alone is insufficient to reliably prevent hallucinations or subsection-selection errors.



---

## BM25 Retrieval and Generation Test

A qualitative test was conducted using BM25 retrieval with the same 500-word chunks and top-k value of 5.

**Question:** Wie oft darf eine Prüfungsleistung wiederholt werden?

### Retrieval Results

The relevant passage (§ 14(1)) was retrieved in chunk 10 at rank 2. However, chunk 21, which contained irrelevant information about the master's thesis, ranked first.

### Generated Answer

The model failed to answer the question correctly. It referred to unrelated provisions about thesis registration deadlines and introduced unsupported conclusions.

### Result

Unsuccessful. BM25 retrieved the relevant passage within the top 5 results, but ranked irrelevant content first. The generation stage also failed to correctly interpret the retrieved information and produced unsupported claims.

### Findings

This test illustrates two separate issues:

- **Retrieval issue:** The relevant chunk was retrieved, but it was not ranked first.
- **Generation issue:** The model failed to extract the correct repetition rule despite having access to the relevant passage.

This single qualitative test does not establish BM25's overall performance, but it highlights the importance of evaluating retrieval ranking and answer generation separately.