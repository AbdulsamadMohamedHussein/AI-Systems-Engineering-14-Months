# LESSON 14 — FUNCTION CALLING AND TOOL SCHEMAS

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 14 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Let a model request tools while keeping execution under application control.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **tool:** Write a definition, a concrete example and one limitation.
- **function schema:** Write a definition, a concrete example and one limitation.
- **arguments:** Write a definition, a concrete example and one limitation.
- **tool call:** Write a definition, a concrete example and one limitation.
- **tool result:** Write a definition, a concrete example and one limitation.
- **allowlist:** Write a definition, a concrete example and one limitation.
- **authorization:** Write a definition, a concrete example and one limitation.
- **validation:** Write a definition, a concrete example and one limitation.
- **side effect:** Write a definition, a concrete example and one limitation.
- **audit log:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Trace model tool selection and application execution.
Trace model tool selection and application execution. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Explain why arguments require validation.
Explain why arguments require validation. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Separate tool proposal from tool permission.
Separate tool proposal from tool permission. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Define a read-only calculator or lookup tool.
- Validate arguments before execution.
- Record tool requests and results in an audit log.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- Does a tool call mean the tool already ran?
- Why use an allowlist?
- Which actions require stronger approval?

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
