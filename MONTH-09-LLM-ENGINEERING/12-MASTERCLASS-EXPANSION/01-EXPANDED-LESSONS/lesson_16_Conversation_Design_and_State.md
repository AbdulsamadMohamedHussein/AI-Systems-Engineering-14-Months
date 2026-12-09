# LESSON 16 — CONVERSATION DESIGN AND STATE

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 16 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Design multi-turn interactions that remain clear and reliable.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **turn:** Write a definition, a concrete example and one limitation.
- **session:** Write a definition, a concrete example and one limitation.
- **state:** Write a definition, a concrete example and one limitation.
- **slot:** Write a definition, a concrete example and one limitation.
- **clarification:** Write a definition, a concrete example and one limitation.
- **history:** Write a definition, a concrete example and one limitation.
- **summary:** Write a definition, a concrete example and one limitation.
- **handoff:** Write a definition, a concrete example and one limitation.
- **conversation policy:** Write a definition, a concrete example and one limitation.
- **user intent:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Distinguish session state from long-term storage.
Distinguish session state from long-term storage. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Design a clarification strategy.
Design a clarification strategy. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Explain how state can become stale.
Explain how state can become stale. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Build a small stateful command-line conversation.
- Add explicit reset and summary behaviour.
- Test missing and contradictory user information.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- What belongs in session state?
- When should the system ask a question?
- How should stale state be handled?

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
