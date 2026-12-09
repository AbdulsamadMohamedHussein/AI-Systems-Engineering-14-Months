 <div align="center">

# 🤖 MONTH 11 — ARTIFICIAL INTELLIGENCE AGENTS ENGINEERING

### FROM LARGE LANGUAGE MODELS TO AUTONOMOUS, TOOL-USING INTELLIGENT SYSTEMS

![Month](https://img.shields.io/badge/PROGRAMME-AI%20SYSTEMS%20ENGINEERING-2563EB?style=for-the-badge)
![Month 11](https://img.shields.io/badge/MONTH-11-7C3AED?style=for-the-badge)
![Subject](https://img.shields.io/badge/SPECIALIZATION-AI%20AGENTS-059669?style=for-the-badge)
![Python](https://img.shields.io/badge/LANGUAGE-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Level](https://img.shields.io/badge/LEVEL-INTERMEDIATE%20TO%20ADVANCED-EA580C?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-ACTIVE%20LEARNING-16A34A?style=for-the-badge)

<br>

**14-MONTH PROFESSIONAL AI SYSTEMS ENGINEERING PROGRAMME**

**LEARN · UNDERSTAND · DESIGN · BUILD · ORCHESTRATE · EVALUATE · DEPLOY**

*Building the engineering knowledge required to create intelligent systems that can reason, plan, use tools, retrieve information, coordinate workflows and operate safely under human supervision.*

</div>

---

# TABLE OF CONTENTS

1. [Programme Overview](#1-programme-overview)
2. [What Are AI Agents?](#2-what-are-ai-agents)
3. [AI, LLMs, Workflows and Agents](#3-ai-llms-workflows-and-agents)
4. [Why AI Agents Matter](#4-why-ai-agents-matter)
5. [Current Industry Trends](#5-current-industry-trends)
6. [AI Agent Architecture](#6-ai-agent-architecture)
7. [The Agent Execution Loop](#7-the-agent-execution-loop)
8. [Core Engineering Concepts](#8-core-engineering-concepts)
9. [Agent Types and Design Patterns](#9-agent-types-and-design-patterns)
10. [How Agents Connect to Other AI Fields](#10-how-agents-connect-to-other-ai-fields)
11. [The Relationship Between Month 09, 10 and 11](#11-the-relationship-between-month-09-10-and-11)
12. [Thirty-Lesson Learning Roadmap](#12-thirty-lesson-learning-roadmap)
13. [Six-Week Learning Strategy](#13-six-week-learning-strategy)
14. [Python Engineering Curriculum](#14-python-engineering-curriculum)
15. [Tools and Technologies](#15-tools-and-technologies)
16. [MCP and Agent Interoperability](#16-mcp-and-agent-interoperability)
17. [Memory and State Management](#17-memory-and-state-management)
18. [Multi-Agent Engineering](#18-multi-agent-engineering)
19. [Security and Responsible AI](#19-security-and-responsible-ai)
20. [Agent Evaluation and Observability](#20-agent-evaluation-and-observability)
21. [Practical Engineering Projects](#21-practical-engineering-projects)
22. [Experiments and Research](#22-experiments-and-research)
23. [Testing and Quality Assurance](#23-testing-and-quality-assurance)
24. [API Engineering](#24-api-engineering)
25. [Deployment and Production Engineering](#25-deployment-and-production-engineering)
26. [Mathematical Foundations](#26-mathematical-foundations)
27. [Learning Methodology](#27-learning-methodology)
28. [Assessment System](#28-assessment-system)
29. [Final Capstone](#29-final-capstone)
30. [Completion Requirements](#30-completion-requirements)
31. [Connection to the Remaining Programme](#31-connection-to-the-remaining-programme)
32. [Glossary](#32-glossary)
33. [Learning Resources](#33-learning-resources)

---

# 1. PROGRAMME OVERVIEW

## 1.1 Programme identity

| Category | Description |
|---|---|
| Programme | AI Systems Engineering — 14 Months |
| Month | 11 |
| Specialization | Artificial Intelligence Agents |
| Primary language | Python |
| Level | Intermediate to Advanced |
| Main subject | Agentic AI Engineering |
| Previous module | Month 10 — RAG Engineering |
| Learning duration | Approximately 6 weeks |
| Lessons | 30 |
| Practical labs | 7 starter labs |
| Technical notes | 10 |
| Projects | 4 project briefs |
| Assessments | Weekly reviews and final examination |

## 1.2 What is the purpose of Month 11?

During Month 09, we learned how Large Language Models work and how to engineer applications around them.

During Month 10, we learned how to connect those models to external knowledge using Retrieval-Augmented Generation.

Now, in Month 11, we are going to learn how to build systems that can use models to accomplish multi-step tasks.

An ordinary LLM application might answer:

> What is the latest information in this document?

An agentic application could:

1. Understand the request.
2. Determine which information is needed.
3. Search the document collection.
4. Retrieve relevant passages.
5. Use an appropriate tool.
6. Analyze the returned information.
7. Decide whether another step is necessary.
8. Produce a verified result.
9. Ask for human approval before consequential actions.

This is the central engineering transition of Month 11.

## 1.3 Our main learning objectives

By the end of this month, we should be able to:

- Explain the architecture of AI agents.
- Understand how LLMs control agent behaviour.
- Design tool-using agents.
- Implement function calling.
- Create structured tool schemas.
- Build agent execution loops.
- Implement task planning and decomposition.
- Manage short-term and long-term memory.
- Connect agents to databases and APIs.
- Connect RAG systems to agents.
- Understand multi-agent systems.
- Understand Model Context Protocol.
- Understand Agent2Agent communication.
- Implement human approval mechanisms.
- Evaluate agent reliability.
- Measure latency, token consumption and cost.
- Implement error handling and recovery.
- Identify agent security vulnerabilities.
- Design production-ready agent architectures.

## 1.4 Expected engineering outcome

At the end of Month 11, we should have the knowledge and practical experience to develop an AI agent that can:

- Accept a user request.
- Understand the objective.
- Plan a sequence of tasks.
- Select appropriate tools.
- Execute controlled operations.
- Use external knowledge.
- Maintain relevant state.
- Validate results.
- Report its work.
- Escalate uncertain or consequential actions to a human.

---

# 2. WHAT ARE AI AGENTS?

## 2.1 Definition

An Artificial Intelligence Agent is a software system that observes information, interprets its environment, determines appropriate actions and works toward an assigned objective.

An LLM-powered agent uses a language model as part of its decision-making process.

The model can interpret instructions, reason about possible next steps, select tools and interpret tool results.

However, the model is only one component of the complete agent.

An engineered agent also needs:

- Instructions.
- State management.
- Tool interfaces.
- Execution logic.
- Permissions.
- Error handling.
- Evaluation.
- Monitoring.
- Safety controls.

## 2.2 A simple example

Imagine building a Research Assistant Agent.

The user asks:

"Research the development of retrieval-augmented generation and prepare a technical report."

The agent could perform a controlled workflow:

1. Understand the research objective.
2. Break the objective into smaller tasks.
3. Search approved sources.
4. Retrieve relevant information.
5. Organize the evidence.
6. Compare findings.
7. Identify missing information.
8. Draft a report.
9. Check citations.
10. Present the final report.

The important concept is that the agent is not simply generating one answer.

It is coordinating several operations.

## 2.3 Traditional software versus an AI agent

| Traditional software | AI agent |
|---|---|
| Executes predefined logic | Can select among available actions |
| Usually follows fixed paths | Can adapt its next step |
| Uses explicit conditions | Can use model-generated decisions |
| Often requires exact inputs | Can interpret natural language |
| Executes predefined workflows | Can coordinate multi-step tasks |
| Usually deterministic | May produce variable outcomes |

Important:

AI agents are not automatically better than traditional software.

A deterministic program is often preferable for simple, predictable and safety-critical operations.

The engineering challenge is knowing when an agent is appropriate.

## 2.4 The fundamental agent model

We can describe an agent as:

\[
Agent = Model + Instructions + State + Tools + Control
\]

Where:

- Model: Interprets information and proposes actions.
- Instructions: Define objectives and constraints.
- State: Stores relevant information about the task.
- Tools: Allow interaction with external systems.
- Control: Determines how execution proceeds.

This is a conceptual model, not a universal implementation standard.

---

# 3. AI, LLMS, WORKFLOWS AND AGENTS

We must understand the difference between these four concepts.

## 3.1 Artificial Intelligence

Artificial Intelligence is the broader field of creating computational systems capable of performing tasks associated with intelligent behaviour.

Examples include:

- Image recognition.
- Speech recognition.
- Recommendation systems.
- Robotics.
- Natural language processing.
- Predictive modelling.
- Intelligent planning.

## 3.2 Large Language Models

An LLM is a neural network trained to model and generate language.

It can perform tasks such as:

- Text generation.
- Summarization.
- Classification.
- Translation.
- Code generation.
- Question answering.
- Instruction following.

Month 09 introduced us to the engineering foundations of these models.

## 3.3 AI workflows

An AI workflow is a sequence of operations that connects one or more AI components.

For example:

```text
User Input
    |
    v
Text Processing
    |
    v
LLM Classification
    |
    v
Database Query
    |
    v
Result Validation
    |
    v
Final Response
```

The sequence is primarily defined by the developer.

## 3.4 AI agents

An agent has a controlled mechanism for selecting its next action based on the task, current state and available capabilities.

```text
User Goal
    |
    v
Agent
    |
    v
Understand and Plan
    |
    v
Choose an Action
    |
    v
Execute a Tool
    |
    v
Observe Result
    |
    v
Determine Next Step
    |
    v
Complete or Escalate
```

## 3.5 When should we use each?

| Problem | Appropriate approach |
|---|---|
| Calculate a total | Traditional Python |
| Validate a form | Deterministic code |
| Summarize a paragraph | LLM |
| Search a document collection | RAG |
| Perform a fixed three-step process | AI workflow |
| Investigate a complex request using several tools | Agent |
| Coordinate independent specialist systems | Multi-agent architecture |

**Engineering principle:** Do not introduce autonomy when a simpler, more predictable design solves the problem.

---

# 4. WHY AI AGENTS MATTER

AI agents can connect intelligence to execution.

An LLM can describe how to perform a task.

An appropriately engineered agent can use authorized tools to perform parts of that task.

## 4.1 Real-world applications

### Software engineering

- Code analysis.
- Test generation.
- Documentation.
- Bug investigation.
- Development workflow coordination.

### Healthcare technology

- Administrative document processing.
- Medical literature research.
- Information retrieval.
- Clinical workflow assistance under professional supervision.

Agents must not replace qualified medical decision-makers.

### Financial technology

- Document analysis.
- Financial report preparation.
- Transaction monitoring assistance.
- Compliance workflow support.

### Education

- Personalized tutoring.
- Learning material organization.
- Question generation.
- Feedback on exercises.
- Learning progress analysis.

### Data engineering

- Data quality investigation.
- Schema analysis.
- Pipeline monitoring.
- Report generation.
- Controlled data transformation.

### Cybersecurity

- Security log summarization.
- Alert classification.
- Incident documentation.
- Defensive investigation assistance.

### Business operations

- Document processing.
- Customer support assistance.
- Research.
- Task routing.
- Workflow coordination.

---

# 5. CURRENT INDUSTRY TRENDS

AI agent engineering is evolving rapidly. Our curriculum must therefore teach transferable engineering principles instead of depending on one framework.

The following trends are important areas to understand and experiment with.

## 5.1 Multi-step agent workflows

The industry is moving beyond single-prompt demonstrations toward agents that coordinate multiple steps.

A 2026 Anthropic and Material research report surveyed more than 500 technical leaders in the United States. It reported that 57% of surveyed organizations deployed agents for multi-stage workflows, while 16% had reached cross-functional processes.

These are survey findings, not universal adoption statistics.

What this means for us:

We must learn how to manage:

- Task decomposition.
- Execution state.
- Tool selection.
- Workflow recovery.
- Verification.
- Human oversight.

## 5.2 AI coding agents

Coding agents can assist with:

- Understanding repositories.
- Generating code.
- Running tests.
- Investigating failures.
- Producing documentation.
- Reviewing proposed changes.

Our objective is to understand their architecture rather than simply learn how to operate a coding assistant.

## 5.3 Model Context Protocol (MCP)

MCP provides a standardized way for applications to expose tools, resources and prompts to connected AI systems.

We will learn:

- MCP clients.
- MCP servers.
- Tool discovery.
- Resource access.
- Protocol messages.
- Permissions.
- Integration patterns.

Official specification:

https://modelcontextprotocol.io/specification

## 5.4 Agent-to-Agent communication

A2A is an open protocol designed to allow agents to communicate and collaborate across different systems.

We will investigate:

- Agent discovery.
- Agent capabilities.
- Task delegation.
- Task status.
- Communication.
- Interoperability.

Official introduction:

https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/

## 5.5 Human-supervised autonomy

Production systems need controls over consequential actions.

Examples:

- Approval before sending important communications.
- Approval before modifying important records.
- Restricted database permissions.
- Confirmation before external transactions.
- Review of uncertain outputs.

We will implement approval gates in Python.

## 5.6 Agent observability

It is not sufficient to know that an agent returned an answer.

We need to understand:

- What the agent attempted.
- Which tools it selected.
- How long operations took.
- Whether tools failed.
- How much each operation cost.
- Whether the final answer was correct.

## 5.7 Agent security

Security is becoming a major engineering requirement.

The OWASP Top 10 for Agentic Applications 2026 includes risks such as:

- Agent goal hijacking.
- Tool misuse and exploitation.
- Identity and privilege abuse.
- Agentic supply-chain vulnerabilities.
- Unexpected code execution.
- Memory and context poisoning.
- Insecure inter-agent communication.
- Cascading failures.
- Human-agent trust exploitation.
- Rogue agents.

We will use these risks as a foundation for our security exercises.

## 5.8 Our industry research priorities

| Trend | What we will learn |
|---|---|
| Agentic workflows | Multi-step execution |
| Coding agents | Software engineering automation |
| MCP | Standardized tool integration |
| A2A | Agent interoperability |
| Multi-agent systems | Collaboration and delegation |
| Long-running agents | State and recovery |
| Agent evaluation | Reliability measurement |
| Agent security | Permission and threat management |
| Human oversight | Controlled autonomy |
| Observability | Tracing and monitoring |

---

# 6. AI AGENT ARCHITECTURE

## 6.1 High-level architecture

A production-oriented agent can contain several connected components.

```mermaid
flowchart TD
    U[User] --> API[Application API]
    API --> O[Agent Orchestrator]
    O --> P[Planning and Reasoning]
    P --> M[Language Model]
    M --> D{Select Action}
    D --> T[Tool Registry]
    D --> R[RAG Retrieval]
    D --> H[Human Approval]
    T --> X[External Systems]
    R --> V[Vector Database]
    X --> O
    V --> O
    H --> O
    O --> E[Evaluation and Validation]
    E --> L[Logs and Traces]
    E --> F[Final Response]
    F --> U
```

## 6.2 Architecture components

### A. User interface

Receives requests and presents results.

Examples:

- Web applications.
- Command-line applications.
- Chat interfaces.
- Internal dashboards.

### B. Application API

Provides the interface between the user and agent system.

Responsibilities:

- Input validation.
- Authentication.
- Request management.
- Rate limiting.
- Response formatting.

### C. Agent orchestrator

Coordinates the execution process.

Responsibilities:

- Task management.
- Tool selection.
- Execution control.
- State updates.
- Error handling.

### D. Language model

Provides language understanding and generates proposed decisions.

### E. Tool registry

Contains the tools available to the agent.

Examples:

- Calculator.
- Search interface.
- Document retrieval.
- Database lookup.
- Approved file operations.

### F. Memory

Stores information needed across steps or sessions.

### G. Evaluation layer

Checks whether the agent has completed the intended task correctly.

### H. Observability

Records execution information for debugging and monitoring.

---

# 7. THE AGENT EXECUTION LOOP

One of the most important concepts in Month 11 is the agent loop.

## 7.1 What is an agent loop?

An agent loop is a controlled execution cycle in which an agent:

1. Receives an objective.
2. Examines the current state.
3. Determines an appropriate action.
4. Executes the action.
5. Observes the result.
6. Updates its state.
7. Determines whether more work is needed.

```mermaid
flowchart TD
    A[Receive Task] --> B[Read Instructions and State]
    B --> C[Model Decision]
    C --> D{Action Required?}
    D -->|Yes| E[Validate Tool Arguments]
    E --> F[Execute Authorized Tool]
    F --> G[Observe Result]
    G --> H[Update State]
    H --> C
    D -->|No| I[Validate Completion]
    I --> J[Return Result]
```

## 7.2 Why is the loop important?

Without an execution loop, an LLM application may simply generate one response.

With a controlled loop, the system can perform multiple operations while tracking progress.

## 7.3 A conceptual Python implementation

```python
def run_agent(task, tools, max_steps=5):

    state = {
        "task": task,
        "history": [],
        "completed": False
    }

    for step in range(max_steps):

        decision = choose_next_action(state)

        if decision["type"] == "finish":
            state["completed"] = True
            return decision["response"]

        if decision["type"] == "tool":

            tool_name = decision["tool"]

            if tool_name not in tools:
                raise ValueError("Unknown tool")

            result = tools[tool_name](
                **decision["arguments"]
            )

            state["history"].append({
                "tool": tool_name,
                "result": result
            })

    return {
        "status": "incomplete",
        "reason": "Maximum execution steps reached"
    }
```

This is a conceptual teaching example. A production implementation also needs strict schema validation, authorization, timeouts, logging, exception handling and model integration.

---

# 8. CORE ENGINEERING CONCEPTS

## 8.1 Reasoning

Reasoning refers to the process through which the model interprets information and proposes decisions.

We will study:

- Task understanding.
- Goal interpretation.
- Context management.
- Decision selection.
- Uncertainty handling.

We will focus on observable decisions and verifiable outputs, not assumptions that a model's internal reasoning is always correct.

## 8.2 Planning

Planning means breaking a large objective into smaller executable tasks.

Example:

```text
Objective:
Prepare a technical research report.

Task 1:
Identify research questions.

Task 2:
Search approved sources.

Task 3:
Retrieve relevant documents.

Task 4:
Organize findings.

Task 5:
Compare evidence.

Task 6:
Draft report.

Task 7:
Validate references.
```

## 8.3 Task decomposition

A complex problem can be decomposed into smaller tasks.

\[
T = \{t_1,t_2,t_3,\ldots,t_n\}
\]

Each task should have:

- An objective.
- Inputs.
- Expected outputs.
- Dependencies.
- Validation criteria.

## 8.4 Tool selection

The model may propose a tool based on the user's objective.

The application must verify that:

- The tool exists.
- The user is authorized.
- The arguments are valid.
- The operation is permitted.
- The result is handled correctly.

## 8.5 Function calling

Function calling allows an LLM application to request that an application execute a defined function.

Example schema:

```python
tool_schema = {
    "name": "calculate_sum",
    "description": "Calculate the sum of two numbers",
    "parameters": {
        "type": "object",
        "properties": {
            "a": {"type": "number"},
            "b": {"type": "number"}
        },
        "required": ["a", "b"],
        "additionalProperties": False
    }
}
```

The application executes the function only after validating the request.

## 8.6 Tool execution

A tool is an external capability.

Examples:

| Tool | Purpose |
|---|---|
| Calculator | Numerical operations |
| Search tool | Information retrieval |
| Database tool | Data queries |
| File reader | Approved document access |
| RAG retriever | Knowledge retrieval |
| API client | External service interaction |
| Validator | Output verification |

## 8.7 Feedback

Agents need feedback from the tools they use.

For example:

- A search returns no results.
- An API reports a timeout.
- A database returns an empty record.
- A validator rejects an output.

The system should respond to the actual result rather than assume success.

---

# 9. AGENT TYPES AND DESIGN PATTERNS

## 9.1 Simple reactive agents

Respond to current input using a limited set of rules or decisions.

## 9.2 Tool-using agents

Use external functions and services to accomplish tasks.

## 9.3 Planning agents

Break objectives into smaller operations and track their execution.

## 9.4 Retrieval-augmented agents

Use external knowledge sources to improve the information available during task execution.

## 9.5 Workflow agents

Coordinate multiple operations through controlled workflows.

## 9.6 Multi-agent systems

Use multiple specialized agents that coordinate to complete a larger objective.

## 9.7 Hierarchical agents

A supervisor coordinates specialized agents.

## 9.8 Event-driven agents

React to defined events, notifications or system changes.

## 9.9 Human-in-the-loop agents

Require human input or approval at important decision points.

## 9.10 Choosing the correct architecture

| Architecture | Suitable application |
|---|---|
| Single agent | Research assistant |
| Tool-using agent | Information lookup |
| Workflow | Document processing |
| Hierarchical | Complex task coordination |
| Multi-agent | Independent specialist tasks |
| Human-in-the-loop | Consequential operations |

---

# 10. HOW AGENTS CONNECT TO OTHER AI FIELDS

AI agents are not isolated technology.

They combine techniques from several areas of artificial intelligence and software engineering.

## 10.1 Machine Learning

Machine Learning provides models that learn patterns from data.

Agents can use ML models for:

- Classification.
- Prediction.
- Anomaly detection.
- Ranking.
- Decision support.

## 10.2 Neural Networks

Neural networks provide the foundation for many modern AI models.

Our Month 07 neural network studies help us understand the model component inside modern agent systems.

## 10.3 Natural Language Processing

NLP provides techniques for:

- Text understanding.
- Entity extraction.
- Text classification.
- Semantic analysis.
- Language generation.

## 10.4 Large Language Models

LLMs provide language understanding and generation capabilities.

They are frequently used as the reasoning and decision proposal component of agent systems.

## 10.5 Retrieval-Augmented Generation

RAG provides access to external knowledge.

A RAG-enabled agent can retrieve information before making a decision or producing an answer.

## 10.6 Computer Vision

Computer vision allows systems to interpret images and visual information.

An agent can use approved vision tools to:

- Classify images.
- Extract information from diagrams.
- Inspect visual documents.
- Interpret charts.

## 10.7 Robotics

Robotics combines perception, planning, control and interaction with physical environments.

An agent can be part of a robotics architecture, but real-world control requires much stricter safety and validation.

## 10.8 Recommendation systems

Agents can use recommendation models to:

- Rank products.
- Recommend learning material.
- Suggest relevant content.
- Identify candidate actions.

## 10.9 Data Engineering

Data engineering provides the pipelines and infrastructure needed to supply agents with reliable information.

## 10.10 Software Engineering

Software engineering makes the complete system maintainable, testable, secure and deployable.

### The complete relationship

```mermaid
flowchart TD
    AI[Artificial Intelligence]
    AI --> ML[Machine Learning]
    AI --> NLP[Natural Language Processing]
    AI --> CV[Computer Vision]
    ML --> NN[Neural Networks]
    NN --> LLM[Large Language Models]
    NLP --> LLM
    LLM --> RAG[Retrieval Augmented Generation]
    LLM --> AG[AI Agents]
    RAG --> AG
    AG --> TOOLS[External Tools and APIs]
    AG --> MULTI[Multi-Agent Systems]
    AG --> APPS[Intelligent Applications]
    CV --> APPS
```

---

# 11. THE RELATIONSHIP BETWEEN MONTH 09, 10 AND 11

This is one of the most important connections in our programme.

We are not learning unrelated subjects.

We are building on previous knowledge.

## Month 09 — LLM Engineering

We learned:

- Transformer architecture.
- Tokenization.
- Embeddings.
- Attention.
- Prompt engineering.
- API integration.
- Structured outputs.
- Model evaluation.
- Reliability.

**Outcome:** Understand how to engineer applications powered by LLMs.

## Month 10 — RAG Engineering

We learned:

- Document ingestion.
- Text cleaning.
- Chunking.
- Embedding generation.
- Vector databases.
- Similarity search.
- Hybrid retrieval.
- Reranking.
- Grounded generation.
- Retrieval evaluation.

**Outcome:** Build systems that retrieve external information and generate evidence-grounded responses.

## Month 11 — AI Agents Engineering

We will learn:

- Agent architecture.
- Planning.
- Tool use.
- Execution loops.
- Memory.
- Orchestration.
- Multi-agent systems.
- MCP.
- A2A.
- Agent evaluation.
- Agent security.
- Deployment.

**Outcome:** Build intelligent systems that coordinate tools, knowledge and controlled multi-step workflows.

### The learning progression

```mermaid
flowchart LR
    A[Month 09<br/>LLM Engineering]
    B[Month 10<br/>RAG Engineering]
    C[Month 11<br/>AI Agents]
    D[Month 12<br/>AI Systems Engineering]
    A --> B
    B --> C
    C --> D
```

Our previous work becomes the foundation for the next stage.

---

# 12. THIRTY-LESSON LEARNING ROADMAP

The following is our intended teaching sequence.

Each lesson should include:

1. Learning objectives.
2. Detailed theoretical explanation.
3. Important terminology.
4. Architecture diagrams.
5. Mathematical foundations where relevant.
6. Practical Python examples.
7. Engineering exercises.
8. Questions and answers.
9. Revision notes.
10. A short assessment.

## PHASE 1 — AGENT FOUNDATIONS

### LESSON 01 — Introduction to Artificial Intelligence Agents

Topics:

- Definition of AI agents.
- Agent characteristics.
- Agent environments.
- Goals and objectives.
- Agent observations.
- Actions and feedback.
- Traditional programs versus agents.
- Real-world applications.

Practical work:

Build a simple rule-based agent in Python.

Expected result:

Explain what an agent is and identify its components.

### LESSON 02 — LLM-Powered Agent Architecture

Topics:

- LLMs inside agents.
- Model instructions.
- Context management.
- Tool interfaces.
- Agent orchestration.
- Input and output boundaries.
- Application architecture.

Practical work:

Build a basic agent architecture diagram and Python skeleton.

### LESSON 03 — The Agent Execution Loop

Topics:

- Observe.
- Decide.
- Act.
- Receive feedback.
- Update state.
- Stop conditions.
- Execution limits.
- Infinite loop prevention.

Practical work:

Implement a bounded agent loop.

### LESSON 04 — Task Understanding and Decomposition

Topics:

- User intent.
- Objectives.
- Subtasks.
- Dependencies.
- Task priorities.
- Completion criteria.
- Uncertainty.

Practical work:

Create a task decomposition engine.

### LESSON 05 — Planning and Decision Strategies

Topics:

- Planning strategies.
- Sequential planning.
- Conditional execution.
- Task dependency graphs.
- Replanning.
- Planning limitations.

Practical work:

Build a simple task planner.

## PHASE 2 — TOOLS AND EXECUTION

### LESSON 06 — Function Calling Fundamentals

Topics:

- Function calling.
- Tool descriptions.
- JSON schemas.
- Function arguments.
- Model-generated tool requests.
- Application-side execution.

Practical work:

Connect an LLM interface to a calculator function.

### LESSON 07 — Tool Design and Tool Registries

Topics:

- Tool registration.
- Tool discovery.
- Tool descriptions.
- Tool input validation.
- Tool outputs.
- Permission checks.

Practical work:

Build a reusable tool registry.

### LESSON 08 — Structured Outputs and Validation

Topics:

- JSON structures.
- Pydantic models.
- Type checking.
- Required fields.
- Schema validation.
- Invalid outputs.
- Error recovery.

Practical work:

Build a structured output validator.

### LESSON 09 — API Integration for Agents

Topics:

- REST APIs.
- HTTP requests.
- Authentication concepts.
- API responses.
- Timeouts.
- Rate limits.
- Error handling.

Practical work:

Connect an agent to a safe demonstration API.

### LESSON 10 — Agent Tool Orchestration

Topics:

- Tool selection.
- Sequential tool execution.
- Conditional tool execution.
- Tool dependencies.
- Execution management.
- Result aggregation.

Practical work:

Build an agent that coordinates several approved tools.

## PHASE 3 — MEMORY AND KNOWLEDGE

### LESSON 11 — Agent Memory Fundamentals

Topics:

- What memory means.
- Conversation history.
- Working memory.
- Persistent memory.
- Memory limitations.
- Memory design.

Practical work:

Build a simple session memory system.

### LESSON 12 — Short-Term and Long-Term Memory

Topics:

- Session state.
- Persistent storage.
- Memory retrieval.
- Memory expiration.
- State updates.
- Data consistency.

Practical work:

Implement a persistent learning assistant memory prototype.

### LESSON 13 — RAG-Enabled Agents

Topics:

- Connecting RAG to an agent.
- Retrieval tools.
- Vector search.
- Context injection.
- Source attribution.
- Retrieval quality.
- Grounded responses.

Practical work:

Connect the Month 10 RAG architecture to an agent.

### LESSON 14 — Context Management

Topics:

- Context windows.
- Token budgets.
- Conversation summarization.
- Context selection.
- Memory retrieval.
- Information prioritization.

Practical work:

Build a context management component.

### LESSON 15 — State Management and Persistence

Topics:

- Agent state.
- Execution checkpoints.
- Task persistence.
- Recovery.
- Session identification.
- State serialization.

Practical work:

Save and restore agent execution state.

## PHASE 4 — ADVANCED AGENT SYSTEMS

### LESSON 16 — Agent Workflows and Graph-Based Execution

Topics:

- Workflow graphs.
- Nodes and edges.
- State transitions.
- Branching.
- Conditional execution.
- Workflow validation.

Practical work:

Implement a graph-based workflow.

### LESSON 17 — Human-in-the-Loop Systems

Topics:

- Human approval.
- Review checkpoints.
- Permission boundaries.
- Escalation.
- Approval records.
- Rejection handling.

Practical work:

Create an agent that pauses before a protected operation.

### LESSON 18 — Multi-Agent System Fundamentals

Topics:

- Multiple specialized agents.
- Agent roles.
- Coordination.
- Delegation.
- Shared objectives.
- Communication challenges.

Practical work:

Design a two-agent collaboration system.

### LESSON 19 — Supervisor and Worker Architectures

Topics:

- Supervisor agents.
- Worker agents.
- Task routing.
- Delegation.
- Result aggregation.
- Failure recovery.

Practical work:

Build a supervisor that delegates approved tasks.

### LESSON 20 — Agent Communication and Interoperability

Topics:

- Agent-to-agent communication.
- Capability discovery.
- Task messages.
- Communication standards.
- A2A concepts.
- Security boundaries.

Practical work:

Build a local demonstration of structured agent-to-agent task communication.

## PHASE 5 — PRODUCTION ENGINEERING

### LESSON 21 — Model Context Protocol

Topics:

- MCP architecture.
- MCP clients.
- MCP servers.
- Tools.
- Resources.
- Prompts.
- Protocol communication.
- Security.

Practical work:

Build a small local MCP demonstration using an official SDK.

### LESSON 22 — Agent Security Engineering

Topics:

- Prompt injection.
- Tool misuse.
- Permission boundaries.
- Identity.
- Data exposure.
- Memory poisoning.
- Secure tool execution.

Practical work:

Build a threat model and security checklist.

### LESSON 23 — Agent Testing and Evaluation

Topics:

- Functional tests.
- Integration tests.
- Task success.
- Tool selection accuracy.
- Output validation.
- Regression testing.

Practical work:

Build an agent evaluation suite.

### LESSON 24 — Agent Observability and Tracing

Topics:

- Execution logs.
- Tool traces.
- Latency.
- Error rates.
- Token consumption.
- Monitoring.
- Debugging.

Practical work:

Implement structured logging and execution tracing.

### LESSON 25 — Agent Reliability and Recovery

Topics:

- Timeouts.
- Retries.
- Backoff.
- Idempotency.
- Checkpoints.
- Fallback strategies.
- Failure isolation.

Practical work:

Create a failure-resistant tool execution layer.

## PHASE 6 — ENGINEERING AND CAPSTONE

### LESSON 26 — Agent Cost and Performance Optimization

Topics:

- Token economics.
- Model selection.
- Latency.
- Tool overhead.
- Context optimization.
- Caching.
- Cost measurement.

Practical work:

Build an agent cost calculator.

### LESSON 27 — Agent Deployment and API Architecture

Topics:

- FastAPI integration.
- Environment configuration.
- Application lifecycle.
- API security.
- Deployment architecture.
- Configuration management.

Practical work:

Expose an agent through a local API.

### LESSON 28 — Production Agent Architecture

Topics:

- System architecture.
- Component separation.
- Scalability.
- Reliability.
- Observability.
- Governance.
- Maintenance.

Practical work:

Design a complete production-oriented architecture.

### LESSON 29 — Capstone System Integration

Topics:

- Agent integration.
- RAG integration.
- Tool orchestration.
- Memory.
- Evaluation.
- Security.
- Documentation.

Practical work:

Develop the main capstone prototype.

### LESSON 30 — Final Technical Review and Examination

Topics:

- Complete revision.
- Architecture review.
- Python assessment.
- Agent design.
- Security review.
- Project demonstration.
- Technical documentation.

Expected result:

Demonstrate the ability to design, build, evaluate and explain an AI agent system.

---

# 13. SIX-WEEK LEARNING STRATEGY

We will not rush through 30 lessons.

We will use six learning phases.

| Week | Lessons | Main objective |
|---|---|---|
| Week 1 | 01–05 | Understand agent fundamentals |
| Week 2 | 06–10 | Build tool-using agents |
| Week 3 | 11–15 | Implement memory and RAG |
| Week 4 | 16–20 | Build advanced agent workflows |
| Week 5 | 21–25 | Security, evaluation and reliability |
| Week 6 | 26–30 | Production architecture and capstone |

## Weekly learning process

Every week follows this structure:

```mermaid
flowchart TD
    A[Study Theory] --> B[Understand Architecture]
    B --> C[Read Python Examples]
    C --> D[Implement Code]
    D --> E[Run Experiments]
    E --> F[Document Findings]
    F --> G[Complete Assessment]
    G --> H[Weekly Review]
```

## Recommended daily routine

| Activity | Suggested time |
|---|---:|
| Read lesson notes | 30 minutes |
| Study technical concepts | 30 minutes |
| Write Python code | 60 minutes |
| Run experiments | 30 minutes |
| Document learning | 15 minutes |
| Revision | 15 minutes |

This is a suggested schedule, not a requirement to study for a fixed number of hours.

Understanding matters more than speed.

---

# 14. PYTHON ENGINEERING CURRICULUM

Python will be our main implementation language.

We already studied Python in Month 01 and used it extensively in Month 07, Month 09 and Month 10.

Now we will apply it to intelligent systems.

## 14.1 Python concepts we will use

- Functions.
- Classes.
- Object-oriented programming.
- Type hints.
- Dictionaries.
- Lists.
- Iterators.
- Exceptions.
- Modules.
- Packages.
- Decorators.
- Async programming.
- File operations.
- HTTP requests.
- JSON.
- Environment variables.
- Unit testing.

## 14.2 Important libraries

| Library | Purpose |
|---|---|
| Python | Core implementation |
| Pydantic | Data validation |
| Requests | HTTP communication |
| HTTPX | HTTP and asynchronous requests |
| FastAPI | API development |
| Pytest | Testing |
| SQLite | Local persistence |
| Pandas | Data analysis |
| Matplotlib | Visualization |
| Official model SDKs | Model communication |
| Official MCP SDK | MCP integration |

Frameworks such as LangGraph and other agent orchestration tools can be introduced after we understand the underlying architecture.

We will not become dependent on a framework before understanding what it does.

## 14.3 Seven starter Python labs

Our starter labs will cover the following engineering tasks:

1. Agent execution loop.
2. Tool registration.
3. Structured tool validation.
4. Task planning.
5. Memory management.
6. Multi-agent coordination.
7. Agent evaluation.

Each lab should contain:

- A clear problem statement.
- Learning objectives.
- Implementation steps.
- Source code.
- Expected output.
- Testing instructions.
- Extension exercises.

---

# 15. TOOLS AND TECHNOLOGIES

## 15.1 Core development environment

| Technology | Role |
|---|---|
| Python | Programming |
| VS Code | Development environment |
| PowerShell | Windows terminal |
| Git | Version control |
| GitHub | Project documentation |
| Jupyter | Experiments |

## 15.2 Agent engineering ecosystem

We will study these categories:

- LLM APIs.
- Tool calling.
- Agent orchestration.
- Workflow graphs.
- Memory systems.
- Vector databases.
- Retrieval systems.
- API frameworks.
- Evaluation frameworks.
- Observability platforms.
- MCP implementations.

## 15.3 Framework learning approach

We will compare frameworks based on:

1. Architecture.
2. Ease of integration.
3. Documentation.
4. Tool support.
5. State management.
6. Observability.
7. Security.
8. Testing.
9. Deployment.
10. Maintenance.

A framework is an implementation choice, not a substitute for engineering knowledge.

---

# 16. MCP AND AGENT INTEROPERABILITY

## 16.1 What is MCP?

Model Context Protocol is a protocol for connecting AI applications with external tools and context sources.

It helps standardize communication between an AI application and external capabilities.

## 16.2 Why MCP matters

Without a shared integration protocol, developers may need to create separate custom integrations for every tool and application.

MCP provides a more standardized integration approach.

## 16.3 MCP architecture

```mermaid
flowchart LR
    A[AI Application]
    B[MCP Client]
    C[MCP Server]
    D[Database]
    E[File Resources]
    F[External Tools]

    A --> B
    B <-->|Protocol Messages| C
    C --> D
    C --> E
    C --> F
```

## 16.4 Important MCP components

### Client

Connects an AI application to an MCP server.

### Server

Exposes capabilities to an MCP client.

### Tools

Provide operations that can be invoked through the protocol.

### Resources

Expose contextual information.

### Prompts

Provide reusable prompt templates.

## 16.5 What we will implement

- A simple MCP server.
- A client connection.
- A demonstration tool.
- Structured tool inputs.
- Error handling.
- Permission checks.
- A small agent integration.

Official documentation:

https://modelcontextprotocol.io/

## 16.6 What is A2A?

Agent2Agent is a protocol designed to support communication between independent agents.

MCP and A2A address different integration problems.

| MCP | A2A |
|---|---|
| Connects applications to tools and context | Connects agents to other agents |
| Tool discovery | Agent capability discovery |
| Resource access | Agent task collaboration |
| Tool execution | Task delegation |
| Client-server interaction | Agent-to-agent interaction |

Official A2A introduction:

https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/

---

# 17. MEMORY AND STATE MANAGEMENT

Memory is important because an agent may need information from previous steps.

However, memory must be designed carefully.

## 17.1 Types of memory

### Working memory

Information needed during the current execution.

### Conversation memory

Relevant conversation history.

### Persistent memory

Information stored beyond one execution.

### Retrieval-based memory

Information retrieved from an external knowledge store when required.

## 17.2 Memory architecture

```mermaid
flowchart TD
    A[Agent]
    A --> B[Working Memory]
    A --> C[Conversation State]
    A --> D[Persistent Storage]
    A --> E[Retrieval System]
    E --> F[Relevant Information]
    F --> A
```

## 17.3 Memory engineering challenges

- Stale information.
- Incorrect memory.
- Conflicting records.
- Excessive context.
- Privacy.
- Data retention.
- Access control.
- Retrieval quality.

## 17.4 Practical objective

We will build a simple system that:

1. Accepts a user interaction.
2. Stores relevant session information.
3. Retrieves appropriate context.
4. Updates the state.
5. Expires information when required.

---

# 18. MULTI-AGENT ENGINEERING

## 18.1 What is a multi-agent system?

A multi-agent system contains multiple agents that coordinate or cooperate to achieve one or more objectives.

Each agent may have a specialized responsibility.

Example:

```mermaid
flowchart TD
    U[User]
    S[Supervisor Agent]
    R[Research Agent]
    D[Data Analysis Agent]
    W[Writing Agent]
    V[Verification Agent]
    U --> S
    S --> R
    S --> D
    R --> W
    D --> W
    W --> V
    V --> S
    S --> U
```

## 18.2 Example responsibilities

### Supervisor Agent

- Understands the overall objective.
- Assigns subtasks.
- Coordinates execution.
- Collects results.

### Research Agent

- Searches approved sources.
- Retrieves information.
- Organizes evidence.

### Data Agent

- Processes datasets.
- Calculates statistics.
- Produces analytical results.

### Writing Agent

- Organizes information.
- Produces reports.
- Formats outputs.

### Verification Agent

- Checks claims.
- Identifies unsupported statements.
- Validates required output fields.

## 18.3 Challenges

Multi-agent systems introduce additional complexity:

- Communication overhead.
- Duplicate work.
- Conflicting outputs.
- Shared state.
- Increased latency.
- Increased model cost.
- Cascading failures.
- Security boundaries.

We will compare single-agent and multi-agent solutions rather than assuming more agents automatically produce better results.

---

# 19. SECURITY AND RESPONSIBLE AI

Security is not an optional part of agent engineering.

Agents can interact with external systems, and this creates additional risks.

## 19.1 Prompt injection

An attacker may attempt to manipulate an agent through untrusted instructions embedded in content.

Our system must distinguish trusted instructions from untrusted external information.

## 19.2 Tool misuse

An agent might select an inappropriate tool or generate invalid arguments.

Controls:

- Tool allowlists.
- Schema validation.
- Permission checks.
- Operation limits.
- Logging.

## 19.3 Excessive permissions

Agents should receive only the permissions needed for their assigned tasks.

This is the principle of least privilege.

## 19.4 Data protection

We will study:

- API key protection.
- Environment variables.
- Secret management.
- Sensitive information.
- Access control.
- Data retention.

## 19.5 Human approval

Consequential actions should require appropriate authorization.

```mermaid
flowchart TD
    A[Agent Requests Action]
    A --> B[Policy Validation]
    B --> C{Approval Required?}
    C -->|Yes| D[Human Review]
    D --> E{Approved?}
    E -->|Yes| F[Execute Authorized Action]
    E -->|No| G[Reject Action]
    C -->|No| F
    F --> H[Log Result]
    G --> H
```

## 19.6 Security resources

- OWASP Agentic Applications: https://genai.owasp.org/top-10-for-agentic-applications-2026/
- OWASP GenAI Security Project: https://genai.owasp.org/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework

---

# 20. AGENT EVALUATION AND OBSERVABILITY

A system that appears intelligent is not necessarily reliable.

We need measurable evidence.

## 20.1 Important evaluation metrics

| Metric | Meaning |
|---|---|
| Task success rate | Percentage of successfully completed tasks |
| Tool accuracy | Correct tool selection |
| Argument validity | Valid tool arguments |
| Completion rate | Tasks reaching a valid completion state |
| Latency | Execution time |
| Cost | Model and infrastructure expense |
| Error rate | Frequency of failures |
| Groundedness | Support from available evidence |
| Human intervention | Frequency of required intervention |

## 20.2 Task success rate

\[
SuccessRate =
\frac{SuccessfulTasks}{TotalTasks}
\times 100
\]

## 20.3 Average latency

\[
AverageLatency =
\frac{\sum_{i=1}^{n}Latency_i}{n}
\]

## 20.4 Error rate

\[
ErrorRate =
\frac{FailedOperations}{TotalOperations}
\times 100
\]

## 20.5 Observability pipeline

```mermaid
flowchart LR
    A[Agent Execution]
    B[Execution Logs]
    C[Tool Traces]
    D[Metrics]
    E[Evaluation]
    F[Monitoring Dashboard]

    A --> B
    A --> C
    A --> D
    B --> E
    C --> E
    D --> E
    E --> F
```

## 20.6 Our evaluation approach

We will create test tasks with known expected outcomes.

Then we will measure:

- Did the agent understand the task?
- Did it select the correct tool?
- Were its arguments valid?
- Did it handle failures?
- Did it complete the objective?
- Was the result supported by evidence?
- Was human approval respected?

---

# 21. PRACTICAL ENGINEERING PROJECTS

The four project briefs in the project directory will guide our implementation work.

The following are the recommended project directions.

## PROJECT 01 — AI RESEARCH ASSISTANT AGENT

### Objective

Build an agent that helps investigate a technical topic using approved information sources.

### Features

- User task input.
- Research planning.
- Information retrieval.
- Source organization.
- Report generation.
- Evidence verification.
- Final summary.

### Architecture

```mermaid
flowchart TD
    U[Research Request]
    A[Research Agent]
    P[Planner]
    S[Search Tool]
    R[Retriever]
    W[Report Generator]
    V[Verification]
    U --> A
    A --> P
    P --> S
    S --> R
    R --> W
    W --> V
    V --> A
```

### Expected outcome

A functioning research assistant prototype with documented limitations.

## PROJECT 02 — AI DATA ANALYST AGENT

### Objective

Create an agent that analyzes approved datasets using Python tools.

### Features

- Dataset inspection.
- Column identification.
- Data quality checks.
- Statistical summaries.
- Visualization generation.
- Report generation.
- Result validation.

### Expected outcome

A controlled data analysis assistant.

## PROJECT 03 — MULTI-AGENT DOCUMENT ASSISTANT

### Objective

Build a system that coordinates specialist agents to process documents.

### Proposed agents

- Document ingestion agent.
- Information extraction agent.
- Summarization agent.
- Verification agent.

### Expected outcome

A coordinated document processing workflow.

## PROJECT 04 — END-TO-END INTELLIGENT AGENT SYSTEM

### Objective

Combine our previous learning into one engineering system.

### Components

- LLM.
- RAG.
- Tool calling.
- Agent memory.
- Workflow orchestration.
- Evaluation.
- Security.
- Observability.
- API interface.

### Expected outcome

A documented, tested and demonstrable agent application.

---

# 22. EXPERIMENTS AND RESEARCH

We will not simply copy code.

We will perform experiments and record what happens.

## Experiment 01 — Rule-Based Versus LLM-Based Decisions

Question:

How does a rule-based system compare with an LLM when selecting an action?

## Experiment 02 — Single-Agent Versus Multi-Agent

Question:

Does dividing tasks between agents improve the result enough to justify additional complexity?

## Experiment 03 — Tool Selection Accuracy

Question:

How often does an agent select the correct tool?

## Experiment 04 — Memory Comparison

Question:

How does persistent memory compare with session-only memory?

## Experiment 05 — RAG Integration

Question:

Does retrieving relevant external knowledge improve an agent's answer quality?

## Experiment 06 — Execution Limits

Question:

How do maximum-step limits affect completion and reliability?

## Experiment 07 — Retry Strategies

Question:

How do retries and timeouts affect system recovery?

## Experiment 08 — Model Comparison

Question:

How do different models perform on the same fixed agent tasks?

## Experiment 09 — Cost and Latency

Question:

How does the number of model and tool calls affect total cost and execution time?

## Experiment 10 — Security Testing

Question:

Can the agent correctly reject unauthorized actions and untrusted instructions?

## Experiment documentation template

Every experiment must record:

1. Experiment name.
2. Research question.
3. Hypothesis.
4. Environment.
5. Dataset.
6. Configuration.
7. Methodology.
8. Results.
9. Graphs.
10. Interpretation.
11. Limitations.
12. Conclusion.

---

# 23. TESTING AND QUALITY ASSURANCE

We will use multiple testing levels.

## Unit testing

Tests individual functions.

## Integration testing

Tests communication between components.

## Workflow testing

Tests the complete execution sequence.

## Regression testing

Checks whether new changes break previously working behaviour.

## Security testing

Checks whether the system respects authorization and input boundaries.

## Evaluation testing

Checks the quality of the agent's decisions and outputs.

### Example test

```python
def test_calculator_tool():

    result = calculate_sum(10, 20)

    assert result == 30


def test_invalid_tool():

    tools = {
        "calculator": calculate_sum
    }

    assert "unknown_tool" not in tools
```

Our tests should be repeatable.

We should never consider an agent reliable merely because one demonstration worked.

---

# 24. API ENGINEERING

Agents frequently need access to application APIs.

We will use FastAPI to understand how to expose an agent through an HTTP interface.

## Example architecture

```mermaid
flowchart LR
    U[User]
    API[FastAPI]
    V[Input Validation]
    A[Agent Service]
    T[Tool Layer]
    R[Response]

    U --> API
    API --> V
    V --> A
    A --> T
    T --> A
    A --> R
    R --> U
```

## API responsibilities

- Accept requests.
- Validate inputs.
- Authenticate callers.
- Invoke the agent service.
- Return structured responses.
- Handle failures.
- Record execution metadata.

## Example request model

```python
from pydantic import BaseModel, Field


class AgentRequest(BaseModel):

    task: str = Field(
        min_length=5,
        max_length=2000
    )

    max_steps: int = Field(
        default=5,
        ge=1,
        le=10
    )
```

The API should enforce request limits independently of model-generated instructions.

---

# 25. DEPLOYMENT AND PRODUCTION ENGINEERING

A working local Python script is not automatically a production system.

Production engineering introduces additional responsibilities.

## 25.1 Configuration

- Environment variables.
- API configuration.
- Model settings.
- Tool permissions.
- Execution limits.

## 25.2 Reliability

- Timeouts.
- Retries.
- Error handling.
- State recovery.
- Logging.

## 25.3 Security

- Authentication.
- Authorization.
- Secret protection.
- Data validation.
- Audit records.

## 25.4 Scalability

- Concurrent requests.
- Task queues.
- Resource limits.
- Database connections.
- Service monitoring.

## 25.5 Deployment architecture

```mermaid
flowchart TD
    U[User]
    G[API Gateway]
    A[Agent Application]
    Q[Task Queue]
    M[Model Service]
    D[Database]
    T[Tool Services]
    O[Observability]

    U --> G
    G --> A
    A --> Q
    A --> M
    A --> D
    A --> T
    A --> O
```

We will initially work locally and understand the architecture before introducing cloud deployment.

---

# 26. MATHEMATICAL FOUNDATIONS

We will not need advanced mathematics for every implementation, but understanding the mathematical ideas behind agent systems will help us reason about their performance.

## 26.1 Probability

Models generate outputs based on probability distributions.

\[
P(x_1,x_2,\ldots,x_n)
\]

We will connect this to language model generation and uncertainty.

## 26.2 Expected utility

An agent may compare candidate actions according to expected outcomes.

\[
EU(a)=\sum_i P(o_i|a)U(o_i)
\]

Where:

- \(a\) represents an action.
- \(o_i\) represents a possible outcome.
- \(P(o_i|a)\) represents the probability of that outcome.
- \(U(o_i)\) represents its utility.

This is a simplified decision-theory model.

## 26.3 State transitions

A system changes state as actions are executed.

\[
s_{t+1}=f(s_t,a_t,o_t)
\]

Where:

- \(s_t\) is the current state.
- \(a_t\) is the selected action.
- \(o_t\) is the observed result.
- \(s_{t+1}\) is the updated state.

## 26.4 Optimization

We can describe agent design as balancing several objectives.

\[
J =
\alpha C +
\beta L +
\gamma E +
\delta R
\]

Where:

- \(C\) represents cost.
- \(L\) represents latency.
- \(E\) represents error.
- \(R\) represents risk.
- The coefficients represent the importance of each factor.

Our engineering objective is not simply to minimize cost.

We must balance performance, reliability and safety.

---

# 27. LEARNING METHODOLOGY

Our teaching method will be based on understanding before implementation.

## Stage 1 — Conceptual understanding

Read the lesson and understand the terminology.

Questions:

- What problem does this technology solve?
- Why does it exist?
- What are its limitations?
- Where is it used?

## Stage 2 — Architecture

Understand how the components connect.

Draw diagrams.

Explain the flow without looking at the notes.

## Stage 3 — Python implementation

Implement the smallest working example.

Do not begin with a complicated multi-agent system.

## Stage 4 — Experimentation

Change parameters and observe the results.

Record what happens.

## Stage 5 — Engineering improvement

Add:

- Validation.
- Error handling.
- Logging.
- Tests.
- Security controls.

## Stage 6 — Documentation

Write down:

- What was built.
- How it works.
- What was learned.
- What failed.
- What should improve.

## Stage 7 — Assessment

Answer questions and complete practical challenges without simply copying the solution.

### Our learning cycle

```mermaid
flowchart TD
    A[UNDERSTAND]
    B[DESIGN]
    C[IMPLEMENT]
    D[TEST]
    E[EXPERIMENT]
    F[DOCUMENT]
    G[REVIEW]
    H[IMPROVE]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> A
```

---

# 28. ASSESSMENT SYSTEM

We will assess both theory and practical engineering.

## Weekly review

Every week should contain:

- Conceptual questions.
- Technical definitions.
- Architecture questions.
- Python exercises.
- Debugging challenges.
- Short practical tasks.

## Suggested assessment weighting

| Component | Weight |
|---|---:|
| Theoretical understanding | 20% |
| Python implementation | 25% |
| Practical projects | 25% |
| Testing and experiments | 15% |
| Documentation and presentation | 10% |
| Security awareness | 5% |
| **Total** | **100%** |

These are proposed learning weights, not externally accredited grading standards.

## Final examination

The final examination should evaluate:

1. Agent fundamentals.
2. Architecture.
3. Tool calling.
4. Planning.
5. Memory.
6. RAG integration.
7. Multi-agent systems.
8. MCP.
9. Security.
10. Evaluation.
11. Python engineering.
12. Deployment.

---

# 29. FINAL CAPSTONE

## The AI Systems Engineering Agent

Our final goal is to integrate the most important skills from the previous months.

### Proposed system

An intelligent research and knowledge assistant capable of:

- Understanding a user objective.
- Creating a task plan.
- Searching an approved knowledge base.
- Using RAG.
- Selecting authorized tools.
- Maintaining task state.
- Delegating suitable subtasks.
- Verifying information.
- Producing a structured report.
- Recording execution traces.
- Reporting failures.
- Requesting approval where necessary.

### Capstone architecture

```mermaid
flowchart TD
    U[User]
    API[Application API]
    SUP[Agent Supervisor]
    PLAN[Task Planner]
    RAG[RAG Knowledge System]
    TOOL[Tool Registry]
    MEM[Memory and State]
    SUB[Specialist Agents]
    VERIFY[Verification Layer]
    HUMAN[Human Approval]
    OBS[Observability]
    OUT[Final Report]

    U --> API
    API --> SUP
    SUP --> PLAN
    PLAN --> RAG
    PLAN --> TOOL
    PLAN --> MEM
    PLAN --> SUB
    RAG --> VERIFY
    TOOL --> VERIFY
    SUB --> VERIFY
    VERIFY --> HUMAN
    HUMAN --> OUT
    VERIFY --> OBS
    OUT --> U
```

### Capstone deliverables

- Python source code.
- Architecture diagram.
- Project README.
- Requirements file.
- Environment example.
- Test suite.
- Evaluation results.
- Experiment reports.
- Security checklist.
- Demonstration.
- Technical documentation.

### Completion standard

The project must be understandable, reproducible and testable.

A successful demonstration alone is not sufficient.

---

# 30. COMPLETION REQUIREMENTS

Use this checklist throughout Month 11.

## Theory

- [ ] Explain AI agents.
- [ ] Explain agent architecture.
- [ ] Explain the execution loop.
- [ ] Explain planning.
- [ ] Explain tool calling.
- [ ] Explain memory.
- [ ] Explain RAG-enabled agents.
- [ ] Explain multi-agent systems.
- [ ] Explain MCP.
- [ ] Explain A2A.
- [ ] Explain agent security.
- [ ] Explain agent evaluation.

## Practical engineering

- [ ] Complete the seven starter Python labs.
- [ ] Build a tool registry.
- [ ] Implement an agent loop.
- [ ] Implement task planning.
- [ ] Implement memory.
- [ ] Integrate RAG.
- [ ] Build an agent workflow.
- [ ] Implement human approval.
- [ ] Complete MCP practice.
- [ ] Complete multi-agent practice.
- [ ] Implement structured logging.
- [ ] Build an evaluation suite.

## Projects

- [ ] Complete Project 01.
- [ ] Complete Project 02.
- [ ] Complete Project 03.
- [ ] Complete Project 04.
- [ ] Complete the final capstone.

## Documentation

- [ ] Maintain engineering notes.
- [ ] Document experiments.
- [ ] Record evaluation results.
- [ ] Document architecture.
- [ ] Update the completion tracker.
- [ ] Review the final examination.

---

# 31. CONNECTION TO THE REMAINING PROGRAMME

Month 11 is an important bridge in the 14-month programme.

The next stages will build on our agent engineering knowledge.

| Month | Subject | Connection |
|---|---|---|
| 01 | Python Engineering | Programming foundation |
| 02 | Software Engineering | Software architecture |
| 03 | Mathematics | Mathematical foundation |
| 04 | Data Engineering | Data pipelines |
| 05 | Machine Learning | Predictive intelligence |
| 06 | Advanced Machine Learning | Advanced modelling |
| 07 | Neural Networks | Deep learning |
| 08 | PyTorch and Transformers | Modern model implementation |
| 09 | LLM Engineering | Language model applications |
| 10 | RAG Engineering | External knowledge retrieval |
| **11** | **AI Agents** | **Intelligent task execution** |
| 12 | AI Systems Engineering | Integration and advanced systems |
| 13 | Production MLOps | Operational engineering |
| 14 | Final Capstone | End-to-end engineering demonstration |

The exact scope of the remaining months will follow their respective curriculum plans.

---

# 32. GLOSSARY

| Term | Explanation |
|---|---|
| AI Agent | System that observes, decides and acts toward an objective |
| Agentic AI | AI systems designed around goal-directed, multi-step behaviour |
| LLM | Large Language Model |
| Tool Calling | Model-requested invocation of an external function |
| Orchestration | Coordination of system components |
| Agent Loop | Repeated decision and execution cycle |
| Planning | Decomposition of an objective into tasks |
| Task | A defined unit of work |
| State | Current execution information |
| Memory | Stored information used by the system |
| RAG | Retrieval-Augmented Generation |
| Embedding | Numerical representation of information |
| Vector Database | Database supporting vector-based operations |
| MCP | Model Context Protocol |
| A2A | Agent2Agent protocol |
| Supervisor | Component coordinating other agents |
| Worker Agent | Specialized agent performing delegated work |
| Multi-Agent | System containing multiple cooperating agents |
| Human-in-the-Loop | Human participation in decisions or approvals |
| Evaluation | Measurement of system performance |
| Observability | Ability to inspect system behaviour |
| Trace | Record of execution steps |
| Latency | Time taken to perform an operation |
| Token | Unit used to represent model input and output |
| Idempotency | Property of safely repeating an operation without unintended duplicate effects |
| Retry | Reattempting an operation after failure |
| Fallback | Alternative operation when the preferred one fails |
| Prompt Injection | Manipulation of model instructions through untrusted content |
| Least Privilege | Giving a component only the permissions it needs |
| Guardrail | Control restricting unsafe or invalid behaviour |
| Checkpoint | Saved execution state |

---

# 33. LEARNING RESOURCES

These are our primary technical references.

## Official documentation

### Python

https://docs.python.org/3/

### FastAPI

https://fastapi.tiangolo.com/

### Pydantic

https://docs.pydantic.dev/

### Pytest

https://docs.pytest.org/

### Model Context Protocol

https://modelcontextprotocol.io/

### Google Agent2Agent

https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/

### LangGraph

https://docs.langchain.com/oss/python/langgraph/overview

### OWASP Agentic Applications

https://genai.owasp.org/top-10-for-agentic-applications-2026/

### NIST AI Risk Management Framework

https://www.nist.gov/itl/ai-risk-management-framework

## Industry research

### The 2026 State of AI Agents Report

https://resources.anthropic.com/hubfs/The%202026%20State%20of%20AI%20Agents%20Report.pdf

Use this report to understand reported enterprise deployment patterns and engineering challenges.

## How to use these resources

Do not try to read every technical specification from beginning to end.

Use this process:

1. Read the corresponding lesson.
2. Identify the technical concept.
3. Open the relevant official documentation.
4. Study the implementation example.
5. Reproduce a small experiment.
6. Document what you learned.

---

# 34. FINAL ENGINEERING PRINCIPLES

Throughout Month 11, we will follow these principles:

**01 — Understand before implementing.**

Never depend on a framework without understanding the underlying architecture.

**02 — Start simple.**

Build a single-agent system before attempting multi-agent orchestration.

**03 — Validate every tool call.**

Model-generated arguments are not automatically trustworthy.

**04 — Maintain control.**

The application must enforce permissions and execution boundaries.

**05 — Measure performance.**

Evaluate task success, latency, cost and reliability.

**06 — Protect information.**

Do not expose API credentials or sensitive information.

**07 — Verify results.**

A completed tool call does not automatically mean a correct answer.

**08 — Document everything.**

Every experiment should be reproducible.

**09 — Prefer reliable engineering over unnecessary complexity.**

Not every task needs an autonomous agent.

**10 — Keep humans accountable.**

The system must make it possible for people to inspect, approve and stop consequential operations.

---

# 35. MONTH 11 COMPLETION STATEMENT

<div align="center">

## 🤖 FROM LANGUAGE MODELS TO INTELLIGENT AGENT SYSTEMS

**MONTH 11 — AI AGENTS ENGINEERING**

LEARN · DESIGN · IMPLEMENT · ORCHESTRATE · EVALUATE · DEPLOY

</div>

This month represents the transition from building LLM-powered applications to engineering systems that can coordinate intelligent operations.

Our objective is not simply to learn how to use AI agents.

Our objective is to understand how they work, how to engineer them, how to connect them to existing AI infrastructure, how to evaluate their behaviour and how to make them reliable and secure.

By completing this module, we should have a strong foundation for the next stages of our AI Systems Engineering programme.

**The goal is to become an engineer who understands the complete system, not just someone who knows how to call an AI API.**

---

<div align="center">

**AI SYSTEMS ENGINEERING — 14 MONTHS**

*Build knowledge. Write code. Test assumptions. Engineer intelligent systems.*

**MONTH 11 — AI AGENTS MASTERCLASS**

</div>

