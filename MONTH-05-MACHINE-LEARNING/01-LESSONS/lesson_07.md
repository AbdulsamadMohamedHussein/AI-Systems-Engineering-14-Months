
# LESSON 07 — CORE SUPERVISED MACHINE LEARNING ALGORITHMS

![Machine Learning](https://img.shields.io/badge/MACHINE_LEARNING-SUPERVISED-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Level](https://img.shields.io/badge/LEVEL-INTERMEDIATE-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-IN_PROGRESS-success?style=for-the-badge)

<div align="center">

# MACHINE LEARNING ENGINEERING

## LESSON 07 — CORE SUPERVISED MACHINE LEARNING ALGORITHMS

**UNDERSTAND · MATHEMATICS · IMPLEMENT · TRAIN · COMPARE**

*Learning how real machine learning algorithms discover patterns and make predictions.*

</div>

---

# TABLE OF CONTENTS

1. Introduction
2. Learning Objectives
3. Understanding Machine Learning Algorithms
4. Parameters and Hyperparameters
5. Linear Regression
6. Logistic Regression
7. K-Nearest Neighbors (KNN)
8. Decision Trees
9. Naive Bayes
10. Support Vector Machines
11. Understanding Decision Boundaries
12. Algorithm Comparison
13. Feature Scaling Requirements
14. Mathematical Foundations
15. Implementing Algorithms from Scratch
16. Scikit-learn Engineering
17. Complete Classification Laboratory
18. Complete Regression Laboratory
19. Model Selection
20. Real-World Applications
21. Professional Engineering Project
22. Assignments
23. Advanced Examination
24. Glossary
25. Completion Checklist

---

# 01 — INTRODUCTION

In the previous lessons, we established the foundations of machine learning.

You learned:

- What machine learning is.
- How machine learning systems work.
- How to process and prepare datasets.
- The difference between supervised and unsupervised learning.
- Regression and classification.
- Clustering and dimensionality reduction.
- Model evaluation and validation.
- Overfitting, underfitting and generalization.

Now we move to an important stage.

**How do we actually build the algorithms that learn from data?**

Imagine that you are developing an intelligent system that predicts whether an email is spam.

You have:
- Thousands of labelled emails.
- Text-based features.
- A target variable representing spam or legitimate email.

You now need an algorithm that can learn from these examples.

Which algorithm should you choose?

Should you use:
- Logistic Regression?
- K-Nearest Neighbors?
- Decision Trees?
- Naive Bayes?
- Support Vector Machines?

These are different supervised machine learning algorithms.

Each learns patterns using a different mathematical approach.

Our objective in this lesson is to understand how these algorithms work, when to use them and how to implement them using Python.

## 1.1 Where Lesson 07 fits into machine learning

```mermaid
flowchart TD
    A["Dataset Preparation"] --> B["Choose Learning Paradigm"]
    B --> C["Supervised Learning"]
    C --> D["Select Algorithm"]
    D --> E["Train Model"]
    E --> F["Generate Predictions"]
    F --> G["Evaluate Model"]
    G --> H["Analyze Results"]
    H --> I["Select Suitable Model"]
```

## 1.2 Important terminology

| Term | Meaning |
|---|---|
| Algorithm | Learning procedure used to build a model |
| Model | Learned representation produced by training |
| Feature | Input variable |
| Target | Variable being predicted |
| Training | Learning from examples |
| Prediction | Producing an output for new inputs |
| Parameter | Value learned during training |
| Hyperparameter | Configuration selected before or during model selection |
| Decision boundary | Boundary separating predicted classes |

---

# 02 — LEARNING OBJECTIVES

By completing this lesson, you should be able to:

## Theoretical objectives

- Explain how supervised learning algorithms work.
- Differentiate regression and classification algorithms.
- Understand linear regression.
- Understand logistic regression.
- Explain K-Nearest Neighbors.
- Understand decision tree construction.
- Explain Naive Bayes.
- Understand Support Vector Machines.
- Explain decision boundaries.
- Differentiate model parameters and hyperparameters.
- Identify the strengths and limitations of different algorithms.

## Mathematical objectives

- Understand linear model equations.
- Calculate predictions using regression coefficients.
- Understand sigmoid probability transformation.
- Calculate Euclidean distance.
- Understand entropy and Gini impurity.
- Apply Bayes' theorem.
- Understand SVM margins and separating hyperplanes.

## Programming objectives

- Implement supervised algorithms using Python.
- Train models using Scikit-learn.
- Make predictions.
- Generate prediction probabilities where supported.
- Build preprocessing pipelines.
- Compare algorithms using cross-validation.
- Save trained models.

## Engineering objectives

- Select appropriate algorithms for different problems.
- Identify algorithm-specific preprocessing requirements.
- Build reproducible training experiments.
- Compare computational requirements.
- Document model limitations.
- Produce a reusable supervised learning pipeline.

---

# 03 — UNDERSTANDING MACHINE LEARNING ALGORITHMS

An algorithm is a procedure used to learn patterns from data.

Different algorithms use different mathematical assumptions and learning strategies.

For example:

- Linear Regression learns numerical relationships.
- Logistic Regression estimates class probabilities.
- KNN predicts using nearby observations.
- Decision Trees learn a sequence of feature-based decisions.
- Naive Bayes uses probability theory.
- SVM learns separating boundaries with maximum margins.

## 3.1 Two major supervised learning tasks

```mermaid
flowchart TD
    A["Supervised Learning"] --> B["Regression"]
    A --> C["Classification"]
    B --> D["Linear Regression"]
    B --> E["Other Regression Models"]
    C --> F["Logistic Regression"]
    C --> G["KNN"]
    C --> H["Decision Trees"]
    C --> I["Naive Bayes"]
    C --> J["SVM"]
```

## 3.2 Regression versus classification algorithms

| Characteristic | Regression | Classification |
|---|---|---|
| Output | Numerical value | Class/category |
| Example | House price | Spam detection |
| Target | Continuous variable | Categorical variable |
| Typical algorithms | Linear Regression | Logistic Regression |
| Evaluation | MAE, RMSE | Precision, Recall, F1 |

Important:

The word regression in Logistic Regression can be confusing.

Despite its name, Logistic Regression is commonly used for classification.

---

# 04 — PARAMETERS AND HYPERPARAMETERS

Before studying the algorithms, we must understand two important concepts.

## 4.1 What are parameters?

Parameters are values learned by a machine learning algorithm during training.

For example, in a linear regression model:

\[
\hat y=wx+b
\]

The model learns:

- Weight \(w\).
- Bias \(b\).

These are model parameters.

## 4.2 What are hyperparameters?

Hyperparameters are configuration values that determine how an algorithm operates or how complex a model can become.

Examples:

| Algorithm | Hyperparameter |
|---|---|
| KNN | Number of neighbors |
| Decision Tree | Maximum depth |
| SVM | Regularization parameter C |
| Logistic Regression | Regularization strength |
| Naive Bayes | Smoothing parameter |
| Random Forest | Number of trees |

## 4.3 Parameters versus hyperparameters

| Parameters | Hyperparameters |
|---|---|
| Learned during model fitting | Set before fitting or selected through tuning |
| Part of the fitted model | Control learning or model complexity |
| Example: regression coefficient | Example: KNN neighbors |
| Example: tree split structure | Example: maximum tree depth |

Remember:

**Parameters are learned. Hyperparameters configure the learning process.**

---

# 05 — LINEAR REGRESSION

## 5.1 Introduction

Linear Regression is a supervised learning algorithm used to predict continuous numerical values.

Examples:

- House prices.
- Electricity consumption.
- Sales revenue.
- Product demand.
- Temperature.
- Delivery duration.

It models the relationship between input features and a numerical target using a linear function.

## 5.2 Simple Linear Regression

A simple linear regression model uses one feature.

Its mathematical representation is:

\[
\hat y=b_0+b_1x
\]

Where:

- \(\hat y\) = predicted value.
- \(x\) = input feature.
- \(b_0\) = intercept.
- \(b_1\) = slope.

The algorithm estimates the coefficients from training data.

## 5.3 Multiple Linear Regression

When we have multiple input features:

\[
\hat y=b_0+b_1x_1+b_2x_2+\cdots+b_px_p
\]

Example:

House prices may depend on:

- Floor area.
- Number of bedrooms.
- Building age.
- Distance to transportation.

Each feature receives a coefficient.

## 5.4 How does Linear Regression learn?

Ordinary Least Squares estimates coefficients by minimizing the sum of squared residuals.

\[
RSS=\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

The algorithm finds coefficients that minimize this objective.

## 5.5 Example

Suppose:

\[
\hat y=2000x+30000
\]

A house has an area of 100 square metres.

\[
\hat y=2000(100)+30000
\]

\[
\hat y=230000
\]

The predicted price is 230,000 illustrative currency units.

## 5.6 Python implementation

```python
from sklearn.linear_model import LinearRegression

import numpy as np

# Input feature
X = np.array([
    [50],
    [60],
    [70],
    [80],
    [90]
])

# Target variable
y = np.array([
    120000,
    140000,
    160000,
    180000,
    200000
])

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict new observation
prediction = model.predict([[100]])

print("Prediction:", prediction[0])

print("Coefficient:", model.coef_)

print("Intercept:", model.intercept_)
```

## 5.7 Strengths

- Easy to understand.
- Computationally efficient.
- Coefficients are interpretable.
- Provides a useful baseline.
- Works well when a linear approximation is suitable.

## 5.8 Limitations

- Cannot automatically capture arbitrary nonlinear relationships.
- Sensitive to influential observations.
- Multicollinearity can make coefficients unstable.
- Requires careful feature representation.
- May perform poorly when its assumptions are unsuitable.

---

# 06 — LOGISTIC REGRESSION

## 6.1 Introduction

Logistic Regression is a supervised classification algorithm.

It estimates the probability that an observation belongs to a particular class.

Examples:

- Spam versus legitimate email.
- Fraud versus legitimate transaction.
- Customer churn versus retention.
- Pass versus fail.
- Positive versus negative sentiment.

## 6.2 Why not use ordinary Linear Regression?

Suppose we want to predict whether an email is spam.

We define:

- 1 = Spam.
- 0 = Not spam.

Ordinary linear regression can produce predictions outside the interval [0,1].

These values are not suitable as probabilities.

Logistic Regression addresses this through a sigmoid function.

## 6.3 The sigmoid function

The sigmoid function transforms a numerical input into a value between zero and one.

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

Its output can be interpreted as a probability under the fitted logistic model.

For a binary classifier:

\[
P(y=1|x)=\sigma(w^Tx+b)
\]

## 6.4 Understanding classification

Suppose a trained model predicts:

\[
P(y=1|x)=0.85
\]

Using a threshold of 0.5:

- Probability >= 0.5: predict class 1.
- Probability < 0.5: predict class 0.

The threshold is a decision rule, not a universal requirement.

Its selection depends on the application and the consequences of different errors.

## 6.5 Decision process

```mermaid
flowchart TD
    A["Input Features"] --> B["Calculate Linear Score"]
    B --> C["Apply Sigmoid"]
    C --> D["Predicted Probability"]
    D --> E{"Compare with Threshold"}
    E -->|Above Threshold| F["Class 1"]
    E -->|Below Threshold| G["Class 0"]
```

## 6.6 Python implementation

```python
from sklearn.linear_model import LogisticRegression

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.metrics import classification_report

# Load educational dataset
data = load_breast_cancer()

X = data.data
y = data.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model
model = LogisticRegression(
    max_iter=3000
)

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
print(
    classification_report(
        y_test,
        predictions,
        target_names=data.target_names
    )
)

# Probability estimates
probabilities = model.predict_proba(X_test)

print("First five probability estimates:")
print(probabilities[:5])
```

For a fair experiment, use preprocessing inside a Pipeline. We will do that in the complete laboratory.

This medical dataset is for educational experimentation only, not clinical decision-making.

## 6.7 Strengths

- Efficient for many classification problems.
- Produces probability estimates.
- Provides interpretable coefficients.
- Useful as a baseline.
- Supports binary and multiclass classification.

## 6.8 Limitations

- Linear decision boundary in the transformed feature space.
- Can struggle with complex nonlinear relationships.
- May require feature scaling.
- Sensitive to strong multicollinearity.
- Probability estimates may require calibration.

---

# 07 — K-NEAREST NEIGHBORS (KNN)

## 7.1 Introduction

K-Nearest Neighbors is a supervised learning algorithm that predicts the class or numerical value of an observation using nearby training examples.

It is called an instance-based or non-parametric learning method.

Unlike many algorithms, KNN does not learn a conventional compact set of coefficients during training.

It retains the training observations and uses them during prediction.

## 7.2 How does KNN work?

Imagine that we want to classify a new fruit.

We have training examples describing:

- Weight.
- Diameter.
- Fruit category.

The algorithm:

1. Receives a new observation.
2. Calculates distances to training observations.
3. Finds the K nearest neighbors.
4. Uses their labels to make a prediction.

For classification, the most common class among the neighbors is generally selected.

For regression, neighboring target values are commonly averaged.

## 7.3 Euclidean distance

A common distance measure is Euclidean distance.

For two points in two-dimensional space:

\[
d=\sqrt{(x_1-y_1)^2+(x_2-y_2)^2}
\]

For p dimensions:

\[
d(x,y)=\sqrt{\sum_{j=1}^{p}(x_j-y_j)^2}
\]

## 7.4 Worked example

Suppose we have:

Point A:

\[
(2,3)
\]

Point B:

\[
(5,7)
\]

Calculate the distance:

\[
d=\sqrt{(5-2)^2+(7-3)^2}
\]

\[
d=\sqrt{9+16}
\]

\[
\boxed{d=5}
\]

The distance between the points is 5.

## 7.5 Understanding K

The value K determines how many neighboring observations are considered.

For example:

- K = 1: use one nearest neighbor.
- K = 3: use three nearest neighbors.
- K = 5: use five nearest neighbors.

A small K can be sensitive to noise.

A larger K can produce smoother decision boundaries but may overlook local patterns.

There is no universally optimal K.

## 7.6 KNN classification example

Suppose K = 5.

The nearest neighbors have labels:

```text
Cat
Dog
Dog
Dog
Cat
```

The majority class is Dog.

Therefore, KNN predicts:

```text
Dog
```

## 7.7 Python implementation

```python
from sklearn.neighbors import KNeighborsClassifier

from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.metrics import accuracy_score

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Build pipeline
model = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=5)
)

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
accuracy = accuracy_score(
    y_test,
    predictions
)

print("KNN Accuracy:", accuracy)
```

## 7.8 Important KNN hyperparameters

| Hyperparameter | Purpose |
|---|---|
| n_neighbors | Number of neighbors |
| weights | Uniform or distance-based voting |
| metric | Distance measurement |
| algorithm | Neighbor-search strategy |
| p | Minkowski distance parameter |

## 7.9 Strengths

- Simple to understand.
- Easy to implement.
- No conventional parametric training process.
- Can model nonlinear decision boundaries.
- Useful for smaller datasets.

## 7.10 Limitations

- Prediction can become expensive with large datasets.
- Sensitive to feature scales.
- Sensitive to irrelevant features.
- Can struggle in high-dimensional spaces.
- Requires appropriate distance measurements.

---

# 08 — DECISION TREES

## 8.1 Introduction

A Decision Tree is a supervised learning algorithm that makes predictions using a sequence of feature-based decisions.

It can be used for both:

- Classification.
- Regression.

Decision Trees are especially useful for understanding rule-based prediction.

## 8.2 Real-world example

Imagine an intelligent system that predicts whether a customer will purchase a product.

It may learn rules such as:

```text
Is customer age below 30?
    |
    YES
    |
Is income above 3000?
    |
    YES
    |
Predict: Purchase
```

The actual learned tree is determined by the training data and selected splitting criteria.

## 8.3 Structure of a Decision Tree

A decision tree contains:

- Root node.
- Internal decision nodes.
- Branches.
- Leaf nodes.

```mermaid
flowchart TD
    A["Root: Income > 3000?"] -->|Yes| B["Age > 25?"]
    A -->|No| C["Predict: No Purchase"]
    B -->|Yes| D["Predict: Purchase"]
    B -->|No| E["Predict: No Purchase"]
```

## 8.4 How does a Decision Tree learn?

The algorithm searches for feature-based splits that improve the purity of the resulting groups.

For classification, common criteria include:

- Gini impurity.
- Entropy and information gain.

## 8.5 Gini impurity

Gini impurity measures the probability of incorrectly assigning a randomly selected observation's class if its label were drawn according to the node's class distribution.

\[
Gini=1-\sum_{i=1}^{C}p_i^2
\]

Where:

- C = number of classes.
- \(p_i\) = proportion of observations belonging to class i.

Example:

Suppose a node contains:

- 5 positive observations.
- 5 negative observations.

Then:

\[
p_1=0.5,\quad p_2=0.5
\]

\[
Gini=1-(0.5^2+0.5^2)
\]

\[
\boxed{Gini=0.5}
\]

A pure node has Gini impurity of zero.

## 8.6 Entropy

Entropy measures uncertainty in a class distribution.

\[
H=-\sum_{i=1}^{C}p_i\log_2(p_i)
\]

A node containing only one class has entropy zero.

For two equally represented classes:

\[
H=1
\]

## 8.7 Information gain

Information gain measures the reduction in entropy resulting from a split.

\[
IG=H(parent)-H(children)
\]

A useful split reduces uncertainty.

The tree searches for splits that improve the selected criterion.

## 8.8 Python implementation

```python
from sklearn.tree import DecisionTreeClassifier

from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.tree import plot_tree

import matplotlib.pyplot as plt

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model
model = DecisionTreeClassifier(
    max_depth=3,
    criterion="gini",
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

print("Predictions:")
print(predictions)

# Visualize tree
plt.figure(figsize=(15, 9))

plot_tree(
    model,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True
)

plt.title("Decision Tree Classifier")

plt.show()
```

## 8.9 Important hyperparameters

| Hyperparameter | Purpose |
|---|---|
| max_depth | Maximum tree depth |
| min_samples_split | Minimum observations needed to split a node |
| min_samples_leaf | Minimum observations in a leaf |
| criterion | Split-quality measure |
| max_features | Features considered for a split |

## 8.10 Strengths

- Easy to visualize.
- Supports nonlinear relationships.
- Requires relatively little feature scaling.
- Can model feature interactions.
- Supports classification and regression.

## 8.11 Limitations

- Can overfit without suitable constraints.
- Small data changes can produce different trees.
- Individual trees can have high variance.
- Complex trees may be difficult to interpret.

---

# 09 — NAIVE BAYES

## 9.1 Introduction

Naive Bayes is a family of supervised classification algorithms based on Bayes' theorem.

It calculates class probabilities using prior probabilities and feature likelihoods.

It is commonly used in:

- Spam detection.
- Text classification.
- Sentiment analysis.
- Document categorization.
- Some baseline classification systems.

## 9.2 Bayes' theorem

\[
P(A|B)=\frac{P(B|A)P(A)}{P(B)}
\]

Where:

- \(P(A|B)\) = posterior probability.
- \(P(B|A)\) = likelihood.
- \(P(A)\) = prior probability.
- \(P(B)\) = evidence.

The theorem updates the probability of an event after observing new information.

## 9.3 Why is it called Naive Bayes?

Naive Bayes makes a simplifying conditional independence assumption about features given the class.

For a feature vector:

\[
x=(x_1,x_2,\ldots,x_n)
\]

The model uses:

\[
P(x|C)=\prod_{i=1}^{n}P(x_i|C)
\]

This assumption is often unrealistic in real datasets.

Nevertheless, Naive Bayes can work surprisingly well, particularly for some text classification problems.

## 9.4 Example: Spam detection

Suppose an email contains the word "winner".

We want to estimate whether the email is spam.

The model uses:

- Prior probability of spam.
- Probability of observing "winner" in spam emails.
- Prior probability of legitimate email.
- Probability of observing "winner" in legitimate emails.

It calculates the corresponding class probabilities and selects the most probable class.

A real text model uses more than one word or feature.

## 9.5 Types of Naive Bayes

| Algorithm | Typical use |
|---|---|
| Gaussian Naive Bayes | Continuous numerical features |
| Multinomial Naive Bayes | Word counts and frequency features |
| Bernoulli Naive Bayes | Binary features |

## 9.6 Python implementation

```python
from sklearn.naive_bayes import GaussianNB

from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.metrics import classification_report

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create model
model = GaussianNB()

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

print(
    classification_report(
        y_test,
        predictions,
        target_names=iris.target_names
    )
)
```

## 9.7 Strengths

- Computationally efficient.
- Useful for high-dimensional text features.
- Can work with relatively small datasets.
- Provides probabilistic predictions.
- Easy to implement.

## 9.8 Limitations

- Conditional independence assumption is often unrealistic.
- Correlated features can affect its behaviour.
- Probability estimates may be poorly calibrated.
- Performance depends on selecting the appropriate variant.

---

# 10 — SUPPORT VECTOR MACHINES (SVM)

## 10.1 Introduction

Support Vector Machines are supervised learning algorithms that identify separating boundaries between classes.

The central idea is to find a decision boundary with a large margin between the classes.

SVM can support:

- Classification.
- Regression.

In this lesson, we focus mainly on classification.

## 10.2 Understanding a hyperplane

In two-dimensional space, a separating boundary can be a line.

In three-dimensional space, it can be a plane.

In higher-dimensional feature spaces, it is called a hyperplane.

The general linear boundary can be represented as:

\[
w^Tx+b=0
\]

## 10.3 What is a margin?

The margin is the separation between the decision boundary and the nearest training observations.

SVM attempts to find a boundary with a large margin.

The nearest observations that determine the boundary are called support vectors.

## 10.4 Why maximize the margin?

A large-margin boundary can help improve generalization.

However, performance still depends on the dataset, kernel, regularization and other modelling choices.

## 10.5 Understanding kernels

Some datasets cannot be separated effectively using a straight line in their original feature space.

Kernels allow SVM to represent more complex relationships.

Common kernel options:

| Kernel | General idea |
|---|---|
| Linear | Linear decision boundary |
| Polynomial | Polynomial relationships |
| RBF | Flexible nonlinear relationships |
| Sigmoid | Sigmoid-based kernel function |

The RBF kernel is a common starting point for nonlinear SVM experiments.

## 10.6 Important SVM hyperparameters

| Hyperparameter | Meaning |
|---|---|
| C | Regularization strength |
| kernel | Kernel function |
| gamma | Influence of individual training observations for applicable kernels |
| degree | Polynomial kernel degree |

## 10.7 Python implementation

```python
from sklearn.svm import SVC

from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.metrics import classification_report

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create SVM pipeline
model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="rbf",
        C=1.0,
        gamma="scale"
    )
)

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

print(
    classification_report(
        y_test,
        predictions,
        target_names=iris.target_names
    )
)
```

Note: SVC does not produce probability estimates by default. Probability estimation can be enabled, but it adds computation and requires additional consideration.

## 10.8 Strengths

- Effective in many high-dimensional feature spaces.
- Supports nonlinear classification through kernels.
- Can perform well on smaller and medium-sized datasets.
- Uses margin-based optimization.

## 10.9 Limitations

- Can be computationally expensive on large datasets.
- Requires careful hyperparameter selection.
- Sensitive to feature scaling.
- Less directly interpretable than simpler models.
- Kernel selection can be challenging.

---

# 11 — UNDERSTANDING DECISION BOUNDARIES

A decision boundary is a surface separating regions assigned to different predicted classes.

For example, a binary classifier might predict:

- Class A on one side.
- Class B on the other side.

Different algorithms can produce very different decision boundaries.

| Algorithm | Typical boundary behaviour |
|---|---|
| Logistic Regression | Linear in the model's feature space |
| KNN | Local, potentially irregular |
| Decision Tree | Axis-aligned regions in the original feature space |
| Naive Bayes | Depends on the selected probability distributions |
| Linear SVM | Linear |
| RBF SVM | Nonlinear |

## 11.1 Why decision boundaries matter

Decision boundaries help us understand:

- Which regions of feature space receive each prediction.
- Whether classes overlap.
- How complex a classifier is.
- How a model responds to changes in inputs.

They are particularly useful for visualizing models with two input features.

## 11.2 Python visualization example

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification

from sklearn.inspection import DecisionBoundaryDisplay

from sklearn.svm import SVC

# Generate two-dimensional dataset
X, y = make_classification(
    n_samples=300,
    n_features=2,
    n_informative=2,
    n_redundant=0,
    n_clusters_per_class=1,
    random_state=42
)

# Train SVM
model = SVC(
    kernel="rbf",
    gamma="scale"
)

model.fit(X, y)

# Plot observations
plt.figure(figsize=(9, 6))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=y
)

# Plot decision boundary
DecisionBoundaryDisplay.from_estimator(
    model,
    X,
    response_method="predict",
    alpha=0.25,
    ax=plt.gca()
)

plt.xlabel("Feature 1")

plt.ylabel("Feature 2")

plt.title("SVM Decision Boundary")

plt.tight_layout()

plt.show()
```

The visualization uses a synthetic two-feature dataset so the decision boundary can be displayed in two dimensions.

---

# 12 — COMPARING THE CORE ALGORITHMS

| Algorithm | Main task | Main idea | Scaling usually needed? |
|---|---|---|---|
| Linear Regression | Regression | Fits a linear relationship | Depends on optimization and regularization |
| Logistic Regression | Classification | Estimates class probabilities | Generally recommended |
| KNN | Both | Uses nearby observations | Yes, generally |
| Decision Tree | Both | Learns feature-based splits | Usually not |
| Naive Bayes | Classification | Uses Bayes' theorem | Depends on variant |
| SVM | Both | Learns margin-based boundaries | Generally yes |

## 12.1 Choosing an algorithm

Consider these examples:

| Problem | Reasonable starting algorithm |
|---|---|
| House price prediction | Linear Regression |
| Email classification | Naive Bayes or Logistic Regression |
| Customer classification | Logistic Regression or Decision Tree |
| Small dataset with local patterns | KNN |
| Rule-based classification | Decision Tree |
| Nonlinear classification | RBF SVM |
| Simple numerical baseline | Linear Regression |

These are starting points, not universal recommendations.

The final choice should be supported by validation results and application requirements.

---

# 13 — FEATURE SCALING REQUIREMENTS

You already learned feature scaling in Lesson 03.

Now we connect it to algorithm behaviour.

Different algorithms respond differently to feature scales.

## 13.1 Why scaling matters

Imagine two input features:

- Annual income: 100,000.
- Number of children: 2.

The numerical scales differ substantially.

For algorithms based on distances, this can cause the larger-scale feature to dominate.

## 13.2 Algorithm-specific requirements

### KNN

Scaling is particularly important because distances determine which observations are considered neighbors.

### SVM

Scaling is generally important because feature magnitudes influence the geometry of the margin and kernel calculations.

### Logistic Regression

Scaling is recommended in many practical pipelines, especially when using regularization.

### Linear Regression

Scaling is not strictly necessary for ordinary least squares predictions, but can help numerical optimization and coefficient regularization.

### Decision Trees

Scaling is generally unnecessary because splits depend on feature ordering and thresholds rather than Euclidean distances.

### Naive Bayes

Requirements depend on the variant and the distributional assumptions.

## 13.3 Correct preprocessing architecture

```mermaid
flowchart TD
    A["Raw Training Data"] --> B["Training Split"]
    B --> C["Fit Scaler on Training Features"]
    C --> D["Train Algorithm"]
    E["Validation or Test Data"] --> F["Apply Fitted Scaler"]
    D --> G["Trained Pipeline"]
    F --> G
    G --> H["Predictions"]
```

Use Scikit-learn Pipelines to ensure transformations are fitted correctly during cross-validation.

---

# 14 — MATHEMATICAL FOUNDATIONS

This section summarizes the mathematical ideas behind the algorithms.

## 14.1 Linear algebra

Important concepts:

- Vectors.
- Matrices.
- Matrix multiplication.
- Dot products.
- Transposes.
- Linear transformations.

Linear Regression, Logistic Regression and SVM all use linear algebra extensively.

## 14.2 Probability

Important concepts:

- Probability distributions.
- Conditional probability.
- Bayes' theorem.
- Likelihood.
- Logarithms.
- Probability estimation.

These are particularly important for Logistic Regression and Naive Bayes.

## 14.3 Distance

Important concepts:

- Euclidean distance.
- Manhattan distance.
- Minkowski distance.
- Similarity measures.

These are important for KNN.

## 14.4 Optimization

Important concepts:

- Objective functions.
- Gradients.
- Convex optimization.
- Regularization.
- Maximum-margin optimization.

These concepts are important for understanding Logistic Regression and SVM.

## 14.5 Information theory

Important concepts:

- Entropy.
- Information gain.
- Gini impurity.

These concepts are essential for understanding Decision Trees.

---

# 15 — IMPLEMENTING ALGORITHMS FROM SCRATCH

Using Scikit-learn is important.

However, professional machine learning engineers should also understand the underlying logic.

We will implement a simplified KNN classifier using NumPy.

## 15.1 KNN from scratch

```python
import numpy as np

class SimpleKNN:

    def __init__(self, k=3):

        self.k = k

    def fit(self, X, y):

        self.X_train = np.asarray(X)

        self.y_train = np.asarray(y)

        return self

    def predict_one(self, x):

        # Calculate Euclidean distances
        distances = np.sqrt(
            np.sum(
                (self.X_train - x) ** 2,
                axis=1
            )
        )

        # Find nearest observation indices
        nearest_indices = np.argsort(distances)[:self.k]

        # Get nearest labels
        nearest_labels = self.y_train[nearest_indices]

        # Majority voting
        labels, counts = np.unique(
            nearest_labels,
            return_counts=True
        )

        return labels[np.argmax(counts)]

    def predict(self, X):

        return np.array([
            self.predict_one(x)
            for x in X
        ])


# Training data
X_train = np.array([
    [1, 2],
    [2, 3],
    [3, 3],
    [6, 7],
    [7, 8],
    [8, 8]
])

y_train = np.array([
    0, 0, 0,
    1, 1, 1
])

# New observations
X_test = np.array([
    [2, 2],
    [7, 7]
])

# Train
model = SimpleKNN(k=3)

model.fit(
    X_train,
    y_train
)

# Predict
predictions = model.predict(X_test)

print("Predictions:", predictions)
```

Expected output:

```text
Predictions: [0 1]
```

This is an educational implementation. It does not include production features such as input validation, optimized neighbor search or distance weighting.

## 15.2 What did we implement?

We implemented:

1. Model initialization.
2. Training-data storage.
3. Euclidean distance calculation.
4. Neighbor selection.
5. Majority voting.
6. Prediction for new observations.

This is an important exercise in understanding how an algorithm works internally.

---

# 16 — SCIKIT-LEARN ENGINEERING

Scikit-learn provides consistent interfaces for many machine learning algorithms.

Most estimators follow a familiar pattern:

```python
model.fit(X_train, y_train)

predictions = model.predict(X_test)
```

Some classifiers additionally support:

```python
probabilities = model.predict_proba(X_test)
```

Some estimators also support decision scores:

```python
scores = model.decision_function(X_test)
```

Availability depends on the estimator.

## 16.1 Important Scikit-learn methods

| Method | Purpose |
|---|---|
| fit() | Train model |
| predict() | Generate predictions |
| predict_proba() | Generate probability estimates when supported |
| score() | Estimator-specific evaluation score |
| get_params() | Inspect hyperparameters |
| set_params() | Change estimator configuration |

## 16.2 Important rule

Do not assume that every estimator supports probability prediction.

For example, ordinary SVC does not enable probability estimates by default.

Also remember:

`fit()` can learn different things depending on the algorithm.

A Decision Tree learns its split structure.

KNN stores training examples.

Logistic Regression estimates coefficients.

---

# 17 — COMPLETE PRACTICAL LABORATORY 01

# PROJECT: MULTI-ALGORITHM CLASSIFICATION SYSTEM

## Objective

Build a reusable experiment that compares several supervised classification algorithms.

We will use the Wine dataset.

The task is to predict the wine category using numerical input features.

## Step 1 — Install libraries

```bash
pip install numpy pandas matplotlib scikit-learn joblib
```

## Step 2 — Create project directory

```text
LESSON_07/
│
├── data/
│
├── models/
│
├── results/
│
├── plots/
│
├── classification_experiment.py
│
└── requirements.txt
```

## Step 3 — Import libraries

```python
import time

import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

from sklearn.datasets import load_wine

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.neighbors import KNeighborsClassifier

from sklearn.tree import DecisionTreeClassifier

from sklearn.naive_bayes import GaussianNB

from sklearn.svm import SVC

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    ConfusionMatrixDisplay
)

import joblib
```

## Step 4 — Load the dataset

```python
wine = load_wine()

X = wine.data

y = wine.target

print("Dataset shape:", X.shape)

print("Target shape:", y.shape)

print("Feature names:")

print(wine.feature_names)

print("Class names:")

print(wine.target_names)
```

## Step 5 — Inspect the dataset

```python
df = pd.DataFrame(
    X,
    columns=wine.feature_names
)

df["target"] = y

print(df.head())

print(df.info())

print(df.describe())

print(df["target"].value_counts())
```

## Step 6 — Split the data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training:", X_train.shape)

print("Testing:", X_test.shape)
```

The test set will remain isolated until the final evaluation.

## Step 7 — Define the algorithms

```python
models = {

    "Logistic Regression": Pipeline([

        ("scaler", StandardScaler()),

        ("model", LogisticRegression(
            max_iter=3000
        ))

    ]),

    "KNN": Pipeline([

        ("scaler", StandardScaler()),

        ("model", KNeighborsClassifier(
            n_neighbors=5
        ))

    ]),

    "Decision Tree": Pipeline([

        ("model", DecisionTreeClassifier(
            max_depth=4,
            random_state=42
        ))

    ]),

    "Naive Bayes": Pipeline([

        ("model", GaussianNB())

    ]),

    "SVM": Pipeline([

        ("scaler", StandardScaler()),

        ("model", SVC(
            kernel="rbf",
            C=1.0,
            gamma="scale"
        ))

    ])

}
```

Notice that scaling is applied to selected algorithms.

## Step 8 — Compare using cross-validation

```python
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = [
    "accuracy",
    "precision_macro",
    "recall_macro",
    "f1_macro"
]

results = []

for name, model in models.items():

    start_time = time.perf_counter()

    scores = cross_validate(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring,
        return_train_score=False
    )

    elapsed = time.perf_counter() - start_time

    results.append({

        "Model": name,

        "Accuracy": scores["test_accuracy"].mean(),

        "Precision": scores["test_precision_macro"].mean(),

        "Recall": scores["test_recall_macro"].mean(),

        "F1": scores["test_f1_macro"].mean(),

        "Training_Time_Seconds": elapsed

    })

results_df = pd.DataFrame(results)

print(results_df.sort_values(
    by="F1",
    ascending=False
))
```

This compares the algorithms using the same cross-validation strategy.

The measured results will depend on the environment and library versions.

## Step 9 — Select the leading candidate

```python
best_model_name = results_df.sort_values(
    by="F1",
    ascending=False
).iloc[0]["Model"]

print("Leading candidate:", best_model_name)
```

The highest cross-validation F1 is a starting selection criterion.

Do not assume that it automatically makes the model best for every operational requirement.

## Step 10 — Fit the selected model

```python
best_model = models[best_model_name]

best_model.fit(
    X_train,
    y_train
)
```

## Step 11 — Final test evaluation

```python
predictions = best_model.predict(X_test)

print(
    classification_report(
        y_test,
        predictions,
        target_names=wine.target_names
    )
)

print(
    "Test Accuracy:",
    accuracy_score(y_test, predictions)
)

print(
    "Test F1:",
    f1_score(
        y_test,
        predictions,
        average="macro"
    )
)
```

## Step 12 — Generate confusion matrix

```python
ConfusionMatrixDisplay.from_predictions(
    y_test,
    predictions,
    display_labels=wine.target_names
)

plt.title(
    f"Confusion Matrix — {best_model_name}"
)

plt.tight_layout()

plt.savefig(
    "plots/confusion_matrix.png",
    dpi=300
)

plt.show()
```

## Step 13 — Save the trained model

```python
joblib.dump(
    best_model,
    "models/best_classifier.joblib"
)

print("Model saved successfully.")
```

## Step 14 — Load the model

```python
loaded_model = joblib.load(
    "models/best_classifier.joblib"
)

new_predictions = loaded_model.predict(
    X_test[:5]
)

print(new_predictions)
```

Only load serialized models from trusted sources. Persist the associated preprocessing and model version information.

---

# 18 — COMPLETE PRACTICAL LABORATORY 02

# PROJECT: LINEAR REGRESSION PREDICTION SYSTEM

## Objective

Build a regression model using Scikit-learn.

We will use the Diabetes dataset included in Scikit-learn.

The target represents a numerical disease-progression measure. This is an educational dataset, not a clinical prediction tool.

## Step 1 — Import libraries

```python
import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

from sklearn.datasets import load_diabetes

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
```

## Step 2 — Load data

```python
data = load_diabetes()

X = data.data

y = data.target

print("Shape:", X.shape)

print("Target shape:", y.shape)
```

## Step 3 — Split dataset

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)
```

## Step 4 — Train Linear Regression

```python
model = LinearRegression()

model.fit(
    X_train,
    y_train
)
```

## Step 5 — Predict

```python
predictions = model.predict(X_test)

print(predictions[:10])
```

## Step 6 — Evaluate

```python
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
```

## Step 7 — Visualize predictions

```python
plt.figure(figsize=(9, 6))

plt.scatter(
    y_test,
    predictions
)

minimum = min(
    y_test.min(),
    predictions.min()
)

maximum = max(
    y_test.max(),
    predictions.max()
)

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)

plt.xlabel("Actual Values")

plt.ylabel("Predicted Values")

plt.title("Linear Regression: Actual vs Predicted")

plt.grid(True)

plt.tight_layout()

plt.show()
```

## Step 8 — Inspect coefficients

```python
coefficient_table = pd.DataFrame({

    "Feature": data.feature_names,

    "Coefficient": model.coef_

})

print(coefficient_table)

print("Intercept:", model.intercept_)
```

Study how each feature contributes to the fitted model's predictions.

---

# 19 — MODEL SELECTION

A professional machine learning engineer does not select an algorithm based on popularity.

The selection must consider several dimensions.

## 19.1 Important considerations

### 1. Dataset size

Some algorithms become computationally expensive as the number of observations grows.

### 2. Number of features

High-dimensional data can influence the suitability of different algorithms.

### 3. Relationship structure

A linear model may be sufficient for a relatively linear relationship.

A more flexible algorithm may be useful when important nonlinear patterns exist.

### 4. Interpretability

Some applications require explanations of how predictions are generated.

### 5. Computational requirements

Consider:

- Training time.
- Prediction time.
- Memory usage.
- Hardware requirements.

### 6. Validation performance

Compare models using appropriate validation procedures.

### 7. Operational requirements

Consider how the model will be used in a real system.

## 19.2 Algorithm selection framework

```mermaid
flowchart TD
    A["Define Prediction Problem"] --> B{"Numerical or Categorical Target?"}
    B -->|Numerical| C["Regression"]
    B -->|Categorical| D["Classification"]
    C --> E["Linear Regression Baseline"]
    D --> F["Logistic Regression Baseline"]
    D --> G["KNN / Decision Tree / Naive Bayes / SVM"]
    E --> H["Validation and Comparison"]
    F --> H
    G --> H
    H --> I["Analyze Performance and Constraints"]
    I --> J["Select Suitable Model"]
```

---

# 20 — REAL-WORLD APPLICATIONS

## Healthcare

- Classification of medical image categories.
- Estimating numerical clinical outcomes.
- Patient risk modelling.
- Laboratory result classification.

## Finance

- Credit-risk classification.
- Transaction categorization.
- Revenue estimation.
- Customer segmentation support.

## Transportation

- Travel-time estimation.
- Traffic classification.
- Vehicle condition prediction.
- Demand forecasting.

## Energy

- Electricity demand estimation.
- Energy consumption prediction.
- Equipment-condition classification.
- Solar output estimation.

## Business

- Customer churn prediction.
- Spam detection.
- Product demand estimation.
- Customer purchasing behaviour.

Real applications require representative data, appropriate validation, privacy safeguards and domain-specific review.

---

# 21 — PROFESSIONAL ENGINEERING PROJECT

# PROJECT: SUPERVISED MACHINE LEARNING ALGORITHM BENCHMARKING PLATFORM

## Project objective

Build a reusable machine learning application that trains and compares different supervised algorithms.

The system should support both regression and classification.

## Required algorithms

### Regression

- Linear Regression.

### Classification

- Logistic Regression.
- KNN.
- Decision Tree.
- Gaussian Naive Bayes.
- SVM.

## Required functionality

### Data management

- Dataset loading.
- Dataset inspection.
- Feature identification.
- Target identification.
- Data validation.

### Model training

- Algorithm selection.
- Pipeline creation.
- Model fitting.
- Prediction generation.

### Evaluation

Use the techniques from Lesson 06:

Regression:
- MAE.
- RMSE.
- R-squared.

Classification:
- Accuracy.
- Precision.
- Recall.
- F1 score.
- Confusion matrix.

### Experiment management

- Record algorithm configurations.
- Save cross-validation scores.
- Record training and prediction times.
- Save selected models.
- Generate reports.

## Suggested architecture

```text
SUPERVISED-ML-BENCHMARK/
│
├── README.md
│
├── requirements.txt
│
├── data/
│
├── models/
│
├── results/
│
├── plots/
│
├── src/
│   │
│   ├── data/
│   │   ├── loader.py
│   │   └── validation.py
│   │
│   ├── algorithms/
│   │   ├── linear_regression.py
│   │   ├── logistic_regression.py
│   │   ├── knn.py
│   │   ├── decision_tree.py
│   │   ├── naive_bayes.py
│   │   └── svm.py
│   │
│   ├── pipelines/
│   │   └── preprocessing.py
│   │
│   ├── evaluation/
│   │   └── metrics.py
│   │
│   ├── experiments/
│   │   └── benchmark.py
│   │
│   └── reporting/
│       └── report.py
│
├── tests/
│   ├── test_algorithms.py
│   └── test_pipelines.py
│
└── main.py
```

## Project acceptance criteria

- [ ] Regression model trains successfully.
- [ ] Classification models train successfully.
- [ ] Dataset splitting is reproducible.
- [ ] Preprocessing is correctly integrated.
- [ ] Algorithms are compared using consistent validation.
- [ ] Evaluation metrics are calculated.
- [ ] Confusion matrices are generated.
- [ ] Prediction graphs are generated.
- [ ] Training time is recorded.
- [ ] Models can be saved and loaded.
- [ ] Results are documented.
- [ ] README is complete.
- [ ] Unit tests pass.

---

# 22 — PRACTICAL ASSIGNMENTS

## Assignment 1 — Linear Regression

Build a house-price prediction model.

Requirements:

- Identify input features.
- Identify target.
- Train Linear Regression.
- Generate predictions.
- Inspect coefficients.
- Calculate MAE and RMSE.
- Explain limitations.

## Assignment 2 — Logistic Regression

Build a binary classification model.

Requirements:

- Prepare labelled data.
- Train Logistic Regression.
- Generate predictions.
- Obtain predicted probabilities.
- Investigate a classification threshold.
- Evaluate using precision, recall and F1.

## Assignment 3 — KNN

Implement KNN from scratch.

Requirements:

- Store training data.
- Calculate Euclidean distance.
- Identify nearest neighbors.
- Perform majority voting.
- Generate predictions.
- Compare with Scikit-learn KNN.

## Assignment 4 — Decision Trees

Train three trees using different maximum depths.

Compare:

- Training performance.
- Validation performance.
- Tree complexity.
- Interpretability.

Explain how tree depth influences model behaviour.

## Assignment 5 — Naive Bayes

Build a text classification experiment.

Investigate:

- Text representation.
- Multinomial Naive Bayes.
- Class predictions.
- Classification probabilities.
- Model limitations.

## Assignment 6 — SVM

Compare:

- Linear kernel.
- RBF kernel.
- Different values of C.

Investigate how decision boundaries change.

## Assignment 7 — Algorithm Benchmark

Train at least five classification algorithms using the same dataset and validation procedure.

Produce a comparison report.

Do not invent results. Record actual outputs from your experiments.

---

# 23 — ADVANCED KNOWLEDGE EXAMINATION

## Section A — Conceptual Questions

1. What is a machine learning algorithm?
2. What is the difference between an algorithm and a trained model?
3. Explain parameters and hyperparameters.
4. What is the difference between regression and classification?
5. Why is Logistic Regression used for classification?
6. What does the sigmoid function do?
7. How does KNN generate predictions?
8. Why is feature scaling important for KNN?
9. What is a decision tree?
10. Explain root nodes and leaf nodes.
11. What is Gini impurity?
12. What is entropy?
13. What is information gain?
14. Explain Bayes' theorem.
15. Why is Naive Bayes called naive?
16. What is a hyperplane?
17. What are support vectors?
18. What is the margin in SVM?
19. What is a kernel?
20. Why do different algorithms require different preprocessing?

## Section B — Mathematical Questions

### Question 1

Given:

\[
\hat y=1500x+25000
\]

Calculate the predicted value when:

\[
x=80
\]

### Question 2

Calculate the Euclidean distance between:

\[
A=(2,4)
\]

\[
B=(5,8)
\]

### Question 3

A Decision Tree node contains:

- 8 observations in class A.
- 2 observations in class B.

Calculate its Gini impurity.

### Question 4

Explain the purpose of the sigmoid function.

### Question 5

Explain why SVM attempts to maximize the margin.

## Section C — Engineering Questions

1. Why would you choose Logistic Regression instead of KNN?
2. When could a Decision Tree be more interpretable than SVM?
3. Why can KNN become expensive when the training dataset grows?
4. Why should scaling occur inside a cross-validation pipeline?
5. How would you compare five classification algorithms fairly?
6. Why is a high training score insufficient for model selection?
7. What would happen if the K value in KNN were excessively large?
8. How can a Decision Tree overfit?
9. Why might Naive Bayes perform well on text classification?
10. How would you select an algorithm for a real business problem?

---

# 24 — GLOSSARY

| Term | Definition |
|---|---|
| Linear Regression | Numerical prediction using a linear model |
| Logistic Regression | Probability-based classification algorithm |
| KNN | Prediction using nearby training observations |
| Decision Tree | Model based on sequential feature decisions |
| Naive Bayes | Probabilistic classifier using Bayes' theorem |
| SVM | Margin-based supervised learning algorithm |
| Hyperplane | Separating surface in feature space |
| Support Vector | Observation influencing an SVM boundary |
| Kernel | Function used to represent relationships in SVM |
| Entropy | Measure of uncertainty |
| Gini Impurity | Measure of class impurity |
| Information Gain | Reduction in entropy after a split |
| Parameter | Value learned by a model |
| Hyperparameter | Configuration controlling model learning |
| Decision Boundary | Surface separating predicted classes |
| Probability Estimate | Estimated probability associated with a prediction |

---

# 25 — LESSON 07 COMPLETION CHECKLIST

## Foundations

- [ ] Understand supervised learning algorithms.
- [ ] Differentiate regression and classification.
- [ ] Understand parameters.
- [ ] Understand hyperparameters.

## Algorithms

- [ ] Understand Linear Regression.
- [ ] Understand Logistic Regression.
- [ ] Understand KNN.
- [ ] Understand Decision Trees.
- [ ] Understand Naive Bayes.
- [ ] Understand SVM.

## Mathematics

- [ ] Understand linear equations.
- [ ] Understand sigmoid functions.
- [ ] Calculate Euclidean distance.
- [ ] Calculate Gini impurity.
- [ ] Understand entropy.
- [ ] Understand Bayes' theorem.
- [ ] Understand SVM margins.

## Programming

- [ ] Implement Linear Regression.
- [ ] Implement Logistic Regression.
- [ ] Implement KNN.
- [ ] Implement a KNN classifier from scratch.
- [ ] Implement Decision Trees.
- [ ] Implement Naive Bayes.
- [ ] Implement SVM.
- [ ] Build Scikit-learn pipelines.
- [ ] Compare algorithms.

## Engineering

- [ ] Complete classification laboratory.
- [ ] Complete regression laboratory.
- [ ] Complete algorithm benchmarking.
- [ ] Save and load a model.
- [ ] Document results.
- [ ] Complete the professional project.

---

<div align="center">

# END OF LESSON 07

## CORE SUPERVISED MACHINE LEARNING ALGORITHMS

**YOU NOW UNDERSTAND THE MAIN ALGORITHMS USED TO BUILD SUPERVISED PREDICTIVE MODELS.**

UNDERSTAND THE MATHEMATICS.

IMPLEMENT THE ALGORITHMS.

COMPARE THEIR BEHAVIOUR.

BUILD INTELLIGENT SYSTEMS.

---

**AI SYSTEMS ENGINEERING**

**MONTH 05 — MACHINE LEARNING**

**LESSON 07**

</div>
