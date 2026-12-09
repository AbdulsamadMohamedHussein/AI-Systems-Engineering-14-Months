# LESSON 18 — DOCUMENT INGESTION AND CHUNKING

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 09 — LLM Engineering  
**Lesson:** 18 of 30  
**Level:** Intermediate to Advanced  
**Suggested study time:** 2–3 hours

## 1. Lesson purpose
Prepare source documents for reliable retrieval.

## 2. Learning outcomes
- Define the key terminology accurately.
- Explain the concept in your own words.
- Draw the relevant data flow or architecture.
- Implement a small Python experiment.
- Test normal, boundary and failure cases.
- Explain limitations and operational risks.

## 3. Key terminology
- **ingestion:** Write a definition, a concrete example and one limitation.
- **parser:** Write a definition, a concrete example and one limitation.
- **normalization:** Write a definition, a concrete example and one limitation.
- **chunk size:** Write a definition, a concrete example and one limitation.
- **overlap:** Write a definition, a concrete example and one limitation.
- **metadata:** Write a definition, a concrete example and one limitation.
- **page number:** Write a definition, a concrete example and one limitation.
- **document ID:** Write a definition, a concrete example and one limitation.
- **deduplication:** Write a definition, a concrete example and one limitation.
- **provenance:** Write a definition, a concrete example and one limitation.

## 4. Detailed explanation
### 4.1 Explain chunk size and overlap trade-offs.
Explain chunk size and overlap trade-offs. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.2 Preserve source identity and page metadata.
Preserve source identity and page metadata. Use a small example, identify assumptions, and state what evidence would confirm the explanation.
### 4.3 Identify parsing and OCR limitations.
Identify parsing and OCR limitations. Use a small example, identify assumptions, and state what evidence would confirm the explanation.

## 5. Guided practical lab
- Ingest a small collection of Markdown or text files.
- Compare chunk sizes and overlap settings.
- Inspect whether important context is split across chunks.

### Lab procedure
1. State the question or hypothesis.
2. Record the environment, versions and assumptions.
3. Create the smallest working example.
4. Run a normal case and at least two edge cases.
5. Record actual output before interpreting it.
6. Compare results with the expected behaviour.
7. Write one limitation and one improvement.

## 6. Checkpoint questions
- Why preserve page metadata?
- What are risks of excessive overlap?
- How can duplicate documents distort retrieval?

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
