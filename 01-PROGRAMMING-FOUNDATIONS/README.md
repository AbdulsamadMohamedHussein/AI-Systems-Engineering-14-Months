
$desktop=[Environment]::GetFolderPath('Desktop')
$folder=Join-Path $desktop 'AI-SYSTEMS-ENGINEER-14-MONTHS\01-PROGRAMMING-FOUNDATIONS'
if(!(Test-Path $folder)){New-Item -ItemType Directory -Path $folder -Force|Out-Null}
$readme=@'
# PROGRAMMING FOUNDATIONS
## AI Systems Engineering — 14-Month Professional Programme

![Programme](https://img.shields.io/badge/Programme-14%20Months-blue?style=for-the-badge)
![Language](https://img.shields.io/badge/Primary%20Language-Python-yellow?style=for-the-badge)
![Focus](https://img.shields.io/badge/Focus-Software%20%26%20AI%20Engineering-purple?style=for-the-badge)

---

# 1. MODULE OVERVIEW

Programming Foundations is the first major engineering discipline
in our 14-month AI Systems Engineering programme.

The purpose of this module is to develop the ability to think
computationally, write professional software, solve problems,
process information, develop applications and integrate
different technologies.

Programming is not simply learning a programming language.

It involves understanding how software works, how problems
are converted into computational instructions, how data moves
through applications and how different components communicate.

Our primary programming language is Python.

Additional technologies include SQL, Git, Linux, HTTP,
REST APIs, testing tools and software engineering practices.

# 2. WHY PROGRAMMING IS ESSENTIAL FOR AI ENGINEERING

Artificial Intelligence depends on software engineering.

An AI model alone does not constitute a complete AI application.

A functional AI system requires software to:

- Receive user requests.
- Process and validate information.
- Prepare data for models.
- Connect to AI model APIs.
- Execute machine learning models.
- Retrieve relevant documents.
- Communicate with databases.
- Manage application workflows.
- Return results to users.
- Monitor performance and errors.

Python will be the primary language connecting these components.

## AI SYSTEM ENGINEERING WORKFLOW

```mermaid
flowchart TD
    A[User Interface] --> B[Python Application]
    B --> C[Input Validation]
    C --> D[Data Processing]
    D --> E[AI Model / LLM]
    E --> F[Decision and Response Processing]
    F --> G[Database / Knowledge Base]
    G --> H[User Response]
    B --> I[External APIs]
    B --> J[Monitoring and Logging]
```

## WHERE PROGRAMMING WILL BE USED

| Engineering Area | Programming Application |
|---|---|
| Software Development | Building applications and services |
| Data Engineering | Collecting, cleaning and transforming data |
| Mathematics | Implementing numerical computations |
| Machine Learning | Training and evaluating predictive models |
| Deep Learning | Developing neural networks |
| LLM Engineering | Connecting and managing language models |
| RAG | Processing documents and retrieving knowledge |
| AI Agents | Developing intelligent workflows |
| Backend Engineering | Building APIs and application services |
| MLOps | Deploying and maintaining AI systems |

# 3. PROGRAMMING LEARNING PHILOSOPHY

We will follow an engineering-oriented learning methodology.

Every topic will follow this cycle:

1. Understand the theoretical concept.
2. Learn the syntax and underlying logic.
3. Study detailed code examples.
4. Modify existing examples.
5. Complete independent exercises.
6. Build practical applications.
7. Test and debug implementations.
8. Document the learning process.
9. Publish completed work on GitHub.
10. Review and assess understanding.

The objective is independent problem-solving, not memorisation.

# 4. FOURTEEN-MONTH PROGRAMMING ROADMAP

## STAGE 1 — PYTHON FOUNDATIONS
### Months 01–02

**Objective:** Develop strong Python programming fundamentals.

### Core Python curriculum

| Lesson | Topic |
|---|---|
| 01 | Python Fundamentals |
| 02 | Conditional Statements and Decision-Making |
| 03 | Loops and Iteration |
| 04 | Dictionaries and Sets |
| 05 | Functions and Reusable Code |
| 06 | Object-Oriented Programming |
| 07 | Modules, Packages and Imports |
| 08 | File Handling |
| 09 | Exception Handling and Debugging |
| 10 | Python Fundamentals Mini-Project |
| 11 | Advanced Functions |
| 12 | Comprehensions |
| 13 | Iterators and Generators |
| 14 | Decorators |
| 15 | Context Managers |
| 16 | Advanced Object-Oriented Programming |
| 17 | Type Hints |
| 18 | Regular Expressions |
| 19 | HTTP and API Fundamentals |
| 20 | SQL with Python |
| 21 | Git and GitHub |
| 22 | Testing with Pytest |
| 23 | Logging and Debugging |
| 24 | Software Architecture |
| 25 | Environment and Dependency Management |
| 26 | Asynchronous Python |
| 27 | Concurrency and Parallel Processing |
| 28 | Python Security Fundamentals |
| 29 | Professional Python Project |
| 30 | Python Practical Assessment |

**Expected outcome:**

Ability to independently write Python programs, structure
applications, manipulate information, work with APIs,
interact with databases and test software.

## STAGE 2 — PROFESSIONAL SOFTWARE ENGINEERING
### Months 02–03

**Objective:** Understand how professional software systems
are developed and maintained.

Topics:

- Git and GitHub workflows.
- Linux command-line fundamentals.
- HTTP and REST API architecture.
- Software architecture.
- Clean code and maintainability.
- Unit and integration testing.
- Debugging and application logging.
- Virtual environments.
- Dependency management.
- Configuration management.
- Security fundamentals.
- Asynchronous application development.

**Expected outcome:**

Ability to build maintainable, testable and organised
software applications.

## STAGE 3 — MATHEMATICS AND DATA PROGRAMMING
### Months 03–04

**Objective:** Use programming to implement mathematical
operations and process real-world datasets.

Technologies:

| Technology | Learning Focus |
|---|---|
| NumPy | Numerical computing and arrays |
| Pandas | Data analysis and transformation |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| SQL | Database querying |

Mathematical implementation:

- Linear algebra.
- Matrix operations.
- Statistics.
- Probability.
- Numerical methods.
- Data transformation.

**Expected outcome:**

Ability to prepare, analyse and visualise datasets
for machine learning applications.

## STAGE 4 — MACHINE LEARNING PROGRAMMING
### Months 05–06

**Objective:** Implement machine learning workflows.

Technology: Scikit-learn.

Topics:

- Data preprocessing.
- Feature engineering.
- Supervised learning.
- Unsupervised learning.
- Regression.
- Classification.
- Clustering.
- Model training.
- Model evaluation.
- Hyperparameter optimisation.
- Cross-validation.

**Expected outcome:**

Ability to develop, train and evaluate machine learning models.

## STAGE 5 — DEEP LEARNING PROGRAMMING
### Months 07–08

**Objective:** Develop neural networks and deep learning systems.

Technology: PyTorch.

Topics:

- Tensors.
- Neural network architecture.
- Activation functions.
- Loss functions.
- Backpropagation.
- Optimisation.
- Training pipelines.
- CNN architectures.
- Sequence models.
- Transformers.
- GPU computing.

**Expected outcome:**

Ability to implement and train deep learning models.

## STAGE 6 — LLM AND RAG ENGINEERING
### Months 09–10

**Objective:** Build applications powered by large language models.

Topics:

- LLM APIs.
- Prompt engineering.
- Tokens and tokenisation.
- Embeddings.
- Semantic search.
- Vector databases.
- Document processing.
- Chunking strategies.
- Retrieval-Augmented Generation.
- RAG evaluation.
- Model integration.

**Expected outcome:**

Ability to build document-based AI assistants
and LLM-powered applications.

## STAGE 7 — AI AGENTS AND AUTOMATION
### Months 11–12

**Objective:** Develop intelligent systems that can
interact with tools and execute workflows.

Topics:

- AI agent architecture.
- Tool calling.
- Function calling.
- Agent state management.
- Workflow orchestration.
- Multi-agent systems.
- API integration.
- FastAPI.
- Database integration.
- Automation pipelines.
- Agent evaluation.

**Expected outcome:**

Ability to build functional AI agents and automation systems.

## STAGE 8 — PRODUCTION AI ENGINEERING
### Months 13–14

**Objective:** Build, deploy, test and maintain production-oriented
AI applications.

Topics:

- Application architecture.
- Docker fundamentals.
- Deployment.
- CI/CD.
- MLOps.
- Model monitoring.
- Performance optimisation.
- Application security.
- Production testing.
- Reliability engineering.
- Final capstone integration.

**Expected outcome:**

Ability to independently engineer and deploy
a complete AI-powered application.

# 5. IMPORTANT PROGRAMMING TECHNOLOGIES

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| SQL | Database operations |
| Git | Version control |
| GitHub | Source code management |
| Linux | Operating environment |
| NumPy | Numerical computing |
| Pandas | Data analysis |
| Matplotlib | Visualisation |
| Scikit-learn | Machine learning |
| PyTorch | Deep learning |
| Hugging Face | AI models and transformers |
| FastAPI | Backend development |
| PostgreSQL | Relational database |
| Docker | Application containerisation |
| Pytest | Software testing |

# 6. PROJECT-BASED LEARNING

We will develop practical applications throughout the programme.

## Project 01 — Student Management System

Skills:
- Python fundamentals.
- Variables and data types.
- Conditions and loops.
- Functions.
- Data structures.
- File handling.

## Project 02 — Data Analysis Application

Skills:
- NumPy.
- Pandas.
- SQL.
- Matplotlib.
- Data cleaning.
- Statistical analysis.

## Project 03 — Machine Learning Application

Skills:
- Data preprocessing.
- Feature engineering.
- Scikit-learn.
- Model training.
- Model evaluation.

## Project 04 — AI Chatbot

Skills:
- Python.
- LLM APIs.
- Prompt engineering.
- FastAPI.
- Database integration.

## Project 05 — RAG Research Assistant

Skills:
- Document processing.
- Embeddings.
- Vector databases.
- Semantic retrieval.
- LLM integration.

## Project 06 — AI Agent System

Skills:
- Agent architecture.
- Tool calling.
- Workflow orchestration.
- API integration.
- State management.

## Final Project — Complete AI-Powered System

Integrate the knowledge acquired throughout the programme
into a complete, documented and tested application.

# 7. DAILY LEARNING ROUTINE

Target: 2–3 focused hours daily, six days per week.

| Activity | Time |
|---|---:|
| Theoretical learning | 40 minutes |
| Code examples | 35 minutes |
| Independent exercises | 45 minutes |
| Project development | 30 minutes |
| Documentation | 10 minutes |
| Review | 10 minutes |

The duration can change depending on the difficulty of a topic.

Understanding and implementation are more important
than completing lessons quickly.

# 8. DOCUMENTATION STANDARDS

Every lesson must be properly documented.

| Material | File Format |
|---|---|
| Python lessons | .py |
| Interactive experiments | .ipynb |
| Theoretical explanations | .md |
| Formal learning notes | .docx |
| Reference materials | .pdf |
| Database exercises | .sql |
| Datasets | .csv and .json |
| Architecture diagrams | .md / Mermaid |
| Certificates | PDF or credential links |

Every lesson should contain:

- Learning objectives.
- Detailed explanations.
- Practical examples.
- Commented code.
- Independent exercises.
- Practical applications.
- Knowledge assessment.
- Learning resources.
- Completion evidence.

# 9. GITHUB LEARNING RECORD

GitHub will be our permanent engineering learning record.

We will document:

- Daily learning.
- Completed lessons.
- Code implementations.
- Independent assignments.
- Projects.
- Bugs and solutions.
- Weekly reviews.
- Monthly achievements.
- Certificates.
- Remaining knowledge gaps.

Example Git commit:

    git add .
    git commit -m "Complete Python Lesson 02"
    git push

Only tested and genuinely completed work will be marked
as completed.

# 10. CERTIFICATION STRATEGY

We will collect credible learning certificates
alongside practical engineering experience.

Potential learning providers:

- Python Institute.
- freeCodeCamp.
- Kaggle Learn.
- Microsoft Learn.
- IBM SkillsBuild.
- NVIDIA Deep Learning Institute.
- Hugging Face.
- Linux Foundation.

Certificate completion and professional certification
examinations will be recorded separately.

We will prioritise useful learning and practical skills
rather than collecting certificates without understanding.

# 11. ENGINEERING PRINCIPLES

Throughout this module, we will follow these principles:

1. Understand before memorising.
2. Write code independently.
3. Practise problem-solving.
4. Build real applications.
5. Test every important implementation.
6. Understand errors rather than hiding them.
7. Write maintainable code.
8. Protect credentials and sensitive information.
9. Document technical decisions.
10. Maintain a professional GitHub portfolio.

# 12. SUCCESS CRITERIA

By the end of the programming foundations module,
I should be able to:

- Write Python applications independently.
- Understand fundamental software architecture.
- Work with data structures and algorithms.
- Process structured and unstructured information.
- Connect applications to APIs.
- Interact with relational databases.
- Build backend services.
- Write automated tests.
- Debug software.
- Use Git and GitHub effectively.
- Work in Linux environments.
- Prepare applications for AI integration.

# 13. FINAL PROGRAMMING OBJECTIVE

The purpose of this module is to transform programming
knowledge into practical engineering capability.

Python is our primary tool, but the larger objective
is to understand software systems.

By the end of the 14-month programme, we aim to possess
the programming and software engineering knowledge needed
to independently design, develop, integrate, test,
deploy and maintain complete AI-powered systems.

---

**Programme:** AI Systems Engineering  
**Duration:** 14 Months  
**Primary Language:** Python  
**Learning Environment:** Visual Studio Code  
**Version Control:** Git and GitHub  
**Documentation:** Every Learning Day  

**Core Principle: Learn. Implement. Test. Build. Document. Improve.**
'@
Set-Content -Path (Join-Path $folder 'README.md') -Value $readme -Encoding UTF8
Write-Host "`nPROGRAMMING FOUNDATIONS README CREATED SUCCESSFULLY!" -ForegroundColor Green
Write-Host (Join-Path $folder 'README.md') -ForegroundColor Cyan
code -r (Join-Path $folder 'README.md')
