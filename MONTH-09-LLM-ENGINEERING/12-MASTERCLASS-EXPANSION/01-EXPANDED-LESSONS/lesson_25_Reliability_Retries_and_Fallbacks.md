# LESSON 25 — RELIABILITY, RETRIES AND FALLBACKS

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 25 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Make LLM applications recover safely from transient failures.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **reliability:** Write a definition, a concrete example and one limitation.
- **retry:** Write a definition, a concrete example and one limitation.
- **exponential backoff:** Write a definition, a concrete example and one limitation.
- **jitter:** Write a definition, a concrete example and one limitation.
- **circuit breaker:** Write a definition, a concrete example and one limitation.
- **fallback:** Write a definition, a concrete example and one limitation.
- **timeout:** Write a definition, a concrete example and one limitation.
- **rate limit:** Write a definition, a concrete example and one limitation.
- **idempotency:** Write a definition, a concrete example and one limitation.
- **degraded mode:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Classify transient and permanent failures.
Classify transient and permanent failures. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Design bounded retries.
Design bounded retries. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Explain why fallback behaviour must be tested.
Explain why fallback behaviour must be tested. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Implement a retry policy against a mock service.
- Simulate rate limits and timeouts.
- Test a fallback response and record limitations.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- Why add jitter?
- Which errors should not be retried?
- What does degraded mode mean?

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
