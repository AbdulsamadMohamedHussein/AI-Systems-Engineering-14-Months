# LESSON 04 — CONTEXT WINDOWS AND CONVERSATION STATE

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 4 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Understand context limits, message history and deliberate state management.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **context window:** Write a definition, a concrete example and one limitation.
- **conversation history:** Write a definition, a concrete example and one limitation.
- **truncation:** Write a definition, a concrete example and one limitation.
- **summarization:** Write a definition, a concrete example and one limitation.
- **system message:** Write a definition, a concrete example and one limitation.
- **developer message:** Write a definition, a concrete example and one limitation.
- **user message:** Write a definition, a concrete example and one limitation.
- **assistant message:** Write a definition, a concrete example and one limitation.
- **state:** Write a definition, a concrete example and one limitation.
- **memory:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Explain the difference between model context and application memory.
Explain the difference between model context and application memory. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Design a policy for long conversations.
Design a policy for long conversations. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Identify what should and should not be retained.
Identify what should and should not be retained. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Create a token-budget worksheet.
- Design a history-trimming strategy.
- Compare full-history and summarized-history approaches.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- What happens when context exceeds a model limit?
- Why should memory be selective?
- How can summaries lose important detail?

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
