# LESSON 19 — RETRIEVAL EVALUATION AND GROUNDED ANSWERS

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 19 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Measure retrieval relevance and answer support.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **recall at k:** Write a definition, a concrete example and one limitation.
- **precision at k:** Write a definition, a concrete example and one limitation.
- **MRR:** Write a definition, a concrete example and one limitation.
- **nDCG:** Write a definition, a concrete example and one limitation.
- **faithfulness:** Write a definition, a concrete example and one limitation.
- **answer relevance:** Write a definition, a concrete example and one limitation.
- **citation precision:** Write a definition, a concrete example and one limitation.
- **citation recall:** Write a definition, a concrete example and one limitation.
- **ground truth:** Write a definition, a concrete example and one limitation.
- **abstention:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Distinguish retrieval metrics from answer metrics.
Distinguish retrieval metrics from answer metrics. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Create a small labelled query set.
Create a small labelled query set. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Evaluate whether each answer claim is supported.
Evaluate whether each answer claim is supported. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Build a query-document relevance table.
- Calculate simple precision@k and recall@k.
- Review citations claim by claim.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- What does recall@k measure?
- Why is citation presence insufficient?
- How can abstention improve reliability?

## 7. Engineering quality checklist
- [ ] Code is readable and separated into functions.
- [ ] Inputs are validated.
- [ ] Errors are handled deliberately.
- [ ] Secrets are read from environment variables, never committed.
- [ ] Tests cover normal and failure cases.
- [ ] Results are reproducible and clearly labelled.
- [ ] Limitations are documented.

## 8. Learning log
**What I understood:**

**What I implemented:**

**What failed and how I debugged it:**

**What I need to revisit:**

**Teach-back summary (without looking at the notes):**

## 9. Completion standard
Mark this lesson complete only when you can define the key terms, explain the system flow, demonstrate the practical work, test edge cases and critique the limitations.
