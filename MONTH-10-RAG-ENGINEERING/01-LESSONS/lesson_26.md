# LESSON 26 — RAG Security: Access Control and Prompt Injection

![Month](https://img.shields.io/badge/MONTH-10_RAG_ENGINEERING-2563EB?style=for-the-badge)
![Phase](https://img.shields.io/badge/PHASE-Security-8B5CF6?style=for-the-badge)
![Python](https://img.shields.io/badge/LANGUAGE-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 10 — RAG Engineering  
**Lesson:** 26 — RAG Security: Access Control and Prompt Injection  
**Phase:** Security  
**Level:** Intermediate to Advanced

---

## 1. Why this lesson matters

Understand malicious documents, prompt injection, sensitive data exposure and unauthorized retrieval.

## 2. Learning outcomes

By the end of this lesson, you should be able to explain and apply:

- Access control
-  document permissions
-  indirect prompt injection
-  data leakage
-  trust boundaries

## 3. Core theory

For every topic above, prepare:
1. A definition in your own words.
2. The problem it solves.
3. How it fits into a RAG pipeline.
4. One example and one limitation.
5. A diagram or worked example where appropriate.

## 4. Practical laboratory

- Create threat model
-  design permission tests
-  treat retrieved text as untrusted data

### Laboratory method
1. Start with a small, controlled dataset.
2. Write down the expected behaviour.
3. Implement the smallest useful version.
4. Test normal, empty, malformed and edge-case inputs.
5. Change one variable at a time.
6. Record the outputs and measurements.
7. Explain what the evidence demonstrates.

## 5. System context

`mermaid
flowchart TD
 A["Documents / Query"] --> B["RAG Security: Access Control and Prompt Injection"]
 B --> C["Validation and Inspection"]
 C --> D["Experiment Results"]
 D --> E["Engineering Notes"]
`

## 6. Check your understanding

1. What problem does this concept solve?
2. Which component of a RAG system uses it?
3. What assumptions does the implementation make?
4. What are its limitations?
5. How would you evaluate it?

## 7. Deliverables

- [ ] Read and annotate the lesson.
- [ ] Explain the concept without copying.
- [ ] Complete the Python laboratory.
- [ ] Test normal and edge cases.
- [ ] Record experiment configuration and results.
- [ ] Complete flashcards and instructor prompts.
- [ ] Write a short technical reflection.

## 8. Engineering notebook

**Date:**  
**Research question:**  
**Hypothesis:**  
**Dataset / inputs:**  
**Configuration:**  
**Implementation:**  
**Results:**  
**Failure cases:**  
**Limitations:**  
**Next experiment:**  

---

**MONTH 10 — RAG ENGINEERING**  
*Understand the component. Implement it. Measure it. Improve it.*
