# LESSON 23 — LATENCY, THROUGHPUT AND STREAMING

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 23 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Measure responsiveness and design useful output delivery.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **latency:** Write a definition, a concrete example and one limitation.
- **time to first token:** Write a definition, a concrete example and one limitation.
- **throughput:** Write a definition, a concrete example and one limitation.
- **tokens per second:** Write a definition, a concrete example and one limitation.
- **streaming:** Write a definition, a concrete example and one limitation.
- **queue:** Write a definition, a concrete example and one limitation.
- **concurrency:** Write a definition, a concrete example and one limitation.
- **backpressure:** Write a definition, a concrete example and one limitation.
- **timeout:** Write a definition, a concrete example and one limitation.
- **p95:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Distinguish average latency from p95 latency.
Distinguish average latency from p95 latency. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Explain streaming user experience.
Explain streaming user experience. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Identify queueing and concurrency risks.
Identify queueing and concurrency risks. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Measure response duration for repeated requests or mocks.
- Compare streaming and non-streaming UX conceptually.
- Plot latency samples and percentiles.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- What is time to first token?
- Why monitor p95?
- What is backpressure?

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
