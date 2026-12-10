# 🧠 LESSON 03 — DATA PREPROCESSING, DATA CLEANING AND FEATURE ENGINEERING

<p align="center">

![Month](https://img.shields.io/badge/MONTH-05-blue?style=for-the-badge)
![Lesson](https://img.shields.io/badge/LESSON-03-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/PANDAS-DATA_ENGINEERING-150458?style=for-the-badge&logo=pandas)
![NumPy](https://img.shields.io/badge/NUMPY-NUMERICAL_COMPUTING-013243?style=for-the-badge&logo=numpy)
![Status](https://img.shields.io/badge/STATUS-IN_PROGRESS-16A34A?style=for-the-badge)

</p>

<p align="center">

## BUILDING HIGH-QUALITY DATA FOR INTELLIGENT SYSTEMS

### From Messy Raw Data to Reliable Machine Learning Features

**14-MONTH PROFESSIONAL AI SYSTEMS ENGINEERING PROGRAMME**

</p>

<p align="center">

**INSPECT · CLEAN · VALIDATE · TRANSFORM · ENCODE · SCALE · ENGINEER · OPTIMIZE**

</p>

<p align="center">

*The quality of a Machine Learning system begins with the quality of its data.*

</p>

---

# 📚 TABLE OF CONTENTS

1. Introduction
2. Learning Objectives
3. Understanding Data Preprocessing
4. Why Data Quality Matters
5. Understanding Real-World Messy Data
6. Setting Up the Python Environment
7. Loading Different Data Formats
8. Data Inspection and Profiling
9. Understanding Data Types
10. Missing Data Fundamentals
11. Detecting Missing Values
12. Missing Data Patterns
13. Mean Imputation
14. Median Imputation
15. Mode Imputation
16. Constant Imputation
17. Advanced Imputation
18. Missingness Indicators
19. Duplicate Data Management
20. Data Validation
21. Handling Invalid Values
22. Outlier Detection
23. Z-Score Method
24. IQR Method
25. Outlier Visualization
26. Outlier Treatment
27. Categorical Data Processing
28. Nominal and Ordinal Variables
29. Label Encoding
30. Ordinal Encoding
31. One-Hot Encoding
32. Frequency Encoding
33. Handling Unknown Categories
34. Numerical Feature Transformation
35. Standardization
36. Min-Max Normalization
37. Robust Scaling
38. Log Transformation
39. Power Transformation
40. Distribution Analysis
41. Skewness and Kurtosis
42. Feature Engineering Fundamentals
43. Mathematical Feature Creation
44. Date and Time Feature Engineering
45. Text Feature Engineering
46. Interaction Features
47. Aggregation Features
48. Feature Selection
49. Correlation Analysis
50. Mutual Information
51. Recursive Feature Elimination
52. Handling Multicollinearity
53. Train-Test Preprocessing Strategy
54. Understanding Data Leakage
55. Scikit-learn Pipelines
56. ColumnTransformer
57. Custom Transformers
58. Reusable Preprocessing Architecture
59. Preprocessing for Classification
60. Preprocessing for Regression
61. Preprocessing for Deep Learning
62. Preprocessing for LLM and RAG Systems
63. Data Versioning and Reproducibility
64. Python Laboratory 01 — Data Profiling
65. Python Laboratory 02 — Missing Data
66. Python Laboratory 03 — Outlier Analysis
67. Python Laboratory 04 — Categorical Encoding
68. Python Laboratory 05 — Numerical Scaling
69. Python Laboratory 06 — Feature Engineering
70. Python Laboratory 07 — Complete Preprocessing Pipeline
71. Engineering Project
72. Common Data Preprocessing Mistakes
73. Professional Engineering Practices
74. Knowledge Assessment
75. Practical Assignments
76. Seven-Day Study Schedule
77. Final Engineering Checklist
78. Lesson Summary
79. Learning Resources

---

# PART 01 — INTRODUCTION

## 1.1 Welcome to Lesson 03

Welcome to another important stage of Machine Learning engineering.

In Lesson 01, we studied Artificial Intelligence, Machine Learning, Deep Learning, neural networks and their mathematical foundations.

In Lesson 02, we explored the complete Machine Learning workflow.

Now we are going to concentrate on one of the most important stages of that workflow:

**DATA PREPROCESSING.**

Imagine that a company gives you a dataset containing 100,000 customer records.

You open the file and discover:

- Some customers have missing ages.
- Some income values are stored as text.
- Some records are duplicated.
- Some dates use different formats.
- Some categories are inconsistent.
- Some numerical values are extremely unusual.
- Some features contain irrelevant information.
- Some columns cannot be understood by a Machine Learning algorithm without transformation.

Would you immediately train a model?

No.

You first need to investigate, clean, validate and transform the information.

This is what we are learning today.

## 1.2 The central engineering objective

Our objective is to transform raw information into a reliable dataset that can be used by Machine Learning algorithms.

```text
              RAW DATA
                  |
                  v
        DATA INSPECTION
                  |
                  v
        DATA QUALITY CHECKS
                  |
                  v
        MISSING VALUE ANALYSIS
                  |
                  v
        DUPLICATE MANAGEMENT
                  |
                  v
        OUTLIER INVESTIGATION
                  |
                  v
        CATEGORICAL ENCODING
                  |
                  v
        NUMERICAL TRANSFORMATION
                  |
                  v
        FEATURE ENGINEERING
                  |
                  v
        FEATURE VALIDATION
                  |
                  v
       MACHINE LEARNING READY DATA
```

The output is not simply a clean CSV file.

It is a dataset with documented transformations, appropriate feature representations and a reproducible preparation process.

---

# PART 02 — LEARNING OBJECTIVES

## 2.1 What you will learn

| Category | Learning objective |
|---|---|
| Data inspection | Understand dataset structure |
| Data quality | Identify inaccurate and inconsistent records |
| Missing values | Detect and handle incomplete information |
| Duplicates | Identify repeated observations |
| Outliers | Investigate extreme numerical observations |
| Encoding | Transform categorical variables |
| Scaling | Transform numerical feature ranges |
| Distribution | Understand skewness and transformations |
| Feature engineering | Create useful variables |
| Feature selection | Identify useful input features |
| Pipelines | Build reusable preprocessing systems |
| Validation | Prevent invalid transformations |
| Reproducibility | Preserve consistent preprocessing |

## 2.2 Technical skills

By the end of the lesson, you should be able to use:

- Python.
- NumPy.
- Pandas.
- Matplotlib.
- Seaborn.
- Scikit-learn.
- SimpleImputer.
- KNNImputer.
- StandardScaler.
- MinMaxScaler.
- RobustScaler.
- OneHotEncoder.
- OrdinalEncoder.
- FunctionTransformer.
- Pipeline.
- ColumnTransformer.
- SelectKBest.
- RFE.

## 2.3 What you should build

You will build a complete preprocessing system that:

1. Accepts raw structured data.
2. Inspects the dataset.
3. Validates important columns.
4. Handles missing numerical values.
5. Handles missing categorical values.
6. Encodes categorical variables.
7. Scales numerical variables.
8. Creates additional features.
9. Produces a reusable transformation pipeline.
10. Saves the fitted preprocessing system.

---

# PART 03 — UNDERSTANDING DATA PREPROCESSING

## 3.1 What is data preprocessing?

Data preprocessing is the process of transforming raw data into a suitable representation for analysis and Machine Learning.

Raw data is not always suitable for direct model training.

For example:

| Age | Income | Country | Purchased |
|---:|---:|---|---|
| 20 | 25000 | Kenya | 1 |
| 25 | NaN | Uganda | 0 |
| 30 | 45000 | Tanzania | 1 |
| 35 | 50000 | Kenya | 1 |
| NaN | 60000 | Rwanda | 0 |

Problems include:

- Missing age.
- Missing income.
- Country is categorical.
- Numerical features have different scales.

We need to prepare this dataset before using algorithms that require complete numerical inputs.

## 3.2 Main preprocessing operations

| Operation | Purpose |
|---|---|
| Cleaning | Correct or manage data quality problems |
| Imputation | Handle missing values |
| Deduplication | Manage repeated records |
| Validation | Check data against rules |
| Encoding | Convert categories into numerical representations |
| Scaling | Adjust numerical feature ranges |
| Transformation | Change numerical distributions |
| Feature engineering | Create meaningful features |
| Feature selection | Select useful features |

## 3.3 Preprocessing architecture

```mermaid
flowchart TD
    A["RAW DATA"] --> B["INSPECTION"]
    B --> C["DATA CLEANING"]
    C --> D["MISSING VALUE HANDLING"]
    D --> E["OUTLIER INVESTIGATION"]
    E --> F["CATEGORICAL ENCODING"]
    F --> G["NUMERICAL SCALING"]
    G --> H["FEATURE ENGINEERING"]
    H --> I["FEATURE VALIDATION"]
    I --> J["READY FOR MODEL TRAINING"]
```

Remember: preprocessing operations depend on the problem and the algorithm. Not every dataset needs every transformation.

---

# PART 04 — WHY DATA QUALITY MATTERS

## 4.1 The relationship between data quality and model quality

Machine Learning algorithms learn patterns from examples.

If those examples contain incorrect, incomplete or misleading information, the model may learn inappropriate relationships.

Consider a model that predicts property prices.

Suppose the dataset contains:

| Property | Area | Bedrooms | Price |
|---|---:|---:|---:|
| A | 100 | 2 | 100000 |
| B | 120 | 3 | 120000 |
| C | 150 | 4 | 150000 |
| D | -500 | 3 | 130000 |

Property D contains an invalid area measurement.

If we blindly use this information, it can distort the learning process.

## 4.2 The data quality dimensions

**Accuracy**

Does the information correctly represent the real-world observation?

**Completeness**

Are the required values available?

**Consistency**

Are values represented using consistent formats and definitions?

**Validity**

Do values follow the expected rules?

**Uniqueness**

Are records duplicated when they should be unique?

**Timeliness**

Is the information sufficiently current for its intended use?

## 4.3 Data quality investigation

```python
import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, 30, -5, 40],
    "income": [20000, 30000, 40000, 50000, 60000],
    "country": [
        "Kenya",
        "Uganda",
        "Kenya",
        "Tanzania",
        "Kenya"
    ]
})

print("DATASET")
print(df)

print("\nMISSING VALUES")
print(df.isna().sum())

print("\nDUPLICATES")
print(df.duplicated().sum())

print("\nINVALID AGES")
print(df[df["age"] < 0])

print("\nSTATISTICS")
print(df.describe())
```

---

# PART 05 — UNDERSTANDING REAL-WORLD MESSY DATA

## 5.1 Example of inconsistent information

Imagine receiving this customer dataset:

```text
customer_id,age,income,country,purchased
101,22,25000,Kenya,Yes
102,,30000,kenya,No
103,30,N/A,UGANDA,Yes
104,35,50000,Uganda,Yes
105,-5,60000,Tanzania,No
106,40,60000,Tanzania,No
106,40,60000,Tanzania,No
```

This dataset contains:

1. Missing age.
2. Missing income.
3. Inconsistent country capitalization.
4. Invalid age.
5. Duplicate records.
6. A categorical target.

A professional engineer should identify each issue before applying transformations.

## 5.2 Load and investigate the data

```python
import pandas as pd

df = pd.read_csv(
    "customer_data.csv"
)

print(df.head(10))

print("\nSHAPE")
print(df.shape)

print("\nCOLUMNS")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isna().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())
```

## 5.3 Why investigation comes first

Cleaning without understanding the dataset can destroy valuable information.

For example:

- Two identical transaction rows might represent separate genuine purchases.
- An unusually high income might be legitimate.
- A missing value might mean that a question was not applicable.
- An unusual category might represent a new customer segment.

Never assume that every unusual value is an error.

---

# PART 06 — SETTING UP THE PYTHON ENVIRONMENT

## 6.1 Recommended libraries

Create:

`requirements.txt`

```text
numpy
pandas
scipy
scikit-learn
matplotlib
seaborn
jupyter
joblib
```

## 6.2 Install dependencies

Open PowerShell:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

pip install -r requirements.txt
```

If PowerShell blocks environment activation, you can use the Python executable inside the virtual environment directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 6.3 Verify installation

```python
import numpy
import pandas
import sklearn
import matplotlib
import seaborn

print("NumPy:", numpy.__version__)
print("Pandas:", pandas.__version__)
print("Scikit-learn:", sklearn.__version__)
print("Matplotlib:", matplotlib.__version__)
print("Seaborn:", seaborn.__version__)

print("\nEnvironment verified.")
```

---

# PART 07 — LOADING DIFFERENT DATA FORMATS

## 7.1 CSV files

CSV is one of the most common formats used in ML projects.

```python
import pandas as pd

df = pd.read_csv(
    "dataset.csv"
)

print(df.head())
```

## 7.2 Excel files

```python
import pandas as pd

df = pd.read_excel(
    "dataset.xlsx",
    sheet_name="Sheet1"
)

print(df.head())
```

## 7.3 JSON files

```python
import pandas as pd

df = pd.read_json(
    "dataset.json"
)

print(df.head())
```

## 7.4 Parquet files

Parquet is a columnar storage format frequently used in data engineering.

```python
import pandas as pd

df = pd.read_parquet(
    "dataset.parquet"
)

print(df.head())
```

## 7.5 SQL databases

```python
import sqlite3
import pandas as pd

connection = sqlite3.connect(
    "company.db"
)

query = """
SELECT *
FROM customers
"""

df = pd.read_sql_query(
    query,
    connection
)

print(df.head())

connection.close()
```

## 7.6 Important engineering considerations

When loading data, investigate:

- Character encoding.
- Column names.
- Delimiters.
- Date formats.
- Missing-value representations.
- Numeric formats.
- File size.
- Schema consistency.

For large datasets, reading the entire file into memory may not be appropriate. Consider chunked loading or database-side processing.

---

# PART 08 — DATA INSPECTION AND PROFILING

## 8.1 What is data profiling?

Data profiling is the systematic examination of dataset structure, distributions, completeness and quality.

It provides an overview of the dataset before deeper preprocessing.

## 8.2 Important Pandas methods

| Method | Function |
|---|---|
| `head()` | First rows |
| `tail()` | Last rows |
| `shape` | Number of rows and columns |
| `info()` | Data types and non-null counts |
| `describe()` | Statistical summary |
| `isna()` | Missing-value detection |
| `nunique()` | Unique values |
| `value_counts()` | Category frequencies |
| `duplicated()` | Duplicate detection |
| `memory_usage()` | Memory consumption |

## 8.3 Build a reusable profiling function

```python
import pandas as pd

def profile_dataset(df):

    print("=" * 60)
    print("DATASET PROFILE")
    print("=" * 60)

    print("\nSHAPE")
    print(df.shape)

    print("\nCOLUMN INFORMATION")
    print(df.info())

    print("\nDATA TYPES")
    print(df.dtypes)

    print("\nMISSING VALUES")
    print(df.isna().sum())

    print("\nMISSING PERCENTAGE")
    print(
        df.isna().mean() * 100
    )

    print("\nDUPLICATES")
    print(df.duplicated().sum())

    print("\nUNIQUE VALUES")
    print(df.nunique())

    print("\nSTATISTICAL SUMMARY")
    print(df.describe(include="all"))

    print("\nMEMORY USAGE")
    print(df.memory_usage(deep=True).sum())

    print("=" * 60)


data = pd.DataFrame({
    "age": [20, 25, 30, 35, 40],
    "income": [20000, 30000, 40000, 50000, 60000],
    "country": [
        "Kenya",
        "Uganda",
        "Kenya",
        "Tanzania",
        "Uganda"
    ]
})

profile_dataset(data)
```

## 8.4 Understanding missing percentages

A column containing 2 missing values out of 100 records has:

\[
Missing\ Percentage=
\frac{2}{100}\times100=2\%
\]

Python:

```python
missing_percentage = (
    df.isna().mean() * 100
)

print(missing_percentage)
```

This helps prioritize data quality investigations.

---

# PART 09 — UNDERSTANDING DATA TYPES

## 9.1 Numerical data

Numerical data represents measurable quantities.

Examples:

- Age.
- Income.
- Temperature.
- Weight.
- Distance.

Numerical data may be continuous or discrete.

## 9.2 Categorical data

Categorical data represents groups.

Examples:

- Country.
- Department.
- Product category.
- Subscription type.

## 9.3 Boolean data

Boolean data represents two logical states.

```python
is_active = True

has_purchased = False
```

## 9.4 Date and time data

Dates represent temporal information.

```python
import pandas as pd

df = pd.DataFrame({
    "date": [
        "2025-01-01",
        "2025-02-01",
        "2025-03-01"
    ]
})

df["date"] = pd.to_datetime(
    df["date"]
)

print(df.dtypes)
```

## 9.5 Inspect data types

```python
print(df.dtypes)

for column in df.columns:

    print(
        column,
        df[column].dtype,
        df[column].nunique()
    )
```

A column stored as `object` might contain strings, mixed types or incorrectly parsed numerical values.

Investigate before converting.

---

# PART 10 — MISSING DATA FUNDAMENTALS

## 10.1 What is missing data?

Missing data occurs when information is unavailable for an observation.

Example:

| Customer | Age | Income |
|---|---:|---:|
| A | 20 | 25000 |
| B | NaN | 30000 |
| C | 30 | NaN |
| D | 35 | 50000 |

Missing values are often represented by:

- `NaN`.
- `None`.
- `NaT`.
- Empty fields.
- Specific text placeholders.

## 10.2 Why does missing data occur?

Possible reasons include:

1. Incomplete forms.
2. Sensor malfunction.
3. Database problems.
4. Data migration.
5. Optional questions.
6. Measurement errors.
7. Information not being applicable.

## 10.3 Three important missingness mechanisms

### MCAR — Missing Completely At Random

The probability of a value being missing is unrelated to observed or unobserved data.

### MAR — Missing At Random

Missingness depends on observed information.

### MNAR — Missing Not At Random

Missingness depends on the missing value itself or other unobserved information.

These distinctions matter because different missingness mechanisms can introduce different statistical biases.

## 10.4 Detect missing values

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "age": [20, 25, np.nan, 35],
    "income": [20000, np.nan, 40000, 50000],
    "country": [
        "Kenya",
        None,
        "Uganda",
        "Tanzania"
    ]
})

print(df.isna())

print("\nTotal missing values:")

print(df.isna().sum())

print("\nTotal missing cells:")

print(df.isna().sum().sum())
```

## 10.5 Calculate missing percentages

```python
missing_count = df.isna().sum()

missing_percentage = (
    df.isna().mean() * 100
)

missing_report = pd.DataFrame({
    "missing_count": missing_count,
    "missing_percentage": missing_percentage
})

print(missing_report)
```

---

# PART 11 — MISSING DATA VISUALIZATION

## 11.1 Why visualize missing values?

Visualization helps identify which variables have incomplete information.

```python
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10, 6))

sns.heatmap(
    df.isna(),
    cbar=False,
    cmap="viridis"
)

plt.title("Missing Data Pattern")

plt.xlabel("Features")
plt.ylabel("Observations")

plt.tight_layout()
plt.show()
```

## 11.2 Missing-value bar chart

```python
missing = df.isna().sum()

missing = missing[missing > 0]

plt.figure(figsize=(8, 5))

missing.plot(
    kind="bar"
)

plt.title("Missing Values Per Feature")

plt.xlabel("Feature")
plt.ylabel("Missing Count")

plt.tight_layout()
plt.show()
```

## 11.3 Engineering interpretation

A missing-value visualization does not automatically tell you why data is missing.

You need domain understanding and, where possible, investigation of the data collection process.

---

# PART 12 — MEAN IMPUTATION

## 12.1 What is mean imputation?

Mean imputation replaces missing numerical values with the arithmetic mean of observed values.

\[
\mu=\frac{1}{n}\sum_{i=1}^{n}x_i
\]

Example:

```text
10, 20, NaN, 30, 40
```

The mean is:

\[
Mean=\frac{10+20+30+40}{4}=25
\]

The resulting values become:

```text
10, 20, 25, 30, 40
```

## 12.2 Pandas implementation

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "age": [20, 25, np.nan, 35, 40]
})

mean_value = df["age"].mean()

df["age"] = df["age"].fillna(
    mean_value
)

print(df)
```

## 12.3 Scikit-learn implementation

```python
import numpy as np

from sklearn.impute import SimpleImputer

X = np.array([
    [20],
    [25],
    [np.nan],
    [35],
    [40]
])

imputer = SimpleImputer(
    strategy="mean"
)

X_imputed = imputer.fit_transform(X)

print(X_imputed)
```

## 12.4 When should mean imputation be considered?

It may be suitable when:

- The variable is numerical.
- Its distribution is reasonably appropriate.
- Missingness is limited.
- The assumptions behind the imputation are acceptable.

It is sensitive to extreme values and may reduce variability.

Always fit the imputer using training data only.

---

# PART 13 — MEDIAN IMPUTATION

## 13.1 What is median imputation?

Median imputation replaces missing numerical values with the middle value of the observed data after sorting.

Example:

```text
10, 15, 20, 25, 100
```

The median is:

\[
Median=20
\]

The median is often useful when the distribution contains extreme values.

## 13.2 Pandas implementation

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "income": [
        20000,
        25000,
        np.nan,
        30000,
        500000
    ]
})

median_value = df["income"].median()

df["income"] = df["income"].fillna(
    median_value
)

print(df)
```

## 13.3 Scikit-learn implementation

```python
from sklearn.impute import SimpleImputer

import numpy as np

X = np.array([
    [20000],
    [25000],
    [np.nan],
    [30000],
    [500000]
])

imputer = SimpleImputer(
    strategy="median"
)

result = imputer.fit_transform(X)

print(result)
```

## 13.4 Mean versus median

| Mean | Median |
|---|---|
| Uses all numerical values | Depends on sorted position |
| Sensitive to extreme values | More robust to extreme values |
| Useful for suitable distributions | Often useful for skewed distributions |

There is no universal rule that the median is always better.

---

# PART 14 — MODE IMPUTATION

## 14.1 What is mode imputation?

Mode imputation replaces missing values with the most frequent observed value.

Example:

```text
Kenya, Kenya, Uganda, Kenya, NaN
```

Mode:

```text
Kenya
```

## 14.2 Pandas implementation

```python
import pandas as pd

df = pd.DataFrame({
    "country": [
        "Kenya",
        "Kenya",
        "Uganda",
        None,
        "Kenya"
    ]
})

mode_value = df["country"].mode()[0]

df["country"] = df["country"].fillna(
    mode_value
)

print(df)
```

## 14.3 Scikit-learn implementation

```python
from sklearn.impute import SimpleImputer

import numpy as np

X = np.array([
    ["Kenya"],
    ["Kenya"],
    ["Uganda"],
    [np.nan],
    ["Kenya"]
], dtype=object)

imputer = SimpleImputer(
    strategy="most_frequent"
)

result = imputer.fit_transform(X)

print(result)
```

## 14.4 Important consideration

Mode imputation can increase the frequency of an already dominant category.

For high-cardinality or strongly imbalanced categorical variables, consider whether an explicit missing category is more informative.

---

# PART 15 — CONSTANT IMPUTATION

## 15.1 What is constant imputation?

Constant imputation replaces missing values with a predefined value.

For numerical features, the constant might be zero when zero has a valid interpretation.

For categorical features, a special category such as `"Unknown"` can be useful.

## 15.2 Numerical example

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "orders": [2, 3, np.nan, 5, 7]
})

df["orders"] = df["orders"].fillna(0)

print(df)
```

## 15.3 Categorical example

```python
import pandas as pd

df = pd.DataFrame({
    "subscription": [
        "Premium",
        "Basic",
        None,
        "Premium"
    ]
})

df["subscription"] = df[
    "subscription"
].fillna("Unknown")

print(df)
```

Do not use zero automatically for every numerical feature. Zero might represent a meaningful measurement rather than missingness.

---

# PART 16 — ADVANCED IMPUTATION

## 16.1 KNN Imputation

K-Nearest Neighbors Imputation estimates missing values using information from similar observations.

The basic idea:

1. Find observations that are similar.
2. Identify nearby records.
3. Use their available values to estimate the missing information.

## 16.2 Python implementation

```python
import numpy as np

from sklearn.impute import KNNImputer

X = np.array([
    [20, 20000],
    [25, 25000],
    [30, np.nan],
    [35, 40000],
    [40, 45000]
])

imputer = KNNImputer(
    n_neighbors=2
)

X_imputed = imputer.fit_transform(X)

print(X_imputed)
```

### Important

KNN imputation is distance-based.

Feature scales can therefore affect which observations are considered neighbors.

When using it, carefully consider the preprocessing strategy, missingness pattern and whether scaling can be performed safely within the training workflow.

## 16.3 Iterative Imputation

Iterative imputation estimates missing values by repeatedly modeling one feature using the other features.

```python
import numpy as np

from sklearn.experimental import enable_iterative_imputer

from sklearn.impute import IterativeImputer

X = np.array([
    [20, 20000, 2],
    [25, 25000, 3],
    [30, np.nan, 4],
    [35, 40000, 5],
    [40, 45000, 6]
])

imputer = IterativeImputer(
    random_state=42,
    max_iter=10
)

X_imputed = imputer.fit_transform(X)

print(X_imputed)
```

This approach is more sophisticated but is not automatically superior to simpler methods.

---

# PART 17 — MISSINGNESS INDICATORS

## 17.1 What is a missingness indicator?

Sometimes the fact that a value is missing contains useful information.

For example, missing income information might be associated with a particular data collection process.

We can create a separate binary feature.

## 17.2 Pandas implementation

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "income": [
        20000,
        np.nan,
        30000,
        40000
    ]
})

df["income_was_missing"] = (
    df["income"].isna().astype(int)
)

df["income"] = df["income"].fillna(
    df["income"].median()
)

print(df)
```

## 17.3 Scikit-learn implementation

```python
from sklearn.impute import SimpleImputer

imputer = SimpleImputer(
    strategy="median",
    add_indicator=True
)
```

The indicator can help a model capture patterns associated with missingness.

However, it should be evaluated rather than assumed to improve predictions.

---

# PART 18 — DUPLICATE DATA MANAGEMENT

## 18.1 What are duplicates?

Duplicate observations are repeated records in a dataset.

Example:

| ID | Age | Income |
|---|---:|---:|
| 101 | 20 | 20000 |
| 102 | 25 | 25000 |
| 101 | 20 | 20000 |

The first and third records are identical in their displayed values.

## 18.2 Detect duplicates

```python
import pandas as pd

df = pd.DataFrame({
    "id": [101, 102, 101, 103],
    "age": [20, 25, 20, 30],
    "income": [20000, 25000, 20000, 30000]
})

print(df.duplicated())
print(df.duplicated().sum())
```

## 18.3 View duplicate records

```python
duplicates = df[
    df.duplicated(keep=False)
]

print(duplicates)
```

## 18.4 Remove complete duplicates

```python
df_clean = df.drop_duplicates()

print(df_clean)
```

## 18.5 Check duplicates using selected columns

```python
duplicates = df[
    df.duplicated(
        subset=["id"],
        keep=False
    )
]

print(duplicates)
```

## 18.6 Keep the latest record

For datasets where each ID has multiple versions:

```python
import pandas as pd

df = pd.DataFrame({
    "id": [101, 101, 102, 102],
    "updated_at": [
        "2025-01-01",
        "2025-02-01",
        "2025-01-05",
        "2025-03-01"
    ],
    "income": [20000, 25000, 30000, 35000]
})

df["updated_at"] = pd.to_datetime(
    df["updated_at"]
)

df = df.sort_values("updated_at")

latest = df.drop_duplicates(
    subset=["id"],
    keep="last"
)

print(latest)
```

The correct duplicate policy depends on the meaning of the records.

In transaction data, two identical purchases may still represent two real events.

---

# PART 19 — DATA VALIDATION

## 19.1 What is data validation?

Data validation checks whether incoming information follows expected rules.

Examples:

- Age must be within an allowed range.
- Income cannot be negative.
- Customer IDs must be unique.
- Purchase labels must belong to an allowed set.
- Dates must be valid.

## 19.2 Numerical validation

```python
import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, -5, 150, 40],
    "income": [20000, 30000, 40000, -1000, 50000]
})

invalid_age = (
    (df["age"] < 0) |
    (df["age"] > 120)
)

invalid_income = df["income"] < 0

print("Invalid ages:")
print(df[invalid_age])

print("\nInvalid incomes:")
print(df[invalid_income])
```

## 19.3 Categorical validation

```python
allowed_values = [
    "Basic",
    "Premium",
    "Enterprise"
]

invalid = ~df.get(
    "subscription",
    pd.Series(dtype="object")
).isin(allowed_values)

print(invalid)
```

For a real dataset, first ensure the column exists and has been normalized appropriately.

## 19.4 Build a validation function

```python
import pandas as pd

def validate_customers(df):

    errors = []

    required_columns = [
        "customer_id",
        "age",
        "income"
    ]

    for column in required_columns:

        if column not in df.columns:

            errors.append(
                f"Missing required column: {column}"
            )

    if errors:
        return errors

    if df["customer_id"].isna().any():

        errors.append(
            "Customer IDs contain missing values."
        )

    if df["customer_id"].duplicated().any():

        errors.append(
            "Customer IDs contain duplicates."
        )

    if (df["age"] < 0).any():

        errors.append(
            "Age contains negative values."
        )

    if (df["income"] < 0).any():

        errors.append(
            "Income contains negative values."
        )

    return errors


data = pd.DataFrame({
    "customer_id": [101, 102, 103],
    "age": [20, 25, -5],
    "income": [20000, 30000, 40000]
})

errors = validate_customers(data)

if errors:

    for error in errors:
        print("VALIDATION ERROR:", error)

else:

    print("Dataset passed validation.")
```

---

# PART 20 — HANDLING INVALID VALUES

## 20.1 Invalid versus unusual values

These concepts are different.

An invalid value violates a known rule.

An unusual value is simply different from most observations.

Example:

- Age = -10: likely invalid.
- Age = 95: unusual in some datasets, but potentially valid.

Do not confuse statistical rarity with data invalidity.

## 20.2 Correct invalid values

Possible strategies:

- Correct from a trusted source.
- Mark as missing.
- Exclude the observation when justified.
- Apply a documented business rule.
- Quarantine the record for investigation.

## 20.3 Example

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "age": [20, 25, -5, 35, 150]
})

invalid = (
    (df["age"] < 0) |
    (df["age"] > 120)
)

df.loc[invalid, "age"] = np.nan

print(df)
```

Afterward, investigate the missing values and choose an appropriate strategy.

---

# PART 21 — OUTLIER DETECTION

## 21.1 What is an outlier?

An outlier is an observation that differs substantially from the overall pattern or an expected distribution.

Example:

```text
10, 12, 13, 14, 15, 16, 200
```

The value 200 is far away from the other values.

## 21.2 Why do outliers occur?

Possible causes:

- Measurement error.
- Data entry mistakes.
- Sensor malfunction.
- Genuine extreme observations.
- Rare events.
- Different underlying populations.

## 21.3 Why are outliers important?

Some algorithms are sensitive to extreme values.

For example:

- Linear Regression can be influenced by extreme observations.
- KNN relies on distances.
- K-Means uses distances to cluster centers.
- StandardScaler uses the mean and standard deviation.

Tree-based methods can behave differently, but they are not immune to all data quality problems.

---

# PART 22 — Z-SCORE METHOD

## 22.1 Understanding Z-scores

A Z-score expresses how many standard deviations a value is from the mean.

\[
z=\frac{x-\mu}{\sigma}
\]

Where:

- \(x\): observation.
- \(\mu\): mean.
- \(\sigma\): standard deviation.

A common exploratory threshold is:

\[
|z|>3
\]

This is a heuristic, not a universal outlier rule.

It is most interpretable when the distribution is reasonably close to normal.

## 22.2 Python implementation

```python
import numpy as np
from scipy.stats import zscore

values = np.array([
    10, 12, 13, 14, 15, 16, 200
])

scores = zscore(values)

print("Z-Scores:")
print(scores)

outliers = np.abs(scores) > 3

print("\nPotential outliers:")
print(values[outliers])
```

## 22.3 Important limitation

An extreme observation can influence the mean and standard deviation used to calculate its own Z-score.

For heavily skewed distributions or small samples, other approaches may be more appropriate.

---

# PART 23 — INTERQUARTILE RANGE METHOD

## 23.1 Understanding IQR

The Interquartile Range measures the spread of the middle 50% of observations.

\[
IQR=Q_3-Q_1
\]

Where:

- \(Q_1\): 25th percentile.
- \(Q_3\): 75th percentile.

Common investigation boundaries:

\[
Lower=Q_1-1.5(IQR)
\]

\[
Upper=Q_3+1.5(IQR)
\]

## 23.2 Python implementation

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

print("Lower boundary:", lower)
print("Upper boundary:", upper)

print("Potential outliers:")
print(outliers)
```

## 23.3 Reusable outlier function

```python
import pandas as pd

def detect_iqr_outliers(series):

    q1 = series.quantile(0.25)

    q3 = series.quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr

    upper = q3 + 1.5 * iqr

    mask = (
        (series < lower) |
        (series > upper)
    )

    return {
        "mask": mask,
        "lower": lower,
        "upper": upper,
        "outliers": series[mask]
    }


data = pd.Series([
    10, 12, 13, 14, 15, 16, 200
])

result = detect_iqr_outliers(data)

print(result["outliers"])
```

---

# PART 24 — OUTLIER VISUALIZATION

## 24.1 Box plots

Box plots provide a useful visualization of numerical distributions and potential outliers.

```python
import matplotlib.pyplot as plt
import seaborn as sns

values = [
    10, 12, 13, 14, 15,
    16, 17, 18, 19, 200
]

plt.figure(figsize=(9, 5))

sns.boxplot(
    x=values
)

plt.title("Outlier Investigation")

plt.xlabel("Values")

plt.tight_layout()

plt.show()
```

## 24.2 Compare distributions

```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(
    1,
    2,
    figsize=(12, 5)
)

axes[0].hist(
    values,
    bins=10,
    edgecolor="black"
)

axes[0].set_title("Histogram")

axes[1].boxplot(values)

axes[1].set_title("Box Plot")

plt.tight_layout()

plt.show()
```

## 24.3 Engineering interpretation

A visualization helps you identify unusual observations.

It does not prove that those observations are incorrect.

Investigate their source and meaning before changing the data.

---

# PART 25 — OUTLIER TREATMENT

## 25.1 Possible strategies

| Strategy | Description |
|---|---|
| Keep | Retain legitimate observations |
| Correct | Fix verified measurement errors |
| Remove | Exclude invalid observations when justified |
| Cap | Limit values to specified boundaries |
| Transform | Reduce skewness |
| Robust methods | Use algorithms less sensitive to extremes |

## 25.2 Capping example

```python
import pandas as pd

df = pd.DataFrame({
    "income": [
        20000,
        25000,
        30000,
        35000,
        500000
    ]
})

lower = df["income"].quantile(0.05)

upper = df["income"].quantile(0.95)

df["income_capped"] = df[
    "income"
].clip(
    lower=lower,
    upper=upper
)

print(df)
```

In real projects, calculate the capping boundaries using training data and apply the same boundaries to future data.

## 25.3 Important warning

Do not remove every outlier simply to make the model's performance look better.

Rare events may be the most important observations in applications such as fraud detection or equipment failure prediction.

---

# PART 26 — CATEGORICAL DATA PROCESSING

## 26.1 What is categorical data?

Categorical variables represent labels or groups.

Examples:

```text
Country:
Kenya
Uganda
Tanzania

Subscription:
Basic
Premium
Enterprise

Department:
Finance
Engineering
Marketing
```

Most classical ML algorithms require numerical input representations.

Encoding converts categories into numerical representations.

## 26.2 Two important categorical types

**Nominal variables**

Categories have no natural ordering.

Example:

- Kenya.
- Uganda.
- Tanzania.

**Ordinal variables**

Categories have a meaningful order.

Example:

- Beginner.
- Intermediate.
- Advanced.

The distinction matters because arbitrary numerical codes can accidentally imply relationships that do not exist.

---

# PART 27 — LABEL ENCODING

## 27.1 What is label encoding?

Label encoding assigns integer values to category labels.

Example:

```text
Red    -> 0
Blue   -> 1
Green  -> 2
```

## 27.2 Python implementation

```python
from sklearn.preprocessing import LabelEncoder

categories = [
    "Red",
    "Blue",
    "Green",
    "Red"
]

encoder = LabelEncoder()

encoded = encoder.fit_transform(
    categories
)

print(encoded)

print(encoder.classes_)
```

## 27.3 Important distinction

LabelEncoder is primarily intended for encoding target labels.

Do not automatically use it for nominal input features because assigning integers can imply an artificial order.

For nominal input features, One-Hot Encoding is often a more appropriate starting point.

---

# PART 28 — ORDINAL ENCODING

## 28.1 What is ordinal encoding?

Ordinal encoding converts ordered categories into numerical values according to a defined sequence.

Example:

```text
Beginner      -> 0
Intermediate  -> 1
Advanced      -> 2
```

## 28.2 Python implementation

```python
from sklearn.preprocessing import OrdinalEncoder

import numpy as np

data = np.array([
    ["Beginner"],
    ["Advanced"],
    ["Intermediate"],
    ["Beginner"]
])

encoder = OrdinalEncoder(
    categories=[[
        "Beginner",
        "Intermediate",
        "Advanced"
    ]]
)

encoded = encoder.fit_transform(data)

print(encoded)
```

## 28.3 Why order matters

If the ordering is incorrectly specified, the model may learn a misleading relationship.

Always establish the category order from domain knowledge.

---

# PART 29 — ONE-HOT ENCODING

## 29.1 What is One-Hot Encoding?

One-Hot Encoding creates a separate binary feature for each category.

Example:

Original:

```text
Country
-------
Kenya
Uganda
Tanzania
```

Encoded:

| Kenya | Uganda | Tanzania |
|---:|---:|---:|
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 1 |

## 29.2 Pandas implementation

```python
import pandas as pd

df = pd.DataFrame({
    "country": [
        "Kenya",
        "Uganda",
        "Tanzania",
        "Kenya"
    ]
})

encoded = pd.get_dummies(
    df,
    columns=["country"],
    dtype=int
)

print(encoded)
```

## 29.3 Scikit-learn implementation

```python
from sklearn.preprocessing import OneHotEncoder

import numpy as np

data = np.array([
    ["Kenya"],
    ["Uganda"],
    ["Tanzania"],
    ["Kenya"]
])

encoder = OneHotEncoder(
    handle_unknown="ignore"
)

encoded = encoder.fit_transform(data)

print(encoded.toarray())

print(encoder.categories_)
```

## 29.4 Handling unknown categories

A production application may receive a category that was not present during training.

For example:

Training categories:

```text
Kenya
Uganda
Tanzania
```

New category:

```text
Rwanda
```

Using:

```python
OneHotEncoder(
    handle_unknown="ignore"
)
```

allows the encoder to handle unseen categories without raising an error.

This does not mean the model understands the new category. It only ensures the transformation can proceed.

---

# PART 30 — FREQUENCY ENCODING

## 30.1 What is frequency encoding?

Frequency encoding replaces a category with its frequency or proportion in the training dataset.

Example:

| Country | Frequency |
|---|---:|
| Kenya | 3 |
| Uganda | 2 |
| Tanzania | 1 |

## 30.2 Python implementation

```python
import pandas as pd

df = pd.DataFrame({
    "country": [
        "Kenya",
        "Kenya",
        "Uganda",
        "Kenya",
        "Tanzania",
        "Uganda"
    ]
})

frequency = df["country"].value_counts(
    normalize=True
)

df["country_frequency"] = (
    df["country"].map(frequency)
)

print(df)
```

## 30.3 Important consideration

Frequency encoding can be useful for high-cardinality categorical variables.

However, categories with equal frequencies become indistinguishable under this representation.

Learn frequency mappings from training data and define a strategy for unseen categories.

---

# PART 31 — NUMERICAL FEATURE TRANSFORMATION

## 31.1 Why transform numerical features?

Numerical features may have very different ranges.

Example:

| Feature | Range |
|---|---:|
| Age | 18–80 |
| Income | 10000–500000 |
| Orders | 0–100 |

Some algorithms are sensitive to feature scales.

Transformation can improve the behavior of distance-based, gradient-based and regularized models.

## 31.2 Common techniques

1. Standardization.
2. Min-Max scaling.
3. Robust scaling.
4. Log transformation.
5. Power transformation.

These methods solve different problems.

---

# PART 32 — STANDARDIZATION

## 32.1 What is standardization?

Standardization transforms numerical data using the mean and standard deviation.

\[
z=\frac{x-\mu}{\sigma}
\]

Where:

- \(x\): original value.
- \(\mu\): mean.
- \(\sigma\): standard deviation.

The transformed training feature generally has mean approximately zero and standard deviation approximately one.

## 32.2 Python implementation

```python
from sklearn.preprocessing import StandardScaler

import numpy as np

X = np.array([
    [20, 20000],
    [25, 30000],
    [30, 40000],
    [35, 50000]
])

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print(X_scaled)

print("\nMeans:")
print(scaler.mean_)

print("\nScales:")
print(scaler.scale_)
```

## 32.3 When is standardization useful?

Common applications:

- Logistic Regression.
- Linear models with regularization.
- Support Vector Machines.
- K-Nearest Neighbors.
- Neural Networks.
- PCA.

Tree-based algorithms generally do not need standard scaling.

---

# PART 33 — MIN-MAX NORMALIZATION

## 33.1 What is Min-Max scaling?

Min-Max scaling transforms values into a specified range.

The common range is 0 to 1.

\[
x'=\frac{x-x_{min}}{x_{max}-x_{min}}
\]

## 33.2 Example

Original:

```text
10, 20, 30, 40, 50
```

Transformed:

```text
0.00, 0.25, 0.50, 0.75, 1.00
```

## 33.3 Python implementation

```python
from sklearn.preprocessing import MinMaxScaler

import numpy as np

X = np.array([
    [10],
    [20],
    [30],
    [40],
    [50]
])

scaler = MinMaxScaler(
    feature_range=(0, 1)
)

X_scaled = scaler.fit_transform(X)

print(X_scaled)
```

## 33.4 Important consideration

Min-Max scaling is sensitive to extreme values.

If an extreme value exists in the training data, the remaining observations may be compressed into a small interval.

Values outside the training minimum and maximum can also transform outside the usual 0-to-1 interval when `clip` is not enabled.

---

# PART 34 — ROBUST SCALING

## 34.1 What is RobustScaler?

RobustScaler uses the median and interquartile range rather than the mean and standard deviation.

\[
x'=\frac{x-Median}{IQR}
\]

This can make scaling less sensitive to extreme observations.

## 34.2 Python implementation

```python
from sklearn.preprocessing import RobustScaler

import numpy as np

X = np.array([
    [10],
    [12],
    [13],
    [14],
    [15],
    [200]
])

scaler = RobustScaler()

X_scaled = scaler.fit_transform(X)

print(X_scaled)
```

## 34.3 Comparing scaling methods

| Method | Uses | Sensitivity to extremes |
|---|---|---|
| StandardScaler | Mean and standard deviation | Sensitive |
| MinMaxScaler | Minimum and maximum | Sensitive |
| RobustScaler | Median and IQR | More robust |

Robust scaling does not remove outliers. It changes how numerical values are represented.

---

# PART 35 — LOG TRANSFORMATION

## 35.1 What is log transformation?

Log transformation changes the scale of numerical variables using a logarithmic function.

It is often useful for investigating heavily right-skewed positive data.

Example:

```text
100
1000
10000
100000
```

The differences become more manageable after a logarithmic transformation.

## 35.2 Mathematical representation

\[
x'=\log(x)
\]

For data that includes zero:

\[
x'=\log(1+x)
\]

## 35.3 Python implementation

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "income": [
        1000,
        2000,
        5000,
        10000,
        100000
    ]
})

df["log_income"] = np.log1p(
    df["income"]
)

print(df)
```

## 35.4 Important warning

Logarithms are not directly defined for negative real-valued inputs.

Investigate the feature's domain before applying this transformation.

---

# PART 36 — POWER TRANSFORMATION

## 36.1 What is power transformation?

Power transformations can make certain numerical distributions more symmetric or easier for particular algorithms to handle.

Two common methods are:

- Box-Cox.
- Yeo-Johnson.

## 36.2 Box-Cox

Box-Cox requires strictly positive values.

```python
from sklearn.preprocessing import PowerTransformer

import numpy as np

X = np.array([
    [10],
    [20],
    [30],
    [100],
    [500]
])

transformer = PowerTransformer(
    method="box-cox"
)

X_transformed = transformer.fit_transform(X)

print(X_transformed)
```

## 36.3 Yeo-Johnson

Yeo-Johnson can handle positive, zero and negative numerical values.

```python
from sklearn.preprocessing import PowerTransformer

import numpy as np

X = np.array([
    [-10],
    [0],
    [5],
    [20],
    [100]
])

transformer = PowerTransformer(
    method="yeo-johnson"
)

X_transformed = transformer.fit_transform(X)

print(X_transformed)
```

## 36.4 Choosing a transformation

Do not transform every numerical feature automatically.

Investigate:

- Distribution shape.
- Algorithm requirements.
- Interpretability.
- Presence of zeros and negatives.
- Whether the transformation improves validation performance.

---

# PART 37 — DISTRIBUTION ANALYSIS

## 37.1 What is a distribution?

A distribution describes how values are spread across a variable.

Understanding distributions helps us investigate:

- Typical values.
- Spread.
- Skewness.
- Unusual observations.
- Multiple populations.

## 37.2 Histogram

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

plt.title("Numerical Feature Distribution")

plt.xlabel("Value")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()
```

## 37.3 KDE visualization

```python
import seaborn as sns
import matplotlib.pyplot as plt

sns.kdeplot(
    values,
    fill=True
)

plt.title("Kernel Density Estimate")

plt.xlabel("Value")

plt.tight_layout()

plt.show()
```

A KDE is a smoothed estimate of a distribution. Its appearance depends on the smoothing bandwidth.

---

# PART 38 — SKEWNESS AND KURTOSIS

## 38.1 What is skewness?

Skewness describes the asymmetry of a distribution.

**Positive skewness**

The distribution has a longer right tail.

**Negative skewness**

The distribution has a longer left tail.

**Approximately zero skewness**

The distribution is approximately symmetric, although zero skewness alone does not prove normality.

## 38.2 Calculate skewness

```python
import pandas as pd

df = pd.DataFrame({
    "income": [
        20000,
        22000,
        25000,
        30000,
        35000,
        100000
    ]
})

print(df["income"].skew())
```

## 38.3 What is kurtosis?

Kurtosis describes aspects of distribution tail behavior relative to a reference distribution.

```python
print(df["income"].kurt())
```

## 38.4 Why these measurements matter

Skewness and kurtosis can help us understand numerical features.

However, they should not be used as automatic instructions to transform or remove observations.

Investigate the distribution visually and in the context of the problem.

---

# PART 39 — FEATURE ENGINEERING FUNDAMENTALS

## 39.1 What is feature engineering?

Feature engineering is the process of creating, transforming or combining variables to provide useful information to a Machine Learning algorithm.

It combines:

- Domain knowledge.
- Mathematics.
- Statistical understanding.
- Programming.
- Experimental evaluation.

## 39.2 Example

Original dataset:

| Total spent | Orders |
|---:|---:|
| 100 | 2 |
| 250 | 5 |
| 500 | 10 |

We can create:

\[
AverageOrderValue=
\frac{TotalSpent}{Orders}
\]

Python:

```python
import pandas as pd

df = pd.DataFrame({
    "total_spent": [100, 250, 500],
    "orders": [2, 5, 10]
})

df["average_order_value"] = (
    df["total_spent"] /
    df["orders"]
)

print(df)
```

## 39.3 Why feature engineering matters

A raw dataset may contain information in a form that does not directly expose useful patterns.

A carefully engineered feature may represent a more relevant relationship.

However, more features do not automatically mean better performance.

Always evaluate the resulting features.

---

# PART 40 — MATHEMATICAL FEATURE CREATION

## 40.1 Addition

```python
df["total"] = (
    df["feature_a"] +
    df["feature_b"]
)
```

## 40.2 Subtraction

```python
df["difference"] = (
    df["feature_a"] -
    df["feature_b"]
)
```

## 40.3 Multiplication

```python
df["interaction"] = (
    df["feature_a"] *
    df["feature_b"]
)
```

## 40.4 Division

```python
df["ratio"] = (
    df["feature_a"] /
    df["feature_b"].replace(0, float("nan"))
)
```

## 40.5 Polynomial features

PolynomialFeatures creates additional mathematical combinations.

```python
from sklearn.preprocessing import PolynomialFeatures

import numpy as np

X = np.array([
    [2, 3],
    [4, 5],
    [6, 7]
])

poly = PolynomialFeatures(
    degree=2,
    include_bias=False
)

X_poly = poly.fit_transform(X)

print(X_poly)

print(poly.get_feature_names_out([
    "feature_a",
    "feature_b"
]))
```

Polynomial features can increase dimensionality significantly.

Use them carefully and evaluate whether they improve generalization.

---

# PART 41 — DATE AND TIME FEATURE ENGINEERING

## 41.1 Why dates are useful

Time-related information can reveal:

- Seasonal patterns.
- Weekly patterns.
- Monthly changes.
- Trends.
- Business cycles.

## 41.2 Extract date components

```python
import pandas as pd

df = pd.DataFrame({
    "date": [
        "2025-01-10",
        "2025-02-15",
        "2025-03-20",
        "2025-04-25"
    ]
})

df["date"] = pd.to_datetime(
    df["date"]
)

df["year"] = df["date"].dt.year

df["month"] = df["date"].dt.month

df["day"] = df["date"].dt.day

df["weekday"] = df["date"].dt.dayofweek

df["quarter"] = df["date"].dt.quarter

df["day_of_year"] = df["date"].dt.dayofyear

print(df)
```

## 41.3 Weekend indicator

```python
df["is_weekend"] = (
    df["weekday"] >= 5
).astype(int)
```

## 41.4 Time differences

```python
import pandas as pd

df = pd.DataFrame({
    "registration_date": [
        "2024-01-01",
        "2024-02-01",
        "2024-03-01"
    ],
    "last_purchase_date": [
        "2024-01-15",
        "2024-02-20",
        "2024-03-25"
    ]
})

df["registration_date"] = pd.to_datetime(
    df["registration_date"]
)

df["last_purchase_date"] = pd.to_datetime(
    df["last_purchase_date"]
)

df["days_between"] = (
    df["last_purchase_date"] -
    df["registration_date"]
).dt.days

print(df)
```

## 41.5 Cyclical encoding

Months have a cyclical relationship.

December and January are adjacent in the calendar, even though their numerical values are far apart.

We can represent periodic variables using sine and cosine.

\[
Month_{sin}=
\sin\left(\frac{2\pi m}{12}\right)
\]

\[
Month_{cos}=
\cos\left(\frac{2\pi m}{12}\right)
\]

Python:

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
})

df["month_sin"] = np.sin(
    2 * np.pi * df["month"] / 12
)

df["month_cos"] = np.cos(
    2 * np.pi * df["month"] / 12
)

print(df)
```

---

# PART 42 — TEXT FEATURE ENGINEERING

## 42.1 What is text feature engineering?

Text feature engineering converts textual information into numerical representations suitable for Machine Learning.

Examples:

- Customer reviews.
- Product descriptions.
- Email messages.
- Support tickets.
- Document categories.

## 42.2 Basic text normalization

```python
import re

def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9\s]",
        "",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


sample = "Machine Learning is AMAZING!"

print(clean_text(sample))
```

## 42.3 Word count

```python
def word_count(text):

    return len(text.split())


text = "Machine Learning is an important field."

print(word_count(text))
```

## 42.4 Character count

```python
def character_count(text):

    return len(text)


print(character_count(
    "Artificial Intelligence"
))
```

## 42.5 TF-IDF

Term Frequency-Inverse Document Frequency represents text using numerical weights.

The general idea is to give greater weight to terms that are informative within a document collection.

```python
from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "Machine learning uses data",
    "Deep learning uses neural networks",
    "Machine learning and deep learning are related"
]

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(documents)

print(vectorizer.get_feature_names_out())

print(X.toarray())
```

## 42.6 Text preprocessing considerations

Text preprocessing may involve:

- Lowercasing.
- Tokenization.
- Punctuation handling.
- Unicode normalization.
- Stop-word decisions.
- Stemming.
- Lemmatization.
- TF-IDF.
- Embeddings.

Do not remove words blindly. Negation, for example, can change the meaning of a sentence.

---

# PART 43 — INTERACTION FEATURES

## 43.1 What are interaction features?

Interaction features represent relationships between two or more variables.

Example:

\[
Interaction=X_1\times X_2
\]

Suppose a model predicts product demand using:

- Price.
- Advertising expenditure.

An interaction feature may help represent how their combined behavior relates to demand.

## 43.2 Python implementation

```python
import pandas as pd

df = pd.DataFrame({
    "price": [10, 20, 30, 40],
    "advertising": [100, 200, 150, 300]
})

df["price_advertising"] = (
    df["price"] *
    df["advertising"]
)

print(df)
```

## 43.3 Polynomial interaction features

```python
from sklearn.preprocessing import PolynomialFeatures

import numpy as np

X = np.array([
    [2, 3],
    [4, 5],
    [6, 7]
])

poly = PolynomialFeatures(
    degree=2,
    interaction_only=True,
    include_bias=False
)

result = poly.fit_transform(X)

print(result)
```

Interactions should be motivated by the problem and evaluated using appropriate validation.

---

# PART 44 — AGGREGATION FEATURES

## 44.1 What are aggregation features?

Aggregation features summarize groups of observations.

Examples:

- Total purchases per customer.
- Average monthly sales.
- Number of transactions.
- Maximum daily spending.

## 44.2 GroupBy example

```python
import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 101, 102, 102, 103],
    "amount": [100, 200, 150, 250, 300]
})

summary = df.groupby(
    "customer_id"
).agg(
    total_spent=("amount", "sum"),
    average_spent=("amount", "mean"),
    transaction_count=("amount", "count"),
    maximum_spent=("amount", "max")
)

print(summary)
```

## 44.3 Rolling averages

Rolling averages can be useful for time-series problems.

```python
import pandas as pd

df = pd.DataFrame({
    "date": pd.date_range(
        "2025-01-01",
        periods=10,
        freq="D"
    ),
    "sales": [10, 12, 15, 13, 18, 20, 17, 22, 25, 24]
})

df["rolling_mean"] = (
    df["sales"]
    .rolling(window=3)
    .mean()
)

print(df)
```

For forecasting, ensure that every feature uses only information available at the prediction time. A rolling calculation that includes future information creates leakage.

---

# PART 45 — FEATURE SELECTION

## 45.1 What is feature selection?

Feature selection is the process of identifying a useful subset of the available input features.

A dataset might contain 100 variables.

Some may be:

- Relevant.
- Irrelevant.
- Redundant.
- Noisy.
- Expensive to collect.

Feature selection can help reduce unnecessary complexity.

## 45.2 Filter methods

Filter methods investigate statistical relationships before model fitting.

Examples:

- Correlation.
- Mutual information.
- Statistical tests.

## 45.3 Wrapper methods

Wrapper methods evaluate feature subsets using a learning algorithm.

Examples:

- Recursive Feature Elimination.
- Sequential Feature Selection.

## 45.4 Embedded methods

Embedded methods perform feature selection during model training.

Examples:

- L1 regularization.
- Tree-based feature importance.

---

# PART 46 — CORRELATION ANALYSIS

## 46.1 What is correlation?

Correlation measures the strength and direction of an association between numerical variables under a chosen correlation measure.

Pearson correlation:

\[
r=
\frac{Cov(X,Y)}
{\sigma_X\sigma_Y}
\]

Its value is between -1 and +1 when defined.

## 46.2 Python implementation

```python
import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, 30, 35, 40],
    "income": [20000, 25000, 30000, 35000, 40000],
    "spending": [100, 150, 200, 250, 300]
})

correlation = df.corr(
    method="pearson"
)

print(correlation)
```

## 46.3 Heatmap

```python
import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title("Feature Correlation")

plt.tight_layout()

plt.show()
```

## 46.4 Important warning

Correlation does not establish causation.

A low Pearson correlation does not prove that two variables have no relationship. They may have a nonlinear association.

---

# PART 47 — MUTUAL INFORMATION

## 47.1 What is mutual information?

Mutual Information measures the amount of information one variable provides about another.

It can detect certain nonlinear statistical relationships that ordinary Pearson correlation may not capture.

## 47.2 Python implementation

```python
from sklearn.datasets import load_iris

from sklearn.feature_selection import mutual_info_classif

dataset = load_iris()

X = dataset.data
y = dataset.target

scores = mutual_info_classif(
    X,
    y,
    random_state=42
)

for name, score in zip(
    dataset.feature_names,
    scores
):

    print(name, score)
```

## 47.3 Important considerations

Mutual Information estimates depend on the data and estimation method.

Calculate feature relevance using training data only.

Do not assume that a high score proves a feature causes the target.

---

# PART 48 — RECURSIVE FEATURE ELIMINATION

## 48.1 What is RFE?

Recursive Feature Elimination repeatedly trains an estimator and removes less important features until the desired number remains.

## 48.2 Python implementation

```python
from sklearn.datasets import load_iris

from sklearn.feature_selection import RFE

from sklearn.linear_model import LogisticRegression

dataset = load_iris()

X = dataset.data
y = dataset.target

model = LogisticRegression(
    max_iter=2000
)

selector = RFE(
    estimator=model,
    n_features_to_select=2
)

selector.fit(X, y)

print("Selected features:")

print(selector.support_)

print("\nFeature ranking:")

print(selector.ranking_)
```

For proper evaluation, place feature selection inside the model-development pipeline so that it is fitted only on the appropriate training folds.

---

# PART 49 — HANDLING MULTICOLLINEARITY

## 49.1 What is multicollinearity?

Multicollinearity occurs when two or more input features are strongly linearly related.

Example:

- Temperature in Celsius.
- Temperature in Fahrenheit.

They represent almost the same information.

## 49.2 Why does it matter?

It can make coefficient estimates unstable or difficult to interpret in certain models, especially ordinary linear regression.

It does not necessarily destroy predictive performance.

## 49.3 Variance Inflation Factor

VIF is one diagnostic measure for investigating multicollinearity.

```python
import pandas as pd

from statsmodels.stats.outliers_influence import variance_inflation_factor

from statsmodels.tools.tools import add_constant

df = pd.DataFrame({
    "feature_1": [1, 2, 3, 4, 5, 6],
    "feature_2": [2, 4, 6, 8, 10, 12],
    "feature_3": [3, 5, 4, 7, 8, 9]
})

X = add_constant(df)

vif = pd.DataFrame()

vif["feature"] = X.columns

vif["VIF"] = [
    variance_inflation_factor(
        X.values,
        i
    )
    for i in range(X.shape[1])
]

print(vif)
```

Install Statsmodels if needed:

```powershell
pip install statsmodels
```

Perfect or near-perfect linear dependencies can make VIF estimates infinite or unstable.

---

# PART 50 — TRAIN-TEST PREPROCESSING STRATEGY

## 50.1 The correct order

This is one of the most important concepts in this lesson.

You must avoid allowing test data to influence the fitting of preprocessing transformations.

Correct approach:

```text
                RAW DATA
                    |
                    v
             TRAIN / TEST SPLIT
                    |
          +---------+---------+
          |                   |
          v                   v
      TRAINING              TESTING
          |
          v
    FIT IMPUTER
          |
          v
    FIT ENCODER
          |
          v
    FIT SCALER
          |
          v
    TRAIN MODEL

TEST DATA
    |
    v
APPLY TRAINED IMPUTER
    |
    v
APPLY TRAINED ENCODER
    |
    v
APPLY TRAINED SCALER
    |
    v
EVALUATE MODEL
```

## 50.2 Incorrect example

```python
# INCORRECT FOR A STANDARD HELD-OUT TEST WORKFLOW

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# The scaler has now learned statistics
# from the complete dataset.
```

## 50.3 Correct example

```python
from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(
    X_train
)

X_test_scaled = scaler.transform(
    X_test
)
```

Notice:

- Training data uses `fit_transform()`.
- Test data uses `transform()`.

The same fitted transformation is reused.

---

# PART 51 — UNDERSTANDING DATA LEAKAGE

## 51.1 What is data leakage?

Data leakage occurs when information that should not be available during training or evaluation influences the learning process.

It can make evaluation results misleading.

## 51.2 Common examples

| Mistake | Problem |
|---|---|
| Scaling before splitting | Test statistics influence training |
| Imputation before splitting | Test information influences imputation |
| Feature selection on all data | Test labels influence selection |
| Future information in features | Prediction uses unavailable information |
| Repeated test-set tuning | Test data becomes part of development |

## 51.3 Target leakage

Suppose you want to predict whether a customer will make a purchase.

Your dataset contains:

```text
customer_id
age
income
purchase_confirmation
```

If `purchase_confirmation` is the target or is generated after the purchase, using it as an input would reveal information unavailable at prediction time.

## 51.4 Prevent leakage

- Split data before fitting transformations.
- Use Scikit-learn Pipelines.
- Fit feature selection inside cross-validation.
- Respect time ordering.
- Define the prediction time clearly.
- Investigate target-derived variables.

---

# PART 52 — SCIKIT-LEARN PIPELINES

## 52.1 What is a Pipeline?

A Pipeline combines preprocessing and model training into one reusable estimator.

Example:

```text
INPUT DATA
    |
    v
IMPUTATION
    |
    v
SCALING
    |
    v
CLASSIFICATION
    |
    v
PREDICTION
```

## 52.2 Basic implementation

```python
from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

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
        "model",
        LogisticRegression(max_iter=1000)
    )
])

print(pipeline)
```

## 52.3 Training the Pipeline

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
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=2000))
])

pipeline.fit(
    X_train,
    y_train
)

print(
    "Test accuracy:",
    pipeline.score(X_test, y_test)
)
```

## 52.4 Why Pipelines are important

They provide:

- Reproducibility.
- Consistent preprocessing.
- Reduced leakage risk.
- Easier hyperparameter tuning.
- Easier model persistence.
- Cleaner code.

---

# PART 53 — COLUMNTRANSFORMER

## 53.1 What is ColumnTransformer?

Real-world datasets often contain different feature types.

For example:

| Feature | Type |
|---|---|
| Age | Numerical |
| Income | Numerical |
| Country | Categorical |
| Subscription | Categorical |

Numerical and categorical variables need different preprocessing.

ColumnTransformer allows us to apply separate transformations to selected columns.

## 53.2 Architecture

```mermaid
flowchart TD
    A["RAW DATAFRAME"] --> B["COLUMN TRANSFORMER"]
    B --> C["NUMERICAL FEATURES"]
    B --> D["CATEGORICAL FEATURES"]
    C --> E["IMPUTATION"]
    E --> F["STANDARD SCALING"]
    D --> G["IMPUTATION"]
    G --> H["ONE-HOT ENCODING"]
    F --> I["COMBINE FEATURES"]
    H --> I
    I --> J["MACHINE LEARNING MODEL"]
```

## 53.3 Complete implementation

```python
import pandas as pd

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.linear_model import LogisticRegression

from sklearn.model_selection import train_test_split

# --------------------------------
# CREATE SAMPLE DATA
# --------------------------------

df = pd.DataFrame({
    "age": [
        20, 25, 30, 35, 40, 45,
        50, 55, 60, 65, 22, 28
    ],

    "income": [
        20000, 25000, 30000, 35000,
        40000, 45000, 50000, 55000,
        60000, 65000, 22000, 28000
    ],

    "country": [
        "Kenya", "Uganda", "Kenya",
        "Tanzania", "Uganda", "Kenya",
        "Tanzania", "Uganda", "Kenya",
        "Tanzania", "Kenya", "Uganda"
    ],

    "subscription": [
        "Basic", "Premium", "Basic",
        "Enterprise", "Premium", "Basic",
        "Enterprise", "Premium", "Basic",
        "Enterprise", "Basic", "Premium"
    ],

    "purchased": [
        0, 1, 0, 1, 1, 0,
        1, 1, 0, 1, 0, 1
    ]
})

# --------------------------------
# DEFINE FEATURES
# --------------------------------

X = df.drop(
    columns=["purchased"]
)

y = df["purchased"]

numerical_features = [
    "age",
    "income"
]

categorical_features = [
    "country",
    "subscription"
]

# --------------------------------
# NUMERICAL PIPELINE
# --------------------------------

numerical_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),

    (
        "scaler",
        StandardScaler()
    )
])

# --------------------------------
# CATEGORICAL PIPELINE
# --------------------------------

categorical_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="most_frequent")
    ),

    (
        "encoder",
        OneHotEncoder(handle_unknown="ignore")
    )
])

# --------------------------------
# COMBINE TRANSFORMATIONS
# --------------------------------

preprocessor = ColumnTransformer([
    (
        "numerical",
        numerical_pipeline,
        numerical_features
    ),

    (
        "categorical",
        categorical_pipeline,
        categorical_features
    )
])

# --------------------------------
# COMPLETE MODEL PIPELINE
# --------------------------------

model_pipeline = Pipeline([
    (
        "preprocessor",
        preprocessor
    ),

    (
        "classifier",
        LogisticRegression(max_iter=1000)
    )
])

# --------------------------------
# SPLIT DATA
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# --------------------------------
# TRAIN
# --------------------------------

model_pipeline.fit(
    X_train,
    y_train
)

# --------------------------------
# EVALUATE
# --------------------------------

print(
    "Accuracy:",
    model_pipeline.score(X_test, y_test)
)

# --------------------------------
# PREDICT
# --------------------------------

predictions = model_pipeline.predict(
    X_test
)

print("Predictions:")
print(predictions)
```

This example demonstrates mixed-type preprocessing. Its small synthetic dataset is for learning the architecture, not for drawing reliable performance conclusions.

---

# PART 54 — CUSTOM TRANSFORMERS

## 54.1 What is a custom transformer?

A custom transformer allows you to implement your own preprocessing logic while following Scikit-learn's estimator interface.

A transformer commonly implements:

- `fit()`
- `transform()`

## 54.2 Example: log transformation

```python
import numpy as np

from sklearn.base import BaseEstimator, TransformerMixin

class LogTransformer(
    BaseEstimator,
    TransformerMixin
):

    def fit(self, X, y=None):

        return self

    def transform(self, X):

        X = np.asarray(X)

        if np.any(X < 0):

            raise ValueError(
                "LogTransformer requires non-negative values."
            )

        return np.log1p(X)


transformer = LogTransformer()

data = np.array([
    [10],
    [20],
    [100]
])

result = transformer.fit_transform(data)

print(result)
```

## 54.3 Example: custom feature creator

```python
import numpy as np

from sklearn.base import BaseEstimator, TransformerMixin

class RatioFeatureCreator(
    BaseEstimator,
    TransformerMixin
):

    def fit(self, X, y=None):

        return self

    def transform(self, X):

        X = np.asarray(X)

        numerator = X[:, 0]

        denominator = X[:, 1]

        safe_denominator = np.where(
            denominator == 0,
            np.nan,
            denominator
        )

        ratio = numerator / safe_denominator

        return np.column_stack([
            X,
            ratio
        ])


X = np.array([
    [100, 2],
    [250, 5],
    [500, 10]
])

creator = RatioFeatureCreator()

result = creator.fit_transform(X)

print(result)
```

For production code, also define and test your strategy for missing or infinite values produced by custom transformations.

---

# PART 55 — REUSABLE PREPROCESSING ARCHITECTURE

## 55.1 Why reusable architecture matters

A professional engineer should avoid copying preprocessing logic into every project.

Instead, build reusable components.

Example:

```text
PREPROCESSING_SYSTEM/
│
├── __init__.py
│
├── validation.py
│
├── cleaning.py
│
├── encoding.py
│
├── scaling.py
│
├── feature_engineering.py
│
├── pipeline.py
│
└── tests/
```

## 55.2 Example validation module

Create:

`validation.py`

```python
import pandas as pd

def validate_dataframe(df):

    if not isinstance(df, pd.DataFrame):

        raise TypeError(
            "Expected a pandas DataFrame."
        )

    if df.empty:

        raise ValueError(
            "Dataset is empty."
        )

    if df.columns.duplicated().any():

        raise ValueError(
            "Duplicate column names detected."
        )

    return True
```

## 55.3 Example cleaning module

Create:

`cleaning.py`

```python
import pandas as pd

def normalize_column_names(df):

    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


def remove_exact_duplicates(df):

    return df.drop_duplicates().copy()


def clean_text_columns(df):

    df = df.copy()

    for column in df.select_dtypes(
        include=["object", "string"]
    ).columns:

        df[column] = df[column].str.strip()

    return df
```

## 55.4 Example pipeline module

Create:

`pipeline.py`

```python
from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.linear_model import LogisticRegression


def build_classification_pipeline(
    numerical_features,
    categorical_features
):

    numerical_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="median")
        ),

        (
            "scaler",
            StandardScaler()
        )
    ])

    categorical_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="most_frequent")
        ),

        (
            "encoder",
            OneHotEncoder(
                handle_unknown="ignore"
            )
        )
    ])

    preprocessor = ColumnTransformer([
        (
            "numerical",
            numerical_pipeline,
            numerical_features
        ),

        (
            "categorical",
            categorical_pipeline,
            categorical_features
        )
    ])

    return Pipeline([
        (
            "preprocessor",
            preprocessor
        ),

        (
            "classifier",
            LogisticRegression(max_iter=1000)
        )
    ])
```

## 55.5 Example usage

```python
import pandas as pd

from sklearn.model_selection import train_test_split

from pipeline import build_classification_pipeline

df = pd.DataFrame({
    "age": [20, 25, 30, 35, 40, 45],
    "income": [20000, 25000, 30000, 35000, 40000, 45000],
    "country": [
        "Kenya",
        "Uganda",
        "Kenya",
        "Tanzania",
        "Uganda",
        "Kenya"
    ],
    "purchased": [0, 1, 0, 1, 1, 0]
})

X = df.drop(columns=["purchased"])

y = df["purchased"]

numerical = ["age", "income"]

categorical = ["country"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.33,
    random_state=42,
    stratify=y
)

pipeline = build_classification_pipeline(
    numerical,
    categorical
)

pipeline.fit(
    X_train,
    y_train
)

print(
    "Accuracy:",
    pipeline.score(X_test, y_test)
)
```

---

# PART 56 — PREPROCESSING FOR CLASSIFICATION

## 56.1 Classification data preparation

Classification projects often contain:

- Numerical features.
- Categorical features.
- Missing values.
- Class imbalance.
- Target labels.

The target variable must be separated from the input features.

## 56.2 Class imbalance

Suppose a dataset contains:

```text
Class 0: 950 observations
Class 1: 50 observations
```

A model that always predicts class 0 achieves 95% accuracy.

But it completely fails to identify class 1.

This demonstrates why accuracy alone can be misleading.

## 56.3 Investigate class distribution

```python
import pandas as pd

y = pd.Series([
    0, 0, 0, 0, 0,
    0, 0, 0, 1, 1
])

print(y.value_counts())

print(
    y.value_counts(normalize=True) * 100
)
```

## 56.4 Stratified splitting

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
```

Stratification helps preserve class proportions across splits.

For some applications, other sampling strategies may be required.

---

# PART 57 — PREPROCESSING FOR REGRESSION

## 57.1 Regression data preparation

Regression predicts numerical targets.

Examples:

- Property prices.
- Sales.
- Delivery duration.
- Energy consumption.

Important preprocessing decisions include:

- Missing-value handling.
- Numerical scaling when appropriate.
- Categorical encoding.
- Skewness investigation.
- Outlier investigation.
- Target transformation when justified.

## 57.2 Example

```python
from sklearn.datasets import make_regression

from sklearn.model_selection import train_test_split

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import StandardScaler

from sklearn.ensemble import RandomForestRegressor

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
        "model",
        RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )
    )
])

pipeline.fit(
    X_train,
    y_train
)

print(
    "R2:",
    pipeline.score(X_test, y_test)
)
```

Random Forest does not require standard scaling, so this example is primarily for pipeline practice. In a real project, choose transformations based on the model and data.

---

# PART 58 — PREPROCESSING FOR DEEP LEARNING

## 58.1 Why Deep Learning requires preprocessing

Deep Learning models also depend on appropriately prepared input data.

However, the details differ depending on the data modality.

Examples:

- Images.
- Text.
- Audio.
- Video.
- Numerical tensors.

## 58.2 Image preprocessing

Typical operations include:

- Resizing.
- Pixel normalization.
- Channel ordering.
- Data augmentation.
- Batch construction.

Example with NumPy:

```python
import numpy as np

image = np.random.randint(
    0,
    256,
    size=(224, 224, 3),
    dtype=np.uint8
)

image_normalized = (
    image.astype(np.float32) / 255.0
)

print("Original shape:", image.shape)

print(
    "Normalized range:",
    image_normalized.min(),
    image_normalized.max()
)
```

The normalization range and image preprocessing should match the model's requirements.

## 58.3 Tensor preparation

```python
import torch

import numpy as np

data = np.random.rand(
    100,
    10
).astype(np.float32)

tensor = torch.tensor(data)

print(tensor.shape)

print(tensor.dtype)
```

## 58.4 Connection to neural networks

The input representation affects the learning process.

The neural network learns numerical patterns from tensors, not from the original real-world concepts directly.

This is why preprocessing is an important part of Deep Learning engineering.

---

# PART 59 — PREPROCESSING FOR LLM AND RAG SYSTEMS

## 59.1 Why preprocessing matters in LLM applications

Large Language Model applications often work with documents, websites, text files and other information sources.

Before this information can be retrieved or processed, it needs preparation.

## 59.2 Typical document preprocessing

```text
DOCUMENT SOURCES
       |
       v
DOCUMENT INGESTION
       |
       v
TEXT EXTRACTION
       |
       v
TEXT CLEANING
       |
       v
DUPLICATE DETECTION
       |
       v
DOCUMENT CHUNKING
       |
       v
METADATA EXTRACTION
       |
       v
EMBEDDING GENERATION
       |
       v
VECTOR INDEXING
```

## 59.3 Text normalization example

```python
import re

def normalize_document(text):

    text = text.replace(
        "\x00",
        ""
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


document = """
Machine Learning is important.

It powers many intelligent systems.
"""

cleaned = normalize_document(document)

print(cleaned)
```

## 59.4 Document chunking

A long document can be divided into smaller sections.

```python
def chunk_text(
    text,
    chunk_size=100,
    overlap=20
):

    if chunk_size <= 0:
        raise ValueError(
            "chunk_size must be positive."
        )

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be between 0 and chunk_size."
        )

    words = text.split()

    chunks = []

    step = chunk_size - overlap

    for start in range(
        0,
        len(words),
        step
    ):

        chunk = words[
            start:start + chunk_size
        ]

        if not chunk:
            continue

        chunks.append(
            " ".join(chunk)
        )

    return chunks


text = """
Machine Learning transforms data into useful patterns.
Data preparation is essential for reliable intelligent systems.
RAG systems retrieve information from external knowledge sources.
"""

chunks = chunk_text(
    text,
    chunk_size=10,
    overlap=2
)

for index, chunk in enumerate(chunks):

    print(f"CHUNK {index + 1}")
    print(chunk)
    print()
```

This is a simple word-based example. Real RAG systems generally use tokenizer-aware chunking and consider document structure, metadata and retrieval requirements.

## 59.5 Connection to embeddings

An embedding model transforms text into a numerical vector representation.

Conceptually:

\[
Text \rightarrow Embedding\ Model \rightarrow Vector
\]

These vectors can be used for semantic similarity and retrieval.

The quality of document extraction and preparation can significantly affect downstream retrieval.

---

# PART 60 — DATA VERSIONING AND REPRODUCIBILITY

## 60.1 What is data versioning?

Data versioning is the process of tracking different versions of datasets and their associated changes.

Why is this important?

Suppose you train a model using one dataset and later update the dataset.

Without version tracking, you may not know:

- Which data trained the model.
- Which records changed.
- Whether preprocessing changed.
- Whether evaluation results are comparable.

## 60.2 Record dataset metadata

```python
import pandas as pd
import hashlib
import json

def file_sha256(path):

    digest = hashlib.sha256()

    with open(path, "rb") as file:

        for block in iter(
            lambda: file.read(8192),
            b""
        ):

            digest.update(block)

    return digest.hexdigest()


metadata = {
    "dataset": "customer_data.csv",
    "version": "1.0",
    "purpose": "Customer classification",
    "random_seed": 42
}

metadata["sha256"] = file_sha256(
    "customer_data.csv"
)

with open(
    "dataset_metadata.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        metadata,
        file,
        indent=4
    )

print("Dataset metadata saved.")
```

## 60.3 Why use random seeds?

Some ML procedures involve randomness.

Using a fixed random seed can improve reproducibility.

```python
import numpy as np

np.random.seed(42)

values = np.random.rand(5)

print(values)
```

For Scikit-learn, use `random_state` where supported.

A fixed seed does not guarantee identical behavior across every library version, operating system or hardware configuration.

---

# PART 61 — PYTHON LABORATORY 01: DATA PROFILING

## Objective

Build a reusable dataset profiling tool.

Create:

`01_data_profiling.py`

```python
import pandas as pd
import numpy as np

# --------------------------------
# CREATE DATASET
# --------------------------------

df = pd.DataFrame({
    "age": [
        20, 25, 30, np.nan, 40, 45
    ],

    "income": [
        20000, 25000, 30000,
        35000, np.nan, 45000
    ],

    "country": [
        "Kenya",
        "Uganda",
        "Kenya",
        "Tanzania",
        None,
        "Uganda"
    ],

    "purchased": [
        0, 1, 0, 1, 1, 0
    ]
})

# --------------------------------
# BASIC INFORMATION
# --------------------------------

print("=" * 50)

print("DATASET PROFILE")

print("=" * 50)

print("\nSHAPE")

print(df.shape)

print("\nCOLUMNS")

print(df.columns.tolist())

print("\nDATA TYPES")

print(df.dtypes)

# --------------------------------
# MISSING VALUES
# --------------------------------

print("\nMISSING COUNTS")

print(df.isna().sum())

print("\nMISSING PERCENTAGES")

print(df.isna().mean() * 100)

# --------------------------------
# DUPLICATES
# --------------------------------

print("\nDUPLICATES")

print(df.duplicated().sum())

# --------------------------------
# UNIQUE VALUES
# --------------------------------

print("\nUNIQUE COUNTS")

print(df.nunique())

# --------------------------------
# STATISTICS
# --------------------------------

print("\nSTATISTICAL SUMMARY")

print(df.describe(include="all"))

# --------------------------------
# MEMORY
# --------------------------------

print("\nMEMORY USAGE")

print(df.memory_usage(deep=True).sum())

print("\nPROFILE COMPLETE")
```

### Tasks

1. Add two new columns.
2. Introduce missing values.
3. Add one duplicate record.
4. Investigate numerical columns.
5. Identify the column with the most missing values.
6. Write a short report describing the dataset.

---

# PART 62 — PYTHON LABORATORY 02: MISSING DATA

## Objective

Compare multiple missing-value strategies.

Create:

`02_missing_data.py`

```python
import pandas as pd
import numpy as np

from sklearn.impute import SimpleImputer

# --------------------------------
# CREATE DATA
# --------------------------------

df = pd.DataFrame({
    "age": [
        20, 25, np.nan, 35, 40
    ],

    "income": [
        20000, 25000, 30000,
        np.nan, 50000
    ],

    "country": [
        "Kenya",
        "Uganda",
        None,
        "Kenya",
        "Tanzania"
    ]
})

print("ORIGINAL DATA")

print(df)

# --------------------------------
# NUMERICAL IMPUTATION
# --------------------------------

numerical_features = [
    "age",
    "income"
]

numerical_imputer = SimpleImputer(
    strategy="median"
)

df[numerical_features] = (
    numerical_imputer.fit_transform(
        df[numerical_features]
    )
)

# --------------------------------
# CATEGORICAL IMPUTATION
# --------------------------------

categorical_imputer = SimpleImputer(
    strategy="constant",
    fill_value="Unknown"
)

df[["country"]] = (
    categorical_imputer.fit_transform(
        df[["country"]]
    )
)

# --------------------------------
# RESULTS
# --------------------------------

print("\nCLEANED DATA")

print(df)

print("\nMISSING VALUES AFTER CLEANING")

print(df.isna().sum())
```

### Tasks

1. Try mean imputation.
2. Try median imputation.
3. Try mode imputation.
4. Try constant imputation.
5. Compare the resulting values.
6. Explain when each approach may be appropriate.

This laboratory demonstrates the methods on a small example. In your real ML projects, fit the imputers using training data only.

---

# PART 63 — PYTHON LABORATORY 03: OUTLIER ANALYSIS

## Objective

Investigate outliers using Z-scores and IQR.

Create:

`03_outlier_analysis.py`

```python
import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns

from scipy.stats import zscore

# --------------------------------
# CREATE DATA
# --------------------------------

data = pd.Series([
    10, 12, 13, 14, 15,
    16, 17, 18, 19, 200
])

# --------------------------------
# Z-SCORE
# --------------------------------

scores = zscore(data)

z_outliers = data[
    np.abs(scores) > 2
]

print("Z-SCORE OUTLIERS")

print(z_outliers)

# --------------------------------
# IQR
# --------------------------------

q1 = data.quantile(0.25)

q3 = data.quantile(0.75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr

upper = q3 + 1.5 * iqr

iqr_outliers = data[
    (data < lower) |
    (data > upper)
]

print("\nIQR OUTLIERS")

print(iqr_outliers)

# --------------------------------
# VISUALIZATION
# --------------------------------

fig, axes = plt.subplots(
    1,
    2,
    figsize=(12, 5)
)

sns.histplot(
    data,
    ax=axes[0]
)

axes[0].set_title("Data Distribution")

sns.boxplot(
    x=data,
    ax=axes[1]
)

axes[1].set_title("Box Plot")

plt.tight_layout()

plt.show()
```

### Tasks

1. Calculate the mean.
2. Calculate the median.
3. Compare their sensitivity to the extreme value.
4. Compare Z-score and IQR.
5. Investigate how the thresholds change when the dataset changes.
6. Explain why outliers should not automatically be deleted.

---

# PART 64 — PYTHON LABORATORY 04: CATEGORICAL ENCODING

## Objective

Practice converting categories into numerical representations.

Create:

`04_categorical_encoding.py`

```python
import pandas as pd

from sklearn.preprocessing import (
    OneHotEncoder,
    OrdinalEncoder,
    LabelEncoder
)

# --------------------------------
# NOMINAL DATA
# --------------------------------

countries = pd.DataFrame({
    "country": [
        "Kenya",
        "Uganda",
        "Tanzania",
        "Kenya"
    ]
})

# --------------------------------
# ONE-HOT ENCODING
# --------------------------------

one_hot = pd.get_dummies(
    countries,
    columns=["country"],
    dtype=int
)

print("ONE-HOT ENCODING")

print(one_hot)

# --------------------------------
# ORDINAL DATA
# --------------------------------

levels = [
    ["Beginner"],
    ["Intermediate"],
    ["Advanced"],
    ["Beginner"]
]

ordinal = OrdinalEncoder(
    categories=[[
        "Beginner",
        "Intermediate",
        "Advanced"
    ]]
)

ordinal_result = ordinal.fit_transform(
    levels
)

print("\nORDINAL ENCODING")

print(ordinal_result)

# --------------------------------
# TARGET LABEL ENCODING
# --------------------------------

labels = [
    "Spam",
    "Not Spam",
    "Spam",
    "Not Spam"
]

encoder = LabelEncoder()

encoded_labels = encoder.fit_transform(
    labels
)

print("\nLABEL ENCODING")

print(encoded_labels)

print("\nCLASSES")

print(encoder.classes_)
```

### Tasks

1. Encode five countries using One-Hot Encoding.
2. Encode subscription levels using Ordinal Encoding.
3. Investigate unknown categories.
4. Explain why nominal data should not automatically be assigned arbitrary ordinal values.
5. Compare the output dimensions of the encoding methods.

---

# PART 65 — PYTHON LABORATORY 05: NUMERICAL SCALING

## Objective

Compare numerical scaling techniques.

Create:

`05_numerical_scaling.py`

```python
import numpy as np

from sklearn.preprocessing import (
    StandardScaler,
    MinMaxScaler,
    RobustScaler
)

# --------------------------------
# DATA
# --------------------------------

X = np.array([
    [10, 100],
    [20, 200],
    [30, 300],
    [40, 400],
    [500, 5000]
])

print("ORIGINAL DATA")

print(X)

# --------------------------------
# STANDARD SCALING
# --------------------------------

standard = StandardScaler()

X_standard = standard.fit_transform(X)

print("\nSTANDARD SCALING")

print(X_standard)

# --------------------------------
# MIN-MAX SCALING
# --------------------------------

minmax = MinMaxScaler()

X_minmax = minmax.fit_transform(X)

print("\nMIN-MAX SCALING")

print(X_minmax)

# --------------------------------
# ROBUST SCALING
# --------------------------------

robust = RobustScaler()

X_robust = robust.fit_transform(X)

print("\nROBUST SCALING")

print(X_robust)

# --------------------------------
# COMPARISON
# --------------------------------

print("\nCOMPARISON COMPLETE")
```

### Tasks

1. Compare the numerical ranges.
2. Investigate the influence of the extreme value.
3. Explain which scaling method is appropriate for different situations.
4. Try the experiment without the final observation.
5. Compare the results.

---

# PART 66 — PYTHON LABORATORY 06: FEATURE ENGINEERING

## Objective

Create useful features from an existing dataset.

Create:

`06_feature_engineering.py`

```python
import pandas as pd

import numpy as np

# --------------------------------
# CREATE DATA
# --------------------------------

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 104],

    "total_spent": [100, 250, 500, 800],

    "orders": [2, 5, 10, 8],

    "age": [20, 30, 40, 50],

    "registration_date": [
        "2024-01-01",
        "2024-02-01",
        "2024-03-01",
        "2024-04-01"
    ]
})

# --------------------------------
# DATE CONVERSION
# --------------------------------

df["registration_date"] = pd.to_datetime(
    df["registration_date"]
)

# --------------------------------
# NUMERICAL FEATURES
# --------------------------------

df["average_order_value"] = (
    df["total_spent"] /
    df["orders"]
)

df["age_squared"] = (
    df["age"] ** 2
)

df["log_total_spent"] = np.log1p(
    df["total_spent"]
)

# --------------------------------
# DATE FEATURES
# --------------------------------

df["registration_year"] = (
    df["registration_date"].dt.year
)

df["registration_month"] = (
    df["registration_date"].dt.month
)

df["registration_quarter"] = (
    df["registration_date"].dt.quarter
)

# --------------------------------
# DISPLAY
# --------------------------------

print(df)

print("\nFEATURE ENGINEERING COMPLETE")
```

### Tasks

1. Create five additional features.
2. Explain their mathematical meaning.
3. Investigate whether they contain useful information.
4. Identify possible leakage risks.
5. Document each new feature.

---

# PART 67 — PYTHON LABORATORY 07: COMPLETE PREPROCESSING PIPELINE

## Objective

Build a reusable preprocessing system for mixed numerical and categorical data.

Create:

`07_complete_preprocessing_pipeline.py`

```python
import pandas as pd

import numpy as np

import joblib

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.linear_model import LogisticRegression

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# --------------------------------
# 1. CREATE DATASET
# --------------------------------

df = pd.DataFrame({
    "age": [
        20, 25, 30, 35, 40,
        45, 50, 55, 60, 65,
        22, 28, 32, 38, 42
    ],

    "income": [
        20000, 25000, 30000, 35000,
        40000, 45000, 50000, 55000,
        60000, 65000, 22000, 28000,
        32000, 38000, 42000
    ],

    "country": [
        "Kenya", "Uganda", "Kenya",
        "Tanzania", "Uganda", "Kenya",
        "Tanzania", "Uganda", "Kenya",
        "Tanzania", "Kenya", "Uganda",
        "Kenya", "Tanzania", "Uganda"
    ],

    "subscription": [
        "Basic", "Premium", "Basic",
        "Enterprise", "Premium", "Basic",
        "Enterprise", "Premium", "Basic",
        "Enterprise", "Basic", "Premium",
        "Basic", "Enterprise", "Premium"
    ],

    "purchased": [
        0, 1, 0, 1, 1,
        0, 1, 1, 0, 1,
        0, 1, 0, 1, 1
    ]
})

# --------------------------------
# 2. SEPARATE FEATURES AND TARGET
# --------------------------------

X = df.drop(
    columns=["purchased"]
)

y = df["purchased"]

# --------------------------------
# 3. DEFINE FEATURE GROUPS
# --------------------------------

numerical_features = [
    "age",
    "income"
]

categorical_features = [
    "country",
    "subscription"
]

# --------------------------------
# 4. NUMERICAL PREPROCESSING
# --------------------------------

numerical_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),

    (
        "scaler",
        StandardScaler()
    )
])

# --------------------------------
# 5. CATEGORICAL PREPROCESSING
# --------------------------------

categorical_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="most_frequent")
    ),

    (
        "encoder",
        OneHotEncoder(handle_unknown="ignore")
    )
])

# --------------------------------
# 6. COLUMN TRANSFORMER
# --------------------------------

preprocessor = ColumnTransformer([
    (
        "numerical",
        numerical_pipeline,
        numerical_features
    ),

    (
        "categorical",
        categorical_pipeline,
        categorical_features
    )
])

# --------------------------------
# 7. COMPLETE PIPELINE
# --------------------------------

pipeline = Pipeline([
    (
        "preprocessor",
        preprocessor
    ),

    (
        "classifier",
        LogisticRegression(max_iter=1000)
    )
])

# --------------------------------
# 8. SPLIT DATA
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# 9. TRAIN
# --------------------------------

pipeline.fit(
    X_train,
    y_train
)

# --------------------------------
# 10. PREDICT
# --------------------------------

predictions = pipeline.predict(
    X_test
)

# --------------------------------
# 11. EVALUATE
# --------------------------------

print("ACCURACY")

print(
    accuracy_score(
        y_test,
        predictions
    )
)

print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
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
# 12. SAVE PIPELINE
# --------------------------------

joblib.dump(
    pipeline,
    "complete_preprocessing_pipeline.joblib"
)

print("\nPIPELINE SAVED")
```

**Important:** This tiny synthetic dataset is designed to demonstrate implementation, not to establish a meaningful predictive model. Use a sufficiently large, representative dataset for serious evaluation.

---

# PART 68 — ENGINEERING PROJECT

# 🏗️ PROJECT 01 — PROFESSIONAL DATA PREPROCESSING ENGINE

<details>
<summary><strong>Expand the full engineering specification</strong></summary>

## Project objective

Develop a reusable Python preprocessing engine that accepts structured datasets, investigates data quality, performs appropriate transformations and produces ML-ready data.

## Phase 1 — Data ingestion

Your engine must:

- Load CSV files.
- Load Excel files.
- Inspect dataset structure.
- Validate required columns.
- Record dataset dimensions.

## Phase 2 — Data profiling

Generate:

- Missing-value report.
- Duplicate report.
- Numerical statistics.
- Categorical statistics.
- Unique-value report.
- Data type report.

## Phase 3 — Data cleaning

Implement:

- Column-name normalization.
- Text normalization.
- Duplicate investigation.
- Invalid-value detection.
- Missing-value handling.
- Numerical validation.

## Phase 4 — Numerical processing

Implement:

- Mean imputation.
- Median imputation.
- Standard scaling.
- Min-Max scaling.
- Robust scaling.
- Log transformation.

## Phase 5 — Categorical processing

Implement:

- One-Hot Encoding.
- Ordinal Encoding.
- Unknown-category handling.
- Missing-category handling.

## Phase 6 — Feature engineering

Create:

- Mathematical features.
- Date features.
- Aggregation features.
- Interaction features.
- At least five problem-specific features.

## Phase 7 — Pipeline development

Build a reusable ColumnTransformer and Pipeline.

## Phase 8 — Testing

Test:

- Empty datasets.
- Missing columns.
- Missing values.
- Invalid values.
- Unknown categories.
- Duplicate records.
- Unexpected input types.

## Phase 9 — Documentation

Document:

- Architecture.
- Data assumptions.
- Transformation decisions.
- Feature definitions.
- Known limitations.
- Execution instructions.

</details>

## 68.1 Recommended project structure

```text
01-DATA-PREPROCESSING-ENGINE/
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_profiling.ipynb
│   ├── 02_missing_data.ipynb
│   ├── 03_outlier_analysis.ipynb
│   ├── 04_encoding.ipynb
│   ├── 05_scaling.ipynb
│   └── 06_feature_engineering.ipynb
│
├── src/
│   ├── __init__.py
│   │
│   ├── ingestion/
│   │   ├── __init__.py
│   │   └── load_data.py
│   │
│   ├── profiling/
│   │   ├── __init__.py
│   │   └── profile.py
│   │
│   ├── cleaning/
│   │   ├── __init__.py
│   │   └── clean.py
│   │
│   ├── validation/
│   │   ├── __init__.py
│   │   └── validate.py
│   │
│   ├── features/
│   │   ├── __init__.py
│   │   └── engineer.py
│   │
│   └── preprocessing/
│       ├── __init__.py
│       └── pipeline.py
│
├── tests/
│   ├── test_cleaning.py
│   ├── test_validation.py
│   ├── test_features.py
│   └── test_pipeline.py
│
├── reports/
│   ├── data_quality_report.md
│   └── figures/
│
├── artifacts/
│   └── preprocessing_pipeline.joblib
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 68.2 Project success criteria

Your project must:

- Load a real or appropriately constructed dataset.
- Generate a data quality report.
- Identify missing values.
- Investigate duplicates.
- Validate important fields.
- Implement numerical preprocessing.
- Implement categorical preprocessing.
- Create meaningful features.
- Build a reusable pipeline.
- Avoid fitting transformations on test data.
- Save and reload the pipeline.
- Include tests and documentation.

---

# PART 69 — COMMON DATA PREPROCESSING MISTAKES

| Mistake | Why it is problematic | Better approach |
|---|---|---|
| Replacing every missing value with zero | Zero may have a different meaning | Investigate missingness |
| Removing every outlier | Genuine rare events may be lost | Investigate the source |
| Scaling before splitting | Leakage risk | Fit scaler on training data |
| Encoding nominal categories as ordered numbers | Artificial ordering | Use suitable encoding |
| Applying log to negative values | Invalid transformation | Inspect domain |
| Dropping too many columns | Useful information may disappear | Evaluate relevance |
| Ignoring unknown categories | Inference failures | Define unknown handling |
| Engineering future information | Target leakage | Respect prediction time |
| Using the test set for tuning | Biased final evaluation | Tune using training data |
| Creating hundreds of unnecessary features | Complexity and overfitting risk | Validate feature usefulness |
| Saving only the estimator | Preprocessing may be lost | Save the complete pipeline |
| Ignoring data schemas | Inconsistent inference | Validate input schemas |

---

# PART 70 — PROFESSIONAL ENGINEERING PRACTICES

## 70.1 Write reusable functions

Avoid repeating the same cleaning logic throughout your project.

```python
def normalize_text(value):

    if not isinstance(value, str):

        return value

    return value.strip().lower()
```

## 70.2 Document transformations

Every transformation should have a reason.

Example:

```markdown
## Feature: average_order_value

Definition:
Total spending divided by number of orders.

Reason:
Represents average customer spending per order.

Input:
total_spent
orders

Output:
average_order_value

Limitations:
Requires a non-zero order count.
```

## 70.3 Use logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

logger.info("Starting preprocessing.")

logger.info("Dataset loaded.")

logger.warning("Missing values detected.")

logger.info("Preprocessing complete.")
```

## 70.4 Write tests

Example:

```python
import pandas as pd

from cleaning import normalize_column_names


def test_normalize_column_names():

    df = pd.DataFrame({
        "Customer Age": [20, 30],
        "Annual Income": [20000, 30000]
    })

    result = normalize_column_names(df)

    assert "customer_age" in result.columns

    assert "annual_income" in result.columns


if __name__ == "__main__":

    test_normalize_column_names()

    print("Tests passed.")
```

## 70.5 Use Git

```powershell
git status

git add MONTH-05-MACHINE-LEARNING/

git diff --cached --check

git commit -m "Add Month 05 Lesson 03 Data Preprocessing"

git push origin main
```

Review the staged files before committing.

---

# PART 71 — KNOWLEDGE ASSESSMENT

## Section A — Fundamentals

1. What is data preprocessing?
2. Why is data quality important?
3. What is data profiling?
4. What is structured data?
5. What is categorical data?
6. What is numerical data?
7. What is the difference between data cleaning and data transformation?

## Section B — Missing Values

8. What are missing values?
9. What does MCAR mean?
10. What does MAR mean?
11. What does MNAR mean?
12. What is mean imputation?
13. What is median imputation?
14. What is mode imputation?
15. What is KNN imputation?
16. What is iterative imputation?
17. What is a missingness indicator?
18. Why should imputers be fitted only on training data?

## Section C — Data Quality

19. What are duplicate observations?
20. Why are duplicates not always errors?
21. What is data validation?
22. What is the difference between an invalid value and an outlier?
23. What is the Z-score method?
24. What is IQR?
25. Why should outliers not automatically be deleted?

## Section D — Encoding

26. What is categorical encoding?
27. What is nominal data?
28. What is ordinal data?
29. What is Label Encoding?
30. What is Ordinal Encoding?
31. What is One-Hot Encoding?
32. What is frequency encoding?
33. How do you handle unknown categories?

## Section E — Numerical Transformation

34. What is standardization?
35. What is Min-Max scaling?
36. What is RobustScaler?
37. What is log transformation?
38. What is power transformation?
39. What is skewness?
40. What is kurtosis?

## Section F — Feature Engineering

41. What is feature engineering?
42. What is a mathematical interaction feature?
43. How do you extract date features?
44. What is cyclical encoding?
45. What is TF-IDF?
46. What is an aggregation feature?
47. What is feature selection?
48. What is mutual information?
49. What is multicollinearity?
50. What is Recursive Feature Elimination?

## Section G — Engineering

51. What is a Scikit-learn Pipeline?
52. What is ColumnTransformer?
53. What is a custom transformer?
54. What is data leakage?
55. Why is train-test separation important?
56. How does preprocessing differ for images and text?
57. How does preprocessing support RAG?
58. Why is model persistence important?
59. Why should preprocessing be reproducible?
60. What should a professional preprocessing engine contain?

---

# PART 72 — PRACTICAL ASSIGNMENTS

## Assignment 01 — Data Quality Investigation

Find a structured dataset.

Investigate:

- Dataset dimensions.
- Missing values.
- Duplicates.
- Data types.
- Invalid values.
- Numerical distributions.
- Categorical distributions.

Write a data quality report.

## Assignment 02 — Missing Data Experiment

Create three versions of a dataset using:

1. Mean imputation.
2. Median imputation.
3. KNN imputation.

Compare the results and explain the limitations.

## Assignment 03 — Outlier Investigation

Choose three numerical features.

For each:

- Create a histogram.
- Create a box plot.
- Calculate IQR.
- Calculate Z-scores.
- Investigate extreme values.
- Justify your treatment strategy.

## Assignment 04 — Categorical Encoding

Use a dataset containing nominal and ordinal variables.

Implement:

- One-Hot Encoding.
- Ordinal Encoding.
- Unknown-category handling.

Explain why you chose each method.

## Assignment 05 — Numerical Scaling

Compare:

- StandardScaler.
- MinMaxScaler.
- RobustScaler.

Investigate the influence of extreme values.

## Assignment 06 — Feature Engineering

Create at least ten features.

Include:

- Numerical transformations.
- Date features.
- Interaction features.
- Aggregation features.

Document their definitions.

## Assignment 07 — Complete Preprocessing Engine

Build the project in Part 68.

Your system should accept a dataset and produce:

- A data quality report.
- A cleaned representation.
- An engineered feature set.
- A fitted preprocessing pipeline.
- A reproducible output.

---

# PART 73 — SEVEN-DAY PRACTICAL STUDY SCHEDULE

| Day | Topics | Practical work |
|---|---|---|
| Day 1 | Data profiling and quality | Build a profiling tool |
| Day 2 | Missing values and duplicates | Implement imputation |
| Day 3 | Outliers and validation | Build outlier detection |
| Day 4 | Categorical encoding | Compare encoding techniques |
| Day 5 | Numerical transformation | Compare scaling methods |
| Day 6 | Feature engineering and selection | Create useful features |
| Day 7 | Pipelines and final project | Build preprocessing engine |

## Daily learning structure

```mermaid
flowchart TD
    A["THEORY"] --> B["MATHEMATICS"]
    B --> C["PYTHON IMPLEMENTATION"]
    C --> D["EXPERIMENTS"]
    D --> E["DOCUMENTATION"]
    E --> F["SELF-ASSESSMENT"]
```

Suggested study blocks:

- 30 minutes theory.
- 30 minutes mathematics.
- 60 minutes Python.
- 30 minutes experiments.
- 30 minutes documentation.

Adjust the schedule to your pace. Understanding is more important than rushing through the material.

---

# PART 74 — FINAL ENGINEERING CHECKLIST

## Data inspection

- [ ] Understand dataset structure.
- [ ] Inspect data types.
- [ ] Calculate missing percentages.
- [ ] Investigate duplicate records.
- [ ] Generate statistical summaries.
- [ ] Visualize distributions.

## Data cleaning

- [ ] Normalize column names.
- [ ] Handle inconsistent text.
- [ ] Investigate missing values.
- [ ] Implement appropriate imputation.
- [ ] Investigate invalid values.
- [ ] Investigate duplicates.
- [ ] Validate important fields.

## Numerical transformation

- [ ] Understand StandardScaler.
- [ ] Understand MinMaxScaler.
- [ ] Understand RobustScaler.
- [ ] Understand log transformation.
- [ ] Understand power transformation.
- [ ] Investigate skewness.
- [ ] Investigate outliers.

## Categorical transformation

- [ ] Understand nominal data.
- [ ] Understand ordinal data.
- [ ] Implement One-Hot Encoding.
- [ ] Implement Ordinal Encoding.
- [ ] Understand Label Encoding.
- [ ] Handle unknown categories.

## Feature engineering

- [ ] Create numerical features.
- [ ] Create date features.
- [ ] Create interaction features.
- [ ] Create aggregation features.
- [ ] Understand text preprocessing.
- [ ] Investigate feature importance.
- [ ] Understand feature selection.

## ML engineering

- [ ] Build a Pipeline.
- [ ] Build a ColumnTransformer.
- [ ] Understand custom transformers.
- [ ] Prevent data leakage.
- [ ] Save preprocessing artifacts.
- [ ] Load saved artifacts.
- [ ] Write tests.
- [ ] Document transformations.

## Final project

- [ ] Complete the Data Preprocessing Engine.
- [ ] Use a suitable dataset.
- [ ] Produce a data quality report.
- [ ] Build reusable transformations.
- [ ] Verify preprocessing behavior.
- [ ] Document all decisions.
- [ ] Publish the project in GitHub.

---

# PART 75 — LESSON SUMMARY

## What have we learned?

In this lesson, we explored how professional Machine Learning engineers prepare raw data before model training.

We covered the most important areas of data preparation:

1. Data inspection and profiling.
2. Missing-value investigation.
3. Imputation techniques.
4. Duplicate management.
5. Data validation.
6. Outlier detection.
7. Categorical encoding.
8. Numerical scaling.
9. Distribution transformations.
10. Feature engineering.
11. Feature selection.
12. Scikit-learn Pipelines.
13. ColumnTransformer.
14. Leakage prevention.
15. Reproducible preprocessing.

## The complete preprocessing architecture

```mermaid
flowchart TD
    A["RAW DATA"] --> B["DATA PROFILING"]
    B --> C["DATA VALIDATION"]
    C --> D["DATA CLEANING"]
    D --> E["MISSING VALUE HANDLING"]
    E --> F["OUTLIER INVESTIGATION"]
    F --> G["FEATURE TRANSFORMATION"]
    G --> H["FEATURE ENGINEERING"]
    H --> I["FEATURE SELECTION"]
    I --> J["PREPROCESSING PIPELINE"]
    J --> K["MACHINE LEARNING MODEL"]
```

## Three engineering principles to remember

> UNDERSTAND YOUR DATA BEFORE TRANSFORMING IT.

> FIT PREPROCESSING ON TRAINING DATA ONLY.

> EVERY FEATURE SHOULD HAVE A REASON TO EXIST.

---

# PART 76 — PROFESSIONAL LEARNING RESOURCES

Use these official resources to strengthen your knowledge.

| Resource | Learning focus |
|---|---|
| [Pandas Documentation](https://pandas.pydata.org/docs/) | Data cleaning and manipulation |
| [NumPy Documentation](https://numpy.org/doc/) | Numerical operations |
| [Scikit-learn Preprocessing](https://scikit-learn.org/stable/modules/preprocessing.html) | Encoding and scaling |
| [Scikit-learn Imputation](https://scikit-learn.org/stable/modules/impute.html) | Missing values |
| [Scikit-learn Pipelines](https://scikit-learn.org/stable/modules/compose.html) | Reusable preprocessing |
| [Scikit-learn Feature Selection](https://scikit-learn.org/stable/modules/feature_selection.html) | Feature selection |
| [Matplotlib](https://matplotlib.org/stable/) | Data visualization |
| [Seaborn](https://seaborn.pydata.org/) | Statistical visualization |
| [PyTorch](https://pytorch.org/docs/stable/) | Deep Learning data preparation |
| [Hugging Face](https://huggingface.co/docs) | Text and LLM data processing |

## Recommended reading order

1. Pandas data manipulation.
2. Missing-value handling.
3. Scikit-learn preprocessing.
4. Scikit-learn pipelines.
5. Feature selection.
6. Practical dataset experiments.

---

# 🎓 FINAL MESSAGE — BECOME A DATA ENGINEER, NOT JUST A MODEL TRAINER

You now understand something extremely important about Machine Learning.

A Machine Learning system does not begin with an algorithm.

It begins with information.

A professional engineer must understand where that information comes from, what it represents, whether it is trustworthy and how it should be transformed.

Your ability to prepare data correctly will influence every future stage of your AI engineering journey.

The same principles will appear again when we study:

- Neural Networks.
- Computer Vision.
- Natural Language Processing.
- Large Language Models.
- Retrieval-Augmented Generation.
- AI Agents.
- Production AI Systems.

**Keep building. Keep experimenting. Document every discovery.**

---

<p align="center">

## AI SYSTEMS ENGINEERING — MONTH 05

### MACHINE LEARNING ENGINEERING

**DATA QUALITY · FEATURE ENGINEERING · REPRODUCIBILITY**

*Building the foundation of intelligent systems, one dataset at a time.*

</p>

---

**NEXT LESSON — LESSON 04**

# SUPERVISED LEARNING — REGRESSION AND CLASSIFICATION

We will move deeper into actual Machine Learning algorithms.

Topics will include:

- Linear Regression.
- Multiple Linear Regression.
- Polynomial Regression.
- Logistic Regression.
- Decision Trees.
- Random Forests.
- K-Nearest Neighbors.
- Support Vector Machines.
- Naive Bayes.
- Gradient Boosting.
- Mathematical foundations.
- Loss functions.
- Optimization.
- Practical model comparison.
- Engineering projects.

**Our next objective: Understand how Machine Learning algorithms actually learn from prepared data and make predictions.**