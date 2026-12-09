# LESSON 15 — TOOL EXECUTION AND ORCHESTRATION

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 15 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Coordinate multiple tool calls with limits and predictable state.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **orchestration:** Write a definition, a concrete example and one limitation.
- **workflow:** Write a definition, a concrete example and one limitation.
- **state machine:** Write a definition, a concrete example and one limitation.
- **tool loop:** Write a definition, a concrete example and one limitation.
- **maximum iterations:** Write a definition, a concrete example and one limitation.
- **timeout:** Write a definition, a concrete example and one limitation.
- **idempotency:** Write a definition, a concrete example and one limitation.
- **parallelism:** Write a definition, a concrete example and one limitation.
- **handoff:** Write a definition, a concrete example and one limitation.
- **failure recovery:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Design a bounded tool loop.
Design a bounded tool loop. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Explain idempotency for retries.
Explain idempotency for retries. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Identify where human approval is needed.
Identify where human approval is needed. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Build a two-tool workflow with mocked tools.
- Add iteration and timeout limits.
- Test tool failure and repeated calls.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- Why cap tool iterations?
- What is idempotency?
- When should a workflow pause for approval?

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
