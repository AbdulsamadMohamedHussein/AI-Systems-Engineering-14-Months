# LESSON 12 — PYTHON CLIENT DESIGN

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 12 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Create reusable Python interfaces around model providers.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **client:** Write a definition, a concrete example and one limitation.
- **adapter:** Write a definition, a concrete example and one limitation.
- **configuration:** Write a definition, a concrete example and one limitation.
- **dependency injection:** Write a definition, a concrete example and one limitation.
- **retry:** Write a definition, a concrete example and one limitation.
- **exception:** Write a definition, a concrete example and one limitation.
- **logging:** Write a definition, a concrete example and one limitation.
- **mock:** Write a definition, a concrete example and one limitation.
- **interface:** Write a definition, a concrete example and one limitation.
- **provider abstraction:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Explain why provider code should be isolated.
Explain why provider code should be isolated. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Design a minimal client interface.
Design a minimal client interface. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Test failure and timeout paths.
Test failure and timeout paths. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Build a small provider adapter using environment configuration.
- Write unit tests with mocked responses.
- Add structured logging without logging secrets.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- What is an adapter pattern?
- When should retries happen?
- What information should logs omit?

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
