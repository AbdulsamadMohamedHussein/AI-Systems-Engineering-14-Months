# 🤖 LESSON 10 — SUPPORT VECTOR MACHINES (SVM)
# FROM MATHEMATICAL OPTIMIZATION TO ADVANCED MACHINE LEARNING

<p align="center">

**MACHINE LEARNING ENGINEERING**

**LESSON 10 — SUPPORT VECTOR MACHINES**

UNDERSTAND · VISUALIZE · DERIVE · IMPLEMENT · OPTIMIZE · EVALUATE

*Learning how machines construct optimal decision boundaries and recognize complex patterns.*

</p>

---

<div align="center">

| PROGRAMME | MONTH | SPECIALIZATION | LANGUAGE | LEVEL | STATUS |
|:---:|:---:|:---:|:---:|:---:|:---:|
| AI SYSTEMS ENGINEERING | 05 | MACHINE LEARNING | PYTHON 3.11+ | ADVANCED | ACTIVE LEARNING |

</div>

> **CORE MISSION:** Understand how Support Vector Machines use geometry, linear algebra, optimization and kernel mathematics to solve classification and regression problems.

---

# 📚 TABLE OF CONTENTS

1. Introduction to Support Vector Machines
2. Learning Objectives
3. What Is an SVM?
4. Why Do We Need Support Vector Machines?
5. Understanding Classification Geometry
6. Decision Boundaries
7. Hyperplanes
8. Support Vectors
9. Maximum Margin Classification
10. Geometric Interpretation of SVM
11. Mathematical Foundations
12. Linear SVM
13. Hard-Margin SVM
14. Soft-Margin SVM
15. Hinge Loss
16. Optimization Problem
17. Lagrange Multipliers
18. Dual Optimization Problem
19. Understanding the Kernel Trick
20. Linear Kernel
21. Polynomial Kernel
22. Radial Basis Function Kernel
23. Sigmoid Kernel
24. Comparing Different Kernels
25. Nonlinear Classification
26. SVM Hyperparameters
27. Understanding C
28. Understanding Gamma
29. Feature Scaling
30. SVM Classification with Scikit-learn
31. SVM Regression (SVR)
32. Multiclass SVM
33. One-vs-Rest Classification
34. One-vs-One Classification
35. Probability Estimation
36. Hyperparameter Optimization
37. Cross-Validation
38. Learning Curves
39. Decision Boundary Visualization
40. SVM vs Other Machine Learning Algorithms
41. SVM for Imbalanced Datasets
42. SVM for High-Dimensional Data
43. SVM Limitations
44. Computational Complexity
45. Practical Python Laboratories
46. Advanced Mathematical Experiments
47. Complete Engineering Project
48. Real-World Applications
49. Common Engineering Mistakes
50. Final Assignments
51. Final Examination
52. Lesson Completion Checklist
53. Preparation for Lesson 11

---

# PART 01 — INTRODUCTION TO SUPPORT VECTOR MACHINES

## 1.1 Welcome to Lesson 10

Welcome to Lesson 10 of the AI Systems Engineering programme.

During our previous lessons, we developed an understanding of machine learning from its foundations to practical model engineering.

We have studied:

- Machine learning fundamentals.
- End-to-end machine learning workflows.
- Data cleaning and preprocessing.
- Feature engineering.
- Supervised learning.
- Regression and classification.
- Unsupervised learning.
- Clustering and dimensionality reduction.
- Anomaly detection.
- Model evaluation and validation.
- Ensemble learning.
- Regularization and generalization.

Now we are going to study another important machine learning algorithm:

**Support Vector Machines (SVM).**

SVM is a supervised learning algorithm that can perform classification and regression.

Its central idea is to identify a decision boundary that separates observations belonging to different classes.

Unlike algorithms that simply learn a convenient classification boundary, SVM classification focuses on maximizing the margin between classes.

This introduces an important mathematical concept:

**Maximum-margin optimization.**

## 1.2 Why is SVM important?

Support Vector Machines have been used in numerous machine learning applications.

Examples include:

- Text classification.
- Spam detection.
- Medical classification.
- Image recognition.
- Biological data analysis.
- Handwriting recognition.
- Financial classification.
- Pattern recognition.
- Anomaly detection through related methods.

SVM is especially interesting because it connects several areas of mathematics:

| Mathematical area | Application in SVM |
|---|---|
| Linear algebra | Vectors, matrices and dot products |
| Geometry | Hyperplanes and margins |
| Calculus | Optimization and derivatives |
| Optimization | Constrained minimization |
| Statistics | Generalization |
| Probability | Optional probability calibration |
| Functional mathematics | Kernel functions |

Understanding these connections will make you a stronger machine learning engineer.

## 1.3 The central idea

Imagine that we have two groups of observations.

- Blue observations represent Class 0.
- Orange observations represent Class 1.

Our task is to separate them.

Several different lines might separate the two groups.

However, SVM attempts to find a boundary that maximizes the margin between the closest observations from each class.

These closest observations are called **support vectors**.

---

# PART 02 — LEARNING OBJECTIVES

By the end of this lesson, you should be able to:

1. Explain Support Vector Machines.
2. Understand classification geometry.
3. Explain decision boundaries.
4. Understand hyperplanes.
5. Identify support vectors.
6. Explain maximum-margin classification.
7. Derive the linear SVM decision function.
8. Understand hard-margin SVM.
9. Understand soft-margin SVM.
10. Explain hinge loss.
11. Understand constrained optimization.
12. Understand Lagrange multipliers.
13. Explain the dual optimization problem.
14. Understand the kernel trick.
15. Implement linear SVM.
16. Implement polynomial SVM.
17. Implement RBF SVM.
18. Understand the sigmoid kernel.
19. Interpret C and gamma.
20. Apply feature scaling.
21. Perform SVM classification.
22. Implement Support Vector Regression.
23. Understand multiclass classification.
24. Perform hyperparameter tuning.
25. Use cross-validation.
26. Visualize decision boundaries.
27. Compare SVM with other algorithms.
28. Build an end-to-end SVM engineering project.

---

# PART 03 — WHAT IS A SUPPORT VECTOR MACHINE?

## 3.1 Definition

A Support Vector Machine is a supervised machine learning algorithm that learns a decision function from labelled training observations.

For binary classification, the model attempts to separate two classes using a decision boundary.

For a linear SVM:

\[
f(x)=w^Tx+b
\]

Where:

- \(x\) represents the input feature vector.
- \(w\) represents the model weight vector.
- \(b\) represents the bias.
- \(f(x)\) represents the decision score.

The predicted class is determined by the sign of the decision function:

\[
\hat y=
\begin{cases}
+1 & f(x)\geq 0\\
-1 & f(x)<0
\end{cases}
\]

The boundary itself is:

\[
w^Tx+b=0
\]

## 3.2 Understanding the algorithm visually

```mermaid
flowchart TD
    A[Input Dataset] --> B[Feature Preparation]
    B --> C[Feature Scaling]
    C --> D[Choose SVM Kernel]
    D --> E[Optimize Decision Boundary]
    E --> F[Identify Support Vectors]
    F --> G[Build Decision Function]
    G --> H[Predict New Observations]
    H --> I[Evaluate Performance]
```

## 3.3 SVM learning process

The algorithm:

1. Receives labelled training observations.
2. Represents observations as feature vectors.
3. Searches for an appropriate separating boundary.
4. Optimizes the margin subject to classification constraints.
5. Uses support vectors to define the learned boundary.
6. Predicts the class of new observations.

---

# PART 04 — UNDERSTANDING CLASSIFICATION GEOMETRY

Before writing advanced SVM code, we need to understand the geometry.

## 4.1 What is a feature vector?

Suppose we have two features:

- Feature 1: Study hours.
- Feature 2: Practice hours.

One observation can be represented as:

\[
x=
\begin{bmatrix}
3\\
5
\end{bmatrix}
\]

Another observation:

\[
x=
\begin{bmatrix}
7\\
8
\end{bmatrix}
\]

Each observation represents a point in a two-dimensional feature space.

With two features, we can visualize observations on a conventional Cartesian plane.

With three features, we can use three-dimensional space.

With hundreds of features, the model operates in a high-dimensional feature space.

## 4.2 Python: Create a two-class dataset

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

X, y = make_blobs(
    n_samples=200,
    centers=2,
    n_features=2,
    cluster_std=1.2,
    random_state=42
)

plt.figure(figsize=(10, 7))

plt.scatter(
    X[y == 0, 0],
    X[y == 0, 1],
    label="Class 0",
    s=60
)

plt.scatter(
    X[y == 1, 0],
    X[y == 1, 1],
    label="Class 1",
    s=60
)

plt.title("Two-Class Classification Dataset")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.grid(alpha=0.3)

plt.show()
```

Study the distribution of the two groups.

Ask yourself:

Can one straight line separate the two classes?

This question leads us to decision boundaries.

---

# PART 05 — DECISION BOUNDARIES

## 5.1 What is a decision boundary?

A decision boundary is a surface that separates different predicted classes in feature space.

For a linear binary classifier:

\[
w^Tx+b=0
\]

For two-dimensional data:

\[
w_1x_1+w_2x_2+b=0
\]

Rearranging:

\[
x_2=
-\frac{w_1}{w_2}x_1
-\frac{b}{w_2}
\]

This equation describes a straight line when \(w_2\neq 0\).

The line divides the feature space into two regions.

## 5.2 Understanding classification regions

```mermaid
flowchart TD
    A[Feature Space] --> B[Decision Boundary]
    B --> C[Region A]
    B --> D[Region B]
    C --> E[Predict Class -1]
    D --> F[Predict Class +1]
```

The decision boundary is not necessarily a physical boundary.

It is a mathematical representation of the model's classification rule.

## 5.3 Different boundaries

Different machine learning algorithms can produce different decision boundaries.

Examples:

- Logistic Regression: Linear boundary.
- Linear SVM: Linear maximum-margin boundary.
- Decision Tree: Piecewise axis-aligned regions.
- KNN: Local boundaries influenced by nearby observations.
- Kernel SVM: Potentially nonlinear boundaries.
- Neural Networks: Highly flexible learned boundaries.

This is one reason why algorithm comparison is important.

---

# PART 06 — HYPERPLANES

## 6.1 What is a hyperplane?

A hyperplane is a flat decision surface in a multidimensional feature space.

For \(p\) features:

\[
w_1x_1+w_2x_2+\cdots+w_px_p+b=0
\]

In different dimensions:

| Number of dimensions | Hyperplane |
|---|---|
| 2 | Line |
| 3 | Plane |
| 4 or more | Higher-dimensional hyperplane |

## 6.2 Mathematical example

Consider:

\[
2x_1+3x_2-6=0
\]

The decision boundary is:

\[
x_2=2-\frac{2}{3}x_1
\]

For:

\[
x_1=0
\]

We obtain:

\[
x_2=2
\]

For:

\[
x_1=3
\]

We obtain:

\[
x_2=0
\]

These points define the line.

## 6.3 Python: Plot a hyperplane

```python
import numpy as np
import matplotlib.pyplot as plt

x1 = np.linspace(-5, 5, 200)

x2 = 2 - (2 / 3) * x1

plt.figure(figsize=(9, 6))

plt.plot(
    x1,
    x2,
    label="Decision Boundary"
)

plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.title("Linear Hyperplane")

plt.axhline(0, alpha=0.3)
plt.axvline(0, alpha=0.3)

plt.legend()
plt.grid(alpha=0.3)

plt.show()
```

---

# PART 07 — SUPPORT VECTORS

## 7.1 What are support vectors?

Support vectors are training observations that are particularly important in defining the learned SVM decision boundary.

For a standard linear maximum-margin SVM, the closest observations to the decision boundary determine the optimal margin.

These observations are called support vectors.

Other observations may be farther away and may not directly determine the final separating hyperplane.

## 7.2 Why are they important?

The position of support vectors influences:

- The separating boundary.
- The margin.
- The learned decision function.
- The model's classification behaviour.

In soft-margin SVM, support vectors can also include observations that lie inside the margin or are misclassified.

## 7.3 Visualizing support vectors

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.svm import SVC

X, y = make_blobs(
    n_samples=200,
    centers=2,
    cluster_std=1.3,
    random_state=42
)

model = SVC(kernel="linear", C=1.0)

model.fit(X, y)

plt.figure(figsize=(10, 7))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=y,
    s=50
)

plt.scatter(
    model.support_vectors_[:, 0],
    model.support_vectors_[:, 1],
    s=180,
    facecolors="none",
    edgecolors="black",
    linewidths=2,
    label="Support Vectors"
)

plt.title("Identifying Support Vectors")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.legend()
plt.grid(alpha=0.3)

plt.show()

print("Number of support vectors:")
print(model.n_support_)

print("Support vector coordinates:")
print(model.support_vectors_)
```

---

# PART 08 — MAXIMUM MARGIN CLASSIFICATION

## 8.1 What is a margin?

The margin is the distance between the decision boundary and the closest observations from each class.

SVM attempts to maximize this margin.

For a linear SVM, the two margin boundaries are:

\[
w^Tx+b=+1
\]

and

\[
w^Tx+b=-1
\]

The central decision boundary is:

\[
w^Tx+b=0
\]

The total margin width is:

\[
Margin=\frac{2}{\|w\|}
\]

Therefore, maximizing the margin is equivalent to minimizing:

\[
\frac{1}{2}\|w\|^2
\]

## 8.2 Why maximize the margin?

A larger margin can produce a more robust separating boundary under suitable assumptions.

It discourages the model from positioning the decision boundary too close to the training observations.

However, maximum margin does not guarantee good performance on every unseen dataset.

The data distribution, feature quality and regularization still matter.

## 8.3 Margin visualization

```text
             CLASS +1

       +       +       +

       -------------------  w.x + b = +1

       ===================  w.x + b = 0
           DECISION BOUNDARY

       -------------------  w.x + b = -1

       -       -       -

             CLASS -1
```

---

# PART 09 — MATHEMATICAL FOUNDATIONS

## 9.1 The binary classification problem

Let the training dataset be:

\[
D=\{(x_i,y_i)\}_{i=1}^{n}
\]

Where:

\[
x_i\in\mathbb{R}^{p}
\]

and:

\[
y_i\in\{-1,+1\}
\]

We want to learn:

\[
f(x)=w^Tx+b
\]

The prediction is determined by:

\[
\hat y=\operatorname{sign}(f(x))
\]

## 9.2 Classification constraints

For correctly classified observations with sufficient margin:

\[
y_i(w^Tx_i+b)\geq1
\]

Why?

For positive observations:

\[
y_i=+1
\]

Therefore:

\[
w^Tx_i+b\geq1
\]

For negative observations:

\[
y_i=-1
\]

Therefore:

\[
w^Tx_i+b\leq-1
\]

Both conditions are represented by:

\[
y_i(w^Tx_i+b)\geq1
\]

This is the central mathematical constraint in hard-margin SVM.

## 9.3 Hard-margin objective

We want to maximize:

\[
\frac{2}{\|w\|}
\]

This is equivalent to minimizing:

\[
\boxed{
\min_{w,b}\frac{1}{2}\|w\|^2
}
\]

Subject to:

\[
y_i(w^Tx_i+b)\geq1
\]

for every training observation.

This is a constrained convex optimization problem.

---

# PART 10 — HARD-MARGIN SVM

## 10.1 Understanding hard-margin SVM

Hard-margin SVM assumes that the two classes can be perfectly separated by a linear hyperplane.

Every training observation must satisfy:

\[
y_i(w^Tx_i+b)\geq1
\]

There is no allowance for:

- Margin violations.
- Misclassified training observations.
- Overlapping classes.

## 10.2 When is hard-margin SVM suitable?

It is appropriate mainly for theoretical understanding and linearly separable datasets.

Real-world datasets frequently contain noise, overlap and outliers.

Consequently, hard-margin SVM can be unsuitable for many practical classification problems.

## 10.3 Python experiment

```python
from sklearn.svm import SVC
from sklearn.datasets import make_blobs
import matplotlib.pyplot as plt

X, y = make_blobs(
    n_samples=100,
    centers=2,
    cluster_std=0.7,
    random_state=42
)

model = SVC(
    kernel="linear",
    C=100000
)

model.fit(X, y)

plt.figure(figsize=(9, 6))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=y
)

plt.scatter(
    model.support_vectors_[:, 0],
    model.support_vectors_[:, 1],
    s=180,
    facecolors="none",
    edgecolors="black"
)

plt.title("Approximate Hard-Margin Behaviour")
plt.show()
```

A very large finite C approximates hard-margin behaviour when the data is separable. It is not mathematically identical to an infinite-C hard-margin optimization problem.

---

# PART 11 — SOFT-MARGIN SVM

## 11.1 Why do we need soft margins?

Real-world data is rarely perfectly separable.

Consider a medical dataset where two groups have overlapping measurements.

Some observations may naturally lie close to the classification boundary.

Forcing perfect separation can lead to excessive sensitivity to noise and outliers.

Soft-margin SVM introduces slack variables.

## 11.2 Slack variables

We introduce:

\[
\xi_i\geq0
\]

These variables measure margin violations.

The constraint becomes:

\[
y_i(w^Tx_i+b)\geq1-\xi_i
\]

The objective becomes:

\[
\boxed{
\min_{w,b,\xi}
\frac{1}{2}\|w\|^2
+
C\sum_{i=1}^{n}\xi_i
}
\]

Subject to:

\[
y_i(w^Tx_i+b)\geq1-\xi_i
\]

\[
\xi_i\geq0
\]

The parameter C controls the trade-off between margin size and violations.

## 11.3 Understanding slack variables

| Slack value | Interpretation |
|---|---|
| \(\xi=0\) | Correctly classified and outside or on margin |
| \(0<\xi<1\) | Correctly classified but inside margin |
| \(\xi=1\) | On decision boundary |
| \(\xi>1\) | Misclassified |

## 11.4 Python experiment

```python
from sklearn.datasets import make_blobs
from sklearn.svm import SVC
import matplotlib.pyplot as plt

X, y = make_blobs(
    n_samples=200,
    centers=2,
    cluster_std=1.8,
    random_state=42
)

model = SVC(
    kernel="linear",
    C=1.0
)

model.fit(X, y)

plt.figure(figsize=(9, 6))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=y
)

plt.scatter(
    model.support_vectors_[:, 0],
    model.support_vectors_[:, 1],
    s=180,
    facecolors="none",
    edgecolors="black"
)

plt.title("Soft-Margin SVM")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.show()
```

---

# PART 12 — HINGE LOSS

## 12.1 What is hinge loss?

Hinge loss is a loss function commonly used in SVM classification.

For one observation:

\[
L(y,f(x))=
\max(0,1-yf(x))
\]

Where:

- \(y\) is the true label.
- \(f(x)\) is the decision score.

## 12.2 Understanding the equation

If:

\[
yf(x)\geq1
\]

Then:

\[
L=0
\]

The observation is correctly classified with sufficient margin.

If:

\[
yf(x)<1
\]

The loss is positive.

The model receives a penalty for being incorrectly classified or being too close to the decision boundary.

## 12.3 Python implementation

```python
import numpy as np

def hinge_loss(y_true, decision_scores):

    losses = np.maximum(
        0,
        1 - y_true * decision_scores
    )

    return losses


y_true = np.array([
    1,
    1,
    -1,
    -1
])

scores = np.array([
    2.5,
    0.5,
    -2.0,
    0.3
])

losses = hinge_loss(
    y_true,
    scores
)

print("Individual losses:", losses)

print("Mean hinge loss:", losses.mean())
```

## 12.4 Plotting hinge loss

```python
import numpy as np
import matplotlib.pyplot as plt

margin_scores = np.linspace(-2, 3, 300)

losses = np.maximum(
    0,
    1 - margin_scores
)

plt.figure(figsize=(9, 6))

plt.plot(
    margin_scores,
    losses,
    linewidth=2
)

plt.axvline(
    1,
    linestyle="--",
    label="Zero-loss threshold"
)

plt.title("Hinge Loss Function")
plt.xlabel("y × f(x)")
plt.ylabel("Hinge Loss")

plt.legend()
plt.grid(alpha=0.3)

plt.show()
```

---

# PART 13 — LAGRANGE MULTIPLIERS

## 13.1 Why do we need Lagrange multipliers?

SVM is a constrained optimization problem.

We want to minimize:

\[
\frac{1}{2}\|w\|^2
\]

Subject to:

\[
y_i(w^Tx_i+b)\geq1
\]

Lagrange multipliers allow us to incorporate constraints into an optimization expression.

Introduce:

\[
\alpha_i\geq0
\]

The Lagrangian is:

\[
\mathcal L(w,b,\alpha)=
\frac12w^Tw
-
\sum_i\alpha_i
[y_i(w^Tx_i+b)-1]
\]

The optimization process seeks a saddle point satisfying the relevant optimality conditions.

## 13.2 Why are alpha values important?

The Lagrange multipliers determine which training observations contribute to the final boundary.

Under the standard linear SVM conditions:

\[
w=\sum_i\alpha_i y_i x_i
\]

Observations with:

\[
\alpha_i=0
\]

do not contribute directly to this expression.

Observations with positive alpha values are associated with support vectors.

---

# PART 14 — THE DUAL OPTIMIZATION PROBLEM

Using the Lagrangian and eliminating the primal variables gives the dual formulation.

For hard-margin SVM:

\[
\boxed{
\max_\alpha
\sum_i\alpha_i
-
\frac12
\sum_i\sum_j
\alpha_i\alpha_jy_iy_jx_i^Tx_j
}
\]

Subject to:

\[
\alpha_i\geq0
\]

and:

\[
\sum_i\alpha_iy_i=0
\]

The dual formulation is important because the training observations appear through dot products.

This leads directly to the kernel trick.

For soft-margin SVM:

\[
0\leq\alpha_i\leq C
\]

The upper bound is introduced by the slack-variable constraints.

---

# PART 15 — UNDERSTANDING THE KERNEL TRICK

## 15.1 The limitation of linear SVM

A straight line cannot separate every dataset.

Imagine a dataset in which one class surrounds another.

No single straight line can correctly separate the two groups.

A nonlinear decision boundary is required.

## 15.2 What is a kernel?

A kernel function measures similarity between observations in a feature space.

We write:

\[
K(x_i,x_j)=
\phi(x_i)^T\phi(x_j)
\]

Where \(\phi(x)\) represents a feature transformation.

The kernel trick allows SVM to calculate these inner products without explicitly constructing every transformed feature.

This can make nonlinear classification practical.

## 15.3 Kernel architecture

```mermaid
flowchart TD
    A[Original Input Data] --> B[Kernel Function]
    B --> C[Implicit Feature-Space Representation]
    C --> D[Maximum-Margin Optimization]
    D --> E[Nonlinear Decision Function]
    E --> F[Predicted Class]
```

## 15.4 Why is this powerful?

The kernel trick allows a linear optimization problem in an appropriate feature space to produce nonlinear decision boundaries in the original input space.

This is one of the most important ideas in classical machine learning.

---

# PART 16 — LINEAR KERNEL

## 16.1 Mathematical definition

The linear kernel is:

\[
K(x,z)=x^Tz
\]

It calculates the dot product between two feature vectors.

It is suitable when a linear decision boundary is appropriate.

## 16.2 Python implementation

```python
from sklearn.svm import SVC
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

X, y = make_classification(
    n_samples=2000,
    n_features=15,
    n_informative=8,
    n_redundant=3,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

model = SVC(
    kernel="linear",
    C=1.0
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(
    classification_report(
        y_test,
        predictions
    )
)
```

---

# PART 17 — POLYNOMIAL KERNEL

## 17.1 Mathematical definition

A polynomial kernel is:

\[
K(x,z)=
(\gamma x^Tz+r)^d
\]

Where:

- \(\gamma\) controls the scale.
- \(r\) is the coefficient.
- \(d\) is the polynomial degree.

It can represent interactions between features.

## 17.2 Understanding degree

A degree of 2 allows quadratic relationships.

A degree of 3 introduces higher-order interactions.

Higher degree can produce more complex boundaries, but it can also increase overfitting risk.

## 17.3 Python implementation

```python
from sklearn.svm import SVC
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

X, y = make_moons(
    n_samples=1500,
    noise=0.2,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

for degree in [2, 3, 4, 5]:

    model = make_pipeline(
        StandardScaler(),
        SVC(
            kernel="poly",
            degree=degree,
            C=1.0
        )
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(
        f"Degree {degree}: "
        f"{accuracy_score(y_test, predictions):.4f}"
    )
```

---

# PART 18 — RADIAL BASIS FUNCTION KERNEL

## 18.1 What is the RBF kernel?

The Radial Basis Function kernel is also known as the Gaussian kernel.

Its mathematical definition is:

\[
\boxed{
K(x,z)=
\exp(-\gamma\|x-z\|^2)
}
\]

It measures similarity based on squared Euclidean distance.

When two observations are close, their kernel similarity approaches 1.

When they are far apart, their similarity approaches 0.

## 18.2 Why is RBF important?

The RBF kernel can create flexible nonlinear decision boundaries.

It is commonly used as a starting point for nonlinear SVM experiments.

## 18.3 Python implementation

```python
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

X, y = make_moons(
    n_samples=2000,
    noise=0.2,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="rbf",
        C=1.0,
        gamma="scale"
    )
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(
    "Accuracy:",
    accuracy_score(y_test, predictions)
)
```

---

# PART 19 — SIGMOID KERNEL

## 19.1 Mathematical definition

The sigmoid kernel is:

\[
K(x,z)=
\tanh(\gamma x^Tz+r)
\]

It resembles a hyperbolic tangent transformation.

Its behaviour is sensitive to parameter settings.

Unlike the linear and standard polynomial/RBF configurations, a sigmoid kernel is not guaranteed to be a valid positive-semidefinite kernel for arbitrary parameter choices.

It should be used with appropriate parameter checks.

## 19.2 Python experiment

```python
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="sigmoid",
        C=1.0,
        gamma="scale"
    )
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Sigmoid predictions:")
print(predictions[:20])
```

---

# PART 20 — COMPARING DIFFERENT KERNELS

| Kernel | Mathematical form | Typical application |
|---|---|---|
| Linear | \(x^Tz\) | Approximately linear data |
| Polynomial | \((\gamma x^Tz+r)^d\) | Polynomial interactions |
| RBF | \(e^{-\gamma\|x-z\|^2}\) | Nonlinear relationships |
| Sigmoid | \(\tanh(\gamma x^Tz+r)\) | Certain nonlinear patterns |

## 20.1 Kernel comparison experiment

```python
import pandas as pd

from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

kernels = [
    "linear",
    "poly",
    "rbf",
    "sigmoid"
]

results = []

for kernel in kernels:

    model = make_pipeline(
        StandardScaler(),
        SVC(
            kernel=kernel,
            C=1.0
        )
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    results.append({
        "Kernel": kernel,
        "Accuracy": accuracy_score(
            y_test,
            predictions
        )
    })

results_df = pd.DataFrame(results)

print(
    results_df.sort_values(
        "Accuracy",
        ascending=False
    )
)
```

Do not assume that RBF will always win. The correct kernel depends on the underlying data.

---

# PART 21 — UNDERSTANDING C

## 21.1 What is C?

C is the regularization parameter in Scikit-learn's SVM implementation.

It controls the trade-off between:

- A wider margin.
- Penalties for margin violations.

A smaller C allows more violations and stronger regularization.

A larger C penalizes violations more heavily and generally produces weaker regularization.

## 21.2 Small C

Possible behaviour:

- Wider margin.
- More tolerated violations.
- Greater regularization.
- Potential underfitting if excessively small.

## 21.3 Large C

Possible behaviour:

- Stronger penalty for violations.
- Narrower margin in many cases.
- Greater sensitivity to training observations.
- Potential overfitting.

## 21.4 Python experiment

```python
import matplotlib.pyplot as plt

from sklearn.svm import SVC
from sklearn.datasets import make_moons
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = make_moons(
    n_samples=500,
    noise=0.2,
    random_state=42
)

C_values = [
    0.01,
    0.1,
    1,
    10,
    100
]

fig, axes = plt.subplots(
    1,
    5,
    figsize=(20, 4)
)

for ax, C in zip(axes, C_values):

    model = make_pipeline(
        StandardScaler(),
        SVC(
            kernel="rbf",
            C=C,
            gamma="scale"
        )
    )

    model.fit(X, y)

    ax.scatter(
        X[:, 0],
        X[:, 1],
        c=y,
        s=15
    )

    ax.set_title(f"C = {C}")

    ax.grid(alpha=0.2)

plt.tight_layout()
plt.show()
```

This experiment provides an initial comparison of C values. In the next laboratories, we will plot the actual decision boundaries.

---

# PART 22 — UNDERSTANDING GAMMA

## 22.1 What is gamma?

Gamma is an important parameter for the RBF kernel.

It controls how far the influence of an individual training observation extends.

The RBF kernel is:

\[
K(x,z)=
e^{-\gamma\|x-z\|^2}
\]

## 22.2 Low gamma

A low gamma generally produces broader influence.

The decision boundary can be smoother.

If gamma is too low, the model may fail to capture important nonlinear patterns.

## 22.3 High gamma

A high gamma generally produces more localized influence.

The model may create more complex boundaries.

Excessively high gamma can cause overfitting.

## 22.4 Gamma experiment

```python
gamma_values = [
    0.001,
    0.01,
    0.1,
    1,
    10
]

for gamma in gamma_values:

    model = make_pipeline(
        StandardScaler(),
        SVC(
            kernel="rbf",
            C=1.0,
            gamma=gamma
        )
    )

    model.fit(X_train, y_train)

    print(
        "Gamma:",
        gamma,
        "Accuracy:",
        model.score(X_test, y_test)
    )
```

## 22.5 Understanding C and gamma together

| C | Gamma | Possible behaviour |
|---|---|---|
| Low | Low | Smooth and strongly constrained |
| High | Low | Smooth but less tolerant of violations |
| Low | High | Localized kernel with stronger regularization |
| High | High | Highly flexible and potentially overfit |

These are qualitative tendencies, not guaranteed outcomes.

---

# PART 23 — FEATURE SCALING

Feature scaling is particularly important for SVM.

Imagine a dataset with:

- Age: 18–80.
- Annual income: 10,000–500,000.
- Experience: 0–40.

Income has a much larger numerical range.

Because SVM relies on geometric relationships and distances, features with large numerical scales can dominate.

Standardization transforms features using:

\[
z=\frac{x-\mu}{\sigma}
\]

Where:

- \(\mu\): Training-set mean.
- \(\sigma\): Training-set standard deviation.

## 23.1 Correct Python implementation

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="rbf",
        C=1.0,
        gamma="scale"
    )
)

model.fit(X_train, y_train)

print(
    "Test accuracy:",
    model.score(X_test, y_test)
)
```

Always fit preprocessing transformations on training data only.

Using a pipeline ensures this also happens correctly during cross-validation.

---

# PART 24 — SVM CLASSIFICATION WITH SCIKIT-LEARN

## 24.1 Complete classification example

We will build a classification model using the Breast Cancer Wisconsin dataset.

This is a standard educational dataset.

It contains numerical measurements derived from breast mass images.

The objective is to classify the observations into the dataset's two diagnostic categories.

This is an educational machine learning exercise, not a clinical diagnostic system.

### Step 1 — Import libraries

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import (
    train_test_split,
    cross_val_score
)

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.svm import SVC

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
```

### Step 2 — Load dataset

```python
data = load_breast_cancer()

X = data.data

y = data.target

print("Dataset shape:", X.shape)

print("Target names:", data.target_names)

print("Feature names:")

print(data.feature_names)
```

### Step 3 — Split data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

print("Training shape:", X_train.shape)

print("Testing shape:", X_test.shape)
```

### Step 4 — Create SVM pipeline

```python
svm_model = Pipeline([

    ("scaler", StandardScaler()),

    ("classifier", SVC(
        kernel="rbf",
        C=1.0,
        gamma="scale"
    ))

])
```

### Step 5 — Train

```python
svm_model.fit(
    X_train,
    y_train
)
```

### Step 6 — Predict

```python
y_predictions = svm_model.predict(
    X_test
)
```

### Step 7 — Evaluate

```python
print(
    "Accuracy:",
    accuracy_score(
        y_test,
        y_predictions
    )
)

print(
    "Precision:",
    precision_score(
        y_test,
        y_predictions
    )
)

print(
    "Recall:",
    recall_score(
        y_test,
        y_predictions
    )
)

print(
    "F1 Score:",
    f1_score(
        y_test,
        y_predictions
    )
)
```

### Step 8 — Classification report

```python
print(
    classification_report(
        y_test,
        y_predictions,
        target_names=data.target_names
    )
)
```

### Step 9 — Confusion matrix

```python
import seaborn as sns

cm = confusion_matrix(
    y_test,
    y_predictions
)

plt.figure(figsize=(8, 6))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=data.target_names,
    yticklabels=data.target_names
)

plt.title("SVM Confusion Matrix")

plt.xlabel("Predicted Class")

plt.ylabel("Actual Class")

plt.tight_layout()

plt.show()
```

Interpret the results carefully.

For medical classification, sensitivity, specificity, false negatives and the consequences of errors are particularly important. Accuracy alone is insufficient.

---

# PART 25 — DECISION BOUNDARY VISUALIZATION

Now we will create one of the most important visual experiments in this lesson.

We will compare:

1. Linear SVM.
2. Polynomial SVM.
3. RBF SVM.

We will use the same dataset for all three models.

## 25.1 Decision boundary function

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons

from sklearn.svm import SVC

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler


X, y = make_moons(
    n_samples=500,
    noise=0.2,
    random_state=42
)


def plot_decision_boundary(
    model,
    X,
    y,
    ax,
    title
):

    model.fit(X, y)

    x_min, x_max = (
        X[:, 0].min() - 0.5,
        X[:, 0].max() + 0.5
    )

    y_min, y_max = (
        X[:, 1].min() - 0.5,
        X[:, 1].max() + 0.5
    )

    xx, yy = np.meshgrid(
        np.linspace(x_min, x_max, 300),
        np.linspace(y_min, y_max, 300)
    )

    grid = np.c_[xx.ravel(), yy.ravel()]

    predictions = model.decision_function(
        grid
    )

    predictions = predictions.reshape(
        xx.shape
    )

    ax.contourf(
        xx,
        yy,
        predictions,
        levels=30,
        alpha=0.25
    )

    ax.contour(
        xx,
        yy,
        predictions,
        levels=[-1, 0, 1],
        linestyles=["--", "-", "--"]
    )

    ax.scatter(
        X[:, 0],
        X[:, 1],
        c=y,
        s=20
    )

    ax.set_title(title)

    ax.set_xlabel("Feature 1")

    ax.set_ylabel("Feature 2")


models = {

    "Linear SVM": SVC(
        kernel="linear",
        C=1
    ),

    "Polynomial SVM": SVC(
        kernel="poly",
        degree=3,
        C=1
    ),

    "RBF SVM": SVC(
        kernel="rbf",
        C=1,
        gamma="scale"
    )

}


fig, axes = plt.subplots(
    1,
    3,
    figsize=(18, 5)
)

for ax, (name, estimator) in zip(
    axes,
    models.items()
):

    pipeline = make_pipeline(
        StandardScaler(),
        estimator
    )

    plot_decision_boundary(
        pipeline,
        X,
        y,
        ax,
        name
    )

plt.tight_layout()

plt.show()
```

## 25.2 What should you observe?

- Linear SVM produces a straight decision boundary.
- Polynomial SVM can capture polynomial relationships.
- RBF SVM can capture more flexible nonlinear relationships.

This is one of the most important experiments in the entire lesson.

---

# PART 26 — SUPPORT VECTOR REGRESSION (SVR)

SVM is not restricted to classification.

Support Vector Regression (SVR) applies the SVM framework to regression problems.

## 26.1 What is SVR?

SVR attempts to fit a function while tolerating errors within a specified epsilon tube.

The epsilon parameter defines a region around the prediction function where errors are not penalized in the standard epsilon-insensitive loss.

The loss is:

\[
L_\epsilon(y,f(x))
=
\max(0,|y-f(x)|-\epsilon)
\]

Where:

- \(y\): Actual target.
- \(f(x)\): Predicted value.
- \(\epsilon\): Width of the tolerance region.

## 26.2 Python implementation

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.svm import SVR

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.model_selection import train_test_split

from sklearn.metrics import mean_squared_error


rng = np.random.default_rng(42)

X = np.sort(
    5 * rng.random(300)
).reshape(-1, 1)

y = (
    np.sin(X[:, 0])
    + rng.normal(
        0,
        0.15,
        size=len(X)
    )
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = make_pipeline(
    StandardScaler(),
    SVR(
        kernel="rbf",
        C=10,
        epsilon=0.1
    )
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(
    "MSE:",
    mean_squared_error(
        y_test,
        predictions
    )
)
```

## 26.3 Visualize SVR

```python
X_plot = np.linspace(
    X.min(),
    X.max(),
    400
).reshape(-1, 1)

predicted_curve = model.predict(
    X_plot
)

plt.figure(figsize=(10, 6))

plt.scatter(
    X_train,
    y_train,
    label="Training"
)

plt.scatter(
    X_test,
    y_test,
    label="Testing"
)

plt.plot(
    X_plot,
    predicted_curve,
    label="SVR Prediction",
    linewidth=2
)

plt.title("Support Vector Regression")

plt.xlabel("Input")

plt.ylabel("Target")

plt.legend()

plt.grid(alpha=0.3)

plt.show()
```

---

# PART 27 — MULTICLASS SVM

Binary SVM naturally handles two classes.

What happens when a dataset contains three or more classes?

For example:

- Cat.
- Dog.
- Bird.

Scikit-learn provides multiclass strategies.

Two important approaches are:

1. One-vs-Rest.
2. One-vs-One.

## 27.1 One-vs-Rest

One-vs-Rest trains one classifier for each class.

For three classes:

```text
CLASS A versus NOT A

CLASS B versus NOT B

CLASS C versus NOT C
```

The model compares decision scores to select the predicted class.

## 27.2 One-vs-One

One-vs-One trains a classifier for each pair of classes.

For three classes:

```text
A versus B

A versus C

B versus C
```

The predictions are combined using voting.

## 27.3 Python experiment

```python
from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.svm import SVC

from sklearn.multiclass import OneVsRestClassifier

from sklearn.multiclass import OneVsOneClassifier

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.metrics import accuracy_score


X, y = make_classification(
    n_samples=2000,
    n_features=20,
    n_informative=12,
    n_classes=3,
    n_clusters_per_class=2,
    random_state=42
)


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)


models = {

    "One-vs-Rest": OneVsRestClassifier(
        make_pipeline(
            StandardScaler(),
            SVC(kernel="linear")
        )
    ),

    "One-vs-One": OneVsOneClassifier(
        make_pipeline(
            StandardScaler(),
            SVC(kernel="linear")
        )
    )

}


for name, model in models.items():

    model.fit(
        X_train,
        y_train
    )

    predictions = model.predict(
        X_test
    )

    print(
        name,
        accuracy_score(
            y_test,
            predictions
        )
    )
```

---

# PART 28 — PROBABILITY ESTIMATION

SVM primarily produces decision scores rather than direct probabilities.

For applications that require probability estimates, Scikit-learn offers probability calibration through `probability=True` in SVC.

```python
from sklearn.svm import SVC

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler


model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="rbf",
        probability=True,
        random_state=42
    )
)

model.fit(
    X_train,
    y_train
)

probabilities = model.predict_proba(
    X_test
)

print(probabilities[:5])
```

Probability estimation can require additional computational work.

Remember:

A prediction score or probability is not automatically a reliable measure of real-world risk. Calibration should be evaluated separately.

---

# PART 29 — HYPERPARAMETER OPTIMIZATION

Professional machine learning engineering requires systematic hyperparameter selection.

For SVM, important hyperparameters include:

- Kernel.
- C.
- Gamma.
- Degree.
- Epsilon for SVR.
- Class weights.

## 29.1 Grid Search

```python
from sklearn.model_selection import GridSearchCV

from sklearn.svm import SVC

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler


pipeline = Pipeline([

    ("scaler", StandardScaler()),

    ("svm", SVC())

])


parameter_grid = {

    "svm__kernel": [
        "linear",
        "rbf",
        "poly"
    ],

    "svm__C": [
        0.1,
        1,
        10,
        100
    ],

    "svm__gamma": [
        "scale",
        "auto",
        0.01,
        0.1
    ]

}


search = GridSearchCV(
    pipeline,
    parameter_grid,
    cv=5,
    scoring="f1",
    n_jobs=-1
)


search.fit(
    X_train,
    y_train
)


print(
    "Best parameters:",
    search.best_params_
)

print(
    "Best CV score:",
    search.best_score_
)
```

For a linear kernel, gamma is not used. A more efficient search can define separate parameter grids for linear and nonlinear kernels.

## 29.2 Randomized Search

When the search space becomes large, randomized search can reduce computational cost.

```python
from sklearn.model_selection import RandomizedSearchCV

from scipy.stats import loguniform

from sklearn.svm import SVC

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler


model = make_pipeline(
    StandardScaler(),
    SVC()
)


parameter_distributions = {

    "svc__C": loguniform(
        0.001,
        1000
    ),

    "svc__gamma": loguniform(
        0.0001,
        10
    ),

    "svc__kernel": [
        "rbf",
        "poly"
    ]

}


search = RandomizedSearchCV(
    model,
    parameter_distributions,
    n_iter=30,
    cv=5,
    scoring="f1",
    random_state=42,
    n_jobs=-1
)


search.fit(
    X_train,
    y_train
)


print(search.best_params_)
```

---

# PART 30 — CROSS-VALIDATION

Cross-validation provides a more reliable estimate of model performance than relying on a single arbitrary validation split.

For five-fold cross-validation:

1. Divide the training dataset into five folds.
2. Train on four folds.
3. Evaluate on the remaining fold.
4. Repeat five times.
5. Calculate the average score.

```python
from sklearn.model_selection import cross_val_score

from sklearn.svm import SVC

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler


model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="rbf",
        C=1.0
    )
)


scores = cross_val_score(
    model,
    X_train,
    y_train,
    cv=5,
    scoring="accuracy"
)


print("Individual scores:", scores)

print("Mean accuracy:", scores.mean())

print("Standard deviation:", scores.std())
```

The test dataset should remain untouched during hyperparameter selection.

For grouped observations, time series or repeated measurements, use an appropriate splitting method rather than assuming random folds are valid.

---

# PART 31 — SVM AND IMBALANCED DATASETS

Consider a dataset containing:

- 9,500 negative observations.
- 500 positive observations.

A model predicting every observation as negative would achieve 95% accuracy.

However, it would fail to identify any positive cases.

This is why accuracy alone is not sufficient.

SVM provides a `class_weight` parameter.

## 31.1 Python implementation

```python
from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.svm import SVC

from sklearn.metrics import classification_report


X, y = make_classification(
    n_samples=5000,
    n_features=20,
    weights=[0.95, 0.05],
    random_state=42
)


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)


model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="rbf",
        class_weight="balanced",
        C=1
    )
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

`class_weight="balanced"` adjusts class penalties based on class frequencies in the training data.

It is not guaranteed to improve every metric. Compare it with alternative strategies using an appropriate validation procedure.

---

# PART 32 — SVM FOR HIGH-DIMENSIONAL DATA

SVM can be useful in datasets with many features.

Examples:

- Text classification.
- Gene-expression analysis.
- Document categorization.
- Scientific measurements.

A linear SVM is often a practical baseline for high-dimensional sparse text representations.

## 32.1 Text classification example

```python
from sklearn.datasets import fetch_20newsgroups

from sklearn.model_selection import train_test_split

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.pipeline import Pipeline

from sklearn.svm import LinearSVC

from sklearn.metrics import classification_report


categories = [
    "sci.med",
    "sci.space"
]


dataset = fetch_20newsgroups(
    subset="all",
    categories=categories,
    remove=("headers", "footers", "quotes")
)


X_train, X_test, y_train, y_test = train_test_split(
    dataset.data,
    dataset.target,
    test_size=0.2,
    random_state=42,
    stratify=dataset.target
)


text_model = Pipeline([

    (
        "tfidf",
        TfidfVectorizer(
            max_features=20000,
            ngram_range=(1, 2)
        )
    ),

    (
        "classifier",
        LinearSVC(
            C=1.0
        )
    )

])


text_model.fit(
    X_train,
    y_train
)


predictions = text_model.predict(
    X_test
)


print(
    classification_report(
        y_test,
        predictions,
        target_names=dataset.target_names
    )
)
```

This is an important connection between classical machine learning and modern language-processing systems.

TF-IDF converts text into numerical features, and Linear SVM learns a classification boundary over those features.

---

# PART 33 — SVM VS OTHER MACHINE LEARNING ALGORITHMS

We have studied several algorithms in previous lessons.

Now we need to understand where SVM fits into the larger machine learning ecosystem.

| Algorithm | Main learning idea | Typical strength |
|---|---|---|
| Linear Regression | Linear relationship | Continuous prediction |
| Logistic Regression | Logistic decision function | Interpretable classification baseline |
| KNN | Neighbour similarity | Local pattern recognition |
| Decision Tree | Recursive feature splitting | Interpretable nonlinear rules |
| Random Forest | Tree ensemble | Flexible nonlinear prediction |
| Gradient Boosting | Sequential boosting | Strong tabular prediction |
| SVM | Maximum-margin optimization | Margin-based classification |
| Neural Networks | Learned nonlinear transformations | Complex representation learning |

## 33.1 When should we consider SVM?

Consider SVM when:

- The dataset has a reasonable number of observations.
- Feature scaling is possible.
- A margin-based classifier is appropriate.
- The feature space is high-dimensional.
- Nonlinear patterns may be captured with kernels.
- You need a strong classical ML baseline.

## 33.2 When might SVM be unsuitable?

Potential problems include:

- Extremely large datasets with nonlinear kernels.
- Very expensive kernel calculations.
- Poorly scaled features.
- Excessive parameter-search costs.
- Very noisy or heavily overlapping classes.
- Problems requiring naturally interpretable probability estimates.

---

# PART 34 — COMPUTATIONAL COMPLEXITY

SVM training cost depends on:

- Number of observations.
- Number of features.
- Kernel choice.
- Solver implementation.
- Data structure.
- Parameter settings.

Kernel SVMs can become expensive as the number of training observations grows because kernel computations involve relationships between observations.

Linear SVM methods can be more scalable, particularly for high-dimensional sparse data.

This explains why text classification often uses LinearSVC rather than a nonlinear RBF SVC.

## 34.1 Practical comparison

```python
import time

from sklearn.svm import SVC, LinearSVC

from sklearn.datasets import make_classification


X, y = make_classification(
    n_samples=3000,
    n_features=50,
    random_state=42
)


models = {

    "Linear SVC": LinearSVC(
        max_iter=10000,
        random_state=42
    ),

    "Kernel Linear SVC": SVC(
        kernel="linear"
    ),

    "RBF SVC": SVC(
        kernel="rbf"
    )

}


for name, model in models.items():

    start = time.perf_counter()

    model.fit(X, y)

    elapsed = time.perf_counter() - start

    print(
        name,
        "Training seconds:",
        round(elapsed, 4)
    )
```

This experiment is for observing relative runtime on your machine, not establishing universal benchmark results.

---

# PART 35 — ADVANCED MATHEMATICAL EXPERIMENTS

## Experiment 01 — Calculate Euclidean Distance

The RBF kernel uses squared Euclidean distance.

\[
d(x,z)=
\sqrt{\sum_j(x_j-z_j)^2}
\]

```python
import numpy as np

x = np.array([2, 3, 5])

z = np.array([4, 1, 2])

distance = np.linalg.norm(x - z)

print("Euclidean distance:", distance)
```

## Experiment 02 — Calculate the Linear Kernel

\[
K(x,z)=x^Tz
\]

```python
import numpy as np

x = np.array([2, 3, 5])

z = np.array([4, 1, 2])

linear_kernel = np.dot(x, z)

print("Linear kernel:", linear_kernel)
```

## Experiment 03 — Calculate the Polynomial Kernel

\[
K(x,z)=(\gamma x^Tz+r)^d
\]

```python
import numpy as np

x = np.array([2, 3])

z = np.array([4, 1])

gamma = 0.5

coef0 = 1

degree = 3

kernel_value = (
    gamma * np.dot(x, z) + coef0
) ** degree

print("Polynomial kernel:", kernel_value)
```

## Experiment 04 — Calculate the RBF Kernel

\[
K(x,z)=e^{-\gamma\|x-z\|^2}
\]

```python
import numpy as np

x = np.array([2, 3])

z = np.array([4, 1])

gamma = 0.5

squared_distance = np.sum(
    (x - z) ** 2
)

rbf_value = np.exp(
    -gamma * squared_distance
)

print("RBF kernel:", rbf_value)
```

## Experiment 05 — Calculate the Decision Score

\[
f(x)=w^Tx+b
\]

```python
import numpy as np

w = np.array([2, 3])

x = np.array([4, 5])

b = -10

score = np.dot(w, x) + b

prediction = 1 if score >= 0 else -1

print("Decision score:", score)

print("Predicted class:", prediction)
```

## Experiment 06 — Calculate the Margin

\[
Margin=\frac{2}{\|w\|}
\]

```python
import numpy as np

w = np.array([3, 4])

margin = 2 / np.linalg.norm(w)

print("Margin width:", margin)
```

---

# PART 36 — COMPLETE ENGINEERING PROJECT

# PROJECT 01 — ADVANCED SVM CLASSIFICATION ENGINE

## 36.1 Project objective

Build a complete machine learning classification system that compares different SVM kernels and identifies a suitable configuration through systematic validation.

The project must include:

- Data loading.
- Exploratory analysis.
- Data preprocessing.
- Feature scaling.
- Linear SVM.
- Polynomial SVM.
- RBF SVM.
- Hyperparameter tuning.
- Cross-validation.
- Performance evaluation.
- Confusion matrix.
- Decision-boundary visualization.
- Model comparison.
- Final engineering report.

## 36.2 Project architecture

```mermaid
flowchart TD
    A[Raw Dataset] --> B[Exploratory Data Analysis]
    B --> C[Data Cleaning]
    C --> D[Train Test Split]
    D --> E[Preprocessing Pipeline]
    E --> F[Linear SVM]
    E --> G[Polynomial SVM]
    E --> H[RBF SVM]
    F --> I[Cross Validation]
    G --> I
    H --> I
    I --> J[Hyperparameter Optimization]
    J --> K[Final Model Selection]
    K --> L[Independent Test Evaluation]
    L --> M[Model Report]
```

## 36.3 Recommended folder structure

```text
MONTH-05-MACHINE-LEARNING/
|
|-- 01-LESSONS/
|   |-- lesson_10.md
|
|-- 04-PYTHON-CODE/
|   |-- svm/
|       |-- 01_linear_svm.py
|       |-- 02_support_vectors.py
|       |-- 03_hard_margin.py
|       |-- 04_soft_margin.py
|       |-- 05_hinge_loss.py
|       |-- 06_linear_kernel.py
|       |-- 07_polynomial_kernel.py
|       |-- 08_rbf_kernel.py
|       |-- 09_sigmoid_kernel.py
|       |-- 10_kernel_comparison.py
|       |-- 11_c_parameter.py
|       |-- 12_gamma_parameter.py
|       |-- 13_decision_boundary.py
|       |-- 14_svr.py
|       |-- 15_multiclass_svm.py
|       |-- 16_text_classification.py
|       |-- 17_grid_search.py
|       |-- 18_random_search.py
|       |-- 19_cross_validation.py
|       |-- 20_complete_svm_project.py
|
|-- 05-PROJECTS/
|   |-- 01-SVM-CLASSIFICATION-ENGINE/
|       |-- data/
|       |-- notebooks/
|       |-- src/
|       |-- models/
|       |-- results/
|       |-- reports/
|       |-- README.md
|
|-- 07-ASSESSMENTS/
|   |-- lesson_10_quiz.md
|   |-- lesson_10_assignment.md
|
|-- 08-EXPERIMENTS/
|   |-- experiment_01_linear_svm.md
|   |-- experiment_02_margin.md
|   |-- experiment_03_kernel_comparison.md
|   |-- experiment_04_c_gamma.md
|   |-- experiment_05_svr.md
|
|-- MONTH_05_COMPLETION_TRACKER.md
```

## 36.4 Project success criteria

Your project must:

1. Run without errors.
2. Use reproducible random seeds.
3. Keep test data separate from hyperparameter selection.
4. Apply scaling correctly.
5. Compare at least three kernels.
6. Evaluate more than one metric.
7. Include a confusion matrix.
8. Include a classification report.
9. Visualize at least two decision boundaries.
10. Document the final model-selection reasoning.

Do not select the model solely because it achieves the highest accuracy. Consider computational cost, stability, recall, precision and the actual application requirements.

---

# PART 37 — REAL-WORLD APPLICATIONS

## 37.1 Text classification

SVM can classify documents using TF-IDF features.

Examples:

- Spam detection.
- News categorization.
- Topic classification.
- Sentiment classification.

## 37.2 Medical research

SVM can be used in research datasets involving:

- Classification of laboratory measurements.
- Pattern recognition.
- Biomarker analysis.
- High-dimensional biological features.

Any clinical application requires independent validation and appropriate clinical oversight.

## 37.3 Computer vision

Historically, SVM has been used with engineered image representations such as:

- Histogram of Oriented Gradients.
- Local feature descriptors.
- Handcrafted texture features.

Modern computer vision frequently uses deep neural networks, but SVM remains useful in certain smaller classification tasks and as a classifier over learned embeddings.

## 37.4 Finance

Potential applications include:

- Credit-risk classification.
- Transaction classification.
- Fraud-related pattern recognition.
- Financial document categorization.

## 37.5 Scientific research

SVM can be useful when datasets contain many measurements and a relatively limited number of labelled observations.

Its usefulness depends on data quality, validation design and computational constraints.

---

# PART 38 — COMMON ENGINEERING MISTAKES

Avoid these mistakes:

1. Forgetting feature scaling.
2. Applying scaling before splitting the dataset.
3. Using an inappropriate kernel.
4. Selecting excessively high C.
5. Selecting excessively high gamma.
6. Ignoring the possibility of underfitting.
7. Evaluating only accuracy.
8. Ignoring class imbalance.
9. Tuning hyperparameters on the test set.
10. Confusing SVC with LinearSVC.
11. Assuming decision scores are probabilities.
12. Ignoring the computational cost of nonlinear kernels.
13. Forgetting that support vectors can include margin violators.
14. Using random cross-validation for dependent time-series observations.
15. Treating the best cross-validation score as guaranteed future performance.

---

# PART 39 — FINAL ASSIGNMENTS

## Assignment 01 — Conceptual Understanding

Answer the following:

1. What is a Support Vector Machine?
2. What is a hyperplane?
3. What is a decision boundary?
4. What are support vectors?
5. What is a margin?
6. Why does SVM maximize the margin?
7. What is the difference between hard-margin and soft-margin SVM?
8. What are slack variables?
9. What is hinge loss?
10. What is the kernel trick?

## Assignment 02 — Mathematical Understanding

Derive and explain:

1. The linear SVM decision function.
2. The hyperplane equation.
3. The geometric margin.
4. The maximum-margin objective.
5. The hard-margin constraints.
6. The soft-margin objective.
7. The hinge-loss function.
8. The Lagrangian.
9. The dual optimization problem.
10. The RBF kernel.
11. The polynomial kernel.
12. The epsilon-insensitive SVR loss.

## Assignment 03 — Python Engineering

Implement:

1. Linear SVM.
2. Support-vector visualization.
3. Hard-margin approximation.
4. Soft-margin SVM.
5. Hinge-loss visualization.
6. Linear kernel.
7. Polynomial kernel.
8. RBF kernel.
9. Sigmoid kernel.
10. Kernel comparison.
11. C experiments.
12. Gamma experiments.
13. Decision-boundary visualization.
14. SVR.
15. Multiclass SVM.
16. Text classification.
17. Grid Search.
18. Randomized Search.
19. Cross-validation.
20. Complete SVM classification engine.

## Assignment 04 — Critical Thinking

Discuss:

- Why does a larger margin matter?
- Why can hard-margin SVM fail on noisy data?
- Why does soft-margin SVM use slack variables?
- Why is the kernel trick important?
- Why does feature scaling influence SVM?
- Why can high gamma cause overfitting?
- Why is linear SVM useful for text classification?
- Why can nonlinear SVM become computationally expensive?
- When would Random Forest be preferable to SVM?
- When would Logistic Regression be preferable to SVM?

---

# PART 40 — FINAL EXAMINATION

## Section A — Fundamentals

1. Define SVM.
2. Explain hyperplanes.
3. Explain support vectors.
4. Define maximum margin.
5. Explain the decision function.
6. Compare linear and nonlinear SVM.
7. Explain the kernel trick.

## Section B — Mathematics

8. Derive the margin equation.
9. Explain the hard-margin objective.
10. Explain the soft-margin objective.
11. Derive the hinge-loss expression.
12. Explain slack variables.
13. Explain Lagrange multipliers.
14. Explain the dual optimization problem.
15. Derive the RBF kernel.

## Section C — Algorithms

16. Explain linear SVM.
17. Explain polynomial SVM.
18. Explain RBF SVM.
19. Explain sigmoid SVM.
20. Explain Support Vector Regression.
21. Explain multiclass SVM.
22. Compare One-vs-Rest and One-vs-One.

## Section D — Engineering

23. Build an SVM classification pipeline.
24. Apply StandardScaler correctly.
25. Compare multiple kernels.
26. Optimize C and gamma.
27. Perform cross-validation.
28. Generate a decision-boundary visualization.
29. Evaluate an imbalanced classification problem.
30. Build and document a complete SVM engineering project.

---

# PART 41 — LESSON COMPLETION CHECKLIST

Before moving forward, make sure you can:

- [ ] Explain Support Vector Machines.
- [ ] Explain decision boundaries.
- [ ] Understand hyperplanes.
- [ ] Identify support vectors.
- [ ] Calculate the geometric margin.
- [ ] Understand maximum-margin optimization.
- [ ] Derive the hard-margin objective.
- [ ] Explain soft-margin SVM.
- [ ] Understand slack variables.
- [ ] Calculate hinge loss.
- [ ] Explain Lagrange multipliers.
- [ ] Understand the dual formulation.
- [ ] Explain the kernel trick.
- [ ] Implement a linear kernel.
- [ ] Implement a polynomial kernel.
- [ ] Implement an RBF kernel.
- [ ] Understand the sigmoid kernel.
- [ ] Understand C.
- [ ] Understand gamma.
- [ ] Apply feature scaling.
- [ ] Implement SVC.
- [ ] Implement SVR.
- [ ] Understand multiclass SVM.
- [ ] Perform hyperparameter optimization.
- [ ] Perform cross-validation.
- [ ] Generate decision-boundary graphs.
- [ ] Compare SVM with other algorithms.
- [ ] Complete the SVM engineering project.

---

# PART 42 — LESSON SUMMARY

Lesson 10 introduced Support Vector Machines as an important supervised machine learning algorithm.

We progressed from classification geometry to advanced optimization mathematics.

The major concepts were:

**Hyperplanes:** Mathematical surfaces that separate feature-space regions.

**Support vectors:** Observations that influence the learned decision boundary.

**Maximum margin:** The optimization principle behind standard SVM classification.

**Hard-margin SVM:** A formulation requiring perfect separation.

**Soft-margin SVM:** A formulation allowing controlled margin violations.

**Hinge loss:** A loss function that penalizes insufficient classification margins.

**Kernel trick:** A mathematical technique that allows nonlinear decision boundaries through kernel evaluations.

**C:** The parameter controlling the trade-off between margin size and violations.

**Gamma:** A parameter controlling the locality of influence in the RBF kernel.

**SVR:** The regression version of the SVM framework.

Most importantly, we connected mathematical theory with actual Python implementations.

---

# PART 43 — WHAT COMES NEXT?

# LESSON 11 — ADVANCED MODEL OPTIMIZATION AND HYPERPARAMETER ENGINEERING

In Lesson 11, we will take the optimization concepts from our previous lessons and develop a more systematic approach to finding strong machine learning models.

We will study:

1. What is model optimization?
2. Parameters versus hyperparameters.
3. Grid Search.
4. Randomized Search.
5. Bayesian Optimization.
6. Sequential model-based optimization.
7. Optuna.
8. Hyperparameter search spaces.
9. Cross-validation strategies.
10. Nested cross-validation.
11. Multi-metric optimization.
12. Learning curves.
13. Validation curves.
14. Automated model selection.
15. Optimization for Random Forest.
16. Optimization for Gradient Boosting.
17. Optimization for SVM.
18. Optimization for Logistic Regression.
19. Optimization for neural networks.
20. Computational budgets.
21. Reproducibility.
22. Experiment tracking.
23. Model comparison.
24. Optimization pipelines.
25. Complete automated model optimization project.

### Our next milestone

We will learn how to systematically search for better model configurations rather than selecting hyperparameters through guesswork.

This will move us closer to building professional, reproducible machine learning systems.

---

<div align="center">

# 🧠 END OF LESSON 10

**AI SYSTEMS ENGINEERING — 14-MONTH PROFESSIONAL PROGRAMME**

UNDERSTAND · DERIVE · IMPLEMENT · OPTIMIZE · EVALUATE · ENGINEER

*From mathematical foundations to intelligent predictive systems.*

**LESSON 10 — SUPPORT VECTOR MACHINES**

</div>