# 🤖 MONTH 10 — RETRIEVAL-AUGMENTED GENERATION (RAG) ENGINEERING

<div align="center">

![RAG Engineering](https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-MONTH_10-2563EB?style=for-the-badge)
![RAG](https://img.shields.io/badge/SPECIALIZATION-RAG_ENGINEERING-7C3AED?style=for-the-badge)
![Python](https://img.shields.io/badge/LANGUAGE-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Level](https://img.shields.io/badge/LEVEL-INTERMEDIATE_TO_ADVANCED-EA580C?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-ACTIVE_LEARNING-16A34A?style=for-the-badge)

# 🧠 FROM LANGUAGE MODELS TO KNOWLEDGE-POWERED AI SYSTEMS

### RETRIEVE · UNDERSTAND · RANK · GENERATE · EVALUATE · DEPLOY

**14-MONTH PROFESSIONAL AI SYSTEMS ENGINEERING PROGRAMME**

*Building the engineering knowledge required to create intelligent applications that retrieve information, understand documents, connect knowledge sources and generate evidence-grounded answers.*

</div>

---

# 1. WELCOME TO MONTH 10

Welcome to Month 10 of the AI Systems Engineering programme.

During Month 09, we studied Large Language Model Engineering. We learned how language models operate, how to communicate with them through APIs, how to design prompts, how to manage context, and how to build applications around them.

Now we are moving to another important engineering discipline:

**Retrieval-Augmented Generation (RAG).**

Imagine building an AI assistant for a university.

The university has:
- Thousands of lecture notes.
- Research papers.
- Student handbooks.
- Examination regulations.
- Administrative documents.
- Department policies.
- Course descriptions.

A normal language model may not know the contents of these private documents.

We want to build an assistant that can read the documents, find relevant information, understand the user's question and generate an answer supported by the university's knowledge.

That is the type of system we will learn to engineer.

## Our mission

By the end of Month 10, we should be able to:

1. Explain RAG mathematically and architecturally.
2. Ingest information from different document formats.
3. Clean and preprocess documents.
4. Design effective document-chunking strategies.
5. Generate and compare embeddings.
6. Understand vector databases.
7. Implement semantic search.
8. Implement keyword-based retrieval.
9. Build hybrid retrieval systems.
10. Understand reranking.
11. Construct advanced retrieval pipelines.
12. Connect retrieval systems to LLM APIs.
13. Build document question-answering applications.
14. Generate answers with supporting sources.
15. Evaluate retrieval and generation quality.
16. Identify and reduce hallucinations.
17. Understand GraphRAG and agentic RAG.
18. Build production-oriented RAG applications.
19. Monitor performance, reliability and costs.
20. Complete an end-to-end RAG engineering capstone.

---

# 2. WHAT EXACTLY IS RAG?

RAG stands for:

**Retrieval-Augmented Generation.**

It is an AI architecture that combines information retrieval with language generation.

Instead of asking an LLM to answer a question using only its learned parameters, we first retrieve relevant information from an external knowledge source.

We then provide that information to the language model as context.

The model uses the retrieved information to formulate an answer.

## The three fundamental components

| Component | Responsibility |
|---|---|
| Retrieval | Finds relevant information. |
| Augmentation | Supplies retrieved information as context. |
| Generation | Produces the final answer. |

## The simplest RAG architecture

```mermaid
flowchart TD
    A["User Question"] --> B["Query Processing"]
    B --> C["Retriever"]
    C --> D["Knowledge Base"]
    D --> E["Relevant Documents"]
    E --> F["Context Construction"]
    F --> G["Large Language Model"]
    G --> H["Grounded Answer"]
    H --> I["Sources and References"]
```

## Example

User:

"What are the university requirements for graduating?"

A RAG application performs the following operations:

1. Receives the question.
2. Converts the question into a searchable representation.
3. Searches the university document collection.
4. Retrieves relevant graduation requirements.
5. Selects the most useful passages.
6. Sends the question and passages to an LLM.
7. Generates an answer using the supplied evidence.
8. Returns the answer with references.

The important point:

**The LLM is not expected to invent the university's graduation policy. It is given relevant university documents to use as evidence.**

RAG can improve factual grounding, but it does not guarantee correctness. Retrieval can fail, documents can be outdated, and models can still generate unsupported statements.

---

# 3. WHY DOES THE AI INDUSTRY NEED RAG?

Language models are powerful, but they have limitations.

## Problem 1 — Knowledge limitations

A pretrained model does not automatically know the contents of every private company database, research paper or recently published document.

RAG gives applications a way to retrieve external knowledge.

## Problem 2 — Changing information

Information changes.

Examples:
- Company policies change.
- Product documentation changes.
- Scientific research develops.
- Regulations are updated.
- University handbooks are revised.

With RAG, an application can retrieve information from an updated knowledge collection without necessarily retraining its language model.

## Problem 3 — Private organizational knowledge

An organization may want an assistant that understands its own internal documents.

RAG provides an architecture for connecting an LLM to authorized external knowledge sources.

## Problem 4 — Evidence and traceability

A well-designed RAG application can return the document passages that support its response.

This makes it easier to inspect, verify and audit the information used.

## RAG compared with ordinary LLM applications

| Capability | Standalone LLM | RAG application |
|---|---|---|
| General language understanding | Yes | Yes |
| External document retrieval | Not inherently | Yes |
| Private knowledge access | Requires integration | Supported |
| Updating knowledge | May require other mechanisms | Update the knowledge index |
| Source references | Not inherently | Can be implemented |
| Semantic document search | Not inherently | Yes |
| Evidence-grounded answers | Not guaranteed | Can be designed and evaluated |

---

# 4. THE COMPLETE RAG ENGINEERING PIPELINE

We will learn RAG as an engineering pipeline, not merely as a collection of Python libraries.

There are two major stages.

**A. Offline knowledge preparation**

This stage prepares the documents before users ask questions.

**B. Online question answering**

This stage retrieves information and generates responses when users interact with the system.

## A. Offline knowledge preparation

```mermaid
flowchart TD
    A["PDF / DOCX / TXT / HTML / CSV"] --> B["Document Ingestion"]
    B --> C["Text Extraction"]
    C --> D["Cleaning and Normalization"]
    D --> E["Document Chunking"]
    E --> F["Metadata Enrichment"]
    F --> G["Embedding Generation"]
    G --> H["Vector Index"]
    H --> I["Knowledge Base Ready"]
```

We will study:

- File loading.
- Text extraction.
- OCR concepts.
- Data cleaning.
- Document segmentation.
- Chunk overlap.
- Metadata.
- Embedding models.
- Vector indexing.
- Index maintenance.

## B. Online question answering

```mermaid
flowchart TD
    A["User Question"] --> B["Query Understanding"]
    B --> C["Query Embedding"]
    C --> D["Vector / Hybrid Search"]
    D --> E["Candidate Retrieval"]
    E --> F["Reranking"]
    F --> G["Context Selection"]
    G --> H["Prompt Construction"]
    H --> I["LLM Generation"]
    I --> J["Answer Verification"]
    J --> K["Response with Sources"]
```

We will study:

- Query processing.
- Semantic retrieval.
- Keyword retrieval.
- Hybrid search.
- Candidate ranking.
- Context selection.
- Prompt construction.
- LLM integration.
- Source attribution.
- Evaluation and monitoring.

## Understanding the complete system

The offline stage creates the searchable knowledge base.

The online stage uses that knowledge base to answer questions.

The two stages work together to produce an intelligent knowledge application.

---

# 5. WHAT WE WILL LEARN — THE COMPLETE CURRICULUM

Our learning programme is organized into 30 lessons.

Each lesson should contain:

- Learning objectives.
- Detailed theoretical notes.
- Important definitions.
- Architecture diagrams.
- Mathematical explanations where appropriate.
- Python implementation.
- Practical exercises.
- Engineering challenges.
- Review questions.
- A mini-project or experiment where relevant.

## MODULE 01 — RAG FOUNDATIONS

**Lessons 01–04**

| Lesson | Subject |
|---|---|
| 01 | Introduction to Retrieval-Augmented Generation |
| 02 | RAG Architecture and the Retrieval-Generation Pipeline |
| 03 | RAG vs Fine-Tuning vs Long-Context LLMs |
| 04 | Knowledge Sources, Data Preparation and RAG Use Cases |

### What we will understand

- What RAG is.
- Why RAG was developed.
- How retrieval connects to generation.
- Why external knowledge matters.
- When RAG is appropriate.
- When RAG is unnecessary.
- The difference between model knowledge and retrieved knowledge.
- The limitations of conventional RAG.

### Practical exercise

Design the architecture of a document question-answering assistant.

---

## MODULE 02 — DOCUMENT INGESTION AND PREPROCESSING

**Lessons 05–08**

| Lesson | Subject |
|---|---|
| 05 | Document Ingestion and File Processing |
| 06 | PDF, DOCX, HTML and Structured Data Extraction |
| 07 | Text Cleaning, Normalization and Metadata |
| 08 | Document Chunking and Chunking Strategies |

### What we will understand

- How documents become machine-readable information.
- Why document structure matters.
- How to extract text from PDFs.
- How to process Word documents.
- How to handle HTML content.
- How to clean noisy text.
- How to preserve headings and sections.
- How to add metadata.
- How to divide documents into chunks.

### Chunking strategies

We will compare:

1. Fixed-size chunking.
2. Character-based chunking.
3. Token-based chunking.
4. Sentence-based chunking.
5. Recursive chunking.
6. Semantic chunking.
7. Structure-aware chunking.

### Practical experiment

Take one long PDF and process it using different chunk sizes.

Compare the resulting chunks and investigate how chunking affects retrieval.

---

## MODULE 03 — EMBEDDINGS AND VECTOR MATHEMATICS

**Lessons 09–12**

| Lesson | Subject |
|---|---|
| 09 | Embedding Models and Vector Representations |
| 10 | Cosine Similarity and Distance Metrics |
| 11 | Vector Databases and Indexing |
| 12 | Semantic Search and Nearest Neighbour Retrieval |

### What we will understand

- What an embedding is.
- How text becomes numerical vectors.
- Vector dimensions.
- Semantic similarity.
- Cosine similarity.
- Euclidean distance.
- Dot product.
- Nearest-neighbour search.
- Approximate nearest-neighbour search.
- Vector indexing.

### The mathematics of cosine similarity

For two vectors A and B:

\[
\operatorname{cosine}(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

A higher cosine similarity generally indicates greater directional similarity between normalized semantic embeddings.

We will implement this calculation using Python.

### Practical experiment

Compare these sentences:

- "Artificial intelligence is changing education."
- "AI is transforming the education industry."
- "The weather is cold today."

Generate embeddings and compare their similarity.

---

## MODULE 04 — RETRIEVAL ENGINEERING

**Lessons 13–16**

| Lesson | Subject |
|---|---|
| 13 | Sparse Retrieval and BM25 |
| 14 | Dense Retrieval and Vector Search |
| 15 | Hybrid Retrieval and Reciprocal Rank Fusion |
| 16 | Reranking and Cross-Encoder Models |

### What we will understand

**Sparse retrieval**

Searches using lexical features such as matching terms.

**Dense retrieval**

Searches using semantic vector representations.

**Hybrid retrieval**

Combines lexical and semantic retrieval.

**Reranking**

Reorders retrieved candidates to prioritize more relevant passages.

### Hybrid retrieval architecture

```mermaid
flowchart TD
    A["User Query"] --> B["Query Processing"]
    B --> C["BM25 Search"]
    B --> D["Dense Vector Search"]
    C --> E["Rank Fusion"]
    D --> E
    E --> F["Candidate Documents"]
    F --> G["Cross-Encoder Reranker"]
    G --> H["Top Relevant Passages"]
```

### Practical experiment

Use the same collection of documents to compare:

- Keyword search.
- Vector search.
- Hybrid search.
- Hybrid search with reranking.

Record the retrieval results and compare relevance.

---

## MODULE 05 — ADVANCED RAG ARCHITECTURES

**Lessons 17–20**

| Lesson | Subject |
|---|---|
| 17 | Advanced RAG and Retrieval Optimization |
| 18 | Query Rewriting, Expansion and Decomposition |
| 19 | Contextual Retrieval and Context Compression |
| 20 | GraphRAG and Knowledge Graph Retrieval |

### What we will understand

- Why a user's original question may not be a good search query.
- How to rewrite ambiguous questions.
- How to break complex questions into smaller questions.
- How to reduce irrelevant context.
- How to preserve relationships between entities.
- How knowledge graphs support retrieval.

### GraphRAG

Traditional vector retrieval searches for semantically related text.

GraphRAG introduces relationships between entities and concepts.

For example:

```mermaid
graph TD
    A["University"] --> B["Computer Science Department"]
    B --> C["Machine Learning Course"]
    B --> D["Data Engineering Course"]
    C --> E["Neural Networks"]
    C --> F["Deep Learning"]
    D --> G["Data Pipelines"]
    D --> H["Databases"]
```

A knowledge graph can help answer questions that require understanding relationships across multiple documents.

We will explore Microsoft's GraphRAG approach and understand when graph-based retrieval is useful.

---

## MODULE 06 — RAG APPLICATION ENGINEERING

**Lessons 21–24**

| Lesson | Subject |
|---|---|
| 21 | Connecting RAG to LLM APIs |
| 22 | Prompt Construction and Grounded Generation |
| 23 | Citations, Source Attribution and Answer Verification |
| 24 | Conversational RAG and Conversation Memory |

### What we will understand

- How retrieval connects to an LLM.
- How to construct a context-aware prompt.
- How to prevent irrelevant documents from dominating responses.
- How to return citations.
- How to maintain conversational context.
- How to distinguish retrieved evidence from model-generated explanation.
- How to handle questions that cannot be answered from the available documents.

### Example system prompt

```text
You are a document knowledge assistant.

Answer the user's question using the supplied context.

Rules:

1. Prioritize the supplied documents.
2. Do not invent facts.
3. Distinguish evidence from assumptions.
4. Provide source references where available.
5. If the context does not contain enough information,
   clearly state that the answer cannot be established
   from the available documents.
6. Never pretend to have retrieved information
   that was not supplied.
```

---

## MODULE 07 — RAG EVALUATION AND OPTIMIZATION

**Lessons 25–27**

| Lesson | Subject |
|---|---|
| 25 | Retrieval Evaluation and Ranking Metrics |
| 26 | Generation Evaluation, Faithfulness and Groundedness |
| 27 | RAG Optimization, Observability and Performance |

### What we will understand

A RAG application must be evaluated at multiple stages.

We will study:

**Retrieval metrics**

- Precision@K.
- Recall@K.
- Mean Reciprocal Rank.
- Mean Average Precision.
- Normalized Discounted Cumulative Gain.

**Generation metrics**

- Faithfulness.
- Answer relevancy.
- Answer correctness.
- Context relevance.
- Context precision.
- Context recall.

**Engineering metrics**

- Response latency.
- Throughput.
- Token usage.
- API cost.
- Failure rates.
- Retrieval duration.

### Evaluation pipeline

```mermaid
flowchart TD
    A["Test Questions"] --> B["RAG Application"]
    B --> C["Retrieved Context"]
    B --> D["Generated Answer"]
    C --> E["Retrieval Evaluation"]
    D --> F["Generation Evaluation"]
    E --> G["Evaluation Report"]
    F --> G
    G --> H["Optimization"]
    H --> B
```

We will use evaluation tools such as Ragas as appropriate, while also learning to calculate important metrics ourselves.

---

## MODULE 08 — PRODUCTION RAG AND CAPSTONE

**Lessons 28–30**

| Lesson | Subject |
|---|---|
| 28 | RAG Security, Reliability and Production Architecture |
| 29 | Agentic and Multimodal RAG Engineering |
| 30 | End-to-End RAG Capstone and Technical Review |

### What we will understand

- Production system architecture.
- Document access permissions.
- Data privacy.
- Prompt injection through retrieved content.
- API reliability.
- Error handling.
- Logging.
- Monitoring.
- Deployment.
- Agentic retrieval workflows.
- Multimodal knowledge retrieval.
- Final system integration.

### Final objective

Build and demonstrate a working RAG application that can ingest documents, retrieve evidence, generate answers and provide source references.

---

# 6. THE MODERN RAG LANDSCAPE — WHAT THE INDUSTRY IS BUILDING

RAG is not one fixed architecture.

It is an evolving engineering discipline.

We will begin with foundational vector RAG and progressively explore more advanced architectures.

The following topics are important parts of the modern RAG landscape.

## 6.1 Traditional Vector RAG

The foundational architecture.

Documents are embedded and stored in a vector index. User questions are embedded and used to retrieve semantically similar passages.

**Our starting point.**

## 6.2 Hybrid RAG

Combines keyword search and semantic search.

Useful when:
- Exact terminology matters.
- Documents contain technical identifiers.
- Semantic matching is important.
- A single retrieval method is insufficient.

## 6.3 Advanced RAG

Improves the conventional pipeline with:

- Query rewriting.
- Metadata filtering.
- Hybrid search.
- Reranking.
- Context compression.
- Retrieval optimization.

## 6.4 GraphRAG

Uses knowledge graphs to represent relationships between entities and concepts.

Useful for questions involving:
- Relationships.
- Connected information.
- Multi-document reasoning.
- Organization-wide knowledge.

## 6.5 Agentic RAG

Introduces an agent or orchestration layer that can decide:

- Whether retrieval is needed.
- Which source to search.
- Whether to rewrite a query.
- Whether to retrieve additional evidence.
- Whether the evidence is sufficient.

Agentic RAG can be powerful, but introduces additional complexity, latency and cost.

## 6.6 Multimodal RAG

Traditional RAG often focuses on text.

Multimodal RAG extends retrieval to other forms of information, including:

- Images.
- Tables.
- Charts.
- Audio transcripts.
- Video-derived information.
- Document layouts.

## 6.7 Adaptive and iterative RAG

Instead of always performing one retrieval pass, the system can inspect intermediate results and determine whether another retrieval operation is necessary.

This can improve difficult multi-step tasks.

## Modern RAG architecture map

```mermaid
flowchart TD
    A["RAG Engineering"] --> B["Vector RAG"]
    A --> C["Hybrid RAG"]
    A --> D["GraphRAG"]
    A --> E["Agentic RAG"]
    A --> F["Multimodal RAG"]
    A --> G["Adaptive RAG"]
    B --> H["Knowledge-Powered AI"]
    C --> H
    D --> H
    E --> H
    F --> H
    G --> H
```

### Our learning priority

| Architecture | Priority |
|---|---|
| Vector RAG | Essential |
| Hybrid RAG | Essential |
| Reranking | Essential |
| Advanced RAG | High |
| GraphRAG | High |
| Agentic RAG | High |
| Multimodal RAG | High |
| Adaptive RAG | Advanced exploration |

We will not attempt to master all architectures on the first day. We will build the foundations first and then extend the system.

---

# 7. HOW RAG CONNECTS TO THE OTHER FIELDS OF AI

This is one of the most important sections of Month 10.

RAG does not exist independently.

It connects many disciplines that we have already studied or will study in the remaining programme.

## 7.1 RAG and Machine Learning

Machine learning provides techniques for learning patterns from data.

In RAG, learned embedding models represent documents and queries in vector spaces.

We use those representations to identify semantically related information.

Connection:

```text
Machine Learning
       |
       v
Embedding Models
       |
       v
Vector Representations
       |
       v
Semantic Retrieval
       |
       v
RAG Application
```

## 7.2 RAG and Neural Networks

Neural networks power many modern embedding and language models.

They learn representations that help computers process language and other information.

Our Month 07 neural network knowledge becomes useful here.

## 7.3 RAG and LLM Engineering

Month 09 taught us how to work with language models.

Month 10 connects those models to external knowledge.

```text
MONTH 09
LLM ENGINEERING
       |
       v
LLM APIs + PROMPT ENGINEERING
       |
       v
MONTH 10
RETRIEVAL ENGINEERING
       |
       v
RAG APPLICATIONS
       |
       v
KNOWLEDGE-POWERED AI
```

## 7.4 RAG and Data Engineering

RAG applications depend on data.

Data engineering teaches us how to:

- Extract information.
- Transform data.
- Clean data.
- Build processing pipelines.
- Store information.
- Maintain data quality.

Without good data engineering, even a sophisticated RAG application can perform poorly.

## 7.5 RAG and AI Agents

AI agents can use retrieval systems as knowledge tools.

An agent may:

1. Receive a task.
2. Decide what information is needed.
3. Search a knowledge base.
4. Inspect retrieved evidence.
5. Call another tool.
6. Combine results.
7. Produce a final response.

This becomes particularly important in Month 11 — AI Agents.

## 7.6 RAG and MLOps

MLOps and production engineering help us manage:

- Model versions.
- Embedding versions.
- Index updates.
- Monitoring.
- Performance.
- Reliability.
- Evaluation pipelines.
- Deployment.

## 7.7 RAG across AI applications

| AI field | How RAG contributes |
|---|---|
| Education AI | Answers questions from authorized learning materials |
| Healthcare AI | Retrieves approved clinical reference information |
| Legal AI | Searches authorized legal documents |
| Financial AI | Retrieves financial reports and policies |
| Research AI | Searches papers and research collections |
| Enterprise AI | Connects assistants to company knowledge |
| Software engineering | Retrieves technical documentation |
| Customer support | Finds relevant support documentation |
| Robotics | Supplies external task and environment knowledge |
| AI agents | Provides knowledge retrieval tools |

RAG is an enabling architecture, not a replacement for domain expertise, professional review or specialized models.

---

# 8. OUR PRACTICAL TECHNOLOGY STACK

We will learn the concepts first and then select tools based on the problem.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical operations |
| Pandas | Data processing |
| PyMuPDF | PDF extraction |
| python-docx | Word document processing |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Chroma | Vector database experimentation |
| rank-bm25 | Keyword retrieval |
| FastAPI | Backend API development |
| Streamlit | Interactive application interface |
| Ragas | RAG evaluation |
| Matplotlib | Performance visualization |
| Pydantic | Data validation |
| Git and GitHub | Version control |

Frameworks such as LangChain and LlamaIndex will be explored after we understand the underlying components.

We will avoid depending on one framework for every task.

**Our objective is to understand the engineering, not merely memorize library commands.**

---

# 9. THE FOUR MAIN PROJECTS

We will connect our practical exercises to four larger engineering projects.

## PROJECT 01 — DOCUMENT KNOWLEDGE ASSISTANT

**Difficulty:** Intermediate

<details>
<summary>Project description and objectives</summary>

Build an assistant that can answer questions about a collection of documents.

Features:

- Upload supported documents.
- Extract text.
- Clean and process content.
- Divide documents into chunks.
- Generate embeddings.
- Store vectors.
- Retrieve relevant passages.
- Connect retrieval to an LLM.
- Generate answers.
- Display supporting sources.

Expected outcome:

A working document question-answering assistant.

</details>

## PROJECT 02 — HYBRID SEARCH AND RERANKING ENGINE

**Difficulty:** Intermediate to Advanced

<details>
<summary>Project description and objectives</summary>

Build a retrieval system that combines multiple search strategies.

Features:

- BM25 retrieval.
- Dense vector retrieval.
- Hybrid search.
- Rank fusion.
- Cross-encoder reranking.
- Top-K comparison.
- Retrieval evaluation.

Expected outcome:

An experimental search engine that demonstrates the advantages and limitations of different retrieval approaches.

</details>

## PROJECT 03 — ENTERPRISE KNOWLEDGE BASE

**Difficulty:** Advanced

<details>
<summary>Project description and objectives</summary>

Build a knowledge system that can organize information from multiple authorized document sources.

Features:

- Document ingestion.
- Metadata management.
- Collection organization.
- Semantic retrieval.
- Source references.
- Access-control design.
- Document update handling.
- Knowledge-base administration.

Expected outcome:

A prototype enterprise knowledge assistant.

</details>

## PROJECT 04 — RAG EVALUATION AND OBSERVABILITY

**Difficulty:** Advanced

<details>
<summary>Project description and objectives</summary>

Build an evaluation system that measures how effectively a RAG application works.

Features:

- Evaluation datasets.
- Test questions.
- Expected answers.
- Retrieval metrics.
- Generation metrics.
- Latency tracking.
- Cost estimation.
- Experiment comparisons.
- Evaluation reports.
- Performance dashboards.

Expected outcome:

A RAG evaluation and monitoring dashboard.

</details>

## Project integration architecture

```mermaid
flowchart TD
    A["Document Knowledge Assistant"] --> E["Integrated RAG Platform"]
    B["Hybrid Search Engine"] --> E
    C["Enterprise Knowledge Base"] --> E
    D["RAG Evaluation System"] --> E
    E --> F["Final RAG Engineering Capstone"]
```

---

# 10. HOW WE WILL STUDY — OUR LEARNING METHODOLOGY

We will follow an engineering-based approach.

We will not simply read 30 lessons and claim that we understand RAG.

Every important concept must be implemented, tested and explained.

## The seven-step learning cycle

### STEP 1 — UNDERSTAND

Read the lesson carefully.

Identify:
- The problem being solved.
- The main concept.
- Important terminology.
- The architecture.
- The limitations.

### STEP 2 — VISUALIZE

Use diagrams to understand the system.

For example, understand the complete journey of a document from ingestion to retrieval.

### STEP 3 — IMPLEMENT

Write Python code.

Do not simply copy the code. Understand each function and its purpose.

### STEP 4 — EXPERIMENT

Change parameters and compare results.

Examples:

- Change chunk sizes.
- Change embedding models.
- Change retrieval Top-K.
- Compare search algorithms.
- Change reranking strategies.

### STEP 5 — EVALUATE

Measure results.

Ask:

- Did retrieval improve?
- Were relevant passages found?
- Was the answer supported by evidence?
- Did latency increase?
- What caused the errors?

### STEP 6 — DOCUMENT

Record:

- What you learned.
- What you implemented.
- What worked.
- What failed.
- What you changed.
- What you would improve.

### STEP 7 — BUILD

Use the knowledge in the four main projects.

## Our learning cycle

```mermaid
flowchart TD
    A["READ THE LESSON"] --> B["UNDERSTAND THE THEORY"]
    B --> C["STUDY THE ARCHITECTURE"]
    C --> D["WRITE PYTHON CODE"]
    D --> E["RUN EXPERIMENTS"]
    E --> F["EVALUATE RESULTS"]
    F --> G["DOCUMENT FINDINGS"]
    G --> H["BUILD PROJECTS"]
    H --> I{"Concept understood?"}
    I -->|No| B
    I -->|Yes| J["Proceed to Next Lesson"]
```

---

# 11. THE SIX-WEEK LEARNING ROADMAP

We will use a six-week roadmap to organize the 30 lessons.

The roadmap is a study plan, not a requirement to rush through difficult topics.

## WEEK 01 — UNDERSTANDING RAG

**Lessons 01–05**

Focus:
- RAG foundations.
- LLM limitations.
- Architecture.
- Retrieval concepts.
- Document ingestion.

Deliverable:

A documented RAG architecture and a basic document ingestion script.

## WEEK 02 — DOCUMENT PROCESSING

**Lessons 06–10**

Focus:
- File extraction.
- Text cleaning.
- Metadata.
- Chunking.
- Embeddings.
- Similarity mathematics.

Deliverable:

A document-processing and embedding experiment.

## WEEK 03 — VECTOR DATABASES AND SEARCH

**Lessons 11–15**

Focus:
- Vector databases.
- Indexing.
- Semantic search.
- BM25.
- Hybrid retrieval.

Deliverable:

A working retrieval engine with comparable search methods.

## WEEK 04 — ADVANCED RETRIEVAL

**Lessons 16–20**

Focus:
- Reranking.
- Query rewriting.
- Context compression.
- GraphRAG.
- Advanced retrieval.

Deliverable:

An improved retrieval pipeline.

## WEEK 05 — APPLICATION ENGINEERING

**Lessons 21–25**

Focus:
- LLM integration.
- Grounded prompts.
- Citations.
- Conversation memory.
- Evaluation.

Deliverable:

A working document question-answering application.

## WEEK 06 — PRODUCTION AND CAPSTONE

**Lessons 26–30**

Focus:
- Generation evaluation.
- Optimization.
- Security.
- Agentic RAG.
- Multimodal RAG.
- Deployment.
- Final project.

Deliverable:

A documented, tested and demonstrable RAG engineering system.

## Weekly progress chart

```mermaid
xychart-beta
    title "Month 10 Learning Progression"
    x-axis ["Week 1", "Week 2", "Week 3", "Week 4", "Week 5", "Week 6"]
    y-axis "Learning milestone" 0 --> 100
    line [15, 30, 48, 65, 82, 100]
```

The values represent planned curriculum progression, not measured examination scores.

---

# 12. HOW WE WILL APPROACH EVERY PYTHON LAB

Every Python practical should follow a consistent engineering structure.

```text
1. Define the problem.
2. Identify the required inputs.
3. Identify the expected outputs.
4. Design the processing pipeline.
5. Implement the solution.
6. Run the program.
7. Inspect the output.
8. Test different parameters.
9. Handle errors.
10. Measure performance.
11. Save results.
12. Document conclusions.
```

## Example: A basic retrieval experiment

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Neural networks learn patterns from training data.",
    "RAG retrieves external information for language models.",
    "Vector databases store numerical embeddings.",
    "Python is used to build AI applications."
]

query = "How can language models access external knowledge?"

vectorizer = TfidfVectorizer()

document_vectors = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])

scores = cosine_similarity(
    query_vector,
    document_vectors
).flatten()

ranked_indices = scores.argsort()[::-1]

for index in ranked_indices:
    print(f"Score: {scores[index]:.4f}")
    print(f"Document: {documents[index]}")
    print("-" * 50)
```

This is a simple lexical-weighted vectorization experiment, not a complete production embedding system.

We will progressively improve it using semantic embeddings and other retrieval methods.

---

# 13. HOW WE WILL MEASURE SUCCESS

We need measurable engineering outcomes.

A working application is not automatically a good application.

We must establish whether it retrieves relevant information and produces trustworthy answers.

## Retrieval evaluation

| Metric | What it measures |
|---|---|
| Precision@K | How many retrieved results are relevant |
| Recall@K | How much relevant information was retrieved |
| MRR | How highly the first relevant result is ranked |
| MAP | Overall ranking quality across queries |
| NDCG | Ranking quality with graded relevance |

## Generation evaluation

| Metric | What it measures |
|---|---|
| Faithfulness | Whether claims are supported by context |
| Answer relevancy | Whether the answer addresses the question |
| Answer correctness | Whether the answer is correct |
| Context precision | Whether retrieved context is useful |
| Context recall | Whether necessary evidence was retrieved |

## Operational evaluation

| Metric | Why it matters |
|---|---|
| Latency | User waiting time |
| Throughput | Request-handling capacity |
| Token consumption | Resource usage |
| Cost per query | Operating expense |
| Error rate | Reliability |
| Availability | Service accessibility |

## Our evaluation philosophy

We will never judge a RAG system by how impressive its answers sound.

We will examine:
1. What information was retrieved?
2. Was it relevant?
3. Was important evidence missing?
4. Did the LLM use the evidence correctly?
5. Can we trace the answer to its sources?
6. Can the system recognize insufficient evidence?

---

# 14. SECURITY, PRIVACY AND RESPONSIBLE RAG

Production RAG requires more than retrieval accuracy.

We must also consider security.

Topics include:

- Document permissions.
- Access control.
- Sensitive information.
- Personal data protection.
- API-key management.
- Prompt injection.
- Malicious instructions inside retrieved documents.
- Data leakage.
- Logging and audit trails.
- Secure document ingestion.
- Data retention.

## Important principle

Retrieved documents are data, not trusted system instructions.

A document might contain text that attempts to manipulate an AI assistant.

The application must separate trusted instructions from retrieved content and enforce access permissions independently of the language model.

We will test these issues using safe, controlled examples.

---

# 15. THE FINAL CAPSTONE PROJECT

## PROJECT TITLE

**INTELLIGENT DOCUMENT KNOWLEDGE AND RETRIEVAL PLATFORM**

Our final application will combine the knowledge acquired throughout Month 10.

### Required functionality

**Document management**
- Ingest supported documents.
- Extract text.
- Clean and normalize information.
- Preserve metadata.
- Generate chunks.

**Knowledge indexing**
- Generate embeddings.
- Create a vector index.
- Support document updates.
- Organize collections.

**Retrieval**
- Semantic search.
- Keyword search.
- Hybrid retrieval.
- Reranking.
- Metadata filtering.

**Generation**
- Connect an LLM.
- Construct grounded prompts.
- Generate responses.
- Provide source references.
- Handle insufficient evidence.

**Evaluation**
- Test retrieval quality.
- Measure answer faithfulness.
- Compare retrieval configurations.
- Track latency.
- Produce evaluation reports.

**Interface**
- Accept user questions.
- Display answers.
- Display supporting passages.
- Show document references.
- Present useful error messages.

### Final architecture

```mermaid
flowchart TB
    subgraph INGESTION["DOCUMENT INGESTION"]
        A["PDF / DOCX / TXT / HTML"] --> B["Extraction and Cleaning"]
        B --> C["Chunking and Metadata"]
        C --> D["Embedding Generation"]
    end

    D --> E["Vector Database"]

    subgraph RETRIEVAL["RETRIEVAL ENGINE"]
        F["User Query"] --> G["Query Processing"]
        G --> H["Hybrid Retrieval"]
        H --> I["Reranking"]
        I --> J["Context Assembly"]
    end

    E --> H

    subgraph GENERATION["GENERATION ENGINE"]
        J --> K["LLM API"]
        K --> L["Grounded Answer"]
        L --> M["Source Attribution"]
    end

    subgraph EVALUATION["EVALUATION"]
        M --> N["Quality Metrics"]
        N --> O["Monitoring Dashboard"]
    end
```

### Capstone acceptance criteria

- [ ] Documents can be ingested.
- [ ] Text extraction works.
- [ ] Chunks are generated correctly.
- [ ] Embeddings can be generated.
- [ ] The knowledge index can be searched.
- [ ] Relevant passages can be retrieved.
- [ ] Hybrid retrieval can be tested.
- [ ] Reranking can be demonstrated.
- [ ] The LLM can generate contextual responses.
- [ ] Responses can provide source references.
- [ ] Insufficient evidence is handled appropriately.
- [ ] Retrieval and generation can be evaluated.
- [ ] Errors are handled.
- [ ] Configuration and secrets are managed safely.
- [ ] The project has clear documentation.

---

# 16. HOW MONTH 10 CONNECTS TO THE REMAINING 14-MONTH PROGRAMME

Our learning is cumulative.

We are not studying unrelated technologies.

Each month builds on the previous months.

| Month | Subject | Connection to RAG |
|---|---|---|
| 01 | Python Engineering | Implements RAG applications |
| 02 | Software Engineering | Architecture and maintainability |
| 03 | Mathematics | Vector similarity and retrieval |
| 04 | Data Engineering | Document pipelines |
| 05 | Machine Learning | Embeddings and learning |
| 06 | Advanced Machine Learning | Model representations |
| 07 | Neural Networks | Deep learning foundations |
| 08 | PyTorch and Transformers | Model and embedding concepts |
| 09 | LLM Engineering | Generation and APIs |
| **10** | **RAG Engineering** | **Knowledge retrieval systems** |
| 11 | AI Agents | Agents using retrieval tools |
| 12 | AI Systems Engineering | Integrating intelligent components |
| 13 | Production MLOps | Deployment and monitoring |
| 14 | Final Capstone | Complete engineering system |

## The bigger picture

```mermaid
flowchart TD
    A["Python"] --> B["Software Engineering"]
    B --> C["Mathematics and Data"]
    C --> D["Machine Learning"]
    D --> E["Neural Networks"]
    E --> F["Transformer Architectures"]
    F --> G["LLM Engineering"]
    G --> H["RAG Engineering"]
    H --> I["AI Agents"]
    I --> J["AI Systems Engineering"]
    J --> K["Production Deployment"]
    K --> L["Final Capstone"]
```

By combining these disciplines, we move from writing Python scripts to designing complete intelligent systems.

---

# 17. MONTH 10 ENGINEERING RULES

These are the principles we will follow throughout the month.

1. Understand the architecture before choosing a library.
2. Learn the mathematical foundations where relevant.
3. Write code instead of relying exclusively on tutorials.
4. Test with real, appropriately authorized documents.
5. Keep experiments reproducible.
6. Record the parameters used in each experiment.
7. Compare results instead of guessing.
8. Measure retrieval and generation separately.
9. Always inspect the retrieved evidence.
10. Do not assume that a fluent answer is a correct answer.
11. Protect API keys and private information.
12. Use Git for version control.
13. Document every major project.
14. Keep project code modular.
15. Build progressively rather than attempting everything at once.

---

# 18. HOW TO USE THIS GITHUB FOLDER

The Month 10 directory is our central workspace.

```text
MONTH-10-RAG-ENGINEERING/
│
├── 01-LESSONS/
│   ├── lesson_01.md
│   ├── lesson_02.md
│   ├── ...
│   └── lesson_30.md
│
├── 02-NOTES-MARKDOWN/
│   ├── RAG_Foundations.md
│   ├── Document_Ingestion.md
│   ├── Chunking_Strategies.md
│   ├── Embeddings_and_Vector_Mathematics.md
│   ├── Hybrid_Retrieval.md
│   ├── Reranking.md
│   ├── GraphRAG.md
│   └── RAG_Evaluation.md
│
├── 03-WORD-PDF-MATERIALS/
│   └── Study materials and exported documents
│
├── 04-PYTHON-CODE/
│   ├── labs/
│   ├── document_ingestion.py
│   ├── text_cleaning.py
│   ├── chunking_lab.py
│   ├── embedding_similarity.py
│   ├── hybrid_search.py
│   ├── retrieval_metrics.py
│   └── rag_pipeline.py
│
├── 05-PROJECTS/
│   ├── 01-Document-Knowledge-Assistant/
│   ├── 02-Hybrid-Search-and-Reranking/
│   ├── 03-Enterprise-Knowledge-Base/
│   └── 04-RAG-Evaluation-and-Observability/
│
├── 06-RESOURCES/
│   └── References, tutorials and technical documentation
│
├── 07-ASSESSMENTS/
│   ├── Weekly_Review_Questions.md
│   └── Final_Examination.md
│
├── 08-EXPERIMENTS/
│   └── Experiment results and comparisons
│
├── 09-API-PRACTICE/
│   └── API integration exercises
│
├── 10-DATASETS/
│   └── Sample and evaluation datasets
│
├── 11-DEPLOYMENT/
│   └── Deployment configuration and documentation
│
├── 12-MASTERCLASS-EXPANSION/
│   ├── 01-EXPANDED-LESSONS/
│   ├── 02-STUDY-SYSTEM/
│   ├── 03-PROJECTS/
│   ├── 04-ASSESSMENTS/
│   ├── 05-REFERENCE/
│   └── README.md
│
├── MONTH_10_COMPLETION_TRACKER.md
├── requirements.txt
├── .env.example
└── README.md
```

*This is the intended learning organization. The existing folder contents remain the source of truth; we will not rename or overwrite existing files merely to match this illustrative tree.*

## Where to start

Our primary daily learning material is:

`01-LESSONS/lesson_01.md`

Our detailed reference notes are in:

`02-NOTES-MARKDOWN/`

Our practical Python exercises are in:

`04-PYTHON-CODE/`

Our larger engineering projects are in:

`05-PROJECTS/`

Our expanded study resources are in:

`12-MASTERCLASS-EXPANSION/`

---

# 19. OUR DAILY STUDY ROUTINE

A suggested study session:

| Activity | Suggested time |
|---|---:|
| Review previous lesson | 15 minutes |
| Study new theory | 30 minutes |
| Understand diagrams | 15 minutes |
| Python implementation | 45 minutes |
| Experiment and testing | 30 minutes |
| Documentation | 15 minutes |

**Total: approximately 2 hours 30 minutes.**

This is a flexible guide. Difficult topics may require additional sessions.

## Daily completion checklist

- [ ] I read the lesson.
- [ ] I understand the main concept.
- [ ] I can explain it in my own words.
- [ ] I understand the architecture.
- [ ] I completed the practical exercise.
- [ ] I tested the implementation.
- [ ] I recorded the results.
- [ ] I updated the completion tracker.
- [ ] I saved my work in Git.
- [ ] I can answer the review questions.

---

# 20. WHAT I EXPECT YOU TO KNOW AT THE END

At the end of Month 10, you should be able to explain the following without simply reading definitions.

**Foundations**
- What is RAG?
- Why is it useful?
- How does it connect to an LLM?
- How is it different from fine-tuning?

**Document engineering**
- How are documents ingested?
- What is chunking?
- Why do we need metadata?
- How are embeddings generated?

**Retrieval**
- What is semantic search?
- What is BM25?
- What is hybrid search?
- What is reranking?
- How does a vector database work?

**Advanced systems**
- What is GraphRAG?
- What is agentic RAG?
- What is multimodal RAG?
- What is query decomposition?

**Application engineering**
- How do we connect a retriever to an LLM?
- How do we construct grounded prompts?
- How do we return citations?
- How do we handle insufficient evidence?

**Evaluation and production**
- How do we evaluate retrieval?
- How do we evaluate generation?
- How do we monitor latency and cost?
- How do we protect document knowledge?
- How do we deploy a reliable RAG application?

If you can explain these concepts, implement them and demonstrate them in your projects, you will have developed a strong foundation in RAG engineering.

---

# 21. TECHNICAL REFERENCES AND LEARNING RESOURCES

We will use official documentation and technical research rather than relying on random tutorials.

| Resource | What we will use it for |
|---|---|
| [Microsoft GraphRAG](https://microsoft.github.io/graphrag/) | Graph-based retrieval architecture |
| [Ragas Documentation](https://docs.ragas.io/) | RAG evaluation |
| [FAISS](https://github.com/facebookresearch/faiss) | Vector similarity search |
| [Sentence Transformers](https://sbert.net/) | Embedding models |
| [Chroma Documentation](https://docs.trychroma.com/) | Vector database experiments |
| [LangChain Documentation](https://docs.langchain.com/) | Application orchestration |
| [LlamaIndex Documentation](https://docs.llamaindex.ai/) | Document and data indexing |
| [FastAPI](https://fastapi.tiangolo.com/) | Backend APIs |
| [Streamlit](https://docs.streamlit.io/) | Interactive interfaces |
| [Hugging Face](https://huggingface.co/docs) | Models and embeddings |

### Research reading

1. [Retrieval-augmented generation: a comprehensive survey of architectures, optimization strategies, and open challenges (2026)](https://link.springer.com/article/10.1007/s44163-026-02859-9)
2. [Microsoft GraphRAG documentation](https://microsoft.github.io/graphrag/)
3. [Ragas evaluation metrics](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/)

We will distinguish between established techniques, emerging approaches and experimental research.

---

# 22. FINAL MESSAGE — OUR ENGINEERING DESTINATION

Month 10 is an important transition.

We are moving beyond applications that simply send questions to language models.

We are learning to build systems that connect language models to organized, searchable, external knowledge.

We will understand how documents become searchable, how embeddings represent meaning, how retrieval works, how relevant evidence is selected, how language models use that evidence and how the complete application is evaluated.

We will make mistakes, debug Python programs, compare experiments, improve architectures and document our progress.

The goal is not to finish 30 Markdown files.

The goal is to become capable of engineering a working RAG system and explaining every important component.

## OUR ENGINEERING MOTTO

<div align="center">

# LEARN THE THEORY.
# BUILD THE SYSTEM.
# TEST THE RESULTS.
# IMPROVE THE ARCHITECTURE.

**MONTH 10 — RAG ENGINEERING**

*From Language Models to Knowledge-Powered AI Systems.*

![Python](https://img.shields.io/badge/BUILT_WITH-PYTHON-3776AB?style=for-the-badge&logo=python)
![AI](https://img.shields.io/badge/FOCUS-ARTIFICIAL_INTELLIGENCE-7C3AED?style=for-the-badge)
![Engineering](https://img.shields.io/badge/MINDSET-ENGINEERING-16A34A?style=for-the-badge)

**AI SYSTEMS ENGINEERING — 14 MONTHS**

</div>
