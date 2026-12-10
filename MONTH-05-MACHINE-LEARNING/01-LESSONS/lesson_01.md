# 🧠 LESSON 01 — INTRODUCTION TO MACHINE LEARNING
## From Programming Foundations to Intelligent Systems Engineering

<p align="center">

![Machine Learning](https://img.shields.io/badge/MONTH-05-blue?style=for-the-badge)
![Level](https://img.shields.io/badge/LEVEL-BEGINNER_TO_INTERMEDIATE-success?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.x-yellow?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/STATUS-ACTIVE_LEARNING-brightgreen?style=for-the-badge)

</p>

<p align="center">

**AI SYSTEMS ENGINEERING — 14-MONTH PROFESSIONAL LEARNING PROGRAMME**

*Understand · Calculate · Program · Train · Evaluate · Build*

</p>

---

# PART 01 — WELCOME TO MACHINE LEARNING

## 1.1 What are we learning?

Welcome to Month 05 of the AI Systems Engineering programme.

During this month, we will study Machine Learning (ML), one of the most important disciplines in modern artificial intelligence.

Machine Learning enables computers to learn useful patterns from data and use those patterns to make predictions, classify information, identify relationships and support decisions.

Traditional programming generally requires developers to specify the rules that a computer should follow.

Machine Learning introduces another approach: developers provide examples and a learning algorithm, and the algorithm estimates patterns from those examples.

### Traditional programming versus Machine Learning

**Traditional programming**

```text
        INPUT DATA
             |
             v
      PROGRAMMED RULES
             |
             v
           OUTPUT
```

**Machine Learning**

```text
       TRAINING DATA
             |
             v
      LEARNING ALGORITHM
             |
             v
        TRAINED MODEL
             |
             v
      NEW INPUT DATA
             |
             v
         PREDICTION
```

The important difference is that a Machine Learning model learns parameters from examples rather than relying entirely on manually written rules.

However, this does not mean ML works without programming. Engineers still design the pipeline, select algorithms, prepare data, choose objectives, evaluate results and deploy the resulting system.

---

## 1.2 Why is Machine Learning important?

Machine Learning powers many technologies that people use every day.

Examples include:

| Application | How Machine Learning helps |
|---|---|
| Email filtering | Identifies likely spam messages |
| Banking | Helps detect unusual transactions |
| Healthcare research | Finds patterns in medical datasets |
| Transportation | Supports demand and traffic prediction |
| E-commerce | Recommends relevant products |
| Manufacturing | Helps predict equipment failures |
| Computer vision | Recognizes objects and visual patterns |
| Natural language processing | Helps computers process human language |
| Search engines | Helps rank relevant information |
| Robotics | Supports perception and decision-making |

Machine Learning is important because many real-world problems are too complicated to solve using manually written rules alone.

Consider email spam detection.

It would be difficult to manually write a complete list of every possible spam message.

Instead, we can collect examples of spam and legitimate emails, extract useful features, train a classification model and evaluate how well it distinguishes the two categories.

That is the central idea of supervised Machine Learning.

---

# PART 02 — UNDERSTANDING ARTIFICIAL INTELLIGENCE

## 2.1 What is Artificial Intelligence?

Artificial Intelligence (AI) is the broader field of developing computer systems that perform tasks associated with intelligent behavior.

These tasks can include:

- Understanding language.
- Recognizing objects.
- Learning from experience.
- Solving problems.
- Planning actions.
- Making predictions.
- Processing visual information.
- Interacting with people.
- Supporting decisions.

AI is an umbrella field. Machine Learning is one of the major approaches used to develop AI systems.

Not every AI system needs to learn from data.

For example, a manually designed rule-based expert system can be considered an AI system without using Machine Learning.

## 2.2 The relationship between AI, ML and DL

```mermaid
flowchart TD
    A["ARTIFICIAL INTELLIGENCE"] --> B["MACHINE LEARNING"]
    A --> C["RULE-BASED AI"]
    B --> D["DEEP LEARNING"]
    D --> E["NEURAL NETWORKS"]
    E --> F["TRANSFORMERS"]
    F --> G["LARGE LANGUAGE MODELS"]
```

The hierarchy is simplified for learning purposes.

- **AI:** The broad discipline.
- **ML:** Algorithms that learn patterns from data.
- **DL:** Machine Learning using multi-layer neural networks.
- **Neural Networks:** Computational models inspired by interconnected processing units.
- **Transformers:** A neural network architecture that uses attention mechanisms.
- **LLMs:** Large language models trained to process and generate language.

Deep Learning is a subset of Machine Learning, and Machine Learning is a major subset of AI.

## 2.3 AI versus Machine Learning

| Feature | Artificial Intelligence | Machine Learning |
|---|---|---|
| Scope | Broad discipline | Specialized field within AI |
| Main objective | Intelligent behavior | Learning patterns from data |
| Techniques | Rules, search, planning, ML | Statistical and computational algorithms |
| Data requirements | Depends on method | Usually central to training |
| Example | Rule-based expert system | Spam classifier |

### Important understanding

AI is not simply another name for Machine Learning.

Machine Learning is one way to build intelligent systems.

As an AI Systems Engineer, you must understand the difference because real applications frequently combine different techniques.

---

# PART 03 — HOW MACHINE LEARNING WORKS

## 3.1 The basic learning process

A Machine Learning system generally follows this workflow:

```mermaid
flowchart TD
    A["Define the Problem"] --> B["Collect Data"]
    B --> C["Explore the Dataset"]
    C --> D["Clean and Prepare Data"]
    D --> E["Split Training and Test Data"]
    E --> F["Choose an Algorithm"]
    F --> G["Train the Model"]
    G --> H["Evaluate Performance"]
    H --> I{"Good Performance?"}
    I -->|No| J["Improve the Pipeline"]
    J --> F
    I -->|Yes| K["Deploy the Model"]
    K --> L["Monitor and Maintain"]
```

Let's understand every stage.

### Stage 1: Define the problem

Before writing code, determine what you want the system to accomplish.

Example:

We want to predict house prices based on:

- Location.
- Number of bedrooms.
- Property size.
- Age of the building.
- Other relevant property characteristics.

Our problem is a regression problem because the expected output is a numerical value.

### Stage 2: Collect data

Machine Learning requires appropriate data.

Data can come from:

- CSV files.
- Databases.
- Public datasets.
- Sensors.
- APIs.
- Business applications.
- Research datasets.

The quality of the data affects the quality of the resulting model.

### Stage 3: Explore the dataset

Before training, investigate:

- Number of records.
- Number of features.
- Missing values.
- Duplicate records.
- Data types.
- Statistical distributions.
- Relationships between variables.

### Stage 4: Clean and prepare data

Real-world datasets are rarely perfect.

You may need to:

- Handle missing values.
- Remove duplicate records.
- Correct inconsistent data.
- Convert categorical variables.
- Scale numerical features.
- Investigate outliers.

### Stage 5: Split the dataset

We generally divide the data into separate groups.

| Dataset | Purpose |
|---|---|
| Training set | Used to fit the model |
| Validation set | Used for model selection and tuning |
| Test set | Used for final performance evaluation |

A common introductory split is:

- 70% training.
- 15% validation.
- 15% testing.

This is an example, not a universal rule. The appropriate split depends on the dataset and problem.

For time-series data, chronological splitting is often more appropriate than random splitting.

### Stage 6: Choose an algorithm

Examples:

- Linear Regression.
- Logistic Regression.
- Decision Trees.
- Random Forest.
- K-Nearest Neighbors.
- Support Vector Machines.
- K-Means Clustering.
- Gradient Boosting.

### Stage 7: Train the model

The algorithm uses the training data to estimate parameters.

### Stage 8: Evaluate the model

We measure whether the model performs well on data it did not use for training.

### Stage 9: Deploy the model

A trained model can be integrated into an application, API or larger AI system.

### Stage 10: Monitor the model

After deployment, engineers monitor:

- Prediction quality.
- Data changes.
- Performance degradation.
- Latency.
- Reliability.
- Operational costs.

A model is not finished simply because training completed successfully.

---

# PART 04 — TYPES OF MACHINE LEARNING

There are several major Machine Learning paradigms.

## 4.1 Supervised Learning

Supervised Learning uses examples containing input features and known target labels.

The model learns a relationship between inputs and outputs.

Example:

| House size | Bedrooms | Price |
|---:|---:|---:|
| 100 | 2 | 120000 |
| 150 | 3 | 180000 |
| 200 | 4 | 250000 |
| 250 | 5 | 310000 |

The model learns from the available examples and predicts prices for new properties.

Two major supervised learning tasks are:

**Regression**

Predicts numerical values.

Examples:

- House prices.
- Electricity demand.
- Temperature.
- Sales revenue.

**Classification**

Predicts categories.

Examples:

- Spam or legitimate email.
- Fraudulent or legitimate transaction.
- Positive or negative review.
- Different object categories.

```mermaid
flowchart TD
    A["SUPERVISED LEARNING"] --> B["REGRESSION"]
    A --> C["CLASSIFICATION"]
    B --> D["Predict numerical values"]
    C --> E["Predict categories"]
```

## 4.2 Unsupervised Learning

Unsupervised Learning works with data without predefined target labels.

The objective is to discover structures, relationships or patterns.

Examples:

- Customer segmentation.
- Clustering similar documents.
- Discovering groups in datasets.
- Detecting unusual observations.

Common algorithms:

- K-Means.
- Hierarchical Clustering.
- DBSCAN.
- Principal Component Analysis.

## 4.3 Semi-Supervised Learning

Semi-Supervised Learning combines a relatively small labeled dataset with a larger unlabeled dataset.

It can be useful when obtaining labels is expensive.

For example, a research team might have:

- 1,000 labeled images.
- 50,000 unlabeled images.

The learning approach can use information from both groups.

## 4.4 Reinforcement Learning

Reinforcement Learning studies how an agent learns to select actions through interaction with an environment.

Important concepts:

- Agent.
- Environment.
- State.
- Action.
- Reward.
- Policy.

```mermaid
flowchart LR
    A["Agent"] -->|"Action"| B["Environment"]
    B -->|"New State and Reward"| A
```

Examples include:

- Robotics research.
- Game-playing systems.
- Resource allocation.
- Control systems.

Reinforcement Learning will also be useful when we later study AI agents, planning and autonomous decision-making.

---

# PART 05 — MACHINE LEARNING AND MATHEMATICS

## 5.1 Why mathematics matters

Mathematics is not an optional decoration in Machine Learning.

It helps engineers understand:

- How algorithms work.
- How models learn.
- Why predictions are wrong.
- How optimization operates.
- How to evaluate uncertainty.
- How to interpret model behavior.

We will gradually develop four important mathematical foundations.

1. Linear algebra.
2. Calculus.
3. Probability.
4. Statistics.

## 5.2 Linear Algebra

Linear Algebra provides the mathematical language used to represent and manipulate numerical data.

Important concepts:

- Scalars.
- Vectors.
- Matrices.
- Tensors.
- Matrix multiplication.
- Dot products.
- Vector norms.
- Eigenvalues and eigenvectors.

### Scalar

A single numerical value.

\[
x=5
\]

### Vector

A collection of numerical values.

\[
x=
\begin{bmatrix}
2\\
4\\
6
\end{bmatrix}
\]

### Matrix

A rectangular collection of numerical values.

\[
X=
\begin{bmatrix}
1&2\\
3&4\\
5&6
\end{bmatrix}
\]

### Dot product

For two vectors:

\[
a=[a_1,a_2]
\]

\[
b=[b_1,b_2]
\]

Their dot product is:

\[
a\cdot b=a_1b_1+a_2b_2
\]

This operation is important in:

- Linear Regression.
- Neural Networks.
- Attention mechanisms.
- Embeddings.
- Similarity calculations.

## 5.3 Calculus

Calculus helps explain how Machine Learning algorithms optimize their parameters.

One important concept is the derivative.

A derivative measures how a function changes as its input changes.

For example:

\[
f(x)=x^2
\]

Its derivative is:

\[
f'(x)=2x
\]

In Machine Learning, gradients help determine how model parameters should change to reduce an objective function.

### Gradient Descent

Gradient Descent is an optimization method.

A simplified parameter update is:

\[
\theta_{new}=\theta_{old}-\eta\nabla J(\theta)
\]

Where:

- \(\theta\) represents model parameters.
- \(\eta\) is the learning rate.
- \(J\) is the objective function.
- \(\nabla J\) is the gradient.

We will study this carefully in later lessons.

## 5.4 Probability

Probability helps us reason about uncertainty.

Important concepts:

- Random variables.
- Probability distributions.
- Conditional probability.
- Bayes' theorem.
- Expected value.
- Variance.

Bayes' theorem:

\[
P(A|B)=\frac{P(B|A)P(A)}{P(B)}
\]

This theorem provides a mathematical foundation for Bayesian reasoning.

## 5.5 Statistics

Statistics helps us understand datasets and evaluate evidence.

Important topics:

| Topic | Meaning |
|---|---|
| Mean | Arithmetic average |
| Median | Middle value after sorting |
| Mode | Most frequent value |
| Variance | Measure of dispersion |
| Standard deviation | Square root of variance |
| Correlation | Measure of association |
| Sampling | Selecting observations |
| Hypothesis testing | Evaluating statistical claims |

Example:

```python
import numpy as np

values = np.array([10, 20, 30, 40, 50])

print("Mean:", np.mean(values))
print("Median:", np.median(values))
print("Variance:", np.var(values))
print("Standard deviation:", np.std(values))
```

Expected output:

```text
Mean: 30.0
Median: 30.0
Variance: 200.0
Standard deviation: 14.142135623730951
```

---

# PART 06 — THE ROLE OF PYTHON

## 6.1 Why Python is important

Python is one of the most widely used programming languages in Machine Learning and AI development.

It provides libraries that make data manipulation, mathematical calculations, model training and evaluation more accessible.

We will use:

| Library | Main purpose |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data manipulation |
| Matplotlib | Visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Classical Machine Learning |
| SciPy | Scientific computing |
| Joblib | Model persistence |
| FastAPI | Building application APIs |

## 6.2 Our first Machine Learning Python environment

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the introductory libraries:

```powershell
python -m pip install numpy pandas matplotlib seaborn scikit-learn scipy joblib jupyter
```

Verify the installation:

```python
import numpy
import pandas
import sklearn

print("NumPy:", numpy.__version__)
print("Pandas:", pandas.__version__)
print("Scikit-learn:", sklearn.__version__)

print("Machine Learning environment ready!")
```

## 6.3 Understanding a dataset with Pandas

```python
import pandas as pd

data = {
    "hours_studied": [1, 2, 3, 4, 5, 6],
    "practice_tests": [1, 1, 2, 2, 3, 3],
    "exam_score": [40, 45, 55, 65, 75, 85]
}

df = pd.DataFrame(data)

print(df)

print("\nDataset information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())
```

This example uses a small synthetic dataset.

We have:

- Two input features.
- One target variable.
- Six observations.

The target variable is `exam_score`.

Our objective is to investigate whether the input variables help predict the target.

---

# PART 07 — YOUR FIRST MACHINE LEARNING MODEL

## 7.1 Introduction to Linear Regression

Linear Regression is one of the most important introductory Machine Learning algorithms.

It models the relationship between input variables and a numerical output.

For a single input feature:

\[
y=mx+b
\]

Where:

- \(x\) is the input.
- \(y\) is the predicted output.
- \(m\) is the slope.
- \(b\) is the intercept.

For multiple features:

\[
\hat y=b+w_1x_1+w_2x_2+\cdots+w_nx_n
\]

The model estimates the weights and intercept using training data.

## 7.2 Build the first model

Create:

`first_linear_regression.py`

```python
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Synthetic dataset
X = np.array([
    [1],
    [2],
    [3],
    [4],
    [5],
    [6],
    [7],
    [8],
    [9],
    [10]
])

y = np.array([
    35,
    40,
    48,
    55,
    60,
    68,
    75,
    80,
    88,
    95
])

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create the model
model = LinearRegression()

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, predictions)

print("Model:", model)
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)

print("\nActual:", y_test)
print("Predicted:", predictions)

print("\nEvaluation:")
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2:", r2)
```

### What did we accomplish?

We:

1. Created a dataset.
2. Separated features and targets.
3. Divided data into training and testing groups.
4. Created a Linear Regression model.
5. Trained the model.
6. Generated predictions.
7. Evaluated the results.

This is the basic structure of a real Machine Learning experiment.

**Important:** This is a learning demonstration, not a production-ready predictive system.

---

# PART 08 — HOW MACHINE LEARNING CONNECTS TO DEEP LEARNING

## 8.1 What is Deep Learning?

Deep Learning is a branch of Machine Learning that uses neural networks with multiple layers to learn representations from data.

A simplified neural network contains:

- Input layer.
- Hidden layers.
- Output layer.

```mermaid
flowchart LR
    A["Input Features"] --> B["Input Layer"]
    B --> C["Hidden Layer 1"]
    C --> D["Hidden Layer 2"]
    D --> E["Output Layer"]
    E --> F["Prediction"]
```

Machine Learning and Deep Learning are related, but they are not identical.

Classical ML algorithms include:

- Linear Regression.
- Logistic Regression.
- Decision Trees.
- Random Forests.
- Support Vector Machines.

Deep Learning algorithms include architectures such as:

- Multilayer Perceptrons.
- Convolutional Neural Networks.
- Recurrent Neural Networks.
- Transformers.

## 8.2 When do we use classical ML and Deep Learning?

| Situation | Possible approach |
|---|---|
| Small structured dataset | Classical ML |
| Customer segmentation | Clustering |
| Numerical prediction | Regression |
| Image recognition | Deep Learning |
| Large-scale language processing | Deep Learning |
| Document classification | Classical ML or Deep Learning |
| Complex speech processing | Deep Learning |

The best choice depends on data, constraints, performance requirements and the nature of the problem.

More complicated models are not automatically better.

---

# PART 09 — HOW MACHINE LEARNING CONNECTS TO LLMs

## 9.1 What is an LLM?

A Large Language Model is a model trained to process and generate language.

Modern LLMs are generally built using Deep Learning, particularly Transformer-based neural network architectures.

Examples of applications include:

- Question answering.
- Text generation.
- Summarization.
- Translation.
- Code assistance.
- Information extraction.
- Conversational applications.

## 9.2 How ML connects to LLM engineering

The relationship can be understood as:

```mermaid
flowchart TD
    A["Artificial Intelligence"] --> B["Machine Learning"]
    B --> C["Deep Learning"]
    C --> D["Neural Networks"]
    D --> E["Transformer Architecture"]
    E --> F["Large Language Models"]
    F --> G["LLM Applications"]
    G --> H["Question Answering"]
    G --> I["Summarization"]
    G --> J["AI Assistants"]
```

Machine Learning provides the broader learning principles.

Deep Learning provides the neural network techniques.

Transformers provide an architecture used by many modern LLMs.

LLM engineering then focuses on building useful applications around these models.

## 9.3 Where does traditional ML remain useful?

Even when using an LLM, classical Machine Learning can still be valuable.

Examples:

- Predicting customer demand.
- Classifying incoming support tickets.
- Ranking search results.
- Detecting unusual application behavior.
- Predicting operational costs.
- Categorizing documents.

An intelligent application may combine an LLM with several specialized ML models.

For example:

```mermaid
flowchart TD
    A["User Request"] --> B["Classification Model"]
    B --> C["Determine Request Type"]
    C --> D["LLM"]
    D --> E["Application Response"]
    E --> F["Evaluation and Monitoring"]
```

The classification model and LLM have different responsibilities.

---

# PART 10 — HOW MACHINE LEARNING CONNECTS TO RAG

## 10.1 What is Retrieval-Augmented Generation?

Retrieval-Augmented Generation (RAG) is an architecture that combines information retrieval with generative models.

It allows an application to retrieve relevant information from an external knowledge source and provide that information as context to a language model.

A simplified RAG system works like this:

```mermaid
flowchart TD
    A["User Question"] --> B["Question Processing"]
    B --> C["Embedding Model"]
    C --> D["Vector Search"]
    D --> E["Retrieve Relevant Documents"]
    E --> F["Build Context"]
    F --> G["LLM"]
    G --> H["Grounded Response"]
```

## 10.2 Where does Machine Learning appear in RAG?

Machine Learning contributes to several components.

| RAG component | Machine Learning connection |
|---|---|
| Embeddings | Learned vector representations |
| Semantic retrieval | Similarity-based search |
| Reranking | Learned relevance estimation |
| Query classification | Classification models |
| Answer generation | Deep Learning and LLMs |
| Evaluation | Statistical and ML evaluation techniques |

### Example: Document question-answering system

Imagine we have 500 technical documents.

A user asks:

"What are the main responsibilities of a data engineer?"

A RAG system can:

1. Process the question.
2. Convert it into a vector representation.
3. Search relevant document chunks.
4. Retrieve useful passages.
5. Supply the passages to an LLM.
6. Generate a response based on the retrieved information.

The important point is that RAG is not simply another Machine Learning algorithm.

It is an application architecture that uses multiple components, some of which rely on Machine Learning and Deep Learning.

## 10.3 What we should understand before Month 10

The Machine Learning knowledge from this month will help us understand:

- Feature representations.
- Similarity.
- Classification.
- Evaluation.
- Model performance.
- Data quality.
- Statistical reasoning.

These concepts are useful when we later build retrieval systems and evaluate their behavior.

---

# PART 11 — MACHINE LEARNING AND AI AGENTS

## 11.1 What is an AI Agent?

An AI Agent is a system that can use information and available tools to pursue a defined objective.

Depending on its architecture, an agent may:

- Interpret a request.
- Plan a sequence of steps.
- Retrieve information.
- Call tools.
- Observe results.
- Adjust its approach.
- Produce a final response.

An agent is not necessarily a new Machine Learning algorithm.

It is a system architecture that can combine LLMs, tools, retrieval, software logic and other components.

## 11.2 Where does Machine Learning contribute?

Machine Learning can support agents through:

- Intent classification.
- Recommendation.
- Predictive decision support.
- Ranking.
- Anomaly detection.
- Language understanding.
- Learning-based perception.

Example architecture:

```mermaid
flowchart TD
    A["User Objective"] --> B["Agent Controller"]
    B --> C["LLM Reasoning"]
    C --> D["Select Tool"]
    D --> E["Execute Tool"]
    E --> F["Observe Result"]
    F --> G{"Task Complete?"}
    G -->|No| C
    G -->|Yes| H["Final Result"]
```

The system should also include appropriate permissions, limits, error handling and human oversight.

## 11.3 Our long-term engineering direction

```mermaid
flowchart TD
    A["Python Engineering"] --> B["Mathematics"]
    B --> C["Machine Learning"]
    C --> D["Deep Learning"]
    D --> E["LLM Engineering"]
    E --> F["RAG Engineering"]
    F --> G["AI Agent Engineering"]
    G --> H["Production AI Systems"]
```

This is the conceptual learning progression, not a claim that every technology must always be built in this exact order.

---

# PART 12 — DATA: THE FOUNDATION OF MACHINE LEARNING

## 12.1 What is a dataset?

A dataset is an organized collection of observations.

Consider:

| Age | Income | Purchased |
|---:|---:|---|
| 22 | 20000 | No |
| 30 | 45000 | Yes |
| 45 | 70000 | Yes |
| 25 | 30000 | No |

Each row represents an observation.

Each column represents a variable.

## 12.2 Features and labels

**Features (X)** are the inputs used by a model.

**Target (y)** is the value the model attempts to predict in supervised learning.

Example:

```python
import pandas as pd

data = {
    "age": [22, 30, 45, 25],
    "income": [20000, 45000, 70000, 30000],
    "purchased": [0, 1, 1, 0]
}

df = pd.DataFrame(data)

X = df[["age", "income"]]
y = df["purchased"]

print("Features:")
print(X)

print("\nTarget:")
print(y)
```

## 12.3 Types of data

| Data type | Example |
|---|---|
| Numerical | Age, income, temperature |
| Categorical | Country, department, category |
| Binary | Yes/No, 0/1 |
| Text | Reviews, messages, documents |
| Time-series | Daily sales, sensor readings |
| Image | Photographs, scanned documents |

Different data types require different preparation techniques.

## 12.4 Data quality

Poor-quality data can cause unreliable predictions.

Common problems include:

- Missing values.
- Duplicate observations.
- Incorrect labels.
- Inconsistent formats.
- Extreme values.
- Biased sampling.
- Data leakage.

Data preparation is an engineering responsibility, not an unimportant preliminary step.

---

# PART 13 — TRAINING, VALIDATION AND TESTING

## 13.1 Why do we split data?

A model can perform very well on examples it has already seen while performing poorly on new examples.

This is why we separate training and evaluation data.

### Training

The model learns from this data.

### Validation

Used to compare models and tune hyperparameters.

### Testing

Used for a final evaluation after the modeling decisions are complete.

## 13.2 Example with Scikit-learn

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

dataset = load_iris()

X = dataset.data
y = dataset.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training observations:", len(X_train))
print("Testing observations:", len(X_test))
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)
```

This example uses the Iris dataset for educational purposes.

## 13.3 What is overfitting?

Overfitting occurs when a model fits the training data too closely and fails to generalize adequately to new data.

## 13.4 What is underfitting?

Underfitting occurs when a model is too limited to capture important patterns in the data.

```mermaid
flowchart TD
    A["MODEL PERFORMANCE"] --> B["UNDERFITTING"]
    A --> C["GOOD GENERALIZATION"]
    A --> D["OVERFITTING"]
    B --> E["Model misses important patterns"]
    C --> F["Learns useful patterns"]
    D --> G["Fits training data too closely"]
```

Our objective is not simply to maximize training performance.

Our objective is to build models that generalize well.

---

# PART 14 — MODEL EVALUATION

## 14.1 Why evaluate models?

A model producing predictions does not automatically mean it is useful.

We need measurable evidence of performance.

The evaluation metric depends on the task.

## 14.2 Regression metrics

Common regression metrics:

- Mean Absolute Error (MAE).
- Mean Squared Error (MSE).
- Root Mean Squared Error (RMSE).
- R-squared.

Mean Absolute Error:

\[
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
\]

Mean Squared Error:

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

Root Mean Squared Error:

\[
RMSE=\sqrt{MSE}
\]

## 14.3 Classification metrics

Common classification metrics:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- ROC-AUC.

Precision:

\[
Precision=\frac{TP}{TP+FP}
\]

Recall:

\[
Recall=\frac{TP}{TP+FN}
\]

F1-score:

\[
F1=2\frac{Precision\cdot Recall}{Precision+Recall}
\]

Where:

- TP = True Positives.
- FP = False Positives.
- FN = False Negatives.

A high accuracy score does not always mean a classification model is good.

For imbalanced datasets, precision, recall, F1-score and other suitable measures may provide more useful information.

---

# PART 15 — PROFESSIONAL ENGINEERING PRACTICES

Machine Learning engineering involves more than writing a model-training script.

We will gradually learn the following professional practices.

## 15.1 Reproducibility

Experiments should be repeatable.

Record:

- Dataset version.
- Model configuration.
- Random seed.
- Training parameters.
- Evaluation results.
- Python dependencies.

## 15.2 Version control

We use Git to track changes in code and documentation.

Example:

```powershell
git status
git add .
git commit -m "Add Month 05 Lesson 01 Machine Learning Foundations"
```

Review the files before committing.

Do not commit passwords, API keys or private datasets.

## 15.3 Project structure

A professional introductory ML project might look like:

```text
machine-learning-project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│   ├── data_preprocessing.py
│   ├── train.py
│   ├── evaluate.py
│   └── predict.py
│
├── models/
│
├── reports/
│   └── figures/
│
├── tests/
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

## 15.4 Testing

Machine Learning code also requires software testing.

Examples:

- Test data-loading functions.
- Test preprocessing functions.
- Test expected input shapes.
- Test prediction output formats.
- Test model serialization.
- Test API responses.

## 15.5 Security and responsible AI

As engineers, we must consider:

- Data privacy.
- Permission to use datasets.
- Bias.
- Fairness.
- Security.
- Model limitations.
- Human oversight.
- Appropriate use of predictions.

Machine Learning predictions should not automatically be treated as objective truth.

---

# PART 16 — PRACTICAL LABORATORY

## LAB 01 — Explore a dataset

**Objective:** Learn to inspect and understand data.

Create:

`01_dataset_exploration.py`

```python
import pandas as pd
import numpy as np

data = {
    "hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "attendance": [50, 55, 60, 65, 75, 80, 90, 95],
    "score": [35, 40, 48, 55, 65, 70, 85, 90]
}

df = pd.DataFrame(data)

print("DATASET")
print(df)

print("\nSHAPE")
print(df.shape)

print("\nDATA TYPES")
print(df.dtypes)

print("\nSTATISTICS")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nCORRELATION")
print(df.corr())
```

### Tasks

1. Run the program.
2. Explain every column.
3. Identify the target variable.
4. Calculate the average score.
5. Investigate the correlation matrix.
6. Explain why correlation does not prove causation.

## LAB 02 — Visualize the dataset

Create:

`02_data_visualization.py`

```python
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "scores": [35, 40, 48, 55, 65, 70, 85, 90]
}

df = pd.DataFrame(data)

plt.figure(figsize=(9, 5))

plt.scatter(
    df["hours"],
    df["scores"],
    label="Observations"
)

plt.xlabel("Study Hours")
plt.ylabel("Score")
plt.title("Study Hours vs Scores")

plt.legend()
plt.grid(True)

plt.savefig("study_hours_vs_scores.png", dpi=150)
plt.show()
```

### Tasks

1. Run the program.
2. Observe the relationship.
3. Explain the horizontal axis.
4. Explain the vertical axis.
5. Describe the pattern.
6. Explain why the graph alone cannot establish causation.

## LAB 03 — Train a regression model

Create:

`03_linear_regression_lab.py`

```python
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score

X = np.array([
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10]
])

y = np.array([
    35, 40, 48, 55, 65,
    70, 78, 85, 90, 98
])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Predictions:", predictions)
print("Actual:", y_test)

print(
    "MAE:",
    mean_absolute_error(y_test, predictions)
)

print(
    "R2:",
    r2_score(y_test, predictions)
)
```

### Tasks

1. Identify the independent variable.
2. Identify the target.
3. Explain `fit()`.
4. Explain `predict()`.
5. Explain MAE.
6. Explain R-squared.
7. Change the training/test ratio and investigate the effect.

---

# PART 17 — LESSON 01 STUDY ROADMAP

## Recommended learning schedule

| Session | Study activity | Expected result |
|---|---|---|
| Day 1 | Introduction to AI and ML | Understand the terminology |
| Day 2 | AI, ML and DL relationships | Understand the hierarchy |
| Day 3 | Supervised Learning | Understand regression and classification |
| Day 4 | Unsupervised Learning | Understand clustering |
| Day 5 | Mathematics foundations | Practice vectors and statistics |
| Day 6 | Python and NumPy | Perform numerical operations |
| Day 7 | Pandas | Inspect and manipulate datasets |
| Day 8 | First ML model | Train Linear Regression |
| Day 9 | Model evaluation | Understand prediction errors |
| Day 10 | Review and assessment | Demonstrate understanding |

The schedule is flexible. Spend more time on concepts that are not yet clear.

## Daily learning method

For every topic, follow this process:

```mermaid
flowchart TD
    A["READ THE THEORY"] --> B["UNDERSTAND THE MATHEMATICS"]
    B --> C["IMPLEMENT IN PYTHON"]
    C --> D["RUN AN EXPERIMENT"]
    D --> E["ANALYZE RESULTS"]
    E --> F["DOCUMENT LEARNINGS"]
    F --> G["EXPLAIN WITHOUT NOTES"]
```

We will use the same approach throughout Month 05.

---

# PART 18 — KNOWLEDGE CHECK

Answer these questions without immediately looking at the explanations.

### Section A — Foundations

1. What is Artificial Intelligence?
2. What is Machine Learning?
3. How are AI and ML related?
4. What is Deep Learning?
5. Why is ML considered a data-driven approach?
6. Can an AI system exist without Machine Learning?
7. What is the difference between traditional programming and ML?

### Section B — Learning paradigms

8. What is supervised learning?
9. What is regression?
10. What is classification?
11. What is unsupervised learning?
12. What is clustering?
13. What is reinforcement learning?
14. What is the role of a reward?

### Section C — Mathematics

15. What is a vector?
16. What is a matrix?
17. What is a derivative?
18. What is gradient descent?
19. What does probability measure?
20. What is standard deviation?
21. Why is linear algebra important in ML?

### Section D — Python

22. What is NumPy?
23. What is Pandas?
24. What is Scikit-learn?
25. What is a DataFrame?
26. What does `model.fit()` do?
27. What does `model.predict()` do?
28. Why do we visualize datasets?

### Section E — AI engineering

29. How does ML contribute to LLM applications?
30. What is an embedding?
31. How does ML contribute to RAG?
32. How can classification help an AI agent?
33. What is overfitting?
34. Why do we need testing data?
35. Why is monitoring important?

---

# PART 19 — PRACTICAL ASSIGNMENT

## Assignment 01: Build a Small Prediction System

**Project name:** Student Performance Prediction

### Objective

Build a basic Machine Learning application that predicts a numerical student performance score from synthetic study-related data.

### Requirements

1. Create a dataset.
2. Load the dataset using Pandas.
3. Explore the dataset.
4. Handle missing values if present.
5. Separate features and target.
6. Split training and testing data.
7. Train Linear Regression.
8. Generate predictions.
9. Calculate MAE.
10. Calculate RMSE.
11. Calculate R-squared.
12. Visualize predictions.
13. Document the experiment.

### Expected directory

```text
01-STUDENT-PERFORMANCE-PREDICTION/
│
├── data/
│   └── student_data.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── train.py
│   └── evaluate.py
│
├── reports/
│   └── figures/
│
├── requirements.txt
│
└── README.md
```

### Expected deliverables

- Working Python program.
- Dataset.
- Training script.
- Evaluation results.
- At least one visualization.
- Explanation of the algorithm.
- Documentation of limitations.

**Important:** This is a learning exercise using synthetic data. It is not a validated system for assessing real students.

---

# PART 20 — ENGINEERING NOTEBOOK

For every experiment, document the following.

```markdown
# MACHINE LEARNING EXPERIMENT

## Experiment Number
01

## Experiment Title
Introduction to Linear Regression

## Objective
What am I trying to understand?

## Dataset
What data did I use?

## Features
Which input variables did I select?

## Target
What am I predicting?

## Algorithm
Which algorithm did I use?

## Training Configuration
What parameters did I configure?

## Results
What were the evaluation results?

## Observations
What patterns did I discover?

## Problems
What failed or behaved unexpectedly?

## Improvements
What would I change?

## Lessons Learned
What do I understand now that I did not understand before?
```

An engineering notebook helps us understand not just what we built, but why we built it and what we learned.

---

# PART 21 — COMMON BEGINNER MISTAKES

Avoid these mistakes throughout the course.

| Mistake | Better approach |
|---|---|
| Memorizing algorithms | Understand their assumptions |
| Ignoring mathematics | Practice the underlying calculations |
| Training without inspecting data | Explore the dataset first |
| Evaluating only training data | Use appropriate held-out data |
| Selecting metrics randomly | Match metrics to the problem |
| Ignoring class imbalance | Investigate class distributions |
| Assuming correlation means causation | Use appropriate statistical reasoning |
| Ignoring data leakage | Keep evaluation data separate |
| Using complicated models unnecessarily | Establish a simple baseline |
| Ignoring documentation | Record experiments |
| Trusting one evaluation score | Investigate multiple relevant metrics |
| Ignoring deployment | Consider the entire ML lifecycle |

---

# PART 22 — LESSON COMPLETION CHECKLIST

Complete these tasks before moving to Lesson 02.

- [ ] Explain Artificial Intelligence.
- [ ] Explain Machine Learning.
- [ ] Explain Deep Learning.
- [ ] Describe how AI, ML and DL relate.
- [ ] Understand supervised learning.
- [ ] Understand unsupervised learning.
- [ ] Explain regression.
- [ ] Explain classification.
- [ ] Understand reinforcement learning.
- [ ] Explain features and targets.
- [ ] Understand training, validation and testing.
- [ ] Understand basic linear algebra.
- [ ] Understand the purpose of calculus.
- [ ] Understand probability and statistics.
- [ ] Install the Python ML environment.
- [ ] Complete the Pandas laboratory.
- [ ] Complete the visualization laboratory.
- [ ] Train the first Linear Regression model.
- [ ] Calculate evaluation metrics.
- [ ] Complete the knowledge check.
- [ ] Complete the Student Performance Prediction assignment.
- [ ] Document your experiment.

---

# PART 23 — FINAL LESSON SUMMARY

At the end of Lesson 01, you should understand the following:

1. Artificial Intelligence is the broader discipline of building intelligent computer systems.
2. Machine Learning is a major AI approach that learns patterns from data.
3. Deep Learning uses multi-layer neural networks.
4. Mathematics provides the foundations for understanding ML algorithms.
5. Python provides practical tools for data processing, training and evaluation.
6. Datasets contain observations, features and sometimes target labels.
7. Supervised Learning includes regression and classification.
8. Unsupervised Learning discovers patterns without predefined target labels.
9. Reinforcement Learning studies learning through interaction and rewards.
10. LLMs are built using Deep Learning.
11. RAG combines information retrieval and language generation.
12. AI agents can combine LLMs, tools and other intelligent components.
13. Professional ML engineering requires testing, evaluation, documentation and monitoring.

## The bigger picture

```mermaid
flowchart TD
    A["PYTHON PROGRAMMING"] --> B["MATHEMATICS"]
    B --> C["MACHINE LEARNING"]
    C --> D["DEEP LEARNING"]
    D --> E["NEURAL NETWORKS"]
    E --> F["LLM ENGINEERING"]
    F --> G["RAG ENGINEERING"]
    G --> H["AI AGENT ENGINEERING"]
    H --> I["PRODUCTION AI SYSTEMS"]
```

This is the engineering direction we are building toward.

---

# PART 24 — REFERENCES AND FURTHER STUDY

Use these resources to deepen your understanding.

| Resource | Purpose |
|---|---|
| [Scikit-learn Documentation](https://scikit-learn.org/stable/) | Classical ML algorithms and practical examples |
| [NumPy Documentation](https://numpy.org/doc/) | Numerical computing |
| [Pandas Documentation](https://pandas.pydata.org/docs/) | Data manipulation |
| [Matplotlib Documentation](https://matplotlib.org/stable/) | Visualization |
| [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) | Structured ML education |
| [3Blue1Brown](https://www.3blue1brown.com/) | Visual mathematical explanations |
| [PyTorch Documentation](https://pytorch.org/docs/stable/index.html) | Deep Learning foundations |

Recommended study order:

1. Understand the concepts in this lesson.
2. Work through the Scikit-learn introductory material.
3. Practice NumPy and Pandas.
4. Study the mathematical foundations.
5. Build small ML experiments.
6. Compare your results with simple baselines.

---

# FINAL MESSAGE — YOUR FIRST STEP INTO MACHINE LEARNING

Machine Learning engineering is not about collecting algorithms or copying Python code.

It is about understanding a problem, examining data, choosing an appropriate mathematical approach, implementing a solution, evaluating the evidence and improving the system.

The objective of this programme is to help you become capable of building and understanding complete AI systems.

**Our rule throughout Month 05:**

> Never train a model you cannot explain. Never trust a prediction you have not evaluated. Never deploy a system you have not tested.

**NEXT LESSON:**

## LESSON 02 — THE MACHINE LEARNING WORKFLOW AND END-TO-END PIPELINE

We will move from understanding what Machine Learning is to understanding how professional engineers organize, prepare, train, evaluate and manage complete Machine Learning projects.

---

<p align="center">

**AI SYSTEMS ENGINEERING — MONTH 05**

*Learn the mathematics. Understand the algorithms. Master the engineering. Build intelligent systems.*

</p>
