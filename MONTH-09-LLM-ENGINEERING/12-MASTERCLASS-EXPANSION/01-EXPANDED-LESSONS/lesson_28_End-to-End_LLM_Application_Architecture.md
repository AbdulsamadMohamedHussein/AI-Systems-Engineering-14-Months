# LESSON 28 — END-TO-END LLM APPLICATION ARCHITECTURE

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 28 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Connect user interface, backend, model, tools, data and evaluation.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **frontend:** Write a definition, a concrete example and one limitation.
- **backend:** Write a definition, a concrete example and one limitation.
- **model adapter:** Write a definition, a concrete example and one limitation.
- **data layer:** Write a definition, a concrete example and one limitation.
- **retrieval:** Write a definition, a concrete example and one limitation.
- **tool layer:** Write a definition, a concrete example and one limitation.
- **validation:** Write a definition, a concrete example and one limitation.
- **observability:** Write a definition, a concrete example and one limitation.
- **deployment:** Write a definition, a concrete example and one limitation.
- **configuration:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Draw a complete request lifecycle.
Draw a complete request lifecycle. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Define trust boundaries and failure paths.
Define trust boundaries and failure paths. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Explain how components can be tested independently.
Explain how components can be tested independently. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Create an architecture diagram.
- Build a small local prototype with mocked model calls.
- Write component-level and integration tests.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- Why isolate provider adapters?
- Where should output validation happen?
- How can architecture support provider changes?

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
