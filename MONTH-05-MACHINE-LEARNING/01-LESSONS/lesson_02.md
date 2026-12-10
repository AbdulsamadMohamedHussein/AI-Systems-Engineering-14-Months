# 🧠 LESSON 02 — THE MACHINE LEARNING WORKFLOW AND END-TO-END PIPELINE

<p align="center">

![Month](https://img.shields.io/badge/MONTH-05-blue?style=for-the-badge)
![Lesson](https://img.shields.io/badge/LESSON-02-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/SPECIALIZATION-MACHINE_LEARNING-7B2CBF?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-IN_PROGRESS-16A34A?style=for-the-badge)

</p>

<p align="center">

## THE COMPLETE MACHINE LEARNING ENGINEERING LIFECYCLE

### From Raw Data to Trained, Evaluated and Production-Ready Models

**14-MONTH PROFESSIONAL AI SYSTEMS ENGINEERING PROGRAMME**

</p>

<p align="center">

**COLLECT · EXPLORE · CLEAN · TRANSFORM · TRAIN · EVALUATE · OPTIMIZE · DEPLOY · MONITOR**

</p>

<p align="center">

*Learning how professional Machine Learning engineers transform raw information into reliable intelligent systems.*

</p>

---

# 📚 TABLE OF CONTENTS

1. Introduction
2. Learning Objectives
3. What Is the Machine Learning Workflow?
4. Understanding the ML Engineering Lifecycle
5. Problem Definition and Business Understanding
6. Identifying the Machine Learning Problem
7. Data Collection and Data Sources
8. Understanding Structured and Unstructured Data
9. Dataset Anatomy
10. Features, Labels and Targets
11. Data Exploration
12. Exploratory Data Analysis (EDA)
13. Data Quality and Data Validation
14. Handling Missing Values
15. Handling Duplicate Records
16. Understanding Outliers
17. Data Transformation
18. Categorical Encoding
19. Feature Scaling and Normalization
20. Feature Engineering
21. Feature Selection
22. Training, Validation and Testing
23. Understanding Data Leakage
24. Building a Baseline Model
25. Selecting an ML Algorithm
26. Model Training
27. Understanding Model Parameters
28. Model Evaluation
29. Regression Evaluation Metrics
30. Classification Evaluation Metrics
31. Confusion Matrix
32. Cross-Validation
33. Hyperparameter Optimization
34. Grid Search
35. Randomized Search
36. Model Comparison
37. Overfitting and Underfitting
38. Bias-Variance Tradeoff
39. Model Interpretation
40. Model Persistence
41. Building a Reusable ML Pipeline
42. Building an End-to-End Classification System
43. Building an End-to-End Regression System
44. Experiment Tracking
45. Model Deployment Fundamentals
46. Model Monitoring
47. Data Drift and Concept Drift
48. ML Engineering Project Structure
49. Python Laboratory 01 — Dataset Exploration
50. Python Laboratory 02 — Data Cleaning
51. Python Laboratory 03 — Feature Engineering
52. Python Laboratory 04 — Training Pipeline
53. Python Laboratory 05 — Model Evaluation
54. Python Laboratory 06 — Hyperparameter Tuning
55. Python Laboratory 07 — Model Saving and Loading
56. Engineering Project — Complete ML Prediction System
57. Connection to Deep Learning
58. Connection to LLM Engineering
59. Connection to RAG Engineering
60. Connection to AI Agents
61. Professional Engineering Practices
62. Common Machine Learning Mistakes
63. Knowledge Assessment
64. Practical Assignment
65. Final Engineering Checklist
66. Lesson Summary
67. Further Learning Resources

---

# PART 01 — INTRODUCTION

## 1.1 Welcome to Lesson 02

In Lesson 01, we introduced Machine Learning and explored its relationship with Artificial Intelligence, Deep Learning, mathematics, Python, LLMs and RAG.

Now we move into the actual engineering process.

Imagine that a company wants to develop an intelligent application that predicts whether a customer is likely to purchase a product.

Where should we begin?

Should we immediately open Python and train a Random Forest?

No.

Professional Machine Learning engineering begins before model training.

We must understand the problem, investigate available data, determine which variables matter, prepare the dataset, establish an evaluation strategy, train models, compare results and consider how the final system will operate.

This entire process is called the **Machine Learning Workflow**.

## 1.2 The central objective

By the end of this lesson, you should be capable of explaining and implementing the complete workflow of a classical Machine Learning project.

You will learn how to transform:

```text
RAW INFORMATION
       |
       v
DATASET
       |
       v
DATA UNDERSTANDING
       |
       v
DATA PREPARATION
       |
       v
FEATURE ENGINEERING
       |
       v
MODEL TRAINING
       |
       v
MODEL EVALUATION
       |
       v
MODEL OPTIMIZATION
       |
       v
MODEL DEPLOYMENT
       |
       v
PRODUCTION MONITORING
```

This is the foundation of practical Machine Learning engineering.

---

# PART 02 — LEARNING OBJECTIVES

## 2.1 What you will learn

At the end of this lesson, you should be able to:

| Area | Learning objective |
|---|---|
| Problem definition | Translate real problems into ML tasks |
| Data collection | Understand data sources and acquisition |
| Data exploration | Investigate datasets using Pandas |
| Data cleaning | Handle missing, duplicate and invalid values |
| Data transformation | Convert raw data into useful representations |
| Feature engineering | Create meaningful input variables |
| Data splitting | Separate training, validation and testing |
| Model training | Train classical ML algorithms |
| Model evaluation | Calculate appropriate metrics |
| Optimization | Improve models through tuning |
| Pipelines | Build repeatable preprocessing and training workflows |
| Deployment | Understand how models become applications |
| Monitoring | Understand model performance after deployment |

## 2.2 Skills you should develop

By completing the practical exercises, you should be comfortable with:

- Python programming.
- NumPy.
- Pandas.
- Matplotlib.
- Scikit-learn.
- Data preprocessing.
- Statistical analysis.
- Model evaluation.
- Experiment documentation.
- Reusable software architecture.

---

# PART 03 — WHAT IS THE MACHINE LEARNING WORKFLOW?

## 3.1 Definition

The Machine Learning workflow is the organized sequence of activities used to develop, evaluate, deploy and maintain a Machine Learning solution.

It provides a repeatable engineering process.

Rather than randomly experimenting with algorithms, we use a structured methodology.

## 3.2 The complete workflow

```mermaid
flowchart TD
    A["01. PROBLEM DEFINITION"] --> B["02. DATA COLLECTION"]
    B --> C["03. DATA EXPLORATION"]
    C --> D["04. DATA VALIDATION"]
    D --> E["05. DATA CLEANING"]
    E --> F["06. FEATURE ENGINEERING"]
    F --> G["07. DATA SPLITTING"]
    G --> H["08. BASELINE MODEL"]
    H --> I["09. MODEL TRAINING"]
    I --> J["10. MODEL EVALUATION"]
    J --> K{"Performance acceptable?"}
    K -->|No| L["IMPROVE DATA OR MODEL"]
    L --> I
    K -->|Yes| M["11. MODEL DEPLOYMENT"]
    M --> N["12. PRODUCTION MONITORING"]
    N --> O["CONTINUOUS IMPROVEMENT"]
```

## 3.3 Understanding the twelve stages

| Stage | What happens |
|---|---|
| 1 | Define the problem |
| 2 | Acquire relevant data |
| 3 | Explore the dataset |
| 4 | Validate data quality |
| 5 | Clean the dataset |
| 6 | Engineer useful features |
| 7 | Split data appropriately |
| 8 | Establish a baseline |
| 9 | Train candidate models |
| 10 | Evaluate and compare models |
| 11 | Deploy the selected model |
| 12 | Monitor and maintain the system |

**Important engineering principle:** These stages are not always strictly linear. Real ML projects frequently require revisiting earlier decisions.

For example, poor evaluation results may reveal that the original problem definition or dataset needs improvement.

---

# PART 04 — PROBLEM DEFINITION AND BUSINESS UNDERSTANDING

## 4.1 Why problem definition comes first

Before collecting data or writing code, we must understand the problem.

Suppose an online retailer wants to improve its customer experience.

The company has customer information and purchasing records.

Possible objectives include:

1. Predict future purchases.
2. Estimate customer spending.
3. Identify unusual transactions.
4. Group customers into segments.
5. Recommend products.

These are different problems and require different approaches.

## 4.2 Translate business problems into ML tasks

| Business problem | ML formulation |
|---|---|
| Predict house prices | Regression |
| Detect spam emails | Classification |
| Group similar customers | Clustering |
| Identify unusual transactions | Anomaly detection |
| Forecast electricity demand | Time-series forecasting |
| Recommend products | Recommendation |

The correct algorithm depends on the problem.

## 4.3 Define measurable objectives

A useful ML problem definition should answer:

- What are we predicting?
- Who will use the prediction?
- What data is available?
- What is the expected output?
- What evaluation metric matters?
- What are the operational constraints?

### Example: Customer purchase prediction

**Problem:** Predict whether a customer will purchase a product.

**Inputs:**

- Customer age.
- Previous purchases.
- Website visits.
- Time spent browsing.
- Product category.

**Output:**

- 0 = No purchase.
- 1 = Purchase.

**ML task:** Binary classification.

**Possible evaluation metrics:**

- Precision.
- Recall.
- F1-score.
- ROC-AUC.

**Important:** A prediction model can support a business decision, but the final decision should account for operational context and the consequences of incorrect predictions.

---

# PART 05 — IDENTIFYING THE MACHINE LEARNING PROBLEM

## 5.1 Regression

Regression predicts numerical values.

Examples:

- Property prices.
- Sales revenue.
- Delivery duration.
- Energy consumption.

A simplified mathematical model is:

\[
\hat y=f(X)
\]

Where:

- \(X\) represents input features.
- \(f\) represents the learned function.
- \(\hat y\) represents the predicted numerical value.

## 5.2 Classification

Classification predicts a category.

Examples:

- Spam or legitimate.
- Fraudulent or legitimate.
- Positive or negative.
- Product category A, B or C.

A classification model estimates a class or class probability.

## 5.3 Clustering

Clustering groups observations according to their similarity.

Unlike ordinary supervised classification, clustering does not require predefined class labels.

Examples:

- Customer segmentation.
- Grouping similar documents.
- Discovering patterns in sensor readings.

## 5.4 Time-series forecasting

Time-series forecasting estimates future values using observations indexed over time.

Examples:

- Monthly demand.
- Daily electricity consumption.
- Website traffic.
- Inventory requirements.

Time order must be respected when splitting and evaluating time-series data.

## 5.5 Anomaly detection

Anomaly detection identifies observations that differ significantly from expected patterns.

Examples:

- Unusual network activity.
- Unexpected equipment behavior.
- Unusual transaction patterns.

## 5.6 Decision guide

```mermaid
flowchart TD
    A["What is the desired output?"] --> B{"Numerical value?"}
    B -->|Yes| C["Regression"]
    B -->|No| D{"Known category labels?"}
    D -->|Yes| E["Classification"]
    D -->|No| F{"Discover groups?"}
    F -->|Yes| G["Clustering"]
    F -->|No| H{"Find unusual observations?"}
    H -->|Yes| I["Anomaly Detection"]
    H -->|No| J["Investigate Other Approaches"]
```

---

# PART 06 — DATA COLLECTION AND DATA SOURCES

## 6.1 What is data collection?

Data collection is the process of obtaining information required to solve an ML problem.

A model cannot learn meaningful patterns from information that does not represent the problem appropriately.

## 6.2 Common data sources

| Source | Example |
|---|---|
| CSV files | Customer records |
| Excel files | Business reports |
| SQL databases | Transaction history |
| APIs | Weather information |
| Sensors | Temperature measurements |
| Public datasets | Research datasets |
| Images | Computer vision datasets |
| Text documents | Language processing |
| Application logs | System behavior |

## 6.3 Primary and secondary data

**Primary data** is collected directly for a particular purpose.

Examples:

- Surveys.
- Experiments.
- Sensor measurements.

**Secondary data** already exists and is reused for another analysis.

Examples:

- Public research datasets.
- Existing business records.
- Published statistical datasets.

## 6.4 Data collection considerations

Before using a dataset, investigate:

1. Where did the data originate?
2. Who collected it?
3. What does each variable represent?
4. Is the data representative?
5. Is the dataset legally usable?
6. Are there privacy restrictions?
7. Are the labels trustworthy?
8. Is the data recent enough?
9. Are there known collection biases?

Data collection is not simply downloading a CSV file.

It requires understanding where the information came from and whether it is appropriate for the intended use.

---

# PART 07 — UNDERSTANDING STRUCTURED AND UNSTRUCTURED DATA

## 7.1 Structured data

Structured data follows an organized schema.

Example:

| Customer ID | Age | Income | Purchased |
|---|---:|---:|---|
| 101 | 22 | 25000 | 0 |
| 102 | 30 | 45000 | 1 |
| 103 | 42 | 68000 | 1 |

Structured data is commonly stored in:

- Relational databases.
- CSV files.
- Spreadsheets.

## 7.2 Unstructured data

Unstructured data does not naturally follow a simple tabular schema.

Examples:

- Images.
- Audio recordings.
- Videos.
- Documents.
- Free-form text.

## 7.3 Semi-structured data

Semi-structured data has some organizational structure without necessarily following a traditional relational table.

Examples:

- JSON.
- XML.
- Application logs.

### JSON example

```json
{
  "customer_id": 101,
  "name": "Example Customer",
  "purchases": 4,
  "active": true
}
```

## 7.4 Why data type matters

Different data types require different processing techniques.

| Data | Typical processing |
|---|---|
| Numerical | Scaling, imputation |
| Categorical | Encoding |
| Text | Tokenization, embeddings |
| Images | Image preprocessing |
| Time-series | Temporal feature extraction |
| Audio | Signal processing |

This becomes especially important when we later study Deep Learning, LLMs and RAG.

---

# PART 08 — DATASET ANATOMY

## 8.1 What is an observation?

An observation represents one recorded example.

In a customer dataset, one observation might represent one customer.

In a house-price dataset, one observation might represent one property.

## 8.2 What is a feature?

A feature is an input variable used by a Machine Learning model.

Examples:

- Age.
- Income.
- Number of purchases.
- Property size.
- Temperature.

## 8.3 What is a target?

A target is the variable that a supervised learning model attempts to predict.

Example:

| Age | Income | Purchases | Purchased |
|---:|---:|---:|---|
| 22 | 25000 | 2 | 0 |
| 30 | 45000 | 5 | 1 |
| 42 | 68000 | 8 | 1 |

Here:

- Features: Age, Income, Purchases.
- Target: Purchased.

Mathematically:

\[
X=
\begin{bmatrix}
22&25000&2\\
30&45000&5\\
42&68000&8
\end{bmatrix}
\]

\[
y=
\begin{bmatrix}
0\\
1\\
1
\end{bmatrix}
\]

## 8.4 Understanding dataset dimensions

Suppose:

```python
X.shape
```

Returns:

```text
(1000, 5)
```

This means:

- 1,000 observations.
- 5 features.

If:

```python
y.shape
```

Returns:

```text
(1000,)
```

There is one target value for each observation.

---

# PART 09 — DATA EXPLORATION

## 9.1 What is Exploratory Data Analysis?

Exploratory Data Analysis (EDA) is the process of investigating a dataset to understand its characteristics before building a model.

EDA helps us identify:

- Data distributions.
- Missing values.
- Duplicate observations.
- Unusual values.
- Relationships between features.
- Class imbalance.
- Potential data quality problems.

## 9.2 Why EDA matters

Imagine training a model without checking the dataset.

You might discover later that:

- Half the records contain missing values.
- The target is heavily imbalanced.
- A numerical feature contains incorrect values.
- The dataset contains duplicate records.
- The target variable accidentally appears in the input features.

EDA helps us discover such problems early.

## 9.3 First inspection with Pandas

```python
import pandas as pd

df = pd.read_csv("data.csv")

print("FIRST FIVE ROWS")
print(df.head())

print("\nLAST FIVE ROWS")
print(df.tail())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nDATA TYPES")
print(df.dtypes)

print("\nDATASET INFORMATION")
df.info()

print("\nSTATISTICAL SUMMARY")
print(df.describe())
```

## 9.4 Understanding important Pandas methods

| Method | Purpose |
|---|---|
| `head()` | Display first rows |
| `tail()` | Display last rows |
| `shape` | Get dimensions |
| `columns` | Get column names |
| `dtypes` | Inspect data types |
| `info()` | Inspect structure |
| `describe()` | Calculate summary statistics |
| `isnull()` | Identify missing values |
| `duplicated()` | Identify duplicate records |
| `value_counts()` | Count category frequencies |
| `corr()` | Calculate numerical correlations |

---

# PART 10 — EXPLORATORY DATA ANALYSIS VISUALIZATION

## 10.1 Why visualize data?

Numbers provide useful information, but visualizations can reveal patterns that are difficult to recognize in tables.

We will use Matplotlib and Seaborn.

## 10.2 Histogram

A histogram shows the distribution of a numerical variable.

```python
import matplotlib.pyplot as plt
import numpy as np

values = np.random.normal(
    loc=50,
    scale=10,
    size=1000
)

plt.figure(figsize=(9, 5))

plt.hist(
    values,
    bins=30,
    edgecolor="black"
)

plt.title("Distribution of Numerical Values")
plt.xlabel("Value")
plt.ylabel("Frequency")

plt.grid(alpha=0.2)
plt.tight_layout()
plt.show()
```

## 10.3 Scatter plot

A scatter plot helps investigate relationships between two numerical variables.

```python
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6, 7, 8]
scores = [35, 40, 48, 55, 65, 70, 85, 90]

plt.figure(figsize=(9, 5))

plt.scatter(hours, scores)

plt.title("Study Hours vs Scores")
plt.xlabel("Study Hours")
plt.ylabel("Scores")

plt.grid(alpha=0.2)
plt.tight_layout()
plt.show()
```

## 10.4 Correlation heatmap

```python
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "attendance": [50, 55, 60, 65, 75, 80, 90, 95],
    "score": [35, 40, 48, 55, 65, 70, 85, 90]
})

plt.figure(figsize=(8, 6))

sns.heatmap(
    df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.show()
```

### Important statistical warning

Correlation does not prove causation.

Two variables can be correlated without one directly causing the other.

A correlation heatmap is an exploratory tool, not proof of a causal relationship.

---

# PART 11 — DATA QUALITY AND DATA VALIDATION

## 11.1 What is data quality?

Data quality describes how suitable a dataset is for its intended purpose.

Important dimensions include:

- Accuracy.
- Completeness.
- Consistency.
- Validity.
- Uniqueness.
- Timeliness.

## 11.2 Common data problems

| Problem | Example |
|---|---|
| Missing value | Age is empty |
| Duplicate record | Same customer appears twice |
| Invalid value | Age is -10 |
| Inconsistent format | Dates stored differently |
| Wrong data type | Income stored as text |
| Incorrect label | Purchase recorded incorrectly |

## 11.3 Basic validation

```python
import pandas as pd

df = pd.DataFrame({
    "age": [22, 30, -5, 45],
    "income": [25000, 45000, 50000, 70000],
    "purchased": [0, 1, 1, 0]
})

print("Negative ages:")
print(df[df["age"] < 0])

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicates:")
print(df.duplicated().sum())

print("\nInvalid target values:")
print(
    df[~df["purchased"].isin([0, 1])]
)
```

Data validation rules must reflect the meaning of the data. Do not delete an unusual value simply because it looks different.

---

# PART 12 — HANDLING MISSING VALUES

## 12.1 What are missing values?

A missing value occurs when information is unavailable for a particular observation.

Example:

| Age | Income | Purchased |
|---:|---:|---|
| 22 | 25000 | 0 |
| 30 | NaN | 1 |
| NaN | 45000 | 1 |
| 45 | 70000 | 0 |

Missing values may result from:

- Incomplete forms.
- Sensor failures.
- Database errors.
- Data collection problems.
- Information not being applicable.

## 12.2 Common strategies

**Mean imputation**

Replace missing numerical values with the mean.

\[
Mean=\frac{\sum_{i=1}^{n}x_i}{n}
\]

**Median imputation**

Replace missing numerical values with the median.

This can be more robust when numerical data contains extreme values.

**Mode imputation**

Replace missing categorical values with the most frequent category.

**Other strategies**

- Constant-value imputation.
- Missingness indicators.
- More advanced statistical imputation.

## 12.3 Python example

```python
import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, None, 35, 40],
    "income": [20000, 30000, 40000, None, 60000]
})

print("Before:")
print(df)

df["age"] = df["age"].fillna(
    df["age"].median()
)

df["income"] = df["income"].fillna(
    df["income"].median()
)

print("\nAfter:")
print(df)
```

### Important: Prevent data leakage

In a proper ML workflow, imputation values must be learned from training data only.

For example, if you calculate the median using the complete dataset before splitting, information from the test dataset influences preprocessing.

Scikit-learn pipelines help prevent this problem.

---

# PART 13 — HANDLING DUPLICATE RECORDS

## 13.1 What are duplicate records?

Duplicate records are repeated observations that may appear more than once in a dataset.

Example:

| Customer | Age | Income |
|---|---:|---:|
| A | 22 | 25000 |
| B | 30 | 45000 |
| A | 22 | 25000 |

## 13.2 Detect duplicates

```python
import pandas as pd

df = pd.DataFrame({
    "customer": ["A", "B", "A"],
    "age": [22, 30, 22],
    "income": [25000, 45000, 25000]
})

print(df.duplicated())

print("Duplicate count:", df.duplicated().sum())
```

## 13.3 Remove duplicates

```python
df_clean = df.drop_duplicates()

print(df_clean)
```

However, duplicates are not always errors.

Repeated transactions may represent genuine events.

Understand the meaning of each record before removing anything.

---

# PART 14 — UNDERSTANDING OUTLIERS

## 14.1 What is an outlier?

An outlier is an observation that differs substantially from the overall distribution or expected pattern.

Example:

```text
10, 12, 13, 14, 15, 16, 200
```

The value 200 is substantially larger than the other observations.

## 14.2 Interquartile Range

The Interquartile Range (IQR) is:

\[
IQR=Q_3-Q_1
\]

Where:

- \(Q_1\) is the first quartile.
- \(Q_3\) is the third quartile.

A common exploratory rule identifies observations outside:

\[
Lower=Q_1-1.5(IQR)
\]

\[
Upper=Q_3+1.5(IQR)
\]

These are investigation thresholds, not universal rules for deleting data.

## 14.3 Python implementation

```python
import pandas as pd

values = pd.Series([
    10, 12, 13, 14, 15, 16, 200
])

q1 = values.quantile(0.25)
q3 = values.quantile(0.75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = values[
    (values < lower) |
    (values > upper)
]

print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Outliers:")
print(outliers)
```

## 14.4 Engineering decision

When you discover an outlier, investigate:

1. Is it a measurement error?
2. Is it a valid extreme observation?
3. Does it represent a rare but important event?
4. Does the algorithm depend heavily on its magnitude?
5. Would a robust statistical method be more appropriate?

Never automatically remove every outlier.

---

# PART 15 — DATA TRANSFORMATION

## 15.1 What is data transformation?

Data transformation converts information into representations that are more suitable for Machine Learning algorithms.

Examples include:

- Scaling numerical features.
- Encoding categorical variables.
- Converting dates into numerical features.
- Transforming skewed distributions.
- Creating derived variables.

## 15.2 Why transformation matters

Consider:

| Feature | Typical range |
|---|---:|
| Age | 18–80 |
| Annual income | 10,000–500,000 |
| Number of purchases | 0–100 |

Some algorithms are sensitive to differences in feature scales.

Scaling can help those algorithms work more effectively.

---

# PART 16 — CATEGORICAL ENCODING

## 16.1 What is categorical data?

Categorical data represents groups or labels.

Examples:

- Country.
- Department.
- Product type.
- Subscription plan.

Most classical ML algorithms require numerical representations of their inputs.

We therefore use encoding techniques.

## 16.2 One-Hot Encoding

Suppose:

```text
Color
-----
Red
Blue
Green
```

One-Hot Encoding transforms the categories into binary columns.

| Color | Red | Blue | Green |
|---|---:|---:|---:|
| Red | 1 | 0 | 0 |
| Blue | 0 | 1 | 0 |
| Green | 0 | 0 | 1 |

## 16.3 Python implementation

```python
import pandas as pd

df = pd.DataFrame({
    "color": [
        "Red",
        "Blue",
        "Green",
        "Red"
    ]
})

encoded = pd.get_dummies(
    df,
    columns=["color"]
)

print(encoded)
```

## 16.4 Scikit-learn implementation

```python
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(
    handle_unknown="ignore"
)

categories = [
    ["Red"],
    ["Blue"],
    ["Green"],
    ["Red"]
]

encoded = encoder.fit_transform(categories)

print(encoded.toarray())
```

For production systems, the encoder should be fitted using training data and reused consistently for future inputs.

---

# PART 17 — FEATURE SCALING AND NORMALIZATION

## 17.1 What is feature scaling?

Feature scaling transforms numerical features to comparable numerical ranges.

Two common approaches are:

- Standardization.
- Min-Max scaling.

## 17.2 Standardization

Standardization transforms values using:

\[
z=\frac{x-\mu}{\sigma}
\]

Where:

- \(x\) is the original value.
- \(\mu\) is the training mean.
- \(\sigma\) is the training standard deviation.

The resulting training feature has approximately zero mean and unit variance when the standard deviation is nonzero.

### Python

```python
from sklearn.preprocessing import StandardScaler

X = [
    [10, 1000],
    [20, 2000],
    [30, 3000]
]

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print(X_scaled)
```

## 17.3 Min-Max scaling

Min-Max scaling commonly transforms values to a chosen interval, often 0 to 1.

\[
x'=\frac{x-x_{min}}{x_{max}-x_{min}}
\]

### Python

```python
from sklearn.preprocessing import MinMaxScaler

X = [
    [10],
    [20],
    [30],
    [40]
]

scaler = MinMaxScaler()

X_scaled = scaler.fit_transform(X)

print(X_scaled)
```

## 17.4 Which algorithms benefit from scaling?

Scaling is often important for:

- K-Nearest Neighbors.
- Support Vector Machines.
- Logistic Regression.
- Linear models with regularization.
- Neural Networks.
- Distance-based clustering.

Tree-based models generally do not require standard feature scaling.

Always consider the algorithm and data characteristics.

---

# PART 18 — FEATURE ENGINEERING

## 18.1 What is feature engineering?

Feature engineering is the process of creating, transforming or selecting variables that help represent a problem more effectively.

It is one of the most important parts of practical ML engineering.

A model is only as useful as the information represented in its inputs.

## 18.2 Example

Suppose we have:

| Year | Month | Sales |
|---:|---:|---:|
| 2024 | 1 | 100 |
| 2024 | 2 | 120 |
| 2024 | 3 | 150 |

We might derive:

- Quarter.
- Previous month's sales.
- Rolling average.
- Month number.
- Seasonal indicators.

## 18.3 Creating new features

```python
import pandas as pd

df = pd.DataFrame({
    "total_spent": [100, 250, 500],
    "total_orders": [2, 5, 10]
})

df["average_order_value"] = (
    df["total_spent"] /
    df["total_orders"]
)

print(df)
```

## 18.4 Date-based features

```python
import pandas as pd

df = pd.DataFrame({
    "date": [
        "2025-01-10",
        "2025-02-15",
        "2025-03-20"
    ]
})

df["date"] = pd.to_datetime(df["date"])

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["weekday"] = df["date"].dt.dayofweek

print(df)
```

## 18.5 Feature engineering and real-world applications

| Application | Possible feature |
|---|---|
| Fraud detection | Transaction frequency |
| Customer prediction | Days since last purchase |
| Price prediction | Price per square metre |
| Demand forecasting | Previous demand |
| Healthcare research | Derived measurements |
| Recommendation | Historical interaction count |

Feature engineering requires domain understanding, not merely mathematical transformations.

---

# PART 19 — FEATURE SELECTION

## 19.1 What is feature selection?

Feature selection identifies a useful subset of the available input variables.

A dataset might contain 200 features, but not all are relevant to the prediction task.

Feature selection can help:

- Reduce unnecessary complexity.
- Improve interpretability.
- Reduce computational cost.
- Reduce exposure to irrelevant or noisy variables.

## 19.2 Common approaches

**Filter methods**

Use statistical properties to investigate feature relevance.

Examples:

- Correlation analysis.
- Mutual information.
- Statistical tests.

**Wrapper methods**

Evaluate subsets of features using model performance.

Examples:

- Recursive Feature Elimination.

**Embedded methods**

Perform feature selection as part of model training.

Examples:

- L1 regularization.
- Tree-based feature selection.

## 19.3 Python example

```python
from sklearn.datasets import load_iris
from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import f_classif

dataset = load_iris()

X = dataset.data
y = dataset.target

selector = SelectKBest(
    score_func=f_classif,
    k=2
)

X_selected = selector.fit_transform(X, y)

print("Original shape:", X.shape)
print("Selected shape:", X_selected.shape)

print(
    "Selected feature indices:",
    selector.get_support(indices=True)
)
```

Feature selection must be fitted within the training process, not on the full dataset before evaluation.

---

# PART 20 — TRAINING, VALIDATION AND TESTING

## 20.1 Why split the dataset?

A model must be evaluated on examples that were not used to fit its parameters.

Otherwise, we may overestimate its ability to generalize.

## 20.2 Training set

The training set is used to estimate model parameters.

## 20.3 Validation set

The validation set supports:

- Model comparison.
- Hyperparameter selection.
- Threshold selection.
- Other development decisions.

## 20.4 Test set

The test set provides a final estimate of performance after development decisions have been made.

## 20.5 Example split

A common introductory strategy is:

```text
TOTAL DATASET
      |
      v
+---------------------------+
|                           |
| TRAINING       70%        |
|                           |
+---------------------------+
| VALIDATION     15%        |
+---------------------------+
| TESTING        15%        |
+---------------------------+
```

Other splits are appropriate depending on dataset size and problem requirements.

## 20.6 Python implementation

```python
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris

dataset = load_iris()

X = dataset.data
y = dataset.target

X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

X_validation, X_test, y_validation, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)

print("Training:", X_train.shape)
print("Validation:", X_validation.shape)
print("Testing:", X_test.shape)
```

---

# PART 21 — UNDERSTANDING DATA LEAKAGE

## 21.1 What is data leakage?

Data leakage occurs when information that would not legitimately be available during model training or prediction influences the learning or evaluation process.

Leakage can produce misleadingly strong evaluation results.

## 21.2 Example of leakage

Imagine predicting whether a customer will purchase a product.

One feature contains:

`purchase_confirmation_time`

This information may only exist after the purchase has already happened.

If used to predict whether a purchase will happen, it reveals information from the future.

This is a form of target leakage.

## 21.3 Common leakage mistakes

| Mistake | Why it is problematic |
|---|---|
| Scaling before splitting | Test statistics influence preprocessing |
| Imputing before splitting | Test data influences imputation |
| Including future information | Prediction uses unavailable information |
| Using target-derived features | Target information leaks into inputs |
| Tuning repeatedly on test data | Test data becomes part of development |

## 21.4 Correct approach

```text
RAW DATA
   |
   v
TRAIN / TEST SPLIT
   |
   +-------------------+
   |                   |
   v                   v
TRAINING DATA       TEST DATA
   |
   v
FIT PREPROCESSING
   |
   v
TRANSFORM TRAINING DATA
   |
   v
TRAIN MODEL

TEST DATA
   |
   v
APPLY TRAINED PREPROCESSING
   |
   v
GENERATE PREDICTIONS
   |
   v
EVALUATE
```

A Scikit-learn Pipeline makes this process easier to implement correctly.

---

# PART 22 — BUILDING A BASELINE MODEL

## 22.1 What is a baseline?

A baseline is a simple reference approach used to determine whether a more sophisticated model provides meaningful improvement.

Without a baseline, we have no useful starting point for comparing models.

## 22.2 Classification baseline

For a classification problem, a simple baseline might predict the most frequent class.

```python
from sklearn.dummy import DummyClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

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

baseline = DummyClassifier(
    strategy="most_frequent"
)

baseline.fit(X_train, y_train)

predictions = baseline.predict(X_test)

print(
    "Baseline accuracy:",
    accuracy_score(y_test, predictions)
)
```

## 22.3 Regression baseline

```python
from sklearn.dummy import DummyRegressor
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

X, y = make_regression(
    n_samples=500,
    n_features=5,
    noise=20,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

baseline = DummyRegressor(
    strategy="mean"
)

baseline.fit(X_train, y_train)

predictions = baseline.predict(X_test)

print(
    "Baseline MAE:",
    mean_absolute_error(y_test, predictions)
)
```

A sophisticated model should be compared against a relevant baseline, not judged by its complexity.

---

# PART 23 — SELECTING AN ML ALGORITHM

## 23.1 Common classical algorithms

| Algorithm | Typical applications |
|---|---|
| Linear Regression | Numerical prediction |
| Logistic Regression | Classification |
| Decision Tree | Regression and classification |
| Random Forest | Regression and classification |
| K-Nearest Neighbors | Classification and regression |
| Support Vector Machine | Classification and regression |
| K-Means | Clustering |
| Gradient Boosting | Regression and classification |
| Naive Bayes | Classification |

## 23.2 How do we choose?

Consider:

1. Type of problem.
2. Dataset size.
3. Number of features.
4. Data quality.
5. Interpretability requirements.
6. Training time.
7. Prediction latency.
8. Memory requirements.
9. Evaluation metrics.
10. Deployment environment.

There is no universally best algorithm.

## 23.3 A sensible experimentation strategy

Start with:

1. A simple baseline.
2. A simple interpretable model.
3. A stronger candidate.
4. A comparison using appropriate evaluation.
5. Further optimization if justified.

Do not select an algorithm simply because it is popular.

---

# PART 24 — MODEL TRAINING

## 24.1 What is training?

Training is the process through which a Machine Learning algorithm estimates model parameters from training data.

For example, Linear Regression estimates coefficients that minimize a specified objective.

A simplified training process:

```mermaid
flowchart TD
    A["Training Features"] --> B["Learning Algorithm"]
    C["Training Targets"] --> B
    B --> D["Optimization"]
    D --> E["Learned Parameters"]
    E --> F["Trained Model"]
```

## 24.2 The fit method

In Scikit-learn:

```python
model.fit(X_train, y_train)
```

The `fit()` method trains the estimator using the supplied data.

## 24.3 The predict method

```python
predictions = model.predict(X_test)
```

The `predict()` method generates predictions using the fitted model.

## 24.4 Training example

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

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

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Predictions:", predictions)
```

---

# PART 25 — MODEL PARAMETERS AND HYPERPARAMETERS

## 25.1 What are parameters?

Model parameters are values estimated during training.

For example, Linear Regression estimates coefficients and an intercept.

\[
\hat y=w_1x_1+w_2x_2+b
\]

The weights and intercept are learned parameters.

## 25.2 What are hyperparameters?

Hyperparameters are configuration choices specified before or during the model development process.

Examples:

- Number of trees.
- Maximum tree depth.
- Learning rate.
- Regularization strength.
- Number of neighbors.

## 25.3 Comparison

| Model parameter | Hyperparameter |
|---|---|
| Learned from training data | Configured by the engineer |
| Example: regression coefficient | Example: regularization strength |
| Updated during model fitting | Selected through development and tuning |

Understanding this distinction is important when studying optimization.

---

# PART 26 — MODEL EVALUATION

## 26.1 Why evaluation is necessary

Training tells us whether an algorithm can learn from available data.

Evaluation helps us understand whether the trained model performs adequately on unseen observations.

A model can train successfully but still be unsuitable for its intended application.

## 26.2 Evaluation depends on the problem

```mermaid
flowchart TD
    A["MODEL EVALUATION"] --> B["REGRESSION"]
    A --> C["CLASSIFICATION"]
    B --> D["MAE"]
    B --> E["MSE / RMSE"]
    B --> F["R-SQUARED"]
    C --> G["ACCURACY"]
    C --> H["PRECISION / RECALL"]
    C --> I["F1-SCORE"]
    C --> J["ROC-AUC"]
```

---

# PART 27 — REGRESSION EVALUATION METRICS

## 27.1 Mean Absolute Error

MAE measures the average absolute difference between actual and predicted values.

\[
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
\]

Lower MAE is generally better when comparing models on the same target scale and dataset.

## 27.2 Mean Squared Error

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

MSE penalizes larger errors more heavily because errors are squared.

## 27.3 Root Mean Squared Error

\[
RMSE=\sqrt{MSE}
\]

RMSE is expressed in the same units as the target variable.

## 27.4 R-squared

R-squared describes the proportion of target variation explained by the model relative to a mean-prediction baseline.

\[
R^2=1-\frac{SS_{res}}{SS_{tot}}
\]

R-squared can be negative on test data.

A high R-squared does not automatically mean a model is appropriate or free from leakage.

## 27.5 Python implementation

```python
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

actual = np.array([100, 150, 200, 250, 300])

predicted = np.array([110, 145, 190, 260, 290])

mae = mean_absolute_error(actual, predicted)

mse = mean_squared_error(actual, predicted)

rmse = np.sqrt(mse)

r2 = r2_score(actual, predicted)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2:", r2)
```

---

# PART 28 — CLASSIFICATION EVALUATION METRICS

## 28.1 Accuracy

Accuracy is the proportion of correctly classified observations.

\[
Accuracy=\frac{Correct\ Predictions}{Total\ Predictions}
\]

Accuracy is useful in many situations but can be misleading when classes are imbalanced.

## 28.2 Precision

Precision measures the proportion of positive predictions that are correct.

\[
Precision=\frac{TP}{TP+FP}
\]

## 28.3 Recall

Recall measures the proportion of actual positive observations that the model identifies.

\[
Recall=\frac{TP}{TP+FN}
\]

## 28.4 F1-score

The F1-score is the harmonic mean of precision and recall.

\[
F1=2\frac{Precision\times Recall}{Precision+Recall}
\]

## 28.5 Python implementation

```python
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

actual = [1, 0, 1, 1, 0, 0, 1, 0]

predicted = [1, 0, 1, 0, 0, 1, 1, 0]

print(
    "Accuracy:",
    accuracy_score(actual, predicted)
)

print(
    "Precision:",
    precision_score(actual, predicted)
)

print(
    "Recall:",
    recall_score(actual, predicted)
)

print(
    "F1:",
    f1_score(actual, predicted)
)
```

For multiclass problems, you must also choose an appropriate averaging method, such as macro, micro or weighted averaging.

---

# PART 29 — CONFUSION MATRIX

## 29.1 What is a confusion matrix?

A confusion matrix compares actual classification labels with predicted labels.

For binary classification:

| | Predicted Positive | Predicted Negative |
|---|---:|---:|
| Actual Positive | TP | FN |
| Actual Negative | FP | TN |

Where:

- TP: True Positive.
- TN: True Negative.
- FP: False Positive.
- FN: False Negative.

## 29.2 Visualize a confusion matrix

```python
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import confusion_matrix

actual = [1, 0, 1, 1, 0, 0, 1, 0]

predicted = [1, 0, 1, 0, 0, 1, 1, 0]

matrix = confusion_matrix(
    actual,
    predicted
)

plt.figure(figsize=(7, 5))

sns.heatmap(
    matrix,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Negative", "Positive"],
    yticklabels=["Negative", "Positive"]
)

plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.title("Confusion Matrix")

plt.tight_layout()
plt.show()
```

## 29.3 Why this matters

In some applications, false negatives and false positives have very different consequences.

For example, in a medical screening research application, missing a potentially important case may have different consequences from incorrectly flagging a healthy case.

The correct evaluation strategy must reflect the application.

---

# PART 30 — CROSS-VALIDATION

## 30.1 What is cross-validation?

Cross-validation is a technique used to estimate model performance using multiple training and validation partitions.

In K-Fold Cross-Validation:

1. Divide the training dataset into K folds.
2. Train on K-1 folds.
3. Evaluate on the remaining fold.
4. Repeat until every fold has been used for validation.
5. Aggregate the results.

## 30.2 Visual explanation

```mermaid
flowchart TD
    A["TRAINING DATA"] --> B["K-FOLD CROSS-VALIDATION"]
    B --> C["FOLD 1"]
    B --> D["FOLD 2"]
    B --> E["FOLD 3"]
    B --> F["FOLD 4"]
    B --> G["FOLD 5"]
    C --> H["AGGREGATE RESULTS"]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I["PERFORMANCE ESTIMATE"]
```

## 30.3 Python example

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier

dataset = load_iris()

X = dataset.data
y = dataset.target

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

scores = cross_val_score(
    model,
    X,
    y,
    cv=5,
    scoring="accuracy"
)

print("Fold scores:", scores)
print("Mean score:", scores.mean())
print("Standard deviation:", scores.std())
```

Cross-validation must be designed appropriately for the problem.

For grouped observations, time-series data or repeated measurements, ordinary random K-Fold may not be suitable.

---

# PART 31 — HYPERPARAMETER OPTIMIZATION

## 31.1 What is hyperparameter tuning?

Hyperparameter tuning searches for model configurations that improve a selected evaluation objective.

Consider a Random Forest.

Potential hyperparameters include:

- `n_estimators`.
- `max_depth`.
- `min_samples_split`.
- `min_samples_leaf`.

## 31.2 Why tune hyperparameters?

Different configurations can produce different:

- Prediction quality.
- Model complexity.
- Training times.
- Memory requirements.
- Generalization behavior.

## 31.3 Grid Search

Grid Search evaluates a specified set of parameter combinations.

```python
from sklearn.datasets import load_iris

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import GridSearchCV

dataset = load_iris()

X = dataset.data
y = dataset.target

model = RandomForestClassifier(
    random_state=42
)

parameters = {
    "n_estimators": [50, 100],
    "max_depth": [None, 3, 5],
    "min_samples_split": [2, 5]
}

search = GridSearchCV(
    estimator=model,
    param_grid=parameters,
    cv=5,
    scoring="accuracy",
    n_jobs=-1
)

search.fit(X, y)

print("Best parameters:")
print(search.best_params_)

print("Best CV score:")
print(search.best_score_)

best_model = search.best_estimator_
```

For rigorous final evaluation, perform model selection within the training data and reserve a separate test set.

## 31.4 Randomized Search

Randomized Search evaluates a specified number of sampled parameter combinations.

It can be more efficient when the search space is large.

```python
from sklearn.model_selection import RandomizedSearchCV

from sklearn.ensemble import RandomForestClassifier

from sklearn.datasets import load_iris

from scipy.stats import randint

dataset = load_iris()

X = dataset.data
y = dataset.target

model = RandomForestClassifier(
    random_state=42
)

parameters = {
    "n_estimators": randint(50, 300),
    "max_depth": [None, 3, 5, 10],
    "min_samples_split": randint(2, 10)
}

search = RandomizedSearchCV(
    estimator=model,
    param_distributions=parameters,
    n_iter=20,
    cv=5,
    scoring="accuracy",
    random_state=42,
    n_jobs=-1
)

search.fit(X, y)

print("Best parameters:", search.best_params_)
print("Best score:", search.best_score_)
```

---

# PART 32 — OVERFITTING AND UNDERFITTING

## 32.1 Overfitting

Overfitting occurs when a model captures details of the training data that do not generalize adequately to new observations.

Symptoms:

- Excellent training performance.
- Poor validation performance.
- High sensitivity to the training sample.

## 32.2 Underfitting

Underfitting occurs when a model cannot capture important patterns in the data.

Symptoms:

- Poor training performance.
- Poor validation performance.
- Model may be too simple or insufficiently trained.

## 32.3 Generalization

Generalization is the ability of a model to perform adequately on new observations drawn from the intended data distribution.

```mermaid
flowchart TD
    A["MODEL LEARNING"] --> B["UNDERFITTING"]
    A --> C["GOOD GENERALIZATION"]
    A --> D["OVERFITTING"]
    B --> E["Insufficiently captures patterns"]
    C --> F["Learns useful relationships"]
    D --> G["Fits training data too closely"]
```

## 32.4 Possible improvements

| Problem | Potential response |
|---|---|
| Underfitting | Increase model capacity |
| Underfitting | Improve useful features |
| Overfitting | Regularization |
| Overfitting | Reduce model complexity |
| Overfitting | Collect more representative data |
| Overfitting | Use suitable cross-validation |
| Both | Investigate data quality |

---

# PART 33 — BIAS-VARIANCE TRADEOFF

## 33.1 Understanding bias

Bias describes systematic error introduced by assumptions in a learning method.

A model with excessive bias may fail to capture important relationships.

## 33.2 Understanding variance

Variance describes how much a model's predictions or learned behavior change across different training samples.

A model with excessive variance may be overly sensitive to the training data.

## 33.3 The tradeoff

A simplified conceptual relationship is:

\[
Expected\ Error \approx Bias^2+Variance+Noise
\]

This is an introductory conceptual decomposition; the exact formulation depends on the assumptions and evaluation setting.

The goal is to find a model with suitable complexity and generalization behavior.

---

# PART 34 — MODEL INTERPRETATION

## 34.1 Why interpretation matters

A Machine Learning system should not be treated as a mysterious box that produces numbers without explanation.

Engineers often need to investigate:

- Which variables influence predictions?
- Are predictions stable?
- Does the model behave differently across groups?
- Are there suspicious dependencies?
- Does the model rely on inappropriate information?

## 34.2 Feature importance

Tree-based models can provide feature importance estimates.

```python
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import pandas as pd

dataset = load_iris()

X = dataset.data
y = dataset.target

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

importance = pd.DataFrame({
    "feature": dataset.feature_names,
    "importance": model.feature_importances_
})

importance = importance.sort_values(
    "importance",
    ascending=False
)

print(importance)
```

Feature importance has limitations. It does not automatically prove causation or explain every individual prediction.

## 34.3 Advanced interpretability

Later, you can investigate:

- Permutation importance.
- Partial dependence.
- SHAP.
- LIME.
- Counterfactual explanations.

These methods provide different kinds of information and have different assumptions.

---

# PART 35 — MODEL PERSISTENCE

## 35.1 What is model persistence?

Model persistence is the process of saving a trained model so it can be loaded later.

This avoids retraining every time the application starts.

## 35.2 Save a model using Joblib

```python
import joblib

from sklearn.datasets import load_iris

from sklearn.ensemble import RandomForestClassifier

dataset = load_iris()

X = dataset.data
y = dataset.target

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(
    model,
    "trained_model.joblib"
)

print("Model saved successfully.")
```

## 35.3 Load the model

```python
import joblib

model = joblib.load(
    "trained_model.joblib"
)

prediction = model.predict([
    [5.1, 3.5, 1.4, 0.2]
])

print("Prediction:", prediction)
```

### Security note

Only load serialized model files from trusted sources. Pickle-based formats, including Joblib serialization, can execute code during loading.

For reliable deployment, preserve the preprocessing steps, dependency versions and metadata together with the model.

---

# PART 36 — BUILDING A REUSABLE MACHINE LEARNING PIPELINE

## 36.1 What is a pipeline?

A Machine Learning pipeline organizes multiple processing steps into a reusable sequence.

For example:

```text
RAW INPUT
    |
    v
MISSING VALUE IMPUTATION
    |
    v
FEATURE SCALING
    |
    v
MODEL TRAINING
    |
    v
PREDICTION
```

A pipeline makes it easier to ensure that the same transformations are applied during training and prediction.

## 36.2 Why use Scikit-learn Pipelines?

Benefits include:

- Reusable preprocessing.
- Consistent transformations.
- Reduced data leakage risk.
- Easier cross-validation.
- Easier hyperparameter tuning.
- Cleaner project structure.

## 36.3 Basic pipeline

```python
from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression())
])

print(pipeline)
```

## 36.4 Train the pipeline

```python
from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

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

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])

pipeline.fit(X_train, y_train)

predictions = pipeline.predict(X_test)

print("Predictions:", predictions)
```

---

# PART 37 — END-TO-END CLASSIFICATION SYSTEM

## 37.1 Project objective

Build a complete classification system using synthetic customer data.

The model will predict whether a customer purchases a product based on selected customer-related features.

We will implement:

1. Data generation.
2. Data inspection.
3. Train/test splitting.
4. Preprocessing.
5. Model training.
6. Evaluation.
7. Model persistence.

## 37.2 Architecture

```mermaid
flowchart TD
    A["CUSTOMER DATA"] --> B["DATA EXPLORATION"]
    B --> C["TRAIN / TEST SPLIT"]
    C --> D["PREPROCESSING PIPELINE"]
    D --> E["LOGISTIC REGRESSION"]
    E --> F["PREDICTIONS"]
    F --> G["EVALUATION"]
    G --> H["SAVE MODEL"]
```

## 37.3 Complete Python implementation

Create:

`classification_pipeline.py`

```python
import pandas as pd
import numpy as np
import joblib

from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# --------------------------------
# 1. GENERATE SYNTHETIC DATA
# --------------------------------

X, y = make_classification(
    n_samples=1000,
    n_features=6,
    n_informative=4,
    n_redundant=1,
    n_classes=2,
    random_state=42
)

columns = [
    "feature_1",
    "feature_2",
    "feature_3",
    "feature_4",
    "feature_5",
    "feature_6"
]

df = pd.DataFrame(
    X,
    columns=columns
)

df["purchased"] = y

# --------------------------------
# 2. EXPLORE DATA
# --------------------------------

print("DATASET SHAPE")
print(df.shape)

print("\nDATASET INFORMATION")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

# --------------------------------
# 3. SEPARATE FEATURES AND TARGET
# --------------------------------

X = df.drop(
    columns=["purchased"]
)

y = df["purchased"]

# --------------------------------
# 4. SPLIT DATA
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# 5. BUILD PIPELINE
# --------------------------------

pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),
    (
        "scaler",
        StandardScaler()
    ),
    (
        "classifier",
        LogisticRegression(max_iter=1000)
    )
])

# --------------------------------
# 6. TRAIN
# --------------------------------

pipeline.fit(
    X_train,
    y_train
)

# --------------------------------
# 7. PREDICT
# --------------------------------

predictions = pipeline.predict(
    X_test
)

# --------------------------------
# 8. EVALUATE
# --------------------------------

print("\nMODEL EVALUATION")

print(
    "Accuracy:",
    accuracy_score(y_test, predictions)
)

print(
    "Precision:",
    precision_score(y_test, predictions)
)

print(
    "Recall:",
    recall_score(y_test, predictions)
)

print(
    "F1:",
    f1_score(y_test, predictions)
)

print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        predictions
    )
)

print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)

# --------------------------------
# 9. SAVE COMPLETE PIPELINE
# --------------------------------

joblib.dump(
    pipeline,
    "customer_purchase_pipeline.joblib"
)

print("\nPipeline saved successfully.")
```

The dataset is synthetic. It demonstrates the engineering workflow, not real customer purchasing behavior.

---

# PART 38 — END-TO-END REGRESSION SYSTEM

## 38.1 Project objective

Build a numerical prediction system.

We will generate synthetic regression data and train a Random Forest Regressor.

## 38.2 Python implementation

Create:

`regression_pipeline.py`

```python
import joblib
import numpy as np

from sklearn.datasets import make_regression

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# --------------------------------
# 1. CREATE DATA
# --------------------------------

X, y = make_regression(
    n_samples=1000,
    n_features=5,
    noise=15,
    random_state=42
)

# --------------------------------
# 2. SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# --------------------------------
# 3. PIPELINE
# --------------------------------

pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),
    (
        "model",
        RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )
    )
])

# --------------------------------
# 4. TRAIN
# --------------------------------

pipeline.fit(
    X_train,
    y_train
)

# --------------------------------
# 5. PREDICT
# --------------------------------

predictions = pipeline.predict(
    X_test
)

# --------------------------------
# 6. EVALUATE
# --------------------------------

mae = mean_absolute_error(
    y_test,
    predictions
)

mse = mean_squared_error(
    y_test,
    predictions
)

rmse = np.sqrt(mse)

r2 = r2_score(
    y_test,
    predictions
)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2:", r2)

# --------------------------------
# 7. SAVE
# --------------------------------

joblib.dump(
    pipeline,
    "regression_pipeline.joblib"
)

print("Regression pipeline saved.")
```

---

# PART 39 — EXPERIMENT TRACKING

## 39.1 Why track experiments?

Machine Learning involves experimentation.

You might train several models using different:

- Algorithms.
- Features.
- Hyperparameters.
- Datasets.
- Preprocessing strategies.

Without documentation, it becomes difficult to determine which experiment performed best and why.

## 39.2 Example experiment table

| Experiment | Algorithm | Features | Metric | Result |
|---|---|---|---|---|
| EXP-001 | Logistic Regression | All | Accuracy | Record result |
| EXP-002 | Random Forest | All | Accuracy | Record result |
| EXP-003 | SVM | Selected | Accuracy | Record result |
| EXP-004 | Tuned Random Forest | Selected | Accuracy | Record result |

Do not invent results. Run the experiments and record the actual outputs.

## 39.3 Experiment record template

```markdown
# EXPERIMENT RECORD

## Experiment ID
EXP-001

## Objective
What am I testing?

## Dataset
Which dataset did I use?

## Features
Which features were included?

## Preprocessing
What transformations were applied?

## Algorithm
Which algorithm was used?

## Hyperparameters
What configuration was selected?

## Training Details
How was the model trained?

## Evaluation Metrics
Which metrics were calculated?

## Results
What did the model achieve?

## Observations
What did I discover?

## Limitations
What are the weaknesses?

## Next Experiment
What will I investigate next?
```

---

# PART 40 — MODEL DEPLOYMENT FUNDAMENTALS

## 40.1 What is model deployment?

Deployment is the process of making a trained model available to an application or another system.

Training a model locally is only one part of Machine Learning engineering.

A model becomes more useful when other software can access its predictions.

## 40.2 Common deployment approaches

| Approach | Description |
|---|---|
| Batch inference | Generate predictions for groups of records |
| REST API | Provide predictions through HTTP |
| Web application | Integrate predictions into a user interface |
| Background service | Process predictions asynchronously |
| Edge deployment | Run models close to data sources |

## 40.3 Typical deployment architecture

```mermaid
flowchart TD
    A["USER OR APPLICATION"] --> B["API REQUEST"]
    B --> C["INPUT VALIDATION"]
    C --> D["PREPROCESSING"]
    D --> E["TRAINED MODEL"]
    E --> F["PREDICTION"]
    F --> G["RESPONSE"]
    G --> A
```

## 40.4 Deployment responsibilities

A production system should consider:

- Input validation.
- Error handling.
- Logging.
- Authentication.
- Authorization.
- Latency.
- Scalability.
- Model versioning.
- Monitoring.
- Data privacy.

We will study API implementation and deployment in later engineering modules.

---

# PART 41 — MODEL MONITORING

## 41.1 Why monitor deployed models?

Model performance can change after deployment.

A model trained on historical information may become less effective when the real-world environment changes.

Monitoring helps identify such problems.

## 41.2 What should we monitor?

| Area | Example |
|---|---|
| Prediction quality | Accuracy or MAE |
| Latency | Prediction response time |
| Reliability | Error rates |
| Data quality | Missing input values |
| Resource use | CPU and memory |
| Data distribution | Feature distribution changes |
| Business performance | Relevant operational outcomes |

## 41.3 Data drift

Data drift describes changes in the distribution of input data.

Example:

A model trained on customer data from one period may receive substantially different customer characteristics later.

## 41.4 Concept drift

Concept drift describes changes in the relationship between inputs and the target.

For example, customer behavior may change, so patterns that previously predicted purchasing behavior may no longer be reliable.

## 41.5 Monitoring lifecycle

```mermaid
flowchart TD
    A["DEPLOYED MODEL"] --> B["COLLECT PRODUCTION DATA"]
    B --> C["MONITOR INPUT DISTRIBUTIONS"]
    C --> D["MONITOR PREDICTION QUALITY"]
    D --> E{"Performance or data issue?"}
    E -->|No| B
    E -->|Yes| F["INVESTIGATE"]
    F --> G["RETRAIN OR IMPROVE"]
    G --> H["RE-EVALUATE"]
    H --> I["CONTROLLED REDEPLOYMENT"]
    I --> B
```

Retraining should not be automatic merely because a distribution changed. First investigate the cause, operational consequences and evidence that a new model would improve the system.

---

# PART 42 — PROFESSIONAL ML PROJECT STRUCTURE

## 42.1 Why project organization matters

A professional Machine Learning project should be understandable and maintainable.

Avoid putting every operation into one enormous Python file.

Separate data processing, training, evaluation and inference into appropriate modules.

## 42.2 Recommended project architecture

```text
END_TO_END_ML_PROJECT/
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_model_experiments.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data/
│   │   ├── __init__.py
│   │   └── load_data.py
│   │
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   └── transform.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── train.py
│   │   ├── evaluate.py
│   │   └── predict.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── logging_config.py
│
├── models/
│
├── reports/
│   ├── figures/
│   └── evaluation/
│
├── tests/
│   ├── test_preprocessing.py
│   └── test_prediction.py
│
├── configs/
│   └── model_config.json
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 42.3 Requirements file

Example:

```text
numpy
pandas
scipy
scikit-learn
matplotlib
seaborn
joblib
jupyter
```

For reproducible projects, use a tested and appropriately pinned dependency set.

---

# PART 43 — PYTHON LABORATORY 01: DATASET EXPLORATION

## Objective

Learn how to inspect and understand a dataset before training.

Create:

`01_dataset_exploration.py`

```python
import pandas as pd
import numpy as np

data = {
    "age": [20, 25, 30, 35, 40, 45, 50],
    "income": [20000, 25000, 30000, 40000, 50000, 60000, 70000],
    "purchases": [1, 2, 3, 4, 5, 6, 7]
}

df = pd.DataFrame(data)

print("FIRST ROWS")
print(df.head())

print("\nSHAPE")
print(df.shape)

print("\nCOLUMNS")
print(df.columns)

print("\nDATA TYPES")
print(df.dtypes)

print("\nSTATISTICS")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nCORRELATION")
print(df.corr())
```

### Laboratory questions

1. How many observations exist?
2. How many features exist?
3. What is the average income?
4. Which column contains the highest numerical values?
5. What does the correlation matrix tell you?
6. Why should you investigate the dataset before training?

---

# PART 44 — PYTHON LABORATORY 02: DATA CLEANING

## Objective

Practice handling missing values and duplicates.

Create:

`02_data_cleaning.py`

```python
import pandas as pd

data = {
    "age": [20, 25, None, 35, 40, 40],
    "income": [20000, 25000, 30000, None, 50000, 50000],
    "purchased": [0, 1, 0, 1, 1, 1]
}

df = pd.DataFrame(data)

print("ORIGINAL DATA")
print(df)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE COUNT")
print(df.duplicated().sum())

df = df.drop_duplicates()

df["age"] = df["age"].fillna(
    df["age"].median()
)

df["income"] = df["income"].fillna(
    df["income"].median()
)

print("\nCLEANED DATA")
print(df)

print("\nFINAL MISSING VALUES")
print(df.isnull().sum())
```

### Laboratory questions

1. How many missing values existed?
2. How many duplicates existed?
3. Why did we use the median?
4. What are the risks of deleting duplicates?
5. Why should preprocessing be fitted only on training data?

---

# PART 45 — PYTHON LABORATORY 03: FEATURE ENGINEERING

## Objective

Create new variables using existing data.

Create:

`03_feature_engineering.py`

```python
import pandas as pd

data = {
    "total_spent": [100, 250, 500, 800],
    "orders": [2, 5, 10, 8],
    "customer_age": [20, 30, 40, 50]
}

df = pd.DataFrame(data)

df["average_order_value"] = (
    df["total_spent"] / df["orders"]
)

df["age_group"] = pd.cut(
    df["customer_age"],
    bins=[0, 25, 40, 100],
    labels=["Young", "Adult", "Senior"]
)

print(df)
```

### Laboratory questions

1. What is feature engineering?
2. Which variables were created?
3. Why might average order value be useful?
4. Can a feature introduce data leakage?
5. How would you create a feature representing the number of days since a purchase?

---

# PART 46 — PYTHON LABORATORY 04: TRAINING PIPELINE

## Objective

Create a complete classification pipeline.

Create:

`04_training_pipeline.py`

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

dataset = load_breast_cancer()

X = dataset.data
y = dataset.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),
    (
        "scaler",
        StandardScaler()
    ),
    (
        "classifier",
        LogisticRegression(max_iter=2000)
    )
])

pipeline.fit(
    X_train,
    y_train
)

predictions = pipeline.predict(X_test)

print("Predictions:")
print(predictions)

print("Actual:")
print(y_test.to_numpy())
```

This is an educational exercise using a public dataset included in Scikit-learn. It is not a clinical diagnostic tool.

### Laboratory questions

1. What is a Pipeline?
2. Why use an imputer?
3. Why scale the features?
4. Why separate training and testing?
5. What happens when `fit()` is called?
6. Why is the test dataset not used to fit preprocessing?

---

# PART 47 — PYTHON LABORATORY 05: MODEL EVALUATION

## Objective

Calculate and interpret classification evaluation metrics.

Create:

`05_model_evaluation.py`

```python
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

actual = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]

predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]

print(
    "Accuracy:",
    accuracy_score(actual, predicted)
)

print(
    "Precision:",
    precision_score(actual, predicted)
)

print(
    "Recall:",
    recall_score(actual, predicted)
)

print(
    "F1:",
    f1_score(actual, predicted)
)

print("\nConfusion Matrix:")
print(confusion_matrix(actual, predicted))

print("\nClassification Report:")
print(classification_report(actual, predicted))
```

### Laboratory questions

1. What is accuracy?
2. What is precision?
3. What is recall?
4. What is F1-score?
5. What is a false positive?
6. What is a false negative?
7. Why can accuracy be misleading?

---

# PART 48 — PYTHON LABORATORY 06: HYPERPARAMETER TUNING

## Objective

Investigate how different Random Forest configurations influence performance.

Create:

`06_hyperparameter_tuning.py`

```python
from sklearn.datasets import load_iris

from sklearn.model_selection import (
    train_test_split,
    GridSearchCV
)

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.svm import SVC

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

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", SVC())
])

parameters = {
    "model__C": [0.1, 1, 10],
    "model__kernel": ["linear", "rbf"],
    "model__gamma": ["scale", "auto"]
}

search = GridSearchCV(
    pipeline,
    parameters,
    cv=5,
    scoring="accuracy",
    n_jobs=-1
)

search.fit(
    X_train,
    y_train
)

print("Best parameters:")
print(search.best_params_)

print("Best CV score:")
print(search.best_score_)

print("Test score:")
print(search.score(X_test, y_test))
```

### Laboratory questions

1. What is a hyperparameter?
2. What is Grid Search?
3. What does cross-validation do?
4. What does `best_params_` return?
5. Why should the test set remain separate from tuning?

---

# PART 49 — PYTHON LABORATORY 07: MODEL SAVING AND LOADING

## Objective

Learn how to save and reload a trained ML pipeline.

Create:

`07_model_persistence.py`

```python
import joblib

from sklearn.datasets import load_iris

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

dataset = load_iris()

X = dataset.data
y = dataset.target

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])

pipeline.fit(X, y)

joblib.dump(
    pipeline,
    "iris_pipeline.joblib"
)

loaded_pipeline = joblib.load(
    "iris_pipeline.joblib"
)

sample = [[5.1, 3.5, 1.4, 0.2]]

prediction = loaded_pipeline.predict(sample)

print("Prediction:", prediction)

print(
    "Predicted class:",
    dataset.target_names[prediction[0]]
)
```

### Laboratory questions

1. Why save a model?
2. What is Joblib?
3. Why save the complete pipeline?
4. Why must the model file come from a trusted source?
5. What happens if preprocessing is different during inference?

---

# PART 50 — ENGINEERING PROJECT

# 🏗️ PROJECT 01 — END-TO-END MACHINE LEARNING PREDICTION SYSTEM

<details>
<summary><strong>Project specification — expand to view</strong></summary>

## Project objective

Develop a reusable Machine Learning system that accepts structured data, performs preprocessing, trains candidate models, evaluates results and saves the selected pipeline.

## Project requirements

### Phase 1 — Problem definition

- Write the problem statement.
- Identify the target variable.
- Identify input features.
- Determine the ML task.
- Select evaluation metrics.

### Phase 2 — Data preparation

- Load the dataset.
- Inspect data types.
- Investigate missing values.
- Identify duplicates.
- Explore feature distributions.
- Investigate outliers.

### Phase 3 — Data transformation

- Handle missing values.
- Encode categorical features.
- Scale numerical features where appropriate.
- Create meaningful features.
- Separate training and testing data.

### Phase 4 — Model training

Train at least three candidate models.

For a classification project, possible candidates are:

1. Logistic Regression.
2. Random Forest Classifier.
3. Support Vector Classifier.

### Phase 5 — Model evaluation

Calculate appropriate metrics.

For classification:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.

### Phase 6 — Optimization

- Perform cross-validation.
- Tune suitable hyperparameters.
- Compare results.
- Select a model based on evidence.

### Phase 7 — Model persistence

- Save the complete preprocessing and prediction pipeline.
- Save configuration details.
- Record dependencies.
- Document the model.

### Phase 8 — Documentation

Prepare:

- Problem statement.
- Dataset description.
- Data preparation methodology.
- Algorithm comparison.
- Evaluation results.
- Limitations.
- Future improvements.

</details>

## 50.1 Expected project structure

```text
01-END-TO-END-ML-SYSTEM/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_exploration.ipynb
│   ├── 02_cleaning.ipynb
│   └── 03_experiments.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── train.py
│   ├── evaluate.py
│   └── predict.py
│
├── models/
│
├── reports/
│   ├── evaluation.md
│   └── figures/
│
├── tests/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 50.2 Project success criteria

Your project should:

- Run without unexplained errors.
- Use a repeatable preprocessing pipeline.
- Avoid test-set leakage.
- Include an appropriate baseline.
- Train and compare candidate models.
- Report actual evaluation results.
- Save the trained pipeline.
- Load the pipeline successfully.
- Document limitations.
- Include a reproducible execution procedure.

---

# PART 51 — CONNECTION TO DEEP LEARNING

## 51.1 Why the ML workflow matters for Deep Learning

Deep Learning projects follow many of the same engineering principles.

For example:

- Data collection.
- Data exploration.
- Data cleaning.
- Feature and label preparation.
- Training and validation.
- Evaluation.
- Optimization.
- Deployment.
- Monitoring.

However, Deep Learning introduces additional concepts.

| Classical ML | Deep Learning |
|---|---|
| Traditional algorithms | Neural network architectures |
| Often manually engineered features | Often learned representations |
| Usually smaller models | Often larger parameter sets |
| Classical optimization | Gradient-based neural network training |
| Scikit-learn | PyTorch or TensorFlow |

## 51.2 Example Deep Learning workflow

```mermaid
flowchart TD
    A["IMAGE OR TEXT DATA"] --> B["DATA PREPARATION"]
    B --> C["TRAINING DATASET"]
    C --> D["NEURAL NETWORK"]
    D --> E["FORWARD PASS"]
    E --> F["LOSS CALCULATION"]
    F --> G["BACKPROPAGATION"]
    G --> H["OPTIMIZER"]
    H --> I["UPDATED PARAMETERS"]
    I --> D
    D --> J["EVALUATION"]
```

The data and evaluation principles learned here will be useful when we reach neural networks.

---

# PART 52 — CONNECTION TO LLM ENGINEERING

## 52.1 How classical ML supports LLM engineering

Modern LLM applications often combine several specialized components.

Classical Machine Learning concepts remain useful for:

- Classification.
- Ranking.
- Evaluation.
- Anomaly detection.
- Recommendation.
- Predictive analytics.

## 52.2 Example: intelligent document application

Imagine an application that receives technical documents.

A possible architecture:

```mermaid
flowchart TD
    A["DOCUMENT"] --> B["DOCUMENT PROCESSING"]
    B --> C["CLASSIFICATION MODEL"]
    C --> D["DOCUMENT CATEGORY"]
    D --> E["LLM PROCESSING"]
    E --> F["STRUCTURED INFORMATION"]
    F --> G["APPLICATION"]
```

The classification model may identify the document type, while the LLM extracts or summarizes information.

Different components solve different problems.

---

# PART 53 — CONNECTION TO RAG ENGINEERING

## 53.1 Why the workflow matters for RAG

RAG systems also require data engineering.

Before retrieving documents, we must:

- Collect information.
- Inspect document quality.
- Extract content.
- Clean text.
- Split documents.
- Generate embeddings.
- Index representations.
- Evaluate retrieval performance.

## 53.2 RAG data preparation

```mermaid
flowchart TD
    A["DOCUMENT SOURCES"] --> B["INGESTION"]
    B --> C["TEXT EXTRACTION"]
    C --> D["CLEANING"]
    D --> E["CHUNKING"]
    E --> F["EMBEDDING MODEL"]
    F --> G["VECTOR INDEX"]
    G --> H["RETRIEVAL"]
    H --> I["RERANKING"]
    I --> J["LLM GENERATION"]
```

## 53.3 Machine Learning concepts reused in RAG

| Lesson 02 concept | RAG application |
|---|---|
| Data quality | Document quality |
| Data transformation | Text cleaning |
| Feature representation | Embeddings |
| Similarity | Vector retrieval |
| Ranking | Document reranking |
| Evaluation | Retrieval metrics |
| Pipelines | Ingestion pipelines |
| Monitoring | Retrieval quality monitoring |

RAG is an architecture rather than a single ML algorithm.

The quality of its data preparation and retrieval components has a major influence on the final system.

---

# PART 54 — CONNECTION TO AI AGENTS

## 54.1 Machine Learning workflow inside an agent-based system

An AI Agent application may use multiple models and tools.

For example:

```mermaid
flowchart TD
    A["USER REQUEST"] --> B["AGENT CONTROLLER"]
    B --> C["INTENT CLASSIFICATION"]
    C --> D["LLM"]
    D --> E["TOOL SELECTION"]
    E --> F["TOOL EXECUTION"]
    F --> G["RESULT VALIDATION"]
    G --> H["FINAL RESPONSE"]
```

A classification model may identify the request type.

An LLM may interpret the request and select an appropriate tool.

A retrieval system may supply additional knowledge.

The agent controller manages the execution process.

## 54.2 Why this lesson matters for agents

The principles of:

- Input validation.
- Data quality.
- Evaluation.
- Reproducibility.
- Error handling.
- Monitoring.

also matter when building reliable AI agents.

An intelligent application is not reliable merely because its underlying model is powerful.

---

# PART 55 — PROFESSIONAL ENGINEERING PRACTICES

## 55.1 Reproducibility

Every experiment should record:

- Dataset version.
- Python version.
- Library versions.
- Random seed.
- Model configuration.
- Training procedure.
- Evaluation metrics.

## 55.2 Version control

Use Git to track code changes.

```powershell
git status

git add .

git commit -m "Add Month 05 Lesson 02 ML Workflow"
```

Review staged changes before committing.

## 55.3 Configuration management

Avoid hardcoding every experimental setting inside the main program.

Example configuration:

```json
{
  "model": "RandomForestClassifier",
  "n_estimators": 100,
  "max_depth": 5,
  "random_state": 42,
  "test_size": 0.2
}
```

## 55.4 Testing

Test:

- Data loading.
- Input validation.
- Preprocessing.
- Prediction output.
- Model loading.
- API behavior.

## 55.5 Security

Never commit:

- API keys.
- Passwords.
- Private credentials.
- Sensitive customer records.

Only use datasets that you are authorized to access and process.

---

# PART 56 — COMMON ENGINEERING MISTAKES

| Mistake | Professional solution |
|---|---|
| Training before understanding the problem | Define the objective first |
| Ignoring data quality | Perform EDA |
| Using every available feature | Investigate feature relevance |
| Splitting data after preprocessing | Split before fitting transformations |
| Ignoring leakage | Use appropriate pipelines |
| Selecting algorithms randomly | Establish baselines |
| Using only accuracy | Select task-appropriate metrics |
| Tuning on test data | Keep the test set for final evaluation |
| Saving only the model | Preserve preprocessing too |
| Ignoring monitoring | Define a monitoring strategy |
| Reporting unverified results | Record actual experiments |
| Ignoring documentation | Maintain an engineering notebook |

---

# PART 57 — KNOWLEDGE ASSESSMENT

## Section A — Machine Learning Workflow

1. What is a Machine Learning workflow?
2. Why does problem definition come first?
3. What happens during data collection?
4. What is Exploratory Data Analysis?
5. Why is data validation important?
6. What is data preprocessing?
7. Why do ML projects require iterative improvement?

## Section B — Data Engineering

8. What is structured data?
9. What is unstructured data?
10. What is a feature?
11. What is a target?
12. What is a missing value?
13. What is an outlier?
14. What is data duplication?
15. What is One-Hot Encoding?
16. What is Standardization?
17. What is feature engineering?
18. What is feature selection?

## Section C — Model Development

19. Why split datasets?
20. What is a training set?
21. What is a validation set?
22. What is a test set?
23. What is data leakage?
24. What is a baseline model?
25. What happens during training?
26. What is the difference between parameters and hyperparameters?
27. What is cross-validation?
28. What is Grid Search?
29. What is Randomized Search?

## Section D — Evaluation

30. What is MAE?
31. What is MSE?
32. What is RMSE?
33. What is R-squared?
34. What is accuracy?
35. What is precision?
36. What is recall?
37. What is F1-score?
38. What is a confusion matrix?
39. What is overfitting?
40. What is underfitting?
41. What is the bias-variance tradeoff?

## Section E — Production Engineering

42. What is a Machine Learning pipeline?
43. Why use Scikit-learn Pipelines?
44. What is model persistence?
45. What is deployment?
46. Why monitor deployed models?
47. What is data drift?
48. What is concept drift?
49. How does the ML workflow connect to RAG?
50. How can ML support AI agents?

---

# PART 58 — PRACTICAL ASSIGNMENTS

## Assignment 01 — Data Exploration Challenge

Find or create a suitable structured dataset.

Complete:

- Dataset inspection.
- Data type analysis.
- Missing-value investigation.
- Duplicate investigation.
- Statistical summary.
- At least three visualizations.
- A written EDA report.

## Assignment 02 — Data Cleaning Challenge

Create a Python program that:

1. Loads a dataset.
2. Identifies missing values.
3. Investigates duplicates.
4. Validates numerical ranges.
5. Handles appropriate missing values.
6. Produces a cleaned dataset.
7. Documents every transformation.

## Assignment 03 — Feature Engineering Challenge

Create at least five meaningful features from an existing dataset.

Explain:

- What each feature represents.
- Why it might be useful.
- How it is calculated.
- Whether it could introduce leakage.

## Assignment 04 — Model Comparison Challenge

Train at least three different algorithms.

Compare them using:

- An appropriate baseline.
- Cross-validation.
- Suitable evaluation metrics.
- Training time.
- Model complexity.

Document the actual results.

## Assignment 05 — End-to-End Pipeline Challenge

Build a reusable Scikit-learn Pipeline.

Requirements:

- Preprocessing.
- Model training.
- Evaluation.
- Hyperparameter tuning.
- Model saving.
- Model loading.
- Prediction testing.

---

# PART 59 — SIX-DAY PRACTICAL STUDY SCHEDULE

| Day | Topic | Practical work |
|---|---|---|
| Day 1 | Problem definition and workflow | Define an ML problem |
| Day 2 | Data collection and EDA | Inspect datasets |
| Day 3 | Cleaning and transformation | Missing values, encoding, scaling |
| Day 4 | Feature engineering and splitting | Build preprocessing |
| Day 5 | Training and evaluation | Train and compare models |
| Day 6 | Pipelines and deployment | Save and test a complete pipeline |

You can spend additional days on the engineering project and assessment.

## Recommended daily study cycle

```mermaid
flowchart TD
    A["30 MINUTES THEORY"] --> B["30 MINUTES MATHEMATICS"]
    B --> C["60 MINUTES PYTHON"]
    C --> D["30 MINUTES EXPERIMENT"]
    D --> E["30 MINUTES DOCUMENTATION"]
    E --> F["SELF-ASSESSMENT"]
```

These are suggested study blocks, not strict requirements.

---

# PART 60 — FINAL ENGINEERING CHECKLIST

Before considering Lesson 02 complete, verify your understanding.

### Theory

- [ ] Understand the complete ML lifecycle.
- [ ] Understand problem definition.
- [ ] Understand regression and classification tasks.
- [ ] Understand structured and unstructured data.
- [ ] Understand features and targets.
- [ ] Understand EDA.
- [ ] Understand data quality.

### Data preparation

- [ ] Inspect a dataset using Pandas.
- [ ] Identify missing values.
- [ ] Investigate duplicate records.
- [ ] Understand outlier detection.
- [ ] Understand categorical encoding.
- [ ] Understand feature scaling.
- [ ] Understand feature engineering.
- [ ] Understand feature selection.

### Model development

- [ ] Understand training and testing.
- [ ] Understand validation.
- [ ] Understand data leakage.
- [ ] Establish a baseline model.
- [ ] Train a classification model.
- [ ] Train a regression model.
- [ ] Understand cross-validation.
- [ ] Understand hyperparameter tuning.

### Evaluation

- [ ] Calculate MAE.
- [ ] Calculate MSE.
- [ ] Calculate RMSE.
- [ ] Interpret R-squared.
- [ ] Calculate accuracy.
- [ ] Calculate precision.
- [ ] Calculate recall.
- [ ] Calculate F1-score.
- [ ] Interpret a confusion matrix.

### Engineering

- [ ] Build a reusable Pipeline.
- [ ] Save a trained model.
- [ ] Load a trained model.
- [ ] Document an experiment.
- [ ] Organize an ML project.
- [ ] Understand deployment.
- [ ] Understand monitoring.

### Final project

- [ ] Complete the End-to-End ML Prediction System.
- [ ] Document the architecture.
- [ ] Record actual evaluation results.
- [ ] Test model persistence.
- [ ] Explain the limitations.
- [ ] Publish the project in your repository.

---

# PART 61 — LESSON SUMMARY

## What have we accomplished?

Lesson 02 introduced the complete Machine Learning engineering lifecycle.

We started with a problem and followed the process through data collection, exploration, preparation, feature engineering, model training, evaluation, optimization and deployment.

The most important engineering principles are:

1. Understand the problem before choosing an algorithm.
2. Investigate data before training.
3. Clean and validate data carefully.
4. Engineer meaningful features.
5. Separate training and evaluation data correctly.
6. Prevent data leakage.
7. Establish a baseline.
8. Evaluate models using appropriate metrics.
9. Use cross-validation and tuning carefully.
10. Build reusable preprocessing pipelines.
11. Preserve trained models safely.
12. Monitor production systems.

## The complete Machine Learning engineering architecture

```mermaid
flowchart TD
    A["PROBLEM UNDERSTANDING"] --> B["DATA ENGINEERING"]
    B --> C["EXPLORATORY ANALYSIS"]
    C --> D["FEATURE ENGINEERING"]
    D --> E["MODEL DEVELOPMENT"]
    E --> F["MODEL EVALUATION"]
    F --> G["MODEL OPTIMIZATION"]
    G --> H["MODEL PERSISTENCE"]
    H --> I["DEPLOYMENT"]
    I --> J["MONITORING"]
    J --> K["CONTINUOUS IMPROVEMENT"]
    K --> A
```

This is the process you will repeatedly apply throughout your AI engineering career.

---

# PART 62 — REFERENCES AND PROFESSIONAL LEARNING RESOURCES

Use official documentation and structured learning resources.

| Resource | What to study |
|---|---|
| [Scikit-learn](https://scikit-learn.org/stable/) | ML algorithms, pipelines and evaluation |
| [Pandas](https://pandas.pydata.org/docs/) | Data preparation and exploration |
| [NumPy](https://numpy.org/doc/) | Numerical computing |
| [Matplotlib](https://matplotlib.org/stable/) | Visualization |
| [Seaborn](https://seaborn.pydata.org/) | Statistical visualization |
| [Google ML Crash Course](https://developers.google.com/machine-learning/crash-course) | ML fundamentals |
| [PyTorch](https://pytorch.org/docs/stable/) | Deep Learning |
| [MLflow](https://mlflow.org/docs/latest/) | Experiment tracking and ML lifecycle |
| [Kaggle](https://www.kaggle.com/) | Datasets and practical competitions |

## Recommended study order

1. Finish the theory.
2. Complete the Python laboratories.
3. Read the relevant Scikit-learn documentation.
4. Build the end-to-end project.
5. Record the results.
6. Explain the entire workflow without referring to the lesson.

---

# 🎓 FINAL MESSAGE — THINK LIKE A MACHINE LEARNING ENGINEER

A Machine Learning engineer does not simply open Python, select an algorithm and hope for a good prediction.

A professional engineer understands the problem, investigates the data, makes justified decisions, implements a reproducible process, evaluates evidence and considers how the solution behaves after deployment.

That is the mindset we are developing.

**Remember these three principles:**

> DATA QUALITY BEFORE MODEL COMPLEXITY.

> EVALUATION BEFORE CONFIDENCE.

> ENGINEERING BEFORE DEPLOYMENT.

---

<p align="center">

## AI SYSTEMS ENGINEERING — MONTH 05

### MACHINE LEARNING ENGINEERING

**UNDERSTAND · EXPERIMENT · IMPLEMENT · EVALUATE · BUILD**

*From raw data to intelligent systems.*

</p>

---

**NEXT LESSON — LESSON 03**

# DATA PREPROCESSING, DATA CLEANING AND FEATURE ENGINEERING

We will go deeper into missing values, categorical encoding, scaling, outlier analysis, feature creation, transformation pipelines and professional data preparation techniques.

**The objective: Become capable of transforming messy real-world datasets into reliable inputs for Machine Learning systems.**