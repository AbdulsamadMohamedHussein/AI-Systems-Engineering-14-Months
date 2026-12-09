# Project — RAG Evaluation and Observability Platform

## Objective
Build an evaluation harness measuring retrieval, answer quality and operational behaviour across controlled experiments.

## Required capabilities
- Versioned evaluation set
- Retrieval metrics
- Answer review rubric
- Failure taxonomy
- Structured logs and timing
- Experiment comparison report

## Suggested architecture
`mermaid
flowchart TD
 A["Source documents"] --> B["Ingestion and parsing"]
 B --> C["Chunking and metadata"]
 C --> D["Embedding and indexing"]
 E["User query"] --> F["Retrieval"]
 D --> F
 F --> G["Evidence and context"]
 G --> H["LLM generation"]
 H --> I["Validation and evaluation"]
 I --> J["Application output"]
`

## Implementation stages
1. Define scope and data boundaries.
2. Create a small test corpus.
3. Implement a baseline.
4. Add validation and failure handling.
5. Build a labelled evaluation set.
6. Run controlled experiments.
7. Document results and limitations.

## Acceptance criteria
- [ ] Architecture and problem statement documented.
- [ ] Reproducible setup instructions.
- [ ] Tests for normal and edge cases.
- [ ] Evaluation evidence reported.
- [ ] Failure cases and limitations explained.

## Deliverables
README, source code, dependency list, architecture diagram, test data description, evaluation report and future improvements.
