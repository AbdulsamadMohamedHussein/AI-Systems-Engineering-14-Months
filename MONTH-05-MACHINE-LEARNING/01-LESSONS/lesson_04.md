# 🧠 LESSON 04 — SUPERVISED LEARNING: REGRESSION AND CLASSIFICATION

<p align="center">

![Month](https://img.shields.io/badge/MONTH-05-blue?style=for-the-badge)
![Lesson](https://img.shields.io/badge/LESSON-04-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/SCIKIT--LEARN-MACHINE_LEARNING-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/STATUS-IN_PROGRESS-16A34A?style=for-the-badge)

</p>

<p align="center">

## SUPERVISED MACHINE LEARNING

### Teaching Machines to Learn from Examples and Make Predictions

**14-MONTH PROFESSIONAL AI SYSTEMS ENGINEERING PROGRAMME**

</p>

<p align="center">

**UNDERSTAND · MATHEMATICS · IMPLEMENT · TRAIN · EVALUATE · OPTIMIZE**

</p>

<p align="center">

*From labeled datasets to intelligent predictive systems.*

</p>

---

# 📚 TABLE OF CONTENTS

1. Introduction to Supervised Learning
2. Learning Objectives
3. Understanding Machine Learning Problems
4. What Is Supervised Learning?
5. How Supervised Learning Works
6. Features and Labels
7. Training Data and Testing Data
8. Regression vs Classification
9. Mathematical Foundations
10. Linear Regression
11. Simple Linear Regression
12. Multiple Linear Regression
13. Regression Mathematics
14. Cost Functions
15. Mean Squared Error
16. Mean Absolute Error
17. Root Mean Squared Error
18. Gradient Descent
19. Learning Rate
20. Polynomial Regression
21. Regularization
22. Ridge Regression
23. Lasso Regression
24. Elastic Net
25. Logistic Regression
26. Binary Classification
27. Multiclass Classification
28. Sigmoid Function
29. Softmax Function
30. Decision Boundaries
31. K-Nearest Neighbors
32. Distance Metrics
33. Decision Trees
34. Entropy
35. Information Gain
36. Gini Impurity
37. Random Forest
38. Ensemble Learning
39. Bagging
40. Support Vector Machines
41. Kernel Trick
42. Naive Bayes
43. Gaussian Naive Bayes
44. Gradient Boosting
45. AdaBoost
46. Gradient Boosting Machines
47. HistGradientBoosting
48. XGBoost and Related Frameworks
49. Classification Evaluation
50. Confusion Matrix
51. Accuracy
52. Precision
53. Recall
54. F1 Score
55. ROC Curve
56. AUC
57. Precision-Recall Curve
58. Regression Evaluation
59. R-Squared
60. Adjusted R-Squared
61. Cross-Validation
62. Hyperparameter Tuning
63. Grid Search
64. Randomized Search
65. Learning Curves
66. Overfitting
67. Underfitting
68. Bias-Variance Tradeoff
69. Class Imbalance
70. Decision Thresholds
71. Model Interpretability
72. Feature Importance
73. SHAP Fundamentals
74. Model Persistence
75. Production Prediction Architecture
76. Python Laboratory 01 — Linear Regression
77. Python Laboratory 02 — Multiple Regression
78. Python Laboratory 03 — Polynomial Regression
79. Python Laboratory 04 — Logistic Regression
80. Python Laboratory 05 — KNN Classification
81. Python Laboratory 06 — Decision Trees and Random Forest
82. Python Laboratory 07 — Support Vector Machines
83. Python Laboratory 08 — Naive Bayes
84. Python Laboratory 09 — Gradient Boosting
85. Python Laboratory 10 — Model Evaluation
86. Python Laboratory 11 — Hyperparameter Optimization
87. Python Laboratory 12 — Complete ML Pipeline
88. Engineering Project 01 — House Price Prediction
89. Engineering Project 02 — Customer Classification
90. Engineering Project 03 — Complete Supervised Learning System
91. Common Engineering Mistakes
92. Professional ML Engineering Practices
93. Knowledge Assessment
94. Practical Assignments
95. Seven-Day Study Schedule
96. Final Engineering Checklist
97. Lesson Summary
98. Learning Resources

---

# PART 01 — INTRODUCTION

## 1.1 Welcome to Supervised Learning

Welcome to Lesson 04.

In our previous lessons, we established the foundations of Machine Learning.

We learned:

- What Artificial Intelligence means.
- How Machine Learning relates to AI.
- How Deep Learning works.
- How neural networks process information.
- How Python supports AI development.
- How to inspect and prepare datasets.
- How to clean missing and incorrect data.
- How to engineer useful features.
- How to build reusable preprocessing pipelines.

Now we are going to learn something extremely important:

**HOW DOES A MACHINE LEARNING ALGORITHM LEARN TO MAKE PREDICTIONS?**

Imagine a company gives you 10,000 historical house records.

Each record contains:

- House size.
- Number of bedrooms.
- Number of bathrooms.
- Location.
- Property age.
- Historical selling price.

The company wants an intelligent system that predicts the price of a new house.

You have historical examples, so you can teach a computer to discover relationships between the inputs and the known prices.

This is supervised learning.

Another company gives you customer information and asks:

"Will this customer purchase our product?"

This is another supervised learning problem, but the output is a category rather than a continuous numerical value.

These two problems introduce the two major branches of supervised learning:

<grid columns={2} gap={3}>
  <grid-item>
    ![Regression visualization](https://scikit-learn.org/stable/_images/sphx_glr_plot_ols_001.png)
    **REGRESSION**

    <text color="secondary" size="sm">Predict continuous numerical values.</text>
    Examples: prices, revenue, temperature.
  </grid-item>
  <grid-item>
    ![Classification visualization](https://scikit-learn.org/stable/_images/sphx_glr_plot_classifier_comparison_001.png)
    **CLASSIFICATION**

    <text color="secondary" size="sm">Predict discrete classes or categories.</text>
    Examples: spam, fraud, customer categories.
  </grid-item>
</grid>

## 1.2 The central objective

By the end of this lesson, you should understand how to:

1. Identify a supervised learning problem.
2. Prepare features and labels.
3. Select a suitable algorithm.
4. Understand the mathematical foundations.
5. Train a model.
6. Evaluate its predictions.
7. Identify overfitting and underfitting.
8. Optimize hyperparameters.
9. Compare different algorithms.
10. Build complete predictive systems.

---

# PART 02 — LEARNING OBJECTIVES

## 2.1 Theoretical objectives

Understand:

- Supervised learning.
- Regression.
- Classification.
- Training and testing.
- Loss functions.
- Optimization.
- Gradient descent.
- Regularization.
- Decision boundaries.
- Classification metrics.
- Regression metrics.
- Cross-validation.
- Generalization.
- Model complexity.

## 2.2 Practical objectives

Become comfortable with:

| Technology | Purpose |
|---|---|
| Python | Programming |
| NumPy | Numerical computing |
| Pandas | Dataset manipulation |
| Matplotlib | Visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | ML algorithms |
| Joblib | Model persistence |
| SciPy | Scientific computing |

## 2.3 Algorithms you will implement

**Regression**

- Linear Regression.
- Multiple Linear Regression.
- Polynomial Regression.
- Ridge Regression.
- Lasso Regression.
- Elastic Net.

**Classification**

- Logistic Regression.
- K-Nearest Neighbors.
- Decision Trees.
- Random Forest.
- Support Vector Machines.
- Naive Bayes.
- Gradient Boosting.

---

# PART 03 — WHAT IS SUPERVISED LEARNING?

## 3.1 Definition

Supervised Learning is a Machine Learning approach in which an algorithm learns relationships between input features and known target labels using labeled training examples.

The algorithm receives:

1. Input information.
2. The correct output associated with that information.

It uses these examples to learn a function that can make predictions on previously unseen inputs.

Mathematically:

\[
f:X\rightarrow Y
\]

Where:

- \(X\) represents input features.
- \(Y\) represents target values.
- \(f\) represents the learned predictive function.

## 3.2 A simple example

Consider this dataset:

| Study Hours | Exam Score |
|---:|---:|
| 1 | 40 |
| 2 | 45 |
| 3 | 55 |
| 4 | 65 |
| 5 | 75 |

The algorithm receives study hours as input and exam scores as target values.

It learns a relationship between them.

Now provide:

```text
Study Hours = 6
```

The model produces an estimated score.

The prediction may not be exact because the model has learned an approximation from the training examples.

## 3.3 Visual learning process

```mermaid
flowchart TD
    A["LABELED DATASET"] --> B["FEATURES X"]
    A --> C["TARGET Y"]
    B --> D["LEARNING ALGORITHM"]
    C --> D
    D --> E["TRAINED MODEL"]
    E --> F["NEW INPUT"]
    F --> G["PREDICTION"]
    G --> H["EVALUATION"]
```

## 3.4 Why is it called supervised?

Think about a student learning mathematics.

The student receives questions and their correct answers.

By studying examples, the student learns how to solve similar questions.

Supervised learning follows a related principle.

The algorithm learns from examples where the expected answer is already known.

---

# PART 04 — UNDERSTANDING FEATURES AND LABELS

## 4.1 What are features?

Features are the input variables used by an ML algorithm to make predictions.

Example:

| Age | Income | Orders | Purchased |
|---:|---:|---:|---:|
| 20 | 20000 | 2 | 0 |
| 25 | 30000 | 5 | 1 |
| 30 | 40000 | 7 | 1 |

Features:

- Age.
- Income.
- Orders.

Target:

- Purchased.

## 4.2 What is a target?

A target is the variable the model is trained to predict.

In regression, the target is numerical.

In classification, the target represents a class.

## 4.3 Separate X and y using Pandas

```python
import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, 30, 35, 40],
    "income": [20000, 30000, 40000, 50000, 60000],
    "orders": [2, 5, 7, 9, 12],
    "purchased": [0, 1, 1, 1, 0]
})

# Input features
X = df[
    ["age", "income", "orders"]
]

# Target
y = df["purchased"]

print("FEATURES:")
print(X)

print("\nTARGET:")
print(y)
```

## 4.4 Understanding feature dimensions

Suppose:

- 1,000 observations.
- 5 input features.

The shape of X is:

\[
X\in\mathbb{R}^{1000\times5}
\]

The target shape for ordinary single-output regression or classification is commonly:

\[
y\in\mathbb{R}^{1000}
\]

Python:

```python
print("X shape:", X.shape)
print("y shape:", y.shape)
```

Understanding dimensions is essential when working with NumPy, Scikit-learn and Deep Learning frameworks.

---

# PART 05 — TRAINING DATA AND TESTING DATA

## 5.1 Why divide datasets?

A model should not only memorize the examples it has already seen.

We want it to perform well on new observations.

Therefore, we separate the dataset into different subsets.

**Training data**

Used to fit the model.

**Validation data**

Used during model development, selection and tuning.

**Testing data**

Used for final evaluation after development decisions have been made.

## 5.2 Common dataset division

A possible strategy:

| Dataset | Percentage |
|---|---:|
| Training | 70% |
| Validation | 15% |
| Testing | 15% |

Another common approach is 80% training and 20% testing, combined with cross-validation on training data.

The correct division depends on dataset size, data structure and the evaluation objective.

## 5.3 Train-test splitting

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("Training labels:", y_train.shape)
print("Testing labels:", y_test.shape)
```

## 5.4 Understanding random_state

```python
random_state=42
```

This controls the pseudorandom split so that you can reproduce the same result under the same conditions.

The number 42 has no special mathematical advantage.

## 5.5 Stratified splitting

Classification datasets may have imbalanced classes.

Stratification helps preserve class proportions between the training and testing subsets.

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

Do not use stratification blindly for regression targets. For regression, splitting strategies should reflect the structure of the problem.

## 5.6 Time-series consideration

If you are predicting future values from historical information, random splitting may be inappropriate.

Use chronological splitting so future information does not influence the training process.

---

# PART 06 — REGRESSION VS CLASSIFICATION

## 6.1 Regression

Regression predicts continuous numerical values.

Examples:

- House prices.
- Temperature.
- Revenue.
- Electricity consumption.
- Delivery time.
- Product demand.

Example:

```text
Input:
House size = 150 square metres

Prediction:
Estimated price = 250000
```

The output is numerical.

## 6.2 Classification

Classification predicts discrete categories.

Examples:

- Spam or not spam.
- Fraudulent or legitimate.
- Customer category.
- Disease category.
- Image class.

Example:

```text
Input:
Email content

Prediction:
Spam
```

The output is a class label.

## 6.3 Comparison

| Property | Regression | Classification |
|---|---|---|
| Output | Continuous value | Discrete class |
| Example | House price | Spam detection |
| Target | Numerical | Categorical |
| Common loss | MSE | Log loss |
| Evaluation | MAE, RMSE, R² | Precision, Recall, F1 |
| Algorithms | Linear Regression | Logistic Regression |

## 6.4 Important distinction

Logistic Regression is used for classification despite having the word "Regression" in its name.

It estimates class probabilities through a logistic function.

---

# PART 07 — MATHEMATICAL FOUNDATIONS

## 7.1 What is a mathematical model?

A mathematical model represents a relationship between variables using mathematical expressions.

For example:

\[
y=mx+c
\]

Where:

- \(x\): input.
- \(y\): predicted output.
- \(m\): slope.
- \(c\): intercept.

Machine Learning algorithms learn parameters that define predictive functions.

## 7.2 Vectors

A vector represents a collection of numerical values.

\[
X=
\begin{bmatrix}
20\\
30\\
40
\end{bmatrix}
\]

Python:

```python
import numpy as np

X = np.array([
    20,
    30,
    40
])

print(X)
```

## 7.3 Matrices

A matrix represents values arranged in rows and columns.

\[
X=
\begin{bmatrix}
20 & 20000\\
30 & 30000\\
40 & 40000
\end{bmatrix}
\]

Python:

```python
import numpy as np

X = np.array([
    [20, 20000],
    [30, 30000],
    [40, 40000]
])

print(X)

print("Shape:", X.shape)
```

## 7.4 Dot product

The dot product is an important mathematical operation in ML.

For two vectors:

\[
a=
\begin{bmatrix}
1\\2
\end{bmatrix}
\]

\[
b=
\begin{bmatrix}
3\\4
\end{bmatrix}
\]

Then:

\[
a\cdot b=(1\times3)+(2\times4)=11
\]

Python:

```python
import numpy as np

a = np.array([1, 2])

b = np.array([3, 4])

result = np.dot(a, b)

print(result)
```

Dot products appear throughout linear models and neural networks.

---

# PART 08 — LINEAR REGRESSION

## 8.1 What is Linear Regression?

Linear Regression is a supervised learning algorithm used to predict numerical values by modeling a linear relationship between input features and a target.

It is one of the foundational algorithms in Machine Learning.

## 8.2 Simple Linear Regression

Simple Linear Regression uses one input feature.

Its mathematical representation is:

\[
\hat y=wx+b
\]

Where:

- \(\hat y\): predicted value.
- \(w\): weight or slope.
- \(x\): input feature.
- \(b\): bias or intercept.

## 8.3 Example

Suppose we want to predict examination scores using study hours.

| Hours | Score |
|---:|---:|
| 1 | 40 |
| 2 | 50 |
| 3 | 60 |
| 4 | 70 |
| 5 | 80 |

A possible relationship is:

\[
\hat y=10x+30
\]

For six study hours:

\[
\hat y=10(6)+30
\]

\[
\hat y=90
\]

This is an illustrative relationship, not a guarantee that real study data follows this exact pattern.

## 8.4 Visualize the relationship

```python
import numpy as np
import matplotlib.pyplot as plt

hours = np.array([1, 2, 3, 4, 5])

scores = np.array([40, 50, 60, 70, 80])

plt.figure(figsize=(9, 5))

plt.scatter(
    hours,
    scores,
    label="Actual observations"
)

plt.plot(
    hours,
    10 * hours + 30,
    label="Linear relationship"
)

plt.title("Study Hours and Exam Scores")

plt.xlabel("Study Hours")
plt.ylabel("Exam Score")

plt.legend()

plt.grid(alpha=0.3)

plt.show()
```

## 8.5 Implement Linear Regression using Scikit-learn

```python
import numpy as np

from sklearn.linear_model import LinearRegression

# Input feature
X = np.array([
    [1],
    [2],
    [3],
    [4],
    [5]
])

# Target
y = np.array([
    40,
    50,
    60,
    70,
    80
])

# Create model
model = LinearRegression()

# Train
model.fit(X, y)

# Predict
prediction = model.predict(
    np.array([[6]])
)

print("Slope:", model.coef_)

print("Intercept:", model.intercept_)

print("Prediction:", prediction)
```

## 8.6 Understanding model parameters

```python
print("Weights:")
print(model.coef_)

print("Bias:")
print(model.intercept_)
```

The model learns these parameters from the training examples.

## 8.7 Predict multiple values

```python
new_hours = np.array([
    [6],
    [7],
    [8],
    [9]
])

predictions = model.predict(
    new_hours
)

for hour, prediction in zip(
    new_hours.flatten(),
    predictions
):

    print(
        f"{hour} hours -> {prediction:.2f}"
    )
```

## 8.8 Understanding limitations

Linear Regression assumes a linear relationship in its modeled feature representation.

It can perform poorly when:

- Relationships are strongly nonlinear.
- Important features are missing.
- Data contains severe measurement errors.
- The relationship changes over time.
- The model's assumptions are inappropriate.

---

# PART 09 — MULTIPLE LINEAR REGRESSION

## 9.1 What is Multiple Linear Regression?

Multiple Linear Regression uses more than one input feature to predict a numerical target.

For house prices:

- Size.
- Bedrooms.
- Bathrooms.
- Age.

The mathematical model becomes:

\[
\hat y=w_1x_1+w_2x_2+\cdots+w_nx_n+b
\]

## 9.2 Example

```python
import pandas as pd

df = pd.DataFrame({
    "size": [80, 100, 120, 150, 180, 200],
    "bedrooms": [2, 2, 3, 3, 4, 4],
    "bathrooms": [1, 2, 2, 2, 3, 3],
    "price": [100000, 130000, 160000, 190000, 240000, 270000]
})

X = df[
    ["size", "bedrooms", "bathrooms"]
]

y = df["price"]

print(X)
print(y)
```

## 9.3 Train a model

```python
from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression

from sklearn.metrics import mean_absolute_error

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.33,
    random_state=42
)

model = LinearRegression()

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    "MAE:",
    mean_absolute_error(
        y_test,
        predictions
    )
)

print("Coefficients:", model.coef_)

print("Intercept:", model.intercept_)
```

This small dataset is intended to demonstrate the mechanics, not reliable real-world prediction.

## 9.4 Feature coefficients

Each coefficient describes the model's estimated change in prediction associated with a one-unit change in that feature, holding the other modeled features constant.

Coefficient interpretation requires attention to:

- Feature units.
- Feature correlations.
- Scaling.
- Model assumptions.

A coefficient does not automatically represent a causal effect.

---

# PART 10 — COST FUNCTIONS

## 10.1 What is a cost function?

A cost function measures how far predictions are from the correct target values.

Suppose:

Actual values:

```text
10, 20, 30
```

Predictions:

```text
12, 18, 35
```

The model makes errors.

A cost function converts these errors into a numerical measure that can be minimized during training.

## 10.2 Prediction error

\[
e_i=y_i-\hat y_i
\]

Where:

- \(y_i\): actual value.
- \(\hat y_i\): predicted value.

## 10.3 Mean Squared Error

\[
MSE=\frac{1}{n}
\sum_{i=1}^{n}
(y_i-\hat y_i)^2
\]

Squaring errors makes larger errors contribute more strongly.

Python:

```python
import numpy as np

actual = np.array([
    10,
    20,
    30
])

predicted = np.array([
    12,
    18,
    35
])

mse = np.mean(
    (actual - predicted) ** 2
)

print("MSE:", mse)
```

## 10.4 Mean Absolute Error

\[
MAE=\frac{1}{n}
\sum_{i=1}^{n}
|y_i-\hat y_i|
\]

Python:

```python
mae = np.mean(
    np.abs(actual - predicted)
)

print("MAE:", mae)
```

MAE is expressed in the same units as the target.

## 10.5 Root Mean Squared Error

\[
RMSE=\sqrt{MSE}
\]

Python:

```python
rmse = np.sqrt(mse)

print("RMSE:", rmse)
```

## 10.6 Compare the three metrics

| Metric | Interpretation |
|---|---|
| MAE | Average absolute prediction error |
| MSE | Average squared prediction error |
| RMSE | Square root of average squared error |

Choose metrics based on the real-world cost of prediction errors.

---

# PART 11 — GRADIENT DESCENT

## 11.1 What is Gradient Descent?

Gradient Descent is an optimization algorithm used to minimize a differentiable objective function.

It updates model parameters in a direction that reduces the objective.

The general update rule is:

\[
w_{new}=w_{old}-\alpha
\frac{\partial J}{\partial w}
\]

Where:

- \(w\): model parameter.
- \(\alpha\): learning rate.
- \(J\): objective function.

## 11.2 Understanding the learning rate

The learning rate controls the size of parameter updates.

A very small learning rate can make training slow.

A very large learning rate can cause unstable updates or prevent convergence.

## 11.3 A simple mathematical implementation

```python
import numpy as np

# Data
X = np.array([1, 2, 3, 4, 5], dtype=float)

y = np.array([2, 4, 6, 8, 10], dtype=float)

# Parameters
w = 0.0

b = 0.0

learning_rate = 0.01

epochs = 1000

n = len(X)

loss_history = []

for epoch in range(epochs):

    predictions = w * X + b

    errors = predictions - y

    loss = np.mean(errors ** 2)

    dw = (2 / n) * np.sum(errors * X)

    db = (2 / n) * np.sum(errors)

    w -= learning_rate * dw

    b -= learning_rate * db

    loss_history.append(loss)

print("Weight:", w)

print("Bias:", b)

print("Final loss:", loss_history[-1])
```

## 11.4 Visualize loss

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 5))

plt.plot(loss_history)

plt.title("Gradient Descent Training Loss")

plt.xlabel("Epoch")

plt.ylabel("MSE")

plt.grid(alpha=0.3)

plt.show()
```

## 11.5 Important concepts

**Epoch**

One complete pass through the training data in a training procedure.

**Batch Gradient Descent**

Uses the entire training dataset for each gradient update.

**Stochastic Gradient Descent**

Uses individual observations for updates.

**Mini-Batch Gradient Descent**

Uses small batches of observations.

Mini-batch methods are especially important in Deep Learning.

---

# PART 12 — POLYNOMIAL REGRESSION

## 12.1 Why do we need Polynomial Regression?

Not every relationship is linear.

For example, the relationship between a feature and a target may be curved.

Polynomial Regression adds polynomial terms to a linear model.

\[
\hat y=w_0+w_1x+w_2x^2
\]

## 12.2 Generate sample data

```python
import numpy as np

import matplotlib.pyplot as plt

np.random.seed(42)

X = np.linspace(
    -3,
    3,
    100
)

y = 2 * X**2 + 3 * X + 5

noise = np.random.normal(
    0,
    2,
    size=100
)

y = y + noise

plt.scatter(X, y)

plt.title("Nonlinear Dataset")

plt.xlabel("X")

plt.ylabel("Y")

plt.show()
```

## 12.3 Implement Polynomial Regression

```python
from sklearn.preprocessing import PolynomialFeatures

from sklearn.linear_model import LinearRegression

from sklearn.pipeline import Pipeline

import numpy as np

X = X.reshape(-1, 1)

model = Pipeline([
    (
        "polynomial",
        PolynomialFeatures(
            degree=2,
            include_bias=False
        )
    ),

    (
        "regression",
        LinearRegression()
    )
])

model.fit(X, y)

predictions = model.predict(X)

print("Training complete.")
```

## 12.4 Visualize predictions

```python
import matplotlib.pyplot as plt

plt.scatter(
    X,
    y,
    label="Actual"
)

plt.plot(
    X,
    predictions,
    label="Predicted",
    linewidth=2
)

plt.title("Polynomial Regression")

plt.legend()

plt.show()
```

## 12.5 Polynomial degree

A higher polynomial degree creates a more complex model.

For example:

Degree 1:

\[
y=w_0+w_1x
\]

Degree 2:

\[
y=w_0+w_1x+w_2x^2
\]

Degree 3:

\[
y=w_0+w_1x+w_2x^2+w_3x^3
\]

A high degree can overfit the training data.

Use validation to choose an appropriate degree.

---

# PART 13 — REGULARIZATION

## 13.1 What is regularization?

Regularization adds a penalty to the learning objective to discourage overly complex parameter values.

It can help control overfitting.

## 13.2 Ridge Regression

Ridge Regression uses an L2 penalty.

\[
J(w)=MSE+\lambda\sum_jw_j^2
\]

The penalty discourages large coefficients.

Python:

```python
from sklearn.linear_model import Ridge

model = Ridge(
    alpha=1.0
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(predictions)
```

## 13.3 Lasso Regression

Lasso uses an L1 penalty.

\[
J(w)=MSE+\lambda\sum_j|w_j|
\]

It can set some coefficients to exactly zero.

Python:

```python
from sklearn.linear_model import Lasso

model = Lasso(
    alpha=0.1,
    max_iter=10000
)

model.fit(
    X_train,
    y_train
)

print(model.coef_)
```

## 13.4 Elastic Net

Elastic Net combines L1 and L2 penalties.

```python
from sklearn.linear_model import ElasticNet

model = ElasticNet(
    alpha=0.1,
    l1_ratio=0.5,
    max_iter=10000
)

model.fit(
    X_train,
    y_train
)

print(model.coef_)
```

## 13.5 Comparing regularization

| Algorithm | Penalty |
|---|---|
| Ridge | L2 |
| Lasso | L1 |
| Elastic Net | L1 + L2 |

Regularization strength must be selected using an appropriate validation strategy.

---

# PART 14 — LOGISTIC REGRESSION

## 14.1 What is Logistic Regression?

Logistic Regression is a supervised learning algorithm used primarily for classification.

It estimates the probability of a class using a logistic function.

Despite its name, it is a classification algorithm.

## 14.2 Sigmoid function

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

The sigmoid function maps a real-valued input to a value between 0 and 1.

## 14.3 Python implementation

```python
import numpy as np

def sigmoid(z):

    return 1 / (1 + np.exp(-z))


values = np.array([
    -5,
    -2,
    0,
    2,
    5
])

print(sigmoid(values))
```

## 14.4 Understanding probability

A binary classifier may output:

```text
Probability of class 1 = 0.85
```

With a default threshold of 0.5, the predicted class would be 1.

However, the best decision threshold depends on the application and the costs of different mistakes.

## 14.5 Logistic Regression implementation

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score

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

model = Pipeline([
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
        LogisticRegression(max_iter=3000)
    )
])

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    "Accuracy:",
    accuracy_score(
        y_test,
        predictions
    )
)
```

## 14.6 Predict probabilities

```python
probabilities = model.predict_proba(
    X_test
)

print(probabilities[:5])
```

Each row contains estimated probabilities for the model's classes.

---

# PART 15 — MULTICLASS CLASSIFICATION

## 15.1 What is multiclass classification?

Multiclass classification predicts one class from three or more possible classes.

Example:

```text
Class 0: Cat
Class 1: Dog
Class 2: Bird
```

## 15.2 Softmax function

Softmax converts a vector of scores into a probability distribution.

\[
P(y=i)=
\frac{e^{z_i}}
{\sum_je^{z_j}}
\]

The resulting probabilities sum to 1.

## 15.3 Python implementation

```python
import numpy as np

def softmax(values):

    shifted = values - np.max(values)

    exponentials = np.exp(shifted)

    return (
        exponentials /
        np.sum(exponentials)
    )


scores = np.array([
    2.0,
    1.0,
    0.5
])

probabilities = softmax(scores)

print(probabilities)

print("Sum:", probabilities.sum())
```

## 15.4 Multiclass Logistic Regression

```python
from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import classification_report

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

model = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "classifier",
        LogisticRegression(max_iter=2000)
    )
])

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    classification_report(
        y_test,
        predictions
    )
)
```

---

# PART 16 — K-NEAREST NEIGHBORS

## 16.1 What is KNN?

K-Nearest Neighbors is a supervised learning algorithm that predicts using nearby observations in feature space.

For classification, it commonly predicts the most frequent class among the selected neighbors.

For regression, it can predict an average of neighboring target values.

## 16.2 Understanding K

The K parameter controls how many neighbors are considered.

Example:

```text
K = 3

Consider the three closest observations.
```

## 16.3 Euclidean distance

\[
d(x,y)=
\sqrt{
\sum_{i=1}^{n}(x_i-y_i)^2
}
\]

Python:

```python
import numpy as np

point_a = np.array([2, 3])

point_b = np.array([5, 7])

distance = np.sqrt(
    np.sum(
        (point_a - point_b) ** 2
    )
)

print(distance)
```

## 16.4 Manhattan distance

\[
d(x,y)=\sum_i|x_i-y_i|
\]

Python:

```python
distance = np.sum(
    np.abs(point_a - point_b)
)

print(distance)
```

## 16.5 KNN classification

```python
from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.neighbors import KNeighborsClassifier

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

model = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "knn",
        KNeighborsClassifier(
            n_neighbors=5
        )
    )
])

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    "Accuracy:",
    accuracy_score(
        y_test,
        predictions
    )
)
```

## 16.6 Advantages and limitations

Advantages:

- Easy to understand.
- Simple implementation.
- Can model nonlinear decision boundaries.

Limitations:

- Prediction can become expensive for large datasets.
- Sensitive to feature scaling.
- Sensitive to irrelevant features.
- Performance depends on the distance metric and K value.

---

# PART 17 — DECISION TREES

## 17.1 What is a Decision Tree?

A Decision Tree learns a sequence of feature-based decisions.

Example:

```text
Is income greater than 30000?
       |
   +---+---+
   |       |
  YES      NO
   |       |
 Is age   Predict
 above 25? No
   |
 +---+---+
 |       |
YES      NO
 |       |
Predict  Predict
Yes      No
```

## 17.2 Important terminology

**Root node**

The first decision.

**Internal node**

A decision within the tree.

**Branch**

The result of a decision.

**Leaf node**

The final prediction.

**Tree depth**

The maximum number of decision levels.

## 17.3 Entropy

Entropy measures class uncertainty.

\[
H(S)=
-\sum_i p_i\log_2(p_i)
\]

For a perfectly pure node, entropy is zero.

## 17.4 Gini impurity

\[
Gini(S)=1-\sum_i p_i^2
\]

Gini impurity is another criterion used to evaluate classification splits.

## 17.5 Decision Tree implementation

```python
from sklearn.datasets import load_iris

from sklearn.tree import DecisionTreeClassifier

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

model = DecisionTreeClassifier(
    max_depth=4,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    "Accuracy:",
    accuracy_score(
        y_test,
        predictions
    )
)
```

## 17.6 Visualize the tree

```python
import matplotlib.pyplot as plt

from sklearn.tree import plot_tree

plt.figure(figsize=(18, 10))

plot_tree(
    model,
    feature_names=dataset.feature_names,
    class_names=dataset.target_names,
    filled=True,
    rounded=True
)

plt.title("Decision Tree Visualization")

plt.show()
```

## 17.7 Decision Tree overfitting

A very deep tree may memorize the training observations.

Control complexity using:

- `max_depth`
- `min_samples_split`
- `min_samples_leaf`
- `max_leaf_nodes`

Evaluate these settings using validation or cross-validation.

---

# PART 18 — RANDOM FOREST

## 18.1 What is Random Forest?

Random Forest is an ensemble learning algorithm that combines multiple decision trees.

For classification, trees vote on the predicted class.

For regression, tree predictions are commonly averaged.

## 18.2 Why use multiple trees?

A single decision tree can be unstable.

Combining many diverse trees can improve prediction stability and generalization.

## 18.3 Random Forest architecture

```mermaid
flowchart TD
    A["TRAINING DATA"] --> B["TREE 1"]
    A --> C["TREE 2"]
    A --> D["TREE 3"]
    A --> E["TREE N"]
    B --> F["ENSEMBLE"]
    C --> F
    D --> F
    E --> F
    F --> G["FINAL PREDICTION"]
```

## 18.4 Python implementation

```python
from sklearn.datasets import load_breast_cancer

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import train_test_split

from sklearn.metrics import classification_report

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

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=None,
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    classification_report(
        y_test,
        predictions
    )
)
```

## 18.5 Important parameters

| Parameter | Purpose |
|---|---|
| `n_estimators` | Number of trees |
| `max_depth` | Maximum tree depth |
| `min_samples_split` | Minimum samples for splitting |
| `min_samples_leaf` | Minimum samples in a leaf |
| `max_features` | Features considered at a split |
| `random_state` | Reproducibility |

---

# PART 19 — ENSEMBLE LEARNING

## 19.1 What is ensemble learning?

Ensemble learning combines multiple predictive models to produce a final prediction.

The central idea is that combining different models can sometimes improve predictive performance.

## 19.2 Bagging

Bagging trains models using bootstrap samples of the training dataset and combines their predictions.

Random Forest is a popular bagging-based ensemble.

## 19.3 Boosting

Boosting builds a sequence of learners where later learners attempt to improve on the errors of earlier learners.

Examples:

- AdaBoost.
- Gradient Boosting.
- XGBoost.
- LightGBM.
- CatBoost.

## 19.4 Bagging versus Boosting

| Bagging | Boosting |
|---|---|
| Models can train independently | Models are built sequentially |
| Uses bootstrap sampling in standard implementations | Focuses on improving previous learners |
| Reduces variance in many settings | Can reduce bias and improve fit |
| Random Forest | Gradient Boosting |

These are broad distinctions; exact behavior depends on the implementation.

---

# PART 20 — SUPPORT VECTOR MACHINES

## 20.1 What is an SVM?

Support Vector Machine is a supervised learning algorithm that attempts to find a decision boundary separating classes.

For classification, it seeks a separating hyperplane with a large margin under its optimization objective.

## 20.2 Understanding the margin

A margin is the distance between a decision boundary and the nearest relevant training observations.

The observations closest to the boundary are called support vectors.

## 20.3 Linear SVM

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.svm import SVC

from sklearn.metrics import accuracy_score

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

model = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "svm",
        SVC(
            kernel="linear",
            C=1.0
        )
    )
])

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    "Accuracy:",
    accuracy_score(
        y_test,
        predictions
    )
)
```

## 20.4 Kernel trick

The kernel trick allows SVMs to model nonlinear relationships using kernel functions.

Common kernels:

- Linear.
- Polynomial.
- Radial Basis Function.

## 20.5 RBF kernel

```python
from sklearn.svm import SVC

model = SVC(
    kernel="rbf",
    C=1.0,
    gamma="scale"
)
```

SVMs are sensitive to parameter choices and feature scales.

For large datasets, training may also become computationally expensive.

---

# PART 21 — NAIVE BAYES

## 21.1 What is Naive Bayes?

Naive Bayes is a family of probabilistic classification algorithms based on Bayes' theorem and conditional independence assumptions.

Bayes' theorem:

\[
P(A|B)=
\frac{P(B|A)P(A)}
{P(B)}
\]

Where:

- \(P(A|B)\): posterior probability.
- \(P(B|A)\): likelihood.
- \(P(A)\): prior probability.
- \(P(B)\): evidence.

## 21.2 Why is it called naive?

Its standard formulation makes simplifying conditional independence assumptions about features given the class.

These assumptions are often unrealistic but can still produce useful predictions.

## 21.3 Gaussian Naive Bayes

Gaussian Naive Bayes models numerical feature likelihoods using Gaussian distributions.

```python
from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.naive_bayes import GaussianNB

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

model = GaussianNB()

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    "Accuracy:",
    accuracy_score(
        y_test,
        predictions
    )
)
```

## 21.4 Multinomial Naive Bayes

Multinomial Naive Bayes is commonly used with count-based text features.

```python
from sklearn.feature_extraction.text import CountVectorizer

from sklearn.naive_bayes import MultinomialNB

documents = [
    "free prize claim now",
    "meeting scheduled tomorrow",
    "win money now",
    "project meeting notes"
]

labels = [
    1,
    0,
    1,
    0
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(documents)

model = MultinomialNB()

model.fit(
    X,
    labels
)

new_message = [
    "free money prize"
]

new_vector = vectorizer.transform(
    new_message
)

prediction = model.predict(
    new_vector
)

print(prediction)
```

This tiny dataset is only an implementation demonstration, not a reliable spam detector.

---

# PART 22 — GRADIENT BOOSTING

## 22.1 What is Gradient Boosting?

Gradient Boosting builds an ensemble of weak learners sequentially.

Each new learner attempts to improve the current ensemble by modeling information related to its errors or residuals.

## 22.2 Gradient Boosting intuition

```text
INITIAL MODEL
     |
     v
CALCULATE ERRORS
     |
     v
TRAIN NEXT LEARNER
     |
     v
UPDATE ENSEMBLE
     |
     v
CALCULATE NEW ERRORS
     |
     v
REPEAT
     |
     v
FINAL MODEL
```

## 22.3 Gradient Boosting Classifier

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.ensemble import GradientBoostingClassifier

from sklearn.metrics import accuracy_score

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

model = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=2,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print(
    "Accuracy:",
    accuracy_score(
        y_test,
        predictions
    )
)
```

## 22.4 Important parameters

- Number of boosting stages.
- Learning rate.
- Tree depth.
- Minimum leaf size.
- Subsampling.

A smaller learning rate often requires more boosting stages.

## 22.5 HistGradientBoosting

```python
from sklearn.ensemble import HistGradientBoostingClassifier

model = HistGradientBoostingClassifier(
    learning_rate=0.1,
    max_iter=100,
    max_leaf_nodes=31,
    random_state=42
)
```

This implementation uses histogram-based techniques to improve efficiency on suitable datasets.

## 22.6 Other boosting frameworks

Professional ML engineers should also become familiar with:

- XGBoost.
- LightGBM.
- CatBoost.

These are separate libraries with their own APIs, capabilities and configuration choices.

---

# PART 23 — CLASSIFICATION EVALUATION

## 23.1 Why evaluate a classifier?

A model can make predictions without making good predictions.

Evaluation measures how well those predictions match the expected labels.

Different metrics describe different aspects of model behavior.

## 23.2 Confusion Matrix

A confusion matrix compares predicted labels with actual labels.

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

## 23.3 Generate a confusion matrix

```python
from sklearn.metrics import confusion_matrix

actual = [1, 0, 1, 1, 0, 0, 1, 0]

predicted = [1, 0, 0, 1, 0, 1, 1, 0]

matrix = confusion_matrix(
    actual,
    predicted
)

print(matrix)
```

## 23.4 Visualize confusion matrix

```python
import matplotlib.pyplot as plt

import seaborn as sns

from sklearn.metrics import confusion_matrix

matrix = confusion_matrix(
    actual,
    predicted
)

sns.heatmap(
    matrix,
    annot=True,
    fmt="d",
    cmap="Blues"
)

plt.title("Confusion Matrix")

plt.xlabel("Predicted")

plt.ylabel("Actual")

plt.show()
```

---

# PART 24 — ACCURACY

## 24.1 What is accuracy?

Accuracy measures the proportion of correct predictions.

\[
Accuracy=
\frac{TP+TN}
{TP+TN+FP+FN}
\]

Python:

```python
from sklearn.metrics import accuracy_score

accuracy = accuracy_score(
    actual,
    predicted
)

print("Accuracy:", accuracy)
```

## 24.2 When can accuracy be misleading?

Imagine a dataset:

```text
Class 0: 990 observations

Class 1: 10 observations
```

A model that always predicts class 0 achieves 99% accuracy.

However, it never identifies class 1.

This is why classification evaluation requires more than one metric.

---

# PART 25 — PRECISION

## 25.1 What is precision?

Precision measures the proportion of predicted positive observations that are actually positive.

\[
Precision=
\frac{TP}{TP+FP}
\]

A high precision means that fewer predicted positives are incorrect.

Python:

```python
from sklearn.metrics import precision_score

precision = precision_score(
    actual,
    predicted
)

print("Precision:", precision)
```

## 25.2 When is precision important?

Precision can be important when false positives are costly.

Examples:

- Unnecessary fraud investigations.
- Incorrect content moderation decisions.
- False alerts in monitoring systems.

---

# PART 26 — RECALL

## 26.1 What is recall?

Recall measures the proportion of actual positive observations correctly identified.

\[
Recall=
\frac{TP}{TP+FN}
\]

Python:

```python
from sklearn.metrics import recall_score

recall = recall_score(
    actual,
    predicted
)

print("Recall:", recall)
```

## 26.2 When is recall important?

Recall is important when missing positive cases is costly.

Examples:

- Detecting fraudulent transactions.
- Identifying equipment failures.
- Screening for important risks.

The correct tradeoff depends on the real-world problem.

---

# PART 27 — F1 SCORE

## 27.1 What is F1?

F1 is the harmonic mean of precision and recall.

\[
F1=
2\times
\frac{Precision\times Recall}
{Precision+Recall}
\]

Python:

```python
from sklearn.metrics import f1_score

f1 = f1_score(
    actual,
    predicted
)

print("F1:", f1)
```

## 27.2 Classification report

```python
from sklearn.metrics import classification_report

print(
    classification_report(
        actual,
        predicted,
        zero_division=0
    )
)
```

The classification report includes:

- Precision.
- Recall.
- F1.
- Support.

For multiclass tasks, also understand macro, micro and weighted averaging.

---

# PART 28 — ROC CURVE AND AUC

## 28.1 What is an ROC curve?

The Receiver Operating Characteristic curve plots:

- True Positive Rate.
- False Positive Rate.

Across different classification thresholds.

\[
TPR=\frac{TP}{TP+FN}
\]

\[
FPR=\frac{FP}{FP+TN}
\]

## 28.2 AUC

AUC means Area Under the ROC Curve.

It summarizes ranking discrimination across thresholds.

An AUC close to 1 indicates strong ranking performance on the evaluated dataset.

It should not be interpreted as a universal measure of real-world model quality.

## 28.3 Python implementation

```python
from sklearn.metrics import (
    roc_curve,
    roc_auc_score
)

import matplotlib.pyplot as plt

probabilities = model.predict_proba(
    X_test
)[:, 1]

fpr, tpr, thresholds = roc_curve(
    y_test,
    probabilities
)

auc = roc_auc_score(
    y_test,
    probabilities
)

plt.figure(figsize=(8, 5))

plt.plot(
    fpr,
    tpr,
    label=f"AUC = {auc:.3f}"
)

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--"
)

plt.title("ROC Curve")

plt.xlabel("False Positive Rate")

plt.ylabel("True Positive Rate")

plt.legend()

plt.show()
```

---

# PART 29 — PRECISION-RECALL CURVE

## 29.1 What is a Precision-Recall curve?

It shows the relationship between precision and recall across different decision thresholds.

It can be particularly informative for imbalanced classification problems.

## 29.2 Python implementation

```python
from sklearn.metrics import (
    precision_recall_curve,
    average_precision_score
)

import matplotlib.pyplot as plt

probabilities = model.predict_proba(
    X_test
)[:, 1]

precision_values, recall_values, thresholds = (
    precision_recall_curve(
        y_test,
        probabilities
    )
)

average_precision = average_precision_score(
    y_test,
    probabilities
)

plt.plot(
    recall_values,
    precision_values,
    label=f"AP = {average_precision:.3f}"
)

plt.title("Precision-Recall Curve")

plt.xlabel("Recall")

plt.ylabel("Precision")

plt.legend()

plt.show()
```

---

# PART 30 — REGRESSION EVALUATION

## 30.1 Why evaluate regression?

A regression model produces numerical predictions.

We need to understand how far those predictions are from actual values.

Common metrics:

- MAE.
- MSE.
- RMSE.
- R².
- Adjusted R².

## 30.2 Mean Absolute Error

```python
from sklearn.metrics import mean_absolute_error

mae = mean_absolute_error(
    y_test,
    predictions
)

print("MAE:", mae)
```

## 30.3 Mean Squared Error

```python
from sklearn.metrics import mean_squared_error

mse = mean_squared_error(
    y_test,
    predictions
)

print("MSE:", mse)
```

## 30.4 Root Mean Squared Error

```python
import numpy as np

rmse = np.sqrt(
    mean_squared_error(
        y_test,
        predictions
    )
)

print("RMSE:", rmse)
```

## 30.5 R-Squared

R² measures the proportion of target variation accounted for by the fitted model relative to a mean-prediction baseline on the evaluated dataset.

\[
R^2=
1-
\frac{\sum_i(y_i-\hat y_i)^2}
{\sum_i(y_i-\bar y)^2}
\]

Python:

```python
from sklearn.metrics import r2_score

r2 = r2_score(
    y_test,
    predictions
)

print("R2:", r2)
```

R² can be negative when a model performs worse than the mean-prediction baseline on the evaluated data.

## 30.6 Adjusted R-Squared

Adjusted R² accounts for the number of predictors relative to the number of observations in a standard regression setting.

\[
Adjusted\ R^2=
1-(1-R^2)
\frac{n-1}{n-p-1}
\]

Where:

- \(n\): observations.
- \(p\): predictors.

Python:

```python
def adjusted_r2(
    r2,
    n,
    p
):

    if n <= p + 1:

        raise ValueError(
            "Not enough observations for adjusted R2."
        )

    return (
        1 -
        (1 - r2) *
        (n - 1) /
        (n - p - 1)
    )


score = adjusted_r2(
    r2=0.85,
    n=100,
    p=5
)

print(score)
```

---

# PART 31 — CROSS-VALIDATION

## 31.1 What is cross-validation?

Cross-validation evaluates a learning procedure across multiple training and validation partitions.

K-Fold Cross-Validation divides the dataset into K folds.

Each fold is used for validation once while the remaining folds are used for training.

## 31.2 Visual explanation

```text
FOLD 1:
[TEST] [TRAIN] [TRAIN] [TRAIN] [TRAIN]

FOLD 2:
[TRAIN] [TEST] [TRAIN] [TRAIN] [TRAIN]

FOLD 3:
[TRAIN] [TRAIN] [TEST] [TRAIN] [TRAIN]

FOLD 4:
[TRAIN] [TRAIN] [TRAIN] [TEST] [TRAIN]

FOLD 5:
[TRAIN] [TRAIN] [TRAIN] [TRAIN] [TEST]
```

## 31.3 Python implementation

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

print("Mean:", scores.mean())

print("Standard deviation:", scores.std())
```

## 31.4 Stratified K-Fold

For classification, StratifiedKFold attempts to preserve class proportions in each fold.

```python
from sklearn.model_selection import StratifiedKFold

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)
```

For grouped or time-dependent data, ordinary K-Fold may be inappropriate. Use group-aware or time-aware validation strategies.

---

# PART 32 — HYPERPARAMETER TUNING

## 32.1 Parameters versus hyperparameters

**Model parameters**

Learned from training data.

Examples:

- Linear Regression coefficients.
- Logistic Regression coefficients.
- Neural network weights.

**Hyperparameters**

Specified before or during model selection.

Examples:

- Number of trees.
- Maximum tree depth.
- Learning rate.
- K in KNN.
- Regularization strength.

## 32.2 Grid Search

Grid Search evaluates combinations from a predefined hyperparameter grid.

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
    "n_estimators": [50, 100, 200],
    "max_depth": [None, 3, 5, 10],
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

print("Best score:")
print(search.best_score_)
```

## 32.3 Randomized Search

RandomizedSearchCV samples a specified number of parameter combinations.

```python
from sklearn.model_selection import RandomizedSearchCV

from scipy.stats import randint

from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    random_state=42
)

parameters = {
    "n_estimators": randint(50, 300),
    "max_depth": [None, 5, 10, 15],
    "min_samples_split": randint(2, 10)
}

search = RandomizedSearchCV(
    estimator=model,
    param_distributions=parameters,
    n_iter=20,
    cv=5,
    random_state=42,
    n_jobs=-1
)

search.fit(X, y)

print(search.best_params_)
```

## 32.4 Important engineering principle

Hyperparameter tuning must not use the final test set to make repeated development decisions.

Use training data and cross-validation for model selection.

Reserve the test set for final evaluation.

---

# PART 33 — OVERFITTING AND UNDERFITTING

## 33.1 What is overfitting?

Overfitting occurs when a model learns the training data too specifically and fails to generalize well to new observations.

Example:

```text
Training accuracy: 99%

Validation accuracy: 65%
```

This difference suggests that the model may be overfitting.

## 33.2 What is underfitting?

Underfitting occurs when a model is too simple or insufficiently trained to capture important patterns.

Example:

```text
Training accuracy: 55%

Validation accuracy: 53%
```

Both results are poor.

## 33.3 Comparison

| Overfitting | Underfitting |
|---|---|
| Learns training data too specifically | Fails to learn important patterns |
| Training performance often high | Training performance often low |
| Validation performance much worse | Validation performance also poor |
| Excessive complexity can contribute | Insufficient complexity can contribute |

## 33.4 Solutions for overfitting

- Regularization.
- More representative training data.
- Feature selection.
- Reduced model complexity.
- Cross-validation.
- Early stopping where supported.
- Appropriate data augmentation for relevant modalities.

## 33.5 Solutions for underfitting

- More expressive models.
- Better features.
- Reduced regularization.
- Improved optimization.
- More suitable algorithms.

---

# PART 34 — BIAS-VARIANCE TRADEOFF

## 34.1 What is bias?

Bias describes systematic error associated with a model's assumptions and learning procedure.

A model with excessive bias may fail to represent important patterns.

## 34.2 What is variance?

Variance describes how much a model's predictions or learned behavior change when the training data changes.

High variance can indicate sensitivity to the particular training sample.

## 34.3 The tradeoff

```text
MODEL COMPLEXITY
       |
       v
LOW COMPLEXITY
       |
       v
POSSIBLE HIGH BIAS

HIGH COMPLEXITY
       |
       v
POSSIBLE HIGH VARIANCE
```

The objective is not to create the most complicated model.

It is to find a model that generalizes well.

---

# PART 35 — CLASS IMBALANCE

## 35.1 What is class imbalance?

Class imbalance occurs when the target classes have very different numbers of observations.

Example:

```text
Legitimate: 9500

Fraud: 500
```

A model may learn to favor the majority class.

## 35.2 Investigate class distribution

```python
import pandas as pd

distribution = pd.Series(y).value_counts()

print(distribution)

print(
    pd.Series(y).value_counts(
        normalize=True
    ) * 100
)
```

## 35.3 Class weighting

Some classifiers support class weighting.

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(
    class_weight="balanced",
    max_iter=2000
)
```

This adjusts the training objective to account for class frequencies.

## 35.4 Resampling

Possible strategies include:

- Random oversampling.
- Random undersampling.
- Synthetic oversampling methods such as SMOTE.

If using resampling, perform it only within the training portion of each validation fold. Never resample the full dataset before splitting.

---

# PART 36 — DECISION THRESHOLDS

## 36.1 What is a decision threshold?

A binary classifier may produce a probability.

For example:

```text
Class 1 probability = 0.72
```

A threshold converts that probability into a predicted class.

Default threshold:

\[
Threshold=0.5
\]

## 36.2 Custom threshold

```python
import numpy as np

probabilities = np.array([
    0.20,
    0.45,
    0.60,
    0.80,
    0.95
])

threshold = 0.7

predictions = (
    probabilities >= threshold
).astype(int)

print(predictions)
```

## 36.3 Why adjust thresholds?

A higher threshold usually reduces positive predictions and may increase precision while reducing recall.

A lower threshold usually increases positive predictions and may increase recall while reducing precision.

Choose the threshold using validation data and the costs of false positives and false negatives.

---

# PART 37 — MODEL INTERPRETABILITY

## 37.1 What is interpretability?

Model interpretability is the ability to understand how a model produces its predictions.

Some models are easier to interpret than others.

Examples:

- Linear Regression.
- Logistic Regression.
- Small Decision Trees.

Complex ensemble models can be more difficult to interpret.

## 37.2 Feature importance

Random Forest can provide feature importance estimates based on impurity reduction.

```python
import pandas as pd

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

## 37.3 Visualize feature importance

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 5))

plt.barh(
    importance["feature"],
    importance["importance"]
)

plt.gca().invert_yaxis()

plt.title("Feature Importance")

plt.xlabel("Importance")

plt.show()
```

Feature importance is not the same as causation.

Impurity-based importance can also favor features with particular statistical properties, such as high cardinality.

## 37.4 Permutation importance

Permutation importance measures how much model performance changes when a feature is randomly permuted.

```python
from sklearn.inspection import permutation_importance

result = permutation_importance(
    model,
    X_test,
    y_test,
    n_repeats=10,
    random_state=42
)

for index in result.importances_mean.argsort()[::-1]:

    print(
        index,
        result.importances_mean[index]
    )
```

Calculate interpretation results on suitable held-out data.

---

# PART 38 — SHAP FUNDAMENTALS

## 38.1 What is SHAP?

SHAP is a framework for explaining model predictions using Shapley-value-based feature attribution.

It helps investigate how features contribute to individual predictions and broader model behavior.

## 38.2 Installation

```powershell
pip install shap
```

## 38.3 Example

```python
import shap

explainer = shap.Explainer(
    model,
    X_train
)

shap_values = explainer(
    X_test
)

shap.plots.beeswarm(
    shap_values
)
```

The exact explainer and supported input formats depend on the estimator.

## 38.4 Why is SHAP useful?

It can help answer:

- Which features influenced this prediction?
- Which features have strong overall influence?
- How does a feature affect predictions?
- Why are two predictions different?

Feature attributions explain model behavior, not necessarily real-world causality.

---

# PART 39 — MODEL PERSISTENCE

## 39.1 What is model persistence?

Model persistence means saving a trained model so it can be loaded and reused later.

Without persistence, you may need to retrain the model every time your application starts.

## 39.2 Save with Joblib

```python
import joblib

joblib.dump(
    model,
    "supervised_model.joblib"
)

print("Model saved.")
```

## 39.3 Load a saved model

```python
import joblib

loaded_model = joblib.load(
    "supervised_model.joblib"
)

predictions = loaded_model.predict(
    X_test
)

print(predictions)
```

Only load model artifacts from trusted sources. Pickle-based formats can execute code during deserialization.

## 39.4 Save the complete pipeline

Prefer saving the complete fitted preprocessing-and-model pipeline rather than saving only the final estimator.

```python
joblib.dump(
    complete_pipeline,
    "complete_ml_system.joblib"
)
```

Also record the library versions and the dataset and feature-schema versions used to build the artifact.

---

# PART 40 — PRODUCTION PREDICTION ARCHITECTURE

## 40.1 How does a trained model become an application?

A trained model can be integrated into a software system.

Example:

```text
USER INPUT
    |
    v
INPUT VALIDATION
    |
    v
FEATURE PREPARATION
    |
    v
SAVED ML PIPELINE
    |
    v
MODEL PREDICTION
    |
    v
OUTPUT VALIDATION
    |
    v
APPLICATION RESPONSE
```

## 40.2 Basic prediction function

```python
def predict_customer(
    pipeline,
    customer
):

    import pandas as pd

    input_data = pd.DataFrame([
        customer
    ])

    prediction = pipeline.predict(
        input_data
    )

    return prediction[0]
```

Example:

```python
customer = {
    "age": 30,
    "income": 40000,
    "country": "Kenya"
}

# Use a fitted pipeline whose expected
# feature schema matches the input.
```

## 40.3 Production considerations

A production system should address:

- Input schema validation.
- Missing feature handling.
- Prediction errors.
- Logging.
- Model versioning.
- Monitoring.
- Data drift.
- Model drift.
- Security.
- Reproducibility.

---

# PART 41 — PYTHON LABORATORY 01: LINEAR REGRESSION

## Objective

Build a simple numerical prediction system.

Create:

`01_linear_regression.py`

```python
import numpy as np

import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# --------------------------------
# 1. DATA
# --------------------------------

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
    50,
    55,
    65,
    70,
    80,
    85,
    95,
    100
])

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
# 3. MODEL
# --------------------------------

model = LinearRegression()

# --------------------------------
# 4. TRAIN
# --------------------------------

model.fit(
    X_train,
    y_train
)

# --------------------------------
# 5. PREDICT
# --------------------------------

predictions = model.predict(
    X_test
)

# --------------------------------
# 6. EVALUATE
# --------------------------------

print("MAE:")

print(
    mean_absolute_error(
        y_test,
        predictions
    )
)

print("MSE:")

print(
    mean_squared_error(
        y_test,
        predictions
    )
)

print("R2:")

print(
    r2_score(
        y_test,
        predictions
    )
)

# --------------------------------
# 7. PARAMETERS
# --------------------------------

print("Weight:", model.coef_)

print("Bias:", model.intercept_)

# --------------------------------
# 8. VISUALIZE
# --------------------------------

plt.scatter(
    X,
    y,
    label="Actual"
)

plt.plot(
    X,
    model.predict(X),
    label="Predicted"
)

plt.title("Linear Regression")

plt.xlabel("Input")

plt.ylabel("Output")

plt.legend()

plt.show()
```

### Tasks

1. Change the dataset.
2. Change the random seed.
3. Investigate the learned coefficient.
4. Add noise.
5. Compare MAE and RMSE.
6. Explain the limitations of linear regression.

---

# PART 42 — PYTHON LABORATORY 02: MULTIPLE REGRESSION

## Objective

Predict numerical values using several features.

Create:

`02_multiple_regression.py`

```python
import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    r2_score
)

# --------------------------------
# DATA
# --------------------------------

df = pd.DataFrame({
    "size": [
        80, 100, 120, 140, 160,
        180, 200, 220, 240, 260
    ],

    "bedrooms": [
        2, 2, 3, 3, 3,
        4, 4, 4, 5, 5
    ],

    "bathrooms": [
        1, 1, 2, 2, 2,
        2, 3, 3, 3, 4
    ],

    "age": [
        20, 18, 15, 12, 10,
        8, 7, 5, 4, 2
    ],

    "price": [
        100000, 120000, 150000,
        170000, 190000, 220000,
        250000, 270000, 300000,
        350000
    ]
})

# --------------------------------
# FEATURES
# --------------------------------

X = df.drop(
    columns=["price"]
)

y = df["price"]

# --------------------------------
# SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# --------------------------------
# MODEL
# --------------------------------

model = LinearRegression()

model.fit(
    X_train,
    y_train
)

# --------------------------------
# PREDICTIONS
# --------------------------------

predictions = model.predict(
    X_test
)

# --------------------------------
# EVALUATION
# --------------------------------

print("MAE:")

print(
    mean_absolute_error(
        y_test,
        predictions
    )
)

print("R2:")

print(
    r2_score(
        y_test,
        predictions
    )
)

# --------------------------------
# COEFFICIENTS
# --------------------------------

for feature, coefficient in zip(
    X.columns,
    model.coef_
):

    print(
        feature,
        coefficient
    )

print("Intercept:", model.intercept_)
```

### Tasks

1. Add more features.
2. Investigate correlated features.
3. Compare the coefficients.
4. Create a residual plot.
5. Compare with Ridge Regression.

---

# PART 43 — PYTHON LABORATORY 03: POLYNOMIAL REGRESSION

## Objective

Investigate nonlinear relationships.

Create:

`03_polynomial_regression.py`

```python
import numpy as np

import matplotlib.pyplot as plt

from sklearn.preprocessing import PolynomialFeatures

from sklearn.linear_model import LinearRegression

from sklearn.pipeline import Pipeline

from sklearn.metrics import mean_squared_error

# --------------------------------
# DATA
# --------------------------------

np.random.seed(42)

X = np.linspace(
    -3,
    3,
    150
).reshape(-1, 1)

y = (
    2 * X.flatten() ** 2
    + 3 * X.flatten()
    + 5
    + np.random.normal(0, 2, 150)
)

# --------------------------------
# MODEL
# --------------------------------

model = Pipeline([
    (
        "poly",
        PolynomialFeatures(
            degree=2,
            include_bias=False
        )
    ),

    (
        "regression",
        LinearRegression()
    )
])

# --------------------------------
# TRAIN
# --------------------------------

model.fit(
    X,
    y
)

# --------------------------------
# PREDICT
# --------------------------------

predictions = model.predict(X)

# --------------------------------
# EVALUATE
# --------------------------------

print(
    "MSE:",
    mean_squared_error(
        y,
        predictions
    )
)

# --------------------------------
# VISUALIZE
# --------------------------------

plt.scatter(
    X,
    y,
    alpha=0.6
)

plt.plot(
    X,
    predictions,
    linewidth=2
)

plt.title("Polynomial Regression")

plt.xlabel("X")

plt.ylabel("Y")

plt.show()
```

### Tasks

1. Try degree 1.
2. Try degree 2.
3. Try degree 5.
4. Try degree 10.
5. Compare training performance.
6. Explain why training performance alone cannot determine generalization.

---

# PART 44 — PYTHON LABORATORY 04: LOGISTIC REGRESSION

## Objective

Build a binary classification model.

Create:

`04_logistic_regression.py`

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.impute import SimpleImputer

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# --------------------------------
# LOAD DATA
# --------------------------------

dataset = load_breast_cancer()

X = dataset.data

y = dataset.target

# --------------------------------
# SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# PIPELINE
# --------------------------------

model = Pipeline([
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
        LogisticRegression(max_iter=3000)
    )
])

# --------------------------------
# TRAIN
# --------------------------------

model.fit(
    X_train,
    y_train
)

# --------------------------------
# PREDICT
# --------------------------------

predictions = model.predict(
    X_test
)

# --------------------------------
# METRICS
# --------------------------------

print("ACCURACY")

print(
    accuracy_score(
        y_test,
        predictions
    )
)

print("\nPRECISION")

print(
    precision_score(
        y_test,
        predictions
    )
)

print("\nRECALL")

print(
    recall_score(
        y_test,
        predictions
    )
)

print("\nF1")

print(
    f1_score(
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

print("\nREPORT")

print(
    classification_report(
        y_test,
        predictions
    )
)
```

### Tasks

1. Inspect the class distribution.
2. Compare precision and recall.
3. Plot the confusion matrix.
4. Generate probabilities.
5. Experiment with decision thresholds.
6. Explain the importance of class imbalance.

---

# PART 45 — PYTHON LABORATORY 05: KNN CLASSIFICATION

## Objective

Build a distance-based classification model.

Create:

`05_knn_classification.py`

```python
from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import accuracy_score

# --------------------------------
# DATA
# --------------------------------

dataset = load_iris()

X = dataset.data

y = dataset.target

# --------------------------------
# SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# MODEL
# --------------------------------

model = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "knn",
        KNeighborsClassifier(
            n_neighbors=5
        )
    )
])

# --------------------------------
# TRAIN
# --------------------------------

model.fit(
    X_train,
    y_train
)

# --------------------------------
# PREDICT
# --------------------------------

predictions = model.predict(
    X_test
)

# --------------------------------
# EVALUATE
# --------------------------------

print(
    "Accuracy:",
    accuracy_score(
        y_test,
        predictions
    )
)

# --------------------------------
# EXPERIMENT WITH K
# --------------------------------

for k in [1, 3, 5, 7, 9]:

    candidate = Pipeline([
        (
            "scaler",
            StandardScaler()
        ),

        (
            "knn",
            KNeighborsClassifier(
                n_neighbors=k
            )
        )
    ])

    candidate.fit(
        X_train,
        y_train
    )

    score = candidate.score(
        X_test,
        y_test
    )

    print(
        f"K={k}: {score:.4f}"
    )
```

### Tasks

1. Try different K values.
2. Compare Euclidean and Manhattan distance.
3. Investigate why scaling matters.
4. Compare with Logistic Regression.
5. Use cross-validation to select K.

---

# PART 46 — PYTHON LABORATORY 06: DECISION TREES AND RANDOM FOREST

## Objective

Compare a single decision tree with an ensemble of trees.

Create:

`06_tree_models.py`

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import classification_report

# --------------------------------
# DATA
# --------------------------------

dataset = load_breast_cancer()

X = dataset.data

y = dataset.target

# --------------------------------
# SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# DECISION TREE
# --------------------------------

tree = DecisionTreeClassifier(
    max_depth=4,
    random_state=42
)

tree.fit(
    X_train,
    y_train
)

tree_predictions = tree.predict(
    X_test
)

print("DECISION TREE")

print(
    classification_report(
        y_test,
        tree_predictions
    )
)

# --------------------------------
# RANDOM FOREST
# --------------------------------

forest = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

forest.fit(
    X_train,
    y_train
)

forest_predictions = forest.predict(
    X_test
)

print("RANDOM FOREST")

print(
    classification_report(
        y_test,
        forest_predictions
    )
)
```

### Tasks

1. Compare training and testing scores.
2. Experiment with tree depth.
3. Change the number of trees.
4. Plot feature importance.
5. Compare computational time.
6. Explain ensemble learning.

---

# PART 47 — PYTHON LABORATORY 07: SUPPORT VECTOR MACHINES

## Objective

Understand maximum-margin classification.

Create:

`07_support_vector_machine.py`

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.svm import SVC

from sklearn.metrics import classification_report

# --------------------------------
# DATA
# --------------------------------

dataset = load_breast_cancer()

X = dataset.data

y = dataset.target

# --------------------------------
# SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# LINEAR SVM
# --------------------------------

linear_model = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "classifier",
        SVC(
            kernel="linear",
            C=1.0
        )
    )
])

linear_model.fit(
    X_train,
    y_train
)

linear_predictions = linear_model.predict(
    X_test
)

print("LINEAR SVM")

print(
    classification_report(
        y_test,
        linear_predictions
    )
)

# --------------------------------
# RBF SVM
# --------------------------------

rbf_model = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "classifier",
        SVC(
            kernel="rbf",
            C=1.0,
            gamma="scale"
        )
    )
])

rbf_model.fit(
    X_train,
    y_train
)

rbf_predictions = rbf_model.predict(
    X_test
)

print("RBF SVM")

print(
    classification_report(
        y_test,
        rbf_predictions
    )
)
```

### Tasks

1. Compare linear and RBF kernels.
2. Change C.
3. Change gamma.
4. Investigate the influence of scaling.
5. Compare with Random Forest.

---

# PART 48 — PYTHON LABORATORY 08: NAIVE BAYES

## Objective

Build a simple text classification model.

Create:

`08_naive_bayes.py`

```python
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.naive_bayes import MultinomialNB

from sklearn.model_selection import train_test_split

from sklearn.metrics import classification_report

# --------------------------------
# TEXT DATA
# --------------------------------

documents = [
    "claim your free reward",
    "win a free prize today",
    "meeting tomorrow at nine",
    "project documentation is ready",
    "claim your reward now",
    "schedule the team meeting",
    "free money and rewards",
    "review the project report",
    "win a prize today",
    "the meeting is tomorrow"
]

labels = [
    1, 1, 0, 0, 1,
    0, 1, 0, 1, 0
]

# --------------------------------
# SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    documents,
    labels,
    test_size=0.2,
    random_state=42,
    stratify=labels
)

# --------------------------------
# VECTORIZATION
# --------------------------------

vectorizer = TfidfVectorizer()

X_train_vectorized = vectorizer.fit_transform(
    X_train
)

X_test_vectorized = vectorizer.transform(
    X_test
)

# --------------------------------
# MODEL
# --------------------------------

model = MultinomialNB()

model.fit(
    X_train_vectorized,
    y_train
)

# --------------------------------
# PREDICTION
# --------------------------------

predictions = model.predict(
    X_test_vectorized
)

# --------------------------------
# REPORT
# --------------------------------

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

# --------------------------------
# NEW TEXT
# --------------------------------

new_text = [
    "free reward available",
    "team project meeting"
]

new_vectors = vectorizer.transform(
    new_text
)

print(
    model.predict(new_vectors)
)
```

### Tasks

1. Add more text examples.
2. Compare CountVectorizer with TF-IDF.
3. Investigate class imbalance.
4. Compare Naive Bayes with Logistic Regression.
5. Explain the independence assumption.

---

# PART 49 — PYTHON LABORATORY 09: GRADIENT BOOSTING

## Objective

Train a boosting classifier and investigate its parameters.

Create:

`09_gradient_boosting.py`

```python
from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.ensemble import GradientBoostingClassifier

from sklearn.metrics import classification_report

# --------------------------------
# DATA
# --------------------------------

dataset = load_breast_cancer()

X = dataset.data

y = dataset.target

# --------------------------------
# SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# MODEL
# --------------------------------

model = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=2,
    random_state=42
)

# --------------------------------
# TRAIN
# --------------------------------

model.fit(
    X_train,
    y_train
)

# --------------------------------
# PREDICT
# --------------------------------

predictions = model.predict(
    X_test
)

# --------------------------------
# EVALUATE
# --------------------------------

print(
    classification_report(
        y_test,
        predictions
    )
)

# --------------------------------
# FEATURE IMPORTANCE
# --------------------------------

for name, importance in zip(
    dataset.feature_names,
    model.feature_importances_
):

    print(
        name,
        importance
    )
```

### Tasks

1. Change the learning rate.
2. Change the number of estimators.
3. Change tree depth.
4. Compare Random Forest.
5. Investigate overfitting.

---

# PART 50 — PYTHON LABORATORY 10: MODEL EVALUATION

## Objective

Build a reusable evaluation report.

Create:

`10_model_evaluation.py`

```python
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

def evaluate_classifier(
    y_true,
    y_pred
):

    results = {
        "accuracy": accuracy_score(
            y_true,
            y_pred
        ),

        "precision": precision_score(
            y_true,
            y_pred,
            average="weighted",
            zero_division=0
        ),

        "recall": recall_score(
            y_true,
            y_pred,
            average="weighted",
            zero_division=0
        ),

        "f1": f1_score(
            y_true,
            y_pred,
            average="weighted",
            zero_division=0
        )
    }

    return results


actual = [0, 1, 1, 0, 1, 0, 1, 0]

predicted = [0, 1, 0, 0, 1, 1, 1, 0]

results = evaluate_classifier(
    actual,
    predicted
)

print("METRICS")

for metric, value in results.items():

    print(
        f"{metric}: {value:.4f}"
    )

print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        actual,
        predicted
    )
)

print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        actual,
        predicted,
        zero_division=0
    )
)

report = pd.DataFrame([
    results
])

report.to_csv(
    "evaluation_report.csv",
    index=False
)

print("\nREPORT SAVED")
```

---

# PART 51 — PYTHON LABORATORY 11: HYPERPARAMETER OPTIMIZATION

## Objective

Find suitable model settings through cross-validation.

Create:

`11_hyperparameter_optimization.py`

```python
from sklearn.datasets import load_iris

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import (
    train_test_split,
    RandomizedSearchCV
)

from scipy.stats import randint

# --------------------------------
# DATA
# --------------------------------

dataset = load_iris()

X = dataset.data

y = dataset.target

# --------------------------------
# FINAL HOLDOUT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# MODEL
# --------------------------------

model = RandomForestClassifier(
    random_state=42
)

# --------------------------------
# SEARCH SPACE
# --------------------------------

parameters = {
    "n_estimators": randint(50, 250),

    "max_depth": [None, 3, 5, 8, 12],

    "min_samples_split": randint(2, 10),

    "min_samples_leaf": randint(1, 5)
}

# --------------------------------
# SEARCH
# --------------------------------

search = RandomizedSearchCV(
    estimator=model,
    param_distributions=parameters,
    n_iter=20,
    cv=5,
    scoring="accuracy",
    random_state=42,
    n_jobs=-1
)

search.fit(
    X_train,
    y_train
)

# --------------------------------
# RESULTS
# --------------------------------

print("BEST PARAMETERS")

print(search.best_params_)

print("\nBEST CV SCORE")

print(search.best_score_)

# --------------------------------
# TEST EVALUATION
# --------------------------------

best_model = search.best_estimator_

print(
    "\nFINAL TEST SCORE:",
    best_model.score(
        X_test,
        y_test
    )
)
```

---

# PART 52 — PYTHON LABORATORY 12: COMPLETE ML PIPELINE

## Objective

Build a complete supervised learning system with preprocessing, model training, evaluation and persistence.

Create:

`12_complete_ml_pipeline.py`

```python
import pandas as pd

import joblib

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score
)

# --------------------------------
# 1. LOAD DATA
# --------------------------------

dataset = load_breast_cancer()

X = pd.DataFrame(
    dataset.data,
    columns=dataset.feature_names
)

y = pd.Series(
    dataset.target,
    name="target"
)

# --------------------------------
# 2. SPLIT DATA
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------
# 3. BUILD PIPELINE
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
        LogisticRegression(max_iter=3000)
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

probabilities = pipeline.predict_proba(
    X_test
)[:, 1]

# --------------------------------
# 6. EVALUATE
# --------------------------------

accuracy = accuracy_score(
    y_test,
    predictions
)

auc = roc_auc_score(
    y_test,
    probabilities
)

print("ACCURACY:", accuracy)

print("ROC AUC:", auc)

print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)

print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        predictions
    )
)

# --------------------------------
# 7. SAVE PIPELINE
# --------------------------------

joblib.dump(
    pipeline,
    "supervised_learning_system.joblib"
)

# --------------------------------
# 8. LOAD PIPELINE
# --------------------------------

loaded_pipeline = joblib.load(
    "supervised_learning_system.joblib"
)

# --------------------------------
# 9. REPEAT PREDICTION
# --------------------------------

reloaded_predictions = loaded_pipeline.predict(
    X_test
)

print(
    "\nRELOADED MODEL ACCURACY:",
    accuracy_score(
        y_test,
        reloaded_predictions
    )
)

print("\nSYSTEM COMPLETE")
```

---

# PART 53 — ENGINEERING PROJECT 01: HOUSE PRICE PREDICTION

## Project objective

Build a regression system that predicts house prices using property characteristics.

### Required features

- Property size.
- Bedrooms.
- Bathrooms.
- Property age.
- Location.
- Parking spaces.

### Expected output

```text
INPUT PROPERTY

Size: 150
Bedrooms: 3
Bathrooms: 2
Age: 5
Parking: 1

MODEL OUTPUT

Estimated property price: [prediction]
```

### Recommended algorithms

- Linear Regression.
- Ridge Regression.
- Random Forest Regressor.
- Gradient Boosting Regressor.

### Project architecture

```mermaid
flowchart TD
    A["PROPERTY DATA"] --> B["DATA CLEANING"]
    B --> C["FEATURE ENGINEERING"]
    C --> D["TRAIN TEST SPLIT"]
    D --> E["PREPROCESSING"]
    E --> F["REGRESSION MODEL"]
    F --> G["PRICE PREDICTION"]
    G --> H["MODEL EVALUATION"]
    H --> I["MODEL SAVING"]
```

### Evaluation

Calculate:

- MAE.
- RMSE.
- R².

### Deliverables

- Dataset.
- Data quality report.
- Training script.
- Evaluation report.
- Saved pipeline.
- README documentation.

---

# PART 54 — ENGINEERING PROJECT 02: CUSTOMER CLASSIFICATION

## Project objective

Build a supervised learning system that predicts whether a customer belongs to a selected category.

Possible problem:

Predict whether a customer will purchase a product using historical customer information.

### Features

- Age.
- Income.
- Number of orders.
- Previous purchases.
- Customer subscription.
- Country.
- Website activity.

### Algorithms

- Logistic Regression.
- KNN.
- Decision Tree.
- Random Forest.
- Gradient Boosting.

### Evaluation

- Accuracy.
- Precision.
- Recall.
- F1.
- ROC-AUC.
- Confusion Matrix.

### Important engineering requirement

Do not use information that becomes available only after the purchase decision.

This is a common example of target leakage.

---

# PART 55 — ENGINEERING PROJECT 03: COMPLETE SUPERVISED LEARNING SYSTEM

## Project specification

Build a reusable framework that supports both regression and classification.

### Recommended architecture

```text
SUPERVISED-LEARNING-ENGINE/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── notebooks/
│   ├── 01_exploration.ipynb
│   ├── 02_regression.ipynb
│   ├── 03_classification.ipynb
│   └── 04_evaluation.ipynb
│
├── src/
│   ├── __init__.py
│   │
│   ├── ingestion/
│   │   └── load_data.py
│   │
│   ├── preprocessing/
│   │   └── pipeline.py
│   │
│   ├── models/
│   │   ├── regression.py
│   │   └── classification.py
│   │
│   ├── evaluation/
│   │   ├── regression_metrics.py
│   │   └── classification_metrics.py
│   │
│   ├── optimization/
│   │   └── tuning.py
│   │
│   └── deployment/
│       └── prediction.py
│
├── tests/
│   ├── test_data.py
│   ├── test_preprocessing.py
│   ├── test_models.py
│   └── test_predictions.py
│
├── artifacts/
│
├── reports/
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

### Project requirements

- [ ] Load a real dataset.
- [ ] Inspect data quality.
- [ ] Identify the learning problem.
- [ ] Define input features.
- [ ] Define target variable.
- [ ] Split the dataset correctly.
- [ ] Implement preprocessing.
- [ ] Train at least three algorithms.
- [ ] Evaluate each algorithm.
- [ ] Perform cross-validation.
- [ ] Tune selected hyperparameters.
- [ ] Compare models.
- [ ] Save the complete pipeline.
- [ ] Reload and test predictions.
- [ ] Document limitations.

---

# PART 56 — COMMON MACHINE LEARNING ENGINEERING MISTAKES

| Mistake | Consequence | Better approach |
|---|---|---|
| Training without understanding the dataset | Poor assumptions | Perform data profiling |
| Using the test set repeatedly | Biased evaluation | Reserve test data |
| Ignoring feature scaling | Poor performance for sensitive algorithms | Use suitable scaling |
| Selecting accuracy alone | Misleading conclusions | Evaluate multiple metrics |
| Ignoring class imbalance | Majority-class bias | Investigate class distribution |
| Using an overly complex model | Overfitting risk | Validate complexity |
| Using an overly simple model | Underfitting risk | Improve model representation |
| Ignoring data leakage | Unrealistic evaluation | Use correct pipelines |
| Tuning on test data | Invalid final assessment | Tune with cross-validation |
| Ignoring feature meaning | Misleading model | Use domain knowledge |
| Saving only model weights | Missing preprocessing | Save complete pipeline |
| Ignoring model monitoring | Undetected degradation | Monitor predictions and data |

---

# PART 57 — PROFESSIONAL ML ENGINEERING PRACTICES

## 57.1 Use reusable code

Create functions instead of repeating training and evaluation code.

```python
def train_model(
    model,
    X_train,
    y_train
):

    model.fit(
        X_train,
        y_train
    )

    return model
```

## 57.2 Use logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

logger.info("Loading dataset.")

logger.info("Preparing training data.")

logger.info("Training model.")

logger.info("Evaluating predictions.")

logger.info("Saving model.")
```

## 57.3 Record experiment configuration

```python
import json

experiment = {
    "experiment_name": "customer_classification",
    "algorithm": "LogisticRegression",
    "random_state": 42,
    "test_size": 0.2,
    "max_iterations": 3000
}

with open(
    "experiment_config.json",
    "w"
) as file:

    json.dump(
        experiment,
        file,
        indent=4
    )
```

## 57.4 Use version control

```powershell
git status

git add .

git diff --cached --check

git commit -m "Add Month 05 Lesson 04 Supervised Learning"

git push origin main
```

Always review the files before committing.

Do not accidentally commit sensitive information, private datasets or large unnecessary model artifacts.

---

# PART 58 — KNOWLEDGE ASSESSMENT

## Section A — Fundamentals

1. What is supervised learning?
2. Why is it called supervised?
3. What are features?
4. What is a target variable?
5. What is training data?
6. What is testing data?
7. What is validation data?
8. What is the difference between regression and classification?
9. What is a prediction function?
10. Why is generalization important?

## Section B — Regression

11. What is Linear Regression?
12. What is the difference between simple and multiple regression?
13. What is a coefficient?
14. What is an intercept?
15. What is a residual?
16. What is a cost function?
17. What is MSE?
18. What is MAE?
19. What is RMSE?
20. What is R²?
21. What is Polynomial Regression?
22. What is Ridge Regression?
23. What is Lasso Regression?
24. What is Elastic Net?

## Section C — Classification

25. What is Logistic Regression?
26. What is the sigmoid function?
27. What is the softmax function?
28. What is binary classification?
29. What is multiclass classification?
30. What is a decision boundary?
31. What is KNN?
32. What is a distance metric?
33. What is a Decision Tree?
34. What is entropy?
35. What is Gini impurity?
36. What is Random Forest?
37. What is Support Vector Machine?
38. What is the kernel trick?
39. What is Naive Bayes?
40. What is Gradient Boosting?

## Section D — Optimization and Evaluation

41. What is Gradient Descent?
42. What is a learning rate?
43. What is regularization?
44. What is overfitting?
45. What is underfitting?
46. What is bias?
47. What is variance?
48. What is cross-validation?
49. What is Grid Search?
50. What is Randomized Search?

## Section E — Classification Metrics

51. What is a confusion matrix?
52. What is accuracy?
53. What is precision?
54. What is recall?
55. What is F1?
56. What is ROC?
57. What is AUC?
58. What is a precision-recall curve?
59. Why can accuracy be misleading?
60. What is class imbalance?

## Section F — Engineering

61. What is a model pipeline?
62. What is feature importance?
63. What is permutation importance?
64. What is SHAP?
65. What is model persistence?
66. What is a prediction threshold?
67. What is model drift?
68. Why is reproducibility important?
69. Why must test data remain separate?
70. What does a production ML system require?

---

# PART 59 — PRACTICAL ASSIGNMENTS

## Assignment 01 — Linear Regression

Build a model that predicts a numerical target.

Requirements:

- Data inspection.
- Feature selection.
- Training.
- Prediction.
- MAE.
- MSE.
- RMSE.
- R².
- Visualization.

## Assignment 02 — Multiple Regression

Use at least three input features.

Compare:

- Linear Regression.
- Ridge.
- Lasso.
- Random Forest Regressor.

Document the results.

## Assignment 03 — Classification

Build a binary classification system.

Requirements:

- Logistic Regression.
- KNN.
- Decision Tree.
- Random Forest.
- Classification report.
- Confusion matrix.

## Assignment 04 — Algorithm Comparison

Compare at least five classifiers using the same training and validation strategy.

Record:

- Accuracy.
- Precision.
- Recall.
- F1.
- Training time.

## Assignment 05 — Hyperparameter Optimization

Use GridSearchCV or RandomizedSearchCV.

Explain:

- Search space.
- Cross-validation.
- Best parameters.
- Best validation score.
- Final test result.

## Assignment 06 — Overfitting Investigation

Train models with different complexity levels.

Compare training and validation performance.

Explain the differences.

## Assignment 07 — Complete Engineering Project

Build the Supervised Learning Engine from Part 55.

Include code, tests, reports and documentation.

---

# PART 60 — SEVEN-DAY STUDY SCHEDULE

| Day | Topics | Practical work |
|---|---|---|
| Day 1 | Supervised learning and regression | Simple Linear Regression |
| Day 2 | Multiple and polynomial regression | Regression comparison |
| Day 3 | Logistic Regression and classification | Binary classifier |
| Day 4 | KNN, trees and Random Forest | Classification experiments |
| Day 5 | SVM, Naive Bayes and boosting | Algorithm comparison |
| Day 6 | Evaluation and optimization | Cross-validation and tuning |
| Day 7 | Engineering projects | Complete supervised learning system |

## Suggested daily study structure

```text
30 MINUTES  — THEORY

30 MINUTES  — MATHEMATICS

60 MINUTES  — PYTHON IMPLEMENTATION

30 MINUTES  — EXPERIMENTS

30 MINUTES  — DOCUMENTATION
```

Do not measure your progress by the number of algorithms you have memorized.

Measure it by how well you can explain, implement, evaluate and debug them.

---

# PART 61 — FINAL ENGINEERING CHECKLIST

## Fundamentals

- [ ] Understand supervised learning.
- [ ] Understand features and labels.
- [ ] Understand training and testing.
- [ ] Understand regression.
- [ ] Understand classification.

## Regression

- [ ] Implement Linear Regression.
- [ ] Implement Multiple Regression.
- [ ] Implement Polynomial Regression.
- [ ] Understand Ridge.
- [ ] Understand Lasso.
- [ ] Understand Elastic Net.
- [ ] Calculate MAE.
- [ ] Calculate MSE.
- [ ] Calculate RMSE.
- [ ] Interpret R².

## Classification

- [ ] Implement Logistic Regression.
- [ ] Implement KNN.
- [ ] Implement Decision Trees.
- [ ] Implement Random Forest.
- [ ] Implement SVM.
- [ ] Implement Naive Bayes.
- [ ] Implement Gradient Boosting.
- [ ] Understand decision boundaries.

## Evaluation

- [ ] Calculate accuracy.
- [ ] Calculate precision.
- [ ] Calculate recall.
- [ ] Calculate F1.
- [ ] Understand confusion matrices.
- [ ] Plot ROC curves.
- [ ] Calculate AUC.
- [ ] Understand class imbalance.

## Optimization

- [ ] Understand Gradient Descent.
- [ ] Understand learning rate.
- [ ] Understand regularization.
- [ ] Understand overfitting.
- [ ] Understand underfitting.
- [ ] Perform cross-validation.
- [ ] Use Grid Search.
- [ ] Use Randomized Search.

## Engineering

- [ ] Build complete ML pipelines.
- [ ] Prevent data leakage.
- [ ] Save trained models.
- [ ] Reload trained models.
- [ ] Write reusable functions.
- [ ] Write tests.
- [ ] Document experiments.
- [ ] Complete the three engineering projects.

---

# PART 62 — PROFESSIONAL LEARNING RESOURCES

Use official documentation to deepen your understanding.

| Resource | Learning focus |
|---|---|
| [Scikit-learn](https://scikit-learn.org/stable/) | ML algorithms |
| [Linear Models](https://scikit-learn.org/stable/modules/linear_model.html) | Regression and classification |
| [Ensemble Methods](https://scikit-learn.org/stable/modules/ensemble.html) | Random Forest and boosting |
| [SVM](https://scikit-learn.org/stable/modules/svm.html) | Support Vector Machines |
| [Nearest Neighbors](https://scikit-learn.org/stable/modules/neighbors.html) | KNN |
| [Naive Bayes](https://scikit-learn.org/stable/modules/naive_bayes.html) | Probabilistic classification |
| [Model Evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html) | Performance metrics |
| [Cross Validation](https://scikit-learn.org/stable/modules/cross_validation.html) | Validation strategies |
| [Model Selection](https://scikit-learn.org/stable/modules/grid_search.html) | Hyperparameter optimization |
| [SHAP](https://shap.readthedocs.io/) | Model interpretation |

---

# PART 63 — LESSON SUMMARY

## What have we learned?

You have now studied the foundations of supervised Machine Learning.

You understand that supervised learning uses labeled examples to learn predictive relationships.

You have explored two major problem types:

**Regression**

Predicting numerical values.

**Classification**

Predicting discrete categories.

You have also studied:

- Linear Regression.
- Multiple Linear Regression.
- Polynomial Regression.
- Ridge and Lasso.
- Logistic Regression.
- KNN.
- Decision Trees.
- Random Forest.
- Support Vector Machines.
- Naive Bayes.
- Gradient Boosting.
- Cost functions.
- Gradient Descent.
- Regularization.
- Model evaluation.
- Cross-validation.
- Hyperparameter optimization.
- Overfitting and underfitting.
- Model interpretability.
- Model persistence.

## The complete supervised learning architecture

```mermaid
flowchart TD
    A["RAW DATA"] --> B["DATA INSPECTION"]
    B --> C["DATA PREPROCESSING"]
    C --> D["FEATURE ENGINEERING"]
    D --> E["TRAIN / VALIDATION / TEST"]
    E --> F["ALGORITHM SELECTION"]
    F --> G["MODEL TRAINING"]
    G --> H["MODEL EVALUATION"]
    H --> I["HYPERPARAMETER OPTIMIZATION"]
    I --> J["FINAL MODEL"]
    J --> K["MODEL PERSISTENCE"]
    K --> L["PRODUCTION PREDICTIONS"]
```

## Five principles to remember

> 1. UNDERSTAND THE PROBLEM BEFORE SELECTING AN ALGORITHM.

> 2. UNDERSTAND THE MATHEMATICS BEHIND YOUR MODEL.

> 3. NEVER CONFUSE TRAINING PERFORMANCE WITH GENERALIZATION.

> 4. SELECT EVALUATION METRICS THAT MATCH THE REAL PROBLEM.

> 5. BUILD REPRODUCIBLE MACHINE LEARNING SYSTEMS.

---

# 🎓 FINAL MESSAGE — THINK LIKE A MACHINE LEARNING ENGINEER

A Machine Learning engineer does not simply import an algorithm and call `.fit()`.

A professional engineer understands:

- Why an algorithm is appropriate.
- What mathematical problem it solves.
- What assumptions it makes.
- How it learns parameters.
- How its predictions are evaluated.
- Where its weaknesses are.
- How to improve its performance.
- How to deploy and monitor the resulting system.

The objective is not to memorize 20 algorithms.

The objective is to understand how learning systems work and how to build them reliably.

You are developing the foundations required for:

- Deep Learning.
- Neural Networks.
- Computer Vision.
- Natural Language Processing.
- Large Language Models.
- Retrieval-Augmented Generation.
- AI Agents.
- Production AI Engineering.

**Keep experimenting. Keep writing Python. Keep documenting your discoveries.**

---

<p align="center">

## MONTH 05 — MACHINE LEARNING ENGINEERING

### LESSON 04 COMPLETED

**REGRESSION · CLASSIFICATION · OPTIMIZATION · EVALUATION**

*From labeled examples to predictive intelligence.*

</p>

---

# 🚀 NEXT LESSON — LESSON 05

# UNSUPERVISED LEARNING — CLUSTERING, DIMENSIONALITY REDUCTION AND ANOMALY DETECTION

Our next lesson will introduce a different way of learning.

Instead of giving the algorithm the correct answers, we will explore how algorithms discover patterns and structure in data without labeled targets.

### Upcoming topics

1. Introduction to Unsupervised Learning.
2. Supervised vs Unsupervised Learning.
3. Clustering Fundamentals.
4. K-Means Clustering.
5. Mathematical Foundations of K-Means.
6. Centroids and Distance.
7. Choosing the Number of Clusters.
8. Elbow Method.
9. Silhouette Score.
10. Hierarchical Clustering.
11. Agglomerative Clustering.
12. DBSCAN.
13. Density-Based Clustering.
14. Gaussian Mixture Models.
15. Principal Component Analysis.
16. Dimensionality Reduction.
17. Eigenvalues and Eigenvectors.
18. t-SNE.
19. UMAP Fundamentals.
20. Anomaly Detection.
21. Isolation Forest.
22. Local Outlier Factor.
23. Clustering Evaluation.
24. Feature Visualization.
25. Python Laboratories.
26. Customer Segmentation Project.
27. Complete Unsupervised Learning Engine.

**OUR NEXT MISSION: TEACH MACHINES TO DISCOVER HIDDEN STRUCTURES IN DATA WITHOUT BEING GIVEN THE ANSWERS.**

