# 🧠 LESSON 12 — ADVANCED DIMENSIONALITY REDUCTION & REPRESENTATION LEARNING

## FROM HIGH-DIMENSIONAL DATA TO INTELLIGENT REPRESENTATIONS

![Machine Learning](https://img.shields.io/badge/MACHINE_LEARNING-ADVANCED-0078D4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Mathematics](https://img.shields.io/badge/MATHEMATICS-LINEAR_ALGEBRA-8A2BE2?style=for-the-badge)
![Deep Learning](https://img.shields.io/badge/DEEP_LEARNING-REPRESENTATION_LEARNING-FF6F00?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-ACTIVE_LEARNING-16A34A?style=for-the-badge)

---

<p align="center">

# MACHINE LEARNING ENGINEERING

### LESSON 12 — ADVANCED DIMENSIONALITY REDUCTION

**UNDERSTAND · VISUALIZE · TRANSFORM · IMPLEMENT · EVALUATE**

*Learning how machines transform complex, high-dimensional information into meaningful representations.*

</p>

---

# TABLE OF CONTENTS

## PART I — FOUNDATIONS

1. Introduction
2. Learning Objectives
3. Why Dimensionality Reduction Matters
4. Understanding High-Dimensional Data
5. What Is a Feature?
6. Understanding the Curse of Dimensionality
7. Feature Selection vs Feature Extraction
8. Linear vs Nonlinear Dimensionality Reduction

## PART II — ADVANCED PCA

9. Revisiting Principal Component Analysis
10. Mathematical Foundations of PCA
11. Mean Centering and Standardization
12. Covariance Matrices
13. Eigenvalues and Eigenvectors
14. Principal Components
15. Explained Variance
16. Cumulative Explained Variance
17. Selecting the Number of Components
18. PCA from Scratch with NumPy
19. PCA with Scikit-Learn
20. PCA Visualization
21. PCA Reconstruction
22. PCA Limitations

## PART III — SVD AND ADVANCED PCA

23. Singular Value Decomposition
24. Mathematical Foundations of SVD
25. Relationship Between PCA and SVD
26. Truncated SVD
27. Incremental PCA
28. Kernel PCA
29. Nonlinear Relationships

## PART IV — MANIFOLD LEARNING

30. Understanding Manifolds
31. Linear and Nonlinear Structures
32. t-SNE
33. Perplexity and Learning Parameters
34. UMAP
35. Neighbourhood Preservation
36. Isomap
37. Locally Linear Embedding
38. Multidimensional Scaling
39. Comparing Manifold Learning Algorithms

## PART V — OTHER REPRESENTATION METHODS

40. Random Projection
41. Feature Embeddings
42. Representation Learning
43. Autoencoders
44. Variational Autoencoders
45. Latent Space
46. Deep Learning and Dimensionality Reduction

## PART VI — ENGINEERING

47. Dimensionality Reduction Before Clustering
48. Dimensionality Reduction Before Classification
49. Dimensionality Reduction in Computer Vision
50. Dimensionality Reduction in NLP
51. Embeddings and LLMs
52. Dimensionality Reduction in RAG
53. Data Leakage and Preprocessing
54. Model Evaluation
55. Performance and Computational Complexity

## PART VII — PRACTICAL ENGINEERING LABORATORIES

56. Laboratory 01 — PCA Fundamentals
57. Laboratory 02 — PCA from Scratch
58. Laboratory 03 — Explained Variance
59. Laboratory 04 — Image Compression
60. Laboratory 05 — Incremental PCA
61. Laboratory 06 — Kernel PCA
62. Laboratory 07 — t-SNE
63. Laboratory 08 — UMAP
64. Laboratory 09 — Isomap
65. Laboratory 10 — LLE
66. Laboratory 11 — Random Projection
67. Laboratory 12 — Dimensionality Reduction Comparison

## PART VIII — PROJECTS

68. Project 01 — Image Compression Engine
69. Project 02 — High-Dimensional Customer Visualization
70. Project 03 — Text Embedding Visualization
71. Project 04 — Unsupervised Learning Representation Pipeline

## PART IX — ASSESSMENT

72. Common Mistakes
73. Engineering Best Practices
74. Final Examination
75. Practical Assessment
76. Lesson Completion Checklist
77. What Comes Next?

---

# PART I — FOUNDATIONS

# 1. INTRODUCTION

Welcome to Lesson 12 of the 14-month AI Systems Engineering Programme.

During our previous lessons, we developed an understanding of:

- Machine learning fundamentals.
- End-to-end machine learning workflows.
- Data cleaning and preprocessing.
- Feature engineering.
- Supervised learning.
- Regression and classification.
- Unsupervised learning.
- Model evaluation and validation.
- Advanced supervised algorithms.
- Advanced unsupervised learning.

Now we are going to study a subject that connects many of these disciplines.

**Dimensionality Reduction and Representation Learning.**

Imagine that you have a dataset containing 100,000 observations and 5,000 features.

Each observation might represent:

- A customer.
- A medical image.
- A document.
- A manufacturing measurement.
- A financial transaction.
- A scientific experiment.

Five thousand features create a complicated mathematical space.

It becomes difficult to visualize the data, understand its structure and efficiently train certain algorithms.

Dimensionality reduction provides techniques for representing the information using fewer dimensions.

For example:

```text
ORIGINAL DATA

100,000 observations
5,000 features

          |
          |
          v

DIMENSIONALITY REDUCTION

PCA / SVD / UMAP / t-SNE

          |
          |
          v

REDUCED REPRESENTATION

100,000 observations
50 dimensions
```

We have reduced the number of features from 5,000 to 50.

However, there is an important question:

**Did we preserve the information that matters?**

That question will guide this entire lesson.

---

# 2. LEARNING OBJECTIVES

By the end of this lesson, you should be able to:

1. Explain dimensionality reduction.
2. Identify problems caused by high-dimensional datasets.
3. Distinguish feature selection from feature extraction.
4. Understand linear and nonlinear dimensionality reduction.
5. Derive the mathematical foundations of PCA.
6. Understand eigenvalues and eigenvectors.
7. Explain singular value decomposition.
8. Implement PCA from scratch.
9. Implement Incremental PCA.
10. Implement Kernel PCA.
11. Understand t-SNE.
12. Understand UMAP.
13. Implement Isomap and LLE.
14. Understand multidimensional scaling.
15. Apply random projection.
16. Understand latent representations.
17. Explain autoencoders.
18. Connect representation learning to deep learning.
19. Understand embeddings used in language models.
20. Apply dimensionality reduction to machine learning pipelines.
21. Evaluate information preservation.
22. Build reproducible engineering experiments.

## Our engineering methodology

Every technique will follow this process:

```text
CONCEPTUAL UNDERSTANDING
          |
          v
MATHEMATICAL FOUNDATION
          |
          v
PYTHON IMPLEMENTATION
          |
          v
EXPERIMENTATION
          |
          v
VISUALIZATION
          |
          v
EVALUATION
          |
          v
ENGINEERING APPLICATION
```

Do not simply copy Python code.

Understand what every operation does.

---

# 3. WHY DIMENSIONALITY REDUCTION MATTERS

Consider a dataset containing information about 1,000 houses.

Each house has the following characteristics:

1. Price.
2. Area.
3. Number of bedrooms.
4. Number of bathrooms.
5. Age.
6. Distance from the city centre.
7. Floor number.
8. Parking spaces.

We have eight features.

A machine learning algorithm can process these features.

Now imagine that we have 10,000 features instead.

Some features may contain useful information.

Others may contain:

- Redundant information.
- Noise.
- Weak relationships.
- Highly correlated variables.
- Unnecessary measurements.

High-dimensional datasets can create several challenges.

## 3.1 Computational complexity

More features can increase:

- Memory requirements.
- Training time.
- Distance calculation costs.
- Model complexity.
- Storage requirements.

## 3.2 Visualization difficulties

Humans can naturally interpret:

- One-dimensional plots.
- Two-dimensional plots.
- Three-dimensional plots.

However, we cannot directly visualize 500-dimensional data.

Dimensionality reduction can transform a high-dimensional dataset into a two-dimensional representation for exploration.

## 3.3 Redundant information

Suppose two features contain almost identical information.

```text
Feature A: House area in square metres

Feature B: House area in square feet
```

Both represent approximately the same underlying characteristic.

Keeping both may introduce redundancy.

Dimensionality reduction can help identify shared variation.

## 3.4 The curse of dimensionality

The curse of dimensionality describes several difficulties that emerge as the number of dimensions increases.

One important problem is that data becomes increasingly sparse in high-dimensional spaces.

Distance measurements can also become less discriminative.

For example, consider randomly distributed observations in a high-dimensional space.

The distance between the nearest and farthest neighbours may become relatively similar under common distributions.

This can weaken methods that rely heavily on distances.

## 3.5 Understanding the dimensionality problem

```mermaid
flowchart TD
    A[Increasing Number of Features] --> B[Higher Dimensional Space]
    B --> C[Data Becomes Sparse]
    B --> D[Higher Computational Cost]
    B --> E[Distance Concentration]
    C --> F[More Difficult Learning]
    D --> F
    E --> F
    F --> G[Investigate Dimensionality Reduction]
```

Dimensionality reduction does not automatically solve every problem.

It is a tool that must be selected according to the data and objective.

---

# 4. WHAT IS A FEATURE?

A feature is an individual measurable property or characteristic of an observation.

For example:

| Student | Age | Study Hours | Attendance |
|---|---:|---:|---:|
| A | 20 | 3 | 85 |
| B | 22 | 5 | 90 |
| C | 21 | 2 | 75 |
| D | 24 | 7 | 95 |

The features are:

- Age.
- Study hours.
- Attendance.

The number of features determines the dimensionality of the feature representation.

If a dataset has 100 numerical features, each observation is represented by a point in a 100-dimensional feature space.

Mathematically:

\[
X\in\mathbb{R}^{n\times d}
\]

Where:

- \(n\) = number of observations.
- \(d\) = number of features.

Example:

\[
X\in\mathbb{R}^{1000\times 100}
\]

This represents 1,000 observations and 100 features.

---

# 5. FEATURE SELECTION VS FEATURE EXTRACTION

These are two important concepts.

They are related but not identical.

## 5.1 Feature selection

Feature selection identifies useful features from the original dataset.

Example:

```text
ORIGINAL FEATURES

Age
Income
Height
Weight
Temperature
Purchase Frequency
Customer Spending

          |
          v

FEATURE SELECTION

Income
Purchase Frequency
Customer Spending
```

We retain selected original features.

## 5.2 Feature extraction

Feature extraction creates new features from the original features.

Example:

```text
ORIGINAL FEATURES

X1, X2, X3, X4, X5

          |
          v

FEATURE EXTRACTION

Z1, Z2
```

The new features are combinations or transformations of the original information.

PCA is a common feature extraction method.

## 5.3 Comparison

| Feature selection | Feature extraction |
|---|---|
| Selects existing features | Creates transformed features |
| Preserves original feature meaning | New dimensions may be difficult to interpret |
| Removes selected variables | Compresses or transforms information |
| Examples: RFE, SelectKBest | Examples: PCA, SVD |

---

# 6. LINEAR VS NONLINEAR DIMENSIONALITY REDUCTION

## 6.1 Linear methods

Linear dimensionality reduction creates new features through linear transformations.

Examples:

- PCA.
- Truncated SVD.
- Linear Discriminant Analysis.
- Random Projection.

A general linear transformation can be written as:

\[
Z=XW
\]

Where:

- \(X\) = original feature matrix.
- \(W\) = transformation matrix.
- \(Z\) = reduced representation.

## 6.2 Nonlinear methods

Nonlinear methods can represent more complicated relationships.

Examples:

- Kernel PCA.
- t-SNE.
- UMAP.
- Isomap.
- Locally Linear Embedding.

Some nonlinear methods preserve neighbourhood or manifold structure rather than maximizing global variance.

## 6.3 Visual comparison

```mermaid
flowchart TD
    A[High-Dimensional Dataset] --> B{Relationship Structure}
    B -->|Approximately Linear| C[PCA / SVD]
    B -->|Nonlinear| D[Kernel PCA / UMAP]
    B -->|Local Visualization| E[t-SNE]
    B -->|Manifold Geometry| F[Isomap / LLE]
    C --> G[Reduced Representation]
    D --> G
    E --> G
    F --> G
```

The correct choice depends on what structure we want to preserve.

---

# PART II — ADVANCED PRINCIPAL COMPONENT ANALYSIS

# 7. REVISITING PRINCIPAL COMPONENT ANALYSIS

PCA stands for Principal Component Analysis.

It is a linear dimensionality reduction method.

Its objective is to find directions in the feature space that capture the largest possible variance.

Suppose we have three original features:

\[
X_1,\ X_2,\ X_3
\]

PCA can transform them into:

\[
PC_1,\ PC_2
\]

The first principal component captures the greatest possible variance among all unit-length linear combinations of the original features.

The second principal component captures the greatest remaining variance while being orthogonal to the first.

## 7.1 Understanding principal components

A principal component is a linear combination of original features.

For example:

\[
PC_1=
0.60X_1+0.50X_2+0.62X_3
\]

The coefficients are called loadings.

They indicate how strongly the original features contribute to the component.

A principal component is not simply one original feature.

It is a transformed direction in the feature space.

## 7.2 Why PCA is important

PCA can help us:

- Reduce feature dimensionality.
- Visualize complex datasets.
- Remove certain redundant directions.
- Compress images.
- Reduce computational requirements.
- Support exploratory analysis.
- Prepare data for some machine learning algorithms.

However, PCA does not automatically improve every model.

Sometimes discarded low-variance components contain important predictive information.

---

# 8. MATHEMATICAL FOUNDATIONS OF PCA

This section is especially important.

We will understand the mathematics before relying on libraries.

## 8.1 Representing the dataset

Suppose our dataset is:

\[
X=
\begin{bmatrix}
x_{11}&x_{12}\\
x_{21}&x_{22}\\
x_{31}&x_{32}\\
x_{41}&x_{42}
\end{bmatrix}
\]

We have four observations and two features.

Therefore:

\[
X\in\mathbb{R}^{4\times2}
\]

## 8.2 Mean centering

PCA is generally performed on mean-centered data.

For each feature:

\[
\mu_j=\frac{1}{n}\sum_{i=1}^{n}x_{ij}
\]

Then:

\[
X_c=X-\mu
\]

Where \(X_c\) is the centered data matrix.

Why do we center?

Because we want to analyze variation around the feature means.

## 8.3 Standardization

When features have substantially different scales, standardization is often appropriate.

The standardization formula is:

\[
z=\frac{x-\mu}{\sigma}
\]

Where:

- \(x\) = original observation.
- \(\mu\) = feature mean.
- \(\sigma\) = feature standard deviation.

Important distinction:

Mean centering is a standard part of PCA.

Scaling to unit variance is a preprocessing decision. It is useful when feature scales should contribute comparably, but it is not always appropriate.

## 8.4 Covariance matrix

The covariance matrix describes how features vary together.

For centered data:

\[
C=\frac{1}{n-1}X_c^TX_c
\]

Suppose we have two features.

The covariance matrix is:

\[
C=
\begin{bmatrix}
Var(X_1)&Cov(X_1,X_2)\\
Cov(X_2,X_1)&Var(X_2)
\end{bmatrix}
\]

Interpretation:

- Diagonal elements represent feature variances.
- Off-diagonal elements represent covariance between features.

If two features tend to increase together, their covariance may be positive.

If one tends to increase while the other decreases, their covariance may be negative.

## 8.5 Eigenvalues and eigenvectors

PCA uses eigenvalues and eigenvectors of the covariance matrix.

The eigenvalue equation is:

\[
Cv=\lambda v
\]

Where:

- \(C\) = covariance matrix.
- \(v\) = eigenvector.
- \(\lambda\) = eigenvalue.

An eigenvector describes a direction.

Its corresponding eigenvalue describes the variance associated with that direction.

Larger eigenvalues correspond to directions with greater variance.

## 8.6 Principal component selection

Suppose the eigenvalues are:

\[
\lambda_1=8
\]

\[
\lambda_2=3
\]

\[
\lambda_3=1
\]

Total variance:

\[
\lambda_{total}=8+3+1=12
\]

Explained variance of the first component:

\[
EV_1=\frac{8}{12}=0.6667
\]

Therefore, PC1 explains approximately 66.67% of the total variance.

Explained variance of the second component:

\[
EV_2=\frac{3}{12}=0.25
\]

PC2 explains 25%.

Explained variance of the third component:

\[
EV_3=\frac{1}{12}=0.0833
\]

PC3 explains approximately 8.33%.

If we retain the first two components:

\[
EV_{cumulative}=66.67\%+25\%
\]

\[
EV_{cumulative}=91.67\%
\]

We have retained approximately 91.67% of the original variance.

## 8.7 Cumulative explained variance

This is one of the most important tools for choosing the number of PCA components.

```text
Component 1: 66.67%

Component 2: 25.00%

Component 3:  8.33%

----------------------

First 2 components:
91.67% cumulative variance
```

A common engineering approach is to investigate how many components are required to retain a chosen amount of variance, such as 90%, 95% or 99%.

These are practical thresholds, not universal rules.

---

# 9. PCA FROM SCRATCH WITH NUMPY

We are now going to build PCA without using Scikit-Learn's PCA implementation.

This is important because it helps us understand the underlying mathematics.

Create:

`04-PYTHON-CODE/21_pca_from_scratch.py`

```python
import numpy as np

# ----------------------------------
# STEP 1: CREATE A DATASET
# ----------------------------------

X = np.array([
    [2.5, 2.4],
    [0.5, 0.7],
    [2.2, 2.9],
    [1.9, 2.2],
    [3.1, 3.0],
    [2.3, 2.7],
    [2.0, 1.6],
    [1.0, 1.1],
    [1.5, 1.6],
    [1.1, 0.9]
])

print("Original Dataset:")
print(X)

# ----------------------------------
# STEP 2: CENTER THE DATA
# ----------------------------------

mean = np.mean(X, axis=0)

X_centered = X - mean

print("\nFeature Means:")
print(mean)

# ----------------------------------
# STEP 3: CALCULATE COVARIANCE
# ----------------------------------

cov_matrix = np.cov(
    X_centered,
    rowvar=False
)

print("\nCovariance Matrix:")
print(cov_matrix)

# ----------------------------------
# STEP 4: CALCULATE EIGENVALUES
# AND EIGENVECTORS
# ----------------------------------

eigenvalues, eigenvectors = np.linalg.eigh(
    cov_matrix
)

print("\nEigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)

# ----------------------------------
# STEP 5: SORT COMPONENTS
# ----------------------------------

sorted_indices = np.argsort(
    eigenvalues
)[::-1]

eigenvalues = eigenvalues[sorted_indices]

eigenvectors = eigenvectors[:, sorted_indices]

# ----------------------------------
# STEP 6: SELECT COMPONENTS
# ----------------------------------

n_components = 1

W = eigenvectors[:, :n_components]

# ----------------------------------
# STEP 7: TRANSFORM DATA
# ----------------------------------

X_reduced = X_centered @ W

print("\nReduced Representation:")
print(X_reduced)

# ----------------------------------
# STEP 8: EXPLAINED VARIANCE
# ----------------------------------

explained_variance_ratio = (
    eigenvalues / np.sum(eigenvalues)
)

print("\nExplained Variance Ratio:")
print(explained_variance_ratio)

print("\nCumulative Explained Variance:")
print(np.cumsum(explained_variance_ratio))
```

## 9.1 Understanding the code

### Step 1

We create a numerical dataset.

Each row represents an observation.

Each column represents a feature.

### Step 2

We calculate feature means.

Then we subtract those means from the original data.

### Step 3

We calculate the covariance matrix.

This describes the variation and relationships between features.

### Step 4

We calculate eigenvalues and eigenvectors.

These provide the principal directions.

### Step 5

We sort the eigenvalues in descending order.

This is necessary because NumPy's eigenvalue functions do not guarantee the order we need for PCA.

### Step 6

We select the first principal component.

### Step 7

We project the centered observations onto that component.

### Step 8

We calculate the explained variance.

This completes a basic PCA implementation.

---

# 10. PCA WITH SCIKIT-LEARN

Manual PCA is useful for understanding.

For real engineering projects, we generally use tested implementations.

Create:

`04-PYTHON-CODE/22_pca_scikit_learn.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Load dataset
data = load_breast_cancer()

X = data.data
y = data.target

# Standardize features
scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# PCA
pca = PCA(
    n_components=2
)

X_pca = pca.fit_transform(X_scaled)

# Explained variance
print(
    "Explained variance:",
    pca.explained_variance_ratio_
)

print(
    "Total explained variance:",
    pca.explained_variance_ratio_.sum()
)

# Visualize
plt.figure(figsize=(10, 7))

for class_id in [0, 1]:

    mask = y == class_id

    plt.scatter(
        X_pca[mask, 0],
        X_pca[mask, 1],
        label=data.target_names[class_id],
        alpha=0.7
    )

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.title("PCA Visualization of Breast Cancer Dataset")

plt.legend()

plt.grid(alpha=0.3)

plt.show()
```

This experiment uses a dataset containing 30 numerical features.

We reduce the representation to two principal components.

We then visualize the observations using the original class labels for interpretation.

Remember: PCA itself did not use the labels.

The labels are only used to colour the visualization.

---

# 11. SELECTING THE NUMBER OF COMPONENTS

We do not want to select the number of components randomly.

We can investigate cumulative explained variance.

Create:

`04-PYTHON-CODE/23_pca_explained_variance.py`

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

data = load_breast_cancer()

X = data.data

X_scaled = StandardScaler().fit_transform(X)

pca = PCA()

pca.fit(X_scaled)

variance = pca.explained_variance_ratio_

cumulative = np.cumsum(variance)

components = np.arange(
    1,
    len(cumulative) + 1
)

plt.figure(figsize=(10, 6))

plt.plot(
    components,
    cumulative,
    marker="o"
)

plt.axhline(
    0.90,
    linestyle="--",
    label="90%"
)

plt.axhline(
    0.95,
    linestyle="--",
    label="95%"
)

plt.axhline(
    0.99,
    linestyle="--",
    label="99%"
)

plt.xlabel("Number of Components")

plt.ylabel("Cumulative Explained Variance")

plt.title("PCA Component Selection")

plt.legend()

plt.grid(alpha=0.3)

plt.show()

for threshold in [0.90, 0.95, 0.99]:

    count = np.argmax(
        cumulative >= threshold
    ) + 1

    print(
        f"{threshold:.0%} variance requires {count} components"
    )
```

## Engineering interpretation

The graph helps us understand the trade-off between:

- Number of retained components.
- Information represented by those components.

A smaller representation can be computationally efficient.

However, we must investigate what information is lost.

---

# 12. PCA RECONSTRUCTION AND INFORMATION LOSS

PCA does not merely reduce dimensionality.

It also allows us to reconstruct an approximation of the original data.

Suppose:

\[
X\in\mathbb{R}^{n\times d}
\]

We transform it into:

\[
Z=X_cW_k
\]

Where \(W_k\) contains the selected principal directions.

Reconstruction:

\[
\hat X=ZW_k^T+\mu
\]

The reconstructed dataset is generally an approximation of the original dataset.

## 12.1 Reconstruction experiment

```python
import numpy as np

from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

digits = load_digits()

X = digits.data

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

pca = PCA(
    n_components=20
)

X_reduced = pca.fit_transform(X_scaled)

X_reconstructed = pca.inverse_transform(
    X_reduced
)

mse = np.mean(
    (X_scaled - X_reconstructed) ** 2
)

print("Original dimensions:", X_scaled.shape)

print("Reduced dimensions:", X_reduced.shape)

print("Reconstruction MSE:", mse)
```

## 12.2 What does reconstruction error tell us?

Mean squared reconstruction error:

\[
MSE=
\frac{1}{nd}
\sum_{i=1}^{n}
\sum_{j=1}^{d}
(x_{ij}-\hat{x}_{ij})^2
\]

Lower reconstruction error indicates that the reconstructed data is closer to the original values under this metric.

However, low reconstruction error does not necessarily mean that a representation preserves information important for a downstream prediction task.

That distinction is essential.

---

# 13. SINGULAR VALUE DECOMPOSITION

SVD is another fundamental mathematical technique.

It is widely used in:

- PCA.
- Image compression.
- Recommendation systems.
- Text processing.
- Numerical linear algebra.
- Low-rank approximation.

## 13.1 What is SVD?

For a real matrix \(X\), singular value decomposition expresses it as:

\[
X=U\Sigma V^T
\]

Where:

- \(U\) = left singular vectors.
- \(\Sigma\) = diagonal matrix of singular values.
- \(V^T\) = transpose of right singular vectors.

SVD decomposes a matrix into structured mathematical components.

## 13.2 Understanding the matrices

### U

Contains left singular vectors.

### Sigma

Contains singular values.

### V transpose

Contains right singular vectors.

The singular values indicate the importance of corresponding directions in the matrix decomposition.

## 13.3 SVD implementation

Create:

`04-PYTHON-CODE/24_svd_fundamentals.py`

```python
import numpy as np

X = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [2, 3, 4]
], dtype=float)

U, S, VT = np.linalg.svd(
    X,
    full_matrices=False
)

Sigma = np.diag(S)

X_reconstructed = U @ Sigma @ VT

print("Original:")
print(X)

print("\nU:")
print(U)

print("\nSingular Values:")
print(S)

print("\nVT:")
print(VT)

print("\nReconstruction:")
print(X_reconstructed)

print(
    "\nReconstruction Error:",
    np.linalg.norm(X - X_reconstructed)
)
```

## 13.4 Relationship between PCA and SVD

PCA can be computed using the eigendecomposition of the covariance matrix or through SVD of the centered data matrix.

If:

\[
X_c=U\Sigma V^T
\]

Then the principal directions are given by the columns of \(V\).

The covariance eigenvalues are related to squared singular values:

\[
\lambda_i=\frac{\sigma_i^2}{n-1}
\]

for the sample covariance convention.

This is one reason SVD is so important in practical PCA implementations.

---

# 14. TRUNCATED SVD

Truncated SVD keeps only the leading singular components.

Suppose the original matrix is:

\[
X\in\mathbb{R}^{1000\times500}
\]

We retain only 30 components.

The reduced representation has approximately:

\[
Z\in\mathbb{R}^{1000\times30}
\]

Truncated SVD is particularly useful for sparse matrices because it does not require the same explicit mean-centering operation used in conventional PCA.

## 14.1 Implementation

```python
from sklearn.datasets import make_blobs
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import StandardScaler

X, _ = make_blobs(
    n_samples=500,
    n_features=20,
    centers=4,
    random_state=42
)

X_scaled = StandardScaler().fit_transform(X)

svd = TruncatedSVD(
    n_components=5,
    random_state=42
)

X_reduced = svd.fit_transform(X_scaled)

print("Original:", X_scaled.shape)

print("Reduced:", X_reduced.shape)

print(
    "Explained variance:",
    svd.explained_variance_ratio_.sum()
)
```

Note: For a dense, centered dataset, PCA is often the more direct choice. For sparse text matrices, Truncated SVD is especially useful.

---

# 15. INCREMENTAL PCA

Traditional PCA may require substantial memory for very large datasets.

Incremental PCA processes data in batches.

It is useful when the complete dataset cannot conveniently be processed in memory at once.

## 15.1 Understanding the idea

```text
LARGE DATASET

Batch 1
Batch 2
Batch 3
Batch 4
Batch 5

       |
       v

INCREMENTAL PCA

Process batches
Update components
Accumulate information

       |
       v

REDUCED REPRESENTATION
```

Incremental PCA does not mean that every batch can be processed independently with unrelated transformations.

The algorithm updates a shared model across batches.

## 15.2 Implementation

```python
import numpy as np

from sklearn.datasets import load_digits
from sklearn.decomposition import IncrementalPCA
from sklearn.preprocessing import StandardScaler

digits = load_digits()

X = digits.data

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

ipca = IncrementalPCA(
    n_components=20,
    batch_size=100
)

ipca.fit(X_scaled)

X_reduced = ipca.transform(X_scaled)

print("Original:", X_scaled.shape)

print("Reduced:", X_reduced.shape)

print(
    "Explained Variance:",
    ipca.explained_variance_ratio_.sum()
)
```

For very large datasets, batches should be designed carefully and the fitted preprocessing transformation should be reused consistently.

---

# 16. KERNEL PCA

Ordinary PCA finds linear directions of maximum variance.

But what if the important structure is nonlinear?

Kernel PCA extends PCA by using kernel functions to represent nonlinear relationships in an implicit feature space.

## 16.1 Understanding the kernel idea

Imagine data distributed in a curved pattern.

A linear projection may not capture the structure effectively.

A kernel transformation allows the algorithm to model nonlinear relationships without explicitly constructing all transformed coordinates.

Common kernels include:

- Linear.
- Polynomial.
- Radial Basis Function.
- Sigmoid.

## 16.2 RBF kernel

The RBF kernel is:

\[
K(x,y)=
\exp(-\gamma\|x-y\|^2)
\]

Where:

- \(x,y\) are observations.
- \(\gamma\) controls the influence of distance.

## 16.3 Kernel PCA implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.decomposition import KernelPCA
from sklearn.preprocessing import StandardScaler

X, y = make_moons(
    n_samples=600,
    noise=0.08,
    random_state=42
)

X_scaled = StandardScaler().fit_transform(X)

kpca = KernelPCA(
    n_components=2,
    kernel="rbf",
    gamma=10
)

X_kernel = kpca.fit_transform(X_scaled)

plt.figure(figsize=(10, 7))

plt.scatter(
    X_kernel[:, 0],
    X_kernel[:, 1],
    c=y,
    cmap="viridis",
    s=25
)

plt.title("Kernel PCA on Nonlinear Data")

plt.xlabel("Kernel Component 1")

plt.ylabel("Kernel Component 2")

plt.show()
```

## 16.4 When should we use Kernel PCA?

Investigate Kernel PCA when:

- Linear PCA is insufficient.
- Nonlinear relationships are important.
- The dataset is manageable for kernel computation.
- You need a nonlinear transformation.

Kernel PCA can be computationally expensive for large datasets because of kernel matrix operations.

---

# PART V — MANIFOLD LEARNING

# 17. UNDERSTANDING MANIFOLDS

A manifold is a mathematical structure that can be locally represented using a lower-dimensional coordinate system, even if it is embedded in a higher-dimensional space.

This idea is important in nonlinear dimensionality reduction.

Imagine a sheet of paper rolled into a tube.

The sheet has an intrinsic two-dimensional structure.

However, when rolled, it occupies three-dimensional space.

The intrinsic dimension and the ambient dimension are different.

This gives us an important idea:

**A dataset may occupy a high-dimensional space while having a much simpler underlying structure.**

## 17.1 Example: Swiss roll

A Swiss roll is a classic synthetic dataset used to demonstrate manifold learning.

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_swiss_roll

X, color = make_swiss_roll(
    n_samples=1500,
    noise=0.05,
    random_state=42
)

fig = plt.figure(figsize=(10, 7))

ax = fig.add_subplot(
    111,
    projection="3d"
)

ax.scatter(
    X[:, 0],
    X[:, 1],
    X[:, 2],
    c=color,
    cmap="Spectral",
    s=8
)

ax.set_title("Swiss Roll Manifold")

plt.show()
```

The data occupies three-dimensional space.

However, its underlying structure is approximately two-dimensional.

Manifold learning methods attempt to uncover this type of structure.

---

# 18. t-SNE

t-SNE stands for t-distributed Stochastic Neighbor Embedding.

It is a nonlinear dimensionality reduction technique commonly used for visualizing high-dimensional data.

Its central idea is to preserve local neighbourhood relationships.

## 18.1 Why do we need t-SNE?

Imagine a dataset containing 500 features.

You want to understand whether observations form visible groups.

A two-dimensional t-SNE representation can help explore local similarities.

However, it is important to understand that a t-SNE plot is not a definitive proof of cluster structure.

## 18.2 How does t-SNE work?

At a high level:

1. Measure similarities between high-dimensional observations.
2. Represent those similarities using probability distributions.
3. Construct low-dimensional similarities.
4. Optimize the low-dimensional arrangement to make the distributions similar.

The optimization commonly minimizes a Kullback-Leibler divergence.

\[
KL(P\|Q)=
\sum_{i,j}p_{ij}
\log\left(\frac{p_{ij}}{q_{ij}}\right)
\]

Where:

- \(P\) represents high-dimensional similarities.
- \(Q\) represents low-dimensional similarities.

## 18.3 Understanding perplexity

Perplexity is an important t-SNE parameter.

It relates to the effective number of neighbours considered when constructing high-dimensional similarities.

It should be selected according to dataset size and structure.

Do not assume that a higher perplexity always produces a better representation.

## 18.4 t-SNE implementation

Create:

`04-PYTHON-CODE/25_tsne_visualization.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.preprocessing import StandardScaler
from sklearn.manifold import TSNE

digits = load_digits()

X = digits.data
y = digits.target

X_scaled = StandardScaler().fit_transform(X)

tsne = TSNE(
    n_components=2,
    perplexity=30,
    learning_rate="auto",
    init="pca",
    max_iter=1000,
    random_state=42
)

X_tsne = tsne.fit_transform(X_scaled)

plt.figure(figsize=(12, 8))

scatter = plt.scatter(
    X_tsne[:, 0],
    X_tsne[:, 1],
    c=y,
    cmap="tab10",
    s=12,
    alpha=0.8
)

plt.colorbar(scatter)

plt.title("t-SNE Visualization of Handwritten Digits")

plt.xlabel("t-SNE Dimension 1")

plt.ylabel("t-SNE Dimension 2")

plt.show()
```

## 18.5 Important t-SNE limitations

1. Global distances between separated groups are not reliably interpretable.
2. Different parameter settings can produce different plots.
3. Results may depend on initialization.
4. It is generally more suitable for visualization than as a general-purpose transformation for a predictive pipeline.
5. It can be computationally expensive.
6. It does not automatically produce a reusable out-of-sample transformation in the standard Scikit-Learn implementation.

Always investigate parameter sensitivity.

---

# 19. UMAP

UMAP stands for Uniform Manifold Approximation and Projection.

It is a nonlinear dimensionality reduction technique that combines ideas from manifold learning and topological data analysis.

It is widely used for high-dimensional data visualization and representation.

## 19.1 Why UMAP matters

UMAP can:

- Produce two-dimensional visualizations.
- Produce higher-dimensional embeddings.
- Capture local relationships.
- Support exploratory analysis.
- Be used before certain downstream algorithms.

Unlike standard Scikit-Learn t-SNE, the common UMAP implementation provides a reusable transformation for new observations after fitting.

## 19.2 Important parameters

### n_neighbors

Controls the neighbourhood size used to construct the manifold approximation.

Smaller values emphasize local structure.

Larger values generally incorporate more broader-scale structure.

### min_dist

Controls how tightly points can be packed together in the low-dimensional representation.

### n_components

Determines the number of output dimensions.

### metric

Defines how distances between observations are measured.

## 19.3 Installation

```bash
pip install umap-learn
```

## 19.4 UMAP implementation

```python
import matplotlib.pyplot as plt

import umap

from sklearn.datasets import load_digits
from sklearn.preprocessing import StandardScaler

digits = load_digits()

X = digits.data

y = digits.target

X_scaled = StandardScaler().fit_transform(X)

reducer = umap.UMAP(
    n_neighbors=15,
    min_dist=0.1,
    n_components=2,
    metric="euclidean",
    random_state=42
)

X_umap = reducer.fit_transform(X_scaled)

plt.figure(figsize=(12, 8))

scatter = plt.scatter(
    X_umap[:, 0],
    X_umap[:, 1],
    c=y,
    cmap="tab10",
    s=12
)

plt.colorbar(scatter)

plt.title("UMAP Visualization of Handwritten Digits")

plt.xlabel("UMAP Dimension 1")

plt.ylabel("UMAP Dimension 2")

plt.show()
```

## 19.5 UMAP parameter experimentation

Try:

```python
n_neighbors = 5
n_neighbors = 15
n_neighbors = 30
n_neighbors = 50
```

Then investigate:

```python
min_dist = 0.0
min_dist = 0.1
min_dist = 0.5
min_dist = 0.9
```

Document how the representation changes.

## 19.6 UMAP versus t-SNE

| Property | t-SNE | UMAP |
|---|---|---|
| Nonlinear | Yes | Yes |
| Local structure | Strong emphasis | Strong emphasis |
| Global structure | Limited interpretability | Can retain more broader structure, but not guaranteed |
| Reusable transform | Not in standard sklearn TSNE | Yes |
| Higher-dimensional output | Supported | Supported |
| Main use | Visualization | Visualization and representation |

Neither algorithm guarantees that visual separation represents true, meaningful categories.

---

# 20. ISOMAP

Isomap stands for Isometric Mapping.

It is a nonlinear dimensionality reduction technique that attempts to preserve geodesic distances along a manifold.

## 20.1 Euclidean distance versus geodesic distance

Euclidean distance measures the straight-line distance between two points.

Geodesic distance measures distance along a curved surface or manifold.

Imagine two points on a rolled sheet.

Their straight-line distance through the surrounding space may be small.

However, the distance along the sheet may be much larger.

Isomap attempts to preserve the manifold distance.

## 20.2 Isomap implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_swiss_roll
from sklearn.manifold import Isomap

X, color = make_swiss_roll(
    n_samples=1500,
    noise=0.05,
    random_state=42
)

isomap = Isomap(
    n_neighbors=10,
    n_components=2
)

X_isomap = isomap.fit_transform(X)

plt.figure(figsize=(10, 7))

plt.scatter(
    X_isomap[:, 0],
    X_isomap[:, 1],
    c=color,
    cmap="Spectral",
    s=10
)

plt.title("Isomap Representation")

plt.xlabel("Dimension 1")

plt.ylabel("Dimension 2")

plt.show()
```

## 20.3 Isomap limitations

- Sensitive to neighbourhood selection.
- Sensitive to disconnected neighbourhood graphs.
- Can be expensive for large datasets.
- May struggle with noise and complicated manifold structures.

---

# 21. LOCALLY LINEAR EMBEDDING

Locally Linear Embedding (LLE) is another manifold learning technique.

It attempts to preserve local reconstruction relationships.

The underlying intuition is that small neighbourhoods on a manifold can often be approximated linearly.

## 21.1 LLE workflow

1. Find nearest neighbours.
2. Calculate local reconstruction weights.
3. Construct a lower-dimensional representation.
4. Preserve the local reconstruction relationships.

## 21.2 LLE implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_swiss_roll
from sklearn.manifold import LocallyLinearEmbedding

X, color = make_swiss_roll(
    n_samples=1200,
    noise=0.05,
    random_state=42
)

lle = LocallyLinearEmbedding(
    n_neighbors=12,
    n_components=2,
    method="standard",
    random_state=42
)

X_lle = lle.fit_transform(X)

plt.figure(figsize=(10, 7))

plt.scatter(
    X_lle[:, 0],
    X_lle[:, 1],
    c=color,
    cmap="Spectral",
    s=10
)

plt.title("Locally Linear Embedding")

plt.show()
```

---

# 22. MULTIDIMENSIONAL SCALING

Multidimensional Scaling (MDS) attempts to represent observations in a lower-dimensional space while preserving pairwise distances as much as possible.

It is useful when we have a distance or dissimilarity matrix.

## 22.1 Main idea

Suppose we have similarities between five cities.

We want to represent these cities in a two-dimensional map.

MDS tries to position the cities so that their distances approximate the original dissimilarities.

## 22.2 Implementation

```python
import matplotlib.pyplot as plt

from sklearn.manifold import MDS
from sklearn.metrics import pairwise_distances
from sklearn.datasets import make_blobs

X, _ = make_blobs(
    n_samples=100,
    centers=4,
    random_state=42
)

distances = pairwise_distances(
    X,
    metric="euclidean"
)

mds = MDS(
    n_components=2,
    dissimilarity="precomputed",
    random_state=42,
    normalized_stress="auto"
)

X_mds = mds.fit_transform(distances)

plt.figure(figsize=(10, 7))

plt.scatter(
    X_mds[:, 0],
    X_mds[:, 1]
)

plt.title("Multidimensional Scaling")

plt.xlabel("Dimension 1")

plt.ylabel("Dimension 2")

plt.show()

print("Stress:", mds.stress_)
```

The stress value measures how well the low-dimensional representation preserves the specified dissimilarities under the chosen MDS formulation.

---

# PART VI — OTHER REPRESENTATION METHODS

# 23. RANDOM PROJECTION

Random projection reduces dimensionality by projecting observations onto a randomly generated lower-dimensional space.

It is based on the idea that pairwise distances can often be approximately preserved using fewer dimensions.

The Johnson-Lindenstrauss lemma provides theoretical support for this approach.

## 23.1 Why use random projection?

Advantages include:

- Computational efficiency.
- Simplicity.
- Useful dimensionality reduction for large datasets.
- Avoiding expensive eigenvalue calculations.

## 23.2 Implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.random_projection import GaussianRandomProjection

digits = load_digits()

X = digits.data

rp = GaussianRandomProjection(
    n_components=20,
    random_state=42
)

X_projected = rp.fit_transform(X)

print("Original:", X.shape)

print("Projected:", X_projected.shape)
```

Random projection does not explicitly optimize explained variance like PCA.

It provides an alternative based on approximate distance preservation.

---

# 24. REPRESENTATION LEARNING

We now arrive at an important connection to modern AI.

Traditional dimensionality reduction uses predefined mathematical transformations or neighbourhood-preservation objectives.

Representation learning attempts to learn useful representations from data.

A representation is a numerical description of an observation.

For example:

An image may contain millions of pixel values.

A learned representation may encode meaningful patterns such as:

- Edges.
- Textures.
- Shapes.
- Objects.
- Semantic information.

A text document may be represented by a dense numerical embedding.

These representations can be used by downstream machine learning systems.

## 24.1 Traditional feature engineering versus representation learning

| Traditional feature engineering | Representation learning |
|---|---|
| Humans design features | Models learn representations |
| Domain knowledge is central | Data and objectives guide learning |
| Often interpretable | Can be difficult to interpret |
| Manual transformations | Learned transformations |
| Examples: ratios and statistical features | Examples: neural embeddings |

---

# 25. AUTOENCODERS

An autoencoder is a neural network trained to reconstruct its input.

It contains two main parts:

1. Encoder.
2. Decoder.

The encoder maps the input to a latent representation.

The decoder attempts to reconstruct the original input from that representation.

## 25.1 Architecture

```mermaid
flowchart LR
    A[Original Input] --> B[Encoder]
    B --> C[Latent Representation]
    C --> D[Decoder]
    D --> E[Reconstructed Input]
    E --> F[Reconstruction Loss]
    A --> F
```

## 25.2 Mathematical formulation

Let the input be:

\[
x\in\mathbb{R}^{d}
\]

The encoder produces:

\[
z=f_{\theta}(x)
\]

The decoder reconstructs:

\[
\hat{x}=g_{\phi}(z)
\]

The training objective may minimize mean squared error:

\[
L(x,\hat{x})=
\frac{1}{d}
\sum_{i=1}^{d}
(x_i-\hat{x}_i)^2
\]

The encoder learns a lower-dimensional representation.

## 25.3 Why are autoencoders important?

They connect dimensionality reduction with deep learning.

Applications include:

- Image compression.
- Denoising.
- Anomaly detection.
- Feature learning.
- Data representation.
- Generative modelling.

## 25.4 Simple autoencoder using PyTorch

Installation:

```bash
pip install torch torchvision
```

Create:

`04-PYTHON-CODE/32_autoencoder_basics.py`

```python
import torch
import torch.nn as nn

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

# Load data
digits = load_digits()

X = digits.data

scaler = MinMaxScaler()

X = scaler.fit_transform(X)

X_train, X_test = train_test_split(
    X,
    test_size=0.2,
    random_state=42
)

X_train = torch.tensor(
    X_train,
    dtype=torch.float32
)

X_test = torch.tensor(
    X_test,
    dtype=torch.float32
)

# Define autoencoder
class Autoencoder(nn.Module):

    def __init__(self):

        super().__init__()

        self.encoder = nn.Sequential(
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 8)
        )

        self.decoder = nn.Sequential(
            nn.Linear(8, 32),
            nn.ReLU(),
            nn.Linear(32, 64),
            nn.Sigmoid()
        )

    def forward(self, x):

        z = self.encoder(x)

        reconstructed = self.decoder(z)

        return reconstructed


model = Autoencoder()

criterion = nn.MSELoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

# Training
epochs = 50

for epoch in range(epochs):

    model.train()

    optimizer.zero_grad()

    reconstructed = model(X_train)

    loss = criterion(
        reconstructed,
        X_train
    )

    loss.backward()

    optimizer.step()

    if (epoch + 1) % 10 == 0:

        print(
            f"Epoch {epoch + 1}/{epochs} "
            f"Loss: {loss.item():.6f}"
        )

# Evaluation
model.eval()

with torch.no_grad():

    reconstructed = model(X_test)

    test_loss = criterion(
        reconstructed,
        X_test
    )

print("Test Reconstruction Loss:", test_loss.item())

# Extract representations
with torch.no_grad():

    embeddings = model.encoder(X_test)

print("Latent representation:", embeddings.shape)
```

## 25.5 Understanding the autoencoder

The original input contains 64 features.

The encoder reduces it to 8 dimensions.

The decoder reconstructs the original 64-dimensional representation.

We train the network by minimizing reconstruction error.

This is a simple introductory autoencoder, not a production-ready generative model.

---

# 26. VARIATIONAL AUTOENCODERS

A Variational Autoencoder (VAE) is a probabilistic generative model.

Unlike a basic autoencoder, which typically maps each observation to a deterministic latent vector, a VAE learns parameters of a probability distribution in latent space.

It commonly learns:

- Mean vector.
- Log variance vector.

A latent vector is then sampled from the learned distribution.

## 26.1 VAE architecture

```mermaid
flowchart LR
    A[Input] --> B[Encoder]
    B --> C[Mean and Variance]
    C --> D[Latent Sampling]
    D --> E[Decoder]
    E --> F[Reconstructed Data]
    F --> G[Reconstruction Loss]
    C --> H[KL Divergence]
    G --> I[Total Loss]
    H --> I
```

## 26.2 VAE objective

A common VAE objective includes:

\[
L=
L_{reconstruction}
+
\beta D_{KL}
\]

Where:

- Reconstruction loss measures how well the model reconstructs observations.
- KL divergence regularizes the approximate latent distribution.
- \(\beta\) controls the strength of the regularization in a beta-VAE formulation.

VAEs connect representation learning to generative modelling.

We will study generative architectures in greater depth during our deep learning specialization.

---

# PART VII — EMBEDDINGS AND MODERN AI

# 27. WHAT IS AN EMBEDDING?

An embedding is a numerical vector representing an object.

The object could be:

- A word.
- A sentence.
- A document.
- An image.
- An audio segment.
- A user.
- A product.

For example:

```python
embedding = [
    0.21,
    -0.14,
    0.73,
    0.09,
    -0.42
]
```

This is a simplified five-dimensional vector.

Real embedding models often produce vectors with hundreds or thousands of dimensions.

## 27.1 Why embeddings matter

Embeddings allow computers to represent complex information numerically.

They can support:

- Similarity search.
- Classification.
- Clustering.
- Recommendation.
- Information retrieval.
- Semantic search.
- Retrieval-Augmented Generation.

## 27.2 Semantic similarity

Suppose we have three sentences:

1. A dog is playing in a garden.
2. A puppy is running outside.
3. A database stores customer records.

An embedding model may place the first two sentences relatively close together in vector space.

The third may be further away.

This depends on the embedding model and the meaning represented by its training.

## 27.3 Cosine similarity

Cosine similarity is commonly used to compare vector directions.

\[
cos(\theta)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

Where:

- \(A\) = first embedding.
- \(B\) = second embedding.
- \(A\cdot B\) = dot product.
- \(\|A\|\) and \(\|B\|\) = vector magnitudes.

Python:

```python
import numpy as np

def cosine_similarity(a, b):

    dot = np.dot(a, b)

    norm_a = np.linalg.norm(a)

    norm_b = np.linalg.norm(b)

    return dot / (norm_a * norm_b)


vector_a = np.array([1, 2, 3])

vector_b = np.array([2, 4, 6])

similarity = cosine_similarity(
    vector_a,
    vector_b
)

print("Cosine Similarity:", similarity)
```

The vectors point in the same direction, so their cosine similarity is 1.

---

# 28. DIMENSIONALITY REDUCTION IN LLMs

Large Language Models use learned representations to process language.

Tokens are converted into numerical representations.

These representations are transformed through neural network layers.

The internal representation contains information useful for predicting subsequent tokens and performing other model tasks.

A simplified conceptual flow:

```text
TEXT
 |
 v
TOKENIZATION
 |
 v
TOKEN EMBEDDINGS
 |
 v
TRANSFORMER LAYERS
 |
 v
CONTEXTUAL REPRESENTATIONS
 |
 v
OUTPUT PREDICTION
```

Important:

The internal representations of an LLM are not simply PCA outputs.

They are learned through neural network training.

PCA, UMAP and related techniques can be applied afterwards to inspect or visualize embeddings.

---

# 29. DIMENSIONALITY REDUCTION IN RAG

This is where our previous lessons become connected to modern AI engineering.

RAG stands for Retrieval-Augmented Generation.

A RAG system retrieves relevant information from an external knowledge source and provides that information to a language model.

A simplified architecture:

```mermaid
flowchart TD
    A[Documents] --> B[Document Processing]
    B --> C[Chunking]
    C --> D[Embedding Model]
    D --> E[High-Dimensional Vectors]
    E --> F[Vector Database]
    G[User Query] --> H[Query Embedding]
    H --> I[Vector Search]
    F --> I
    I --> J[Relevant Context]
    J --> K[LLM]
    K --> L[Generated Answer]
```

## 29.1 Where does dimensionality reduction fit?

Potential applications include:

1. Visualizing document embeddings.
2. Discovering document clusters.
3. Investigating embedding distributions.
4. Detecting unusual document representations.
5. Exploring redundancy.
6. Analysing semantic neighbourhoods.
7. Experimenting with compressed vector representations.

## 29.2 Important production warning

Do not automatically reduce every RAG embedding to two or three dimensions.

A two-dimensional visualization is useful for exploration, but it generally discards information required for semantic retrieval.

Likewise, reducing embeddings before vector search can change retrieval quality.

If compression is needed, it must be tested against the original representation using retrieval metrics such as:

- Recall@K.
- Precision@K.
- Mean Reciprocal Rank.
- Normalized Discounted Cumulative Gain.

Our objective is not merely to reduce dimensions.

It is to preserve the information needed by the downstream system.

---

# PART VIII — ENGINEERING APPLICATIONS

# 30. DIMENSIONALITY REDUCTION BEFORE CLUSTERING

In Lesson 11, we studied:

- DBSCAN.
- Hierarchical clustering.
- Gaussian Mixture Models.
- Isolation Forest.
- Local Outlier Factor.

Now we can investigate whether dimensionality reduction helps these algorithms.

Example:

```text
ORIGINAL DATA

500 FEATURES

     |
     v

PCA

     |
     v

30 COMPONENTS

     |
     v

CLUSTERING

     |
     v

CLUSTER EVALUATION
```

However, dimensionality reduction can remove information relevant to clustering.

Always compare against a suitable baseline.

## 30.1 Example

```python
from sklearn.datasets import load_digits
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

digits = load_digits()

X = digits.data

X_scaled = StandardScaler().fit_transform(X)

pca = PCA(
    n_components=20
)

X_reduced = pca.fit_transform(X_scaled)

model = KMeans(
    n_clusters=10,
    random_state=42,
    n_init=10
)

labels = model.fit_predict(X_reduced)

score = silhouette_score(
    X_reduced,
    labels
)

print("Reduced Shape:", X_reduced.shape)

print("Silhouette Score:", score)
```

---

# 31. DIMENSIONALITY REDUCTION BEFORE CLASSIFICATION

PCA can sometimes reduce the number of inputs required by a classification model.

However, PCA is unsupervised.

It does not necessarily preserve the directions that best separate the target classes.

Therefore, compare:

- Model trained on original features.
- Model trained on PCA features.
- Model trained on selected features.

Use a proper training and testing procedure.

Example:

```python
from sklearn.datasets import load_breast_cancer
from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data = load_breast_cancer()

X = data.data

y = data.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("pca", PCA(n_components=10)),
    ("classifier", LogisticRegression(max_iter=2000))
])

pipeline.fit(X_train, y_train)

predictions = pipeline.predict(X_test)

print(
    "Accuracy:",
    accuracy_score(y_test, predictions)
)
```

Notice that preprocessing and PCA are fitted inside the training pipeline.

This prevents information from the test set from leaking into the fitted transformations.

---

# 32. DIMENSIONALITY REDUCTION IN COMPUTER VISION

Images contain many pixel values.

For example:

A grayscale image with dimensions 100 × 100 contains 10,000 pixel values.

An RGB image with the same dimensions contains 30,000 values.

Dimensionality reduction can help:

- Compress images.
- Visualize image datasets.
- Explore image similarity.
- Analyse learned visual representations.
- Support downstream models.

PCA can be applied to flattened images.

Deep learning models can learn more complex image representations.

---

# 33. DIMENSIONALITY REDUCTION IN NLP

Natural Language Processing systems transform text into numerical representations.

Traditional NLP approaches include:

- Bag of Words.
- TF-IDF.
- Latent Semantic Analysis.

Latent Semantic Analysis often uses Truncated SVD on a document-term matrix.

Modern approaches use learned embeddings from neural networks.

A simplified pipeline:

```text
DOCUMENTS
    |
    v
TEXT CLEANING
    |
    v
TOKENIZATION
    |
    v
TF-IDF REPRESENTATION
    |
    v
TRUNCATED SVD
    |
    v
LOWER-DIMENSIONAL DOCUMENT REPRESENTATION
    |
    v
CLUSTERING / SEARCH / ANALYSIS
```

---

# PART IX — EVALUATION AND ENGINEERING BEST PRACTICES

# 34. HOW DO WE EVALUATE DIMENSIONALITY REDUCTION?

There is no single evaluation metric suitable for every dimensionality reduction algorithm.

The evaluation depends on the objective.

## 34.1 Explained variance

For PCA, explained variance indicates the proportion of variance captured by retained components.

It is useful for assessing variance preservation.

It does not prove that the representation preserves predictive or semantic information.

## 34.2 Reconstruction error

Useful for methods that reconstruct the original input.

\[
MSE=
\frac{1}{n}
\sum_{i=1}^{n}(x_i-\hat{x}_i)^2
\]

## 34.3 Trustworthiness

Trustworthiness measures whether local neighbours in the low-dimensional representation were also neighbours in the original space.

It is useful for evaluating neighbourhood preservation.

## 34.4 Downstream performance

Sometimes the most important test is whether the reduced representation supports the intended task.

For example:

- Classification F1 score.
- Clustering quality.
- Retrieval Recall@K.
- Reconstruction quality.
- Runtime.
- Memory consumption.

## 34.5 Visual inspection

Visual inspection is useful, but a visually attractive plot is not automatically a scientifically meaningful representation.

---

# 35. DATA LEAKAGE

This is an important engineering issue.

Suppose you have training and testing datasets.

You should not fit PCA using the complete dataset before splitting.

Why?

Because PCA would use information from the test distribution when calculating its transformation.

This can lead to data leakage.

Correct procedure:

```text
COMPLETE DATASET
       |
       v
TRAIN / TEST SPLIT
       |
       +----------------+
       |                |
       v                v
TRAINING DATA       TEST DATA
       |
       v
FIT SCALER
       |
       v
FIT PCA
       |
       v
TRAIN MODEL
       |
       v
TRANSFORM TEST USING
FITTED SCALER AND PCA
       |
       v
EVALUATE
```

Using Scikit-Learn pipelines helps enforce the correct order.

---

# 36. PERFORMANCE AND COMPUTATIONAL COMPLEXITY

Different algorithms have different computational costs.

| Algorithm | General computational considerations |
|---|---|
| PCA | Often efficient through SVD |
| Truncated SVD | Useful for sparse matrices |
| Incremental PCA | Processes batches |
| Kernel PCA | Kernel matrix can be expensive |
| t-SNE | Neighbourhood construction and optimization costs |
| UMAP | Graph construction and optimization |
| Isomap | Neighbourhood graph and shortest paths |
| LLE | Neighbourhood reconstruction and eigenproblems |
| Random Projection | Generally computationally efficient |
| Autoencoders | Training cost depends on network and data |

Do not select an algorithm only because it is popular.

Consider:

- Dataset size.
- Number of features.
- Sparsity.
- Memory.
- Runtime.
- Required output dimensions.
- Preservation objective.
- Downstream application.

---

# PART X — PRACTICAL PYTHON ENGINEERING LABORATORIES

# 37. LABORATORY 01 — PCA FUNDAMENTALS

**Objective:** Reduce a dataset to two principal components.

Tasks:

1. Load a dataset.
2. Inspect feature dimensions.
3. Standardize features.
4. Fit PCA.
5. Transform observations.
6. Calculate explained variance.
7. Visualize the result.
8. Explain the information retained.

Expected output:

- Reduced feature matrix.
- Explained variance.
- Two-dimensional visualization.

# 38. LABORATORY 02 — PCA FROM SCRATCH

**Objective:** Implement PCA without Scikit-Learn's PCA class.

Tasks:

1. Center data.
2. Calculate covariance.
3. Calculate eigenvalues.
4. Calculate eigenvectors.
5. Sort components.
6. Select components.
7. Transform observations.
8. Calculate explained variance.

Expected output:

A working NumPy implementation.

# 39. LABORATORY 03 — EXPLAINED VARIANCE

**Objective:** Investigate component selection.

Experiment with:

- 2 components.
- 5 components.
- 10 components.
- 20 components.
- 30 components.

Record:

| Components | Explained Variance | Reconstruction Error |
|---:|---:|---:|
| 2 | Record result | Record result |
| 5 | Record result | Record result |
| 10 | Record result | Record result |
| 20 | Record result | Record result |
| 30 | Record result | Record result |

# 40. LABORATORY 04 — IMAGE COMPRESSION

**Objective:** Use PCA to compress image data.

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

digits = load_digits()

image = digits.images[0]

X = digits.data

pca = PCA(
    n_components=20
)

X_reduced = pca.fit_transform(X)

X_reconstructed = pca.inverse_transform(
    X_reduced
)

fig, axes = plt.subplots(1, 2, figsize=(9, 4))

axes[0].imshow(image, cmap="gray")

axes[0].set_title("Original Image")

axes[1].imshow(
    X_reconstructed[0].reshape(8, 8),
    cmap="gray"
)

axes[1].set_title("Reconstructed Image")

plt.show()
```

Observe how dimensionality reduction affects image reconstruction.

# 41. LABORATORY 05 — INCREMENTAL PCA

**Objective:** Process data using batches.

Tasks:

1. Load a large dataset or construct a sufficiently large synthetic dataset.
2. Divide observations into batches.
3. Fit Incremental PCA.
4. Transform observations.
5. Compare explained variance.
6. Compare memory requirements where possible.

# 42. LABORATORY 06 — KERNEL PCA

**Objective:** Investigate nonlinear feature structures.

Tasks:

1. Generate nonlinear data.
2. Standardize features.
3. Apply linear PCA.
4. Apply RBF Kernel PCA.
5. Visualize both representations.
6. Compare the results.
7. Explain limitations.

# 43. LABORATORY 07 — t-SNE

**Objective:** Visualize a high-dimensional dataset.

Tasks:

1. Load handwritten digits.
2. Standardize data.
3. Apply t-SNE.
4. Experiment with perplexity.
5. Change random initialization.
6. Compare visualizations.
7. Explain why visual distances should be interpreted carefully.

# 44. LABORATORY 08 — UMAP

**Objective:** Explore nonlinear representation.

Tasks:

1. Install UMAP.
2. Load the digits dataset.
3. Apply UMAP.
4. Experiment with n_neighbors.
5. Experiment with min_dist.
6. Compare two-dimensional and higher-dimensional representations.
7. Investigate transformation of new observations.

# 45. LABORATORY 09 — ISOMAP

**Objective:** Investigate manifold structure.

Tasks:

1. Generate a Swiss roll.
2. Visualize the original data.
3. Apply Isomap.
4. Experiment with neighbour counts.
5. Visualize the reduced data.
6. Interpret geodesic structure.

# 46. LABORATORY 10 — LLE

**Objective:** Understand local reconstruction relationships.

Tasks:

1. Generate nonlinear data.
2. Apply LLE.
3. Experiment with neighbour count.
4. Compare representations.
5. Document failures and limitations.

# 47. LABORATORY 11 — RANDOM PROJECTION

**Objective:** Investigate computationally efficient reduction.

Tasks:

1. Generate high-dimensional data.
2. Apply Gaussian random projection.
3. Calculate pairwise distances before reduction.
4. Calculate pairwise distances after reduction.
5. Compare distance distortion.
6. Investigate different target dimensions.

# 48. LABORATORY 12 — ALGORITHM COMPARISON

**Objective:** Compare multiple dimensionality reduction methods.

Algorithms:

- PCA.
- Kernel PCA.
- t-SNE.
- UMAP.
- Isomap.
- LLE.
- Random Projection.

Record:

| Algorithm | Output Dimensions | Runtime | Evaluation | Observations |
|---|---:|---:|---|---|
| PCA | 2 | Measure | Variance | Record |
| Kernel PCA | 2 | Measure | Reconstruction if available | Record |
| t-SNE | 2 | Measure | Trustworthiness | Record |
| UMAP | 2 | Measure | Trustworthiness | Record |
| Isomap | 2 | Measure | Trustworthiness | Record |
| LLE | 2 | Measure | Trustworthiness | Record |
| Random Projection | 2 | Measure | Distance distortion | Record |

Use the same dataset and a clearly documented preprocessing procedure.

Do not assume that all evaluation measures are interchangeable.

---

# PART XI — FOUR ENGINEERING PROJECTS

# 49. PROJECT 01 — IMAGE COMPRESSION ENGINE

## Objective

Develop a Python application that compresses image representations using PCA.

### Requirements

- Load image datasets.
- Convert images into numerical matrices.
- Apply PCA.
- Reconstruct images.
- Compare component counts.
- Calculate reconstruction error.
- Visualize original and reconstructed images.

### Deliverables

```text
PROJECT_01/
|
+-- data/
+-- src/
|   +-- image_loader.py
|   +-- pca_compression.py
|   +-- reconstruction.py
|   +-- visualization.py
|
+-- results/
+-- reports/
+-- README.md
```

### Evaluation

Explain:

- How many components were retained?
- What was the reconstruction error?
- How did quality change?
- What was the compression trade-off?

# 50. PROJECT 02 — HIGH-DIMENSIONAL CUSTOMER VISUALIZATION

## Objective

Explore a dataset with many customer features.

### Requirements

1. Load customer data.
2. Clean missing values.
3. Encode categorical features appropriately.
4. Scale numerical features.
5. Apply PCA.
6. Apply UMAP.
7. Apply t-SNE.
8. Compare visualizations.
9. Investigate clustering.
10. Document limitations.

### Deliverables

- Python scripts.
- Visualization images.
- Parameter experiments.
- Technical report.

# 51. PROJECT 03 — TEXT EMBEDDING VISUALIZATION

## Objective

Explore how documents are represented in vector space.

### Requirements

1. Prepare a small document collection.
2. Generate TF-IDF vectors.
3. Apply Truncated SVD.
4. Visualize document representations.
5. Compare document similarities.
6. Investigate document groups.
7. Explain the limitations of the representations.

Optional extension:

Generate neural text embeddings using a suitable embedding model and compare their neighbourhood structure.

### Important

Do not confuse TF-IDF features with contextual neural embeddings.

They represent text using different approaches.

# 52. PROJECT 04 — UNSUPERVISED REPRESENTATION PIPELINE

## Objective

Build a complete pipeline connecting dimensionality reduction and clustering.

### Architecture

```mermaid
flowchart TD
    A[Raw Dataset] --> B[Data Cleaning]
    B --> C[Feature Engineering]
    C --> D[Feature Scaling]
    D --> E[Dimensionality Reduction]
    E --> F[Clustering]
    F --> G[Cluster Evaluation]
    G --> H[Visualization]
    H --> I[Technical Report]
```

### Required algorithms

- PCA.
- DBSCAN.
- Gaussian Mixture Models.
- UMAP.

### Deliverables

1. Complete Python implementation.
2. Reproducible experiments.
3. Comparison tables.
4. Visualizations.
5. Engineering report.
6. GitHub documentation.

---

# PART XII — ADVANCED ENGINEERING CHALLENGES

# 53. CHALLENGE 01 — INFORMATION PRESERVATION

Investigate whether retaining 95% explained variance is sufficient for a classification task.

Compare:

- Original features.
- PCA with 95% explained variance.
- PCA with 90% explained variance.
- PCA with a fixed number of components.

Report:

- Accuracy.
- Precision.
- Recall.
- F1 score.
- Training time.

Explain why variance preservation and predictive performance are not identical.

# 54. CHALLENGE 02 — NEIGHBOURHOOD PRESERVATION

Compare t-SNE and UMAP.

Use:

- Same dataset.
- Same original feature representation.
- Same target dimension.
- Documented parameters.

Calculate trustworthiness.

Explain which local relationships are preserved and what information is lost.

# 55. CHALLENGE 03 — REPRODUCIBILITY

Run the same dimensionality reduction algorithm multiple times.

Change random seeds where applicable.

Record:

- Runtime.
- Output differences.
- Evaluation metrics.
- Parameter sensitivity.

Explain why reproducibility matters in scientific machine learning.

# 56. CHALLENGE 04 — REPRESENTATION QUALITY

Train a basic autoencoder.

Extract latent representations.

Compare them with PCA representations.

Investigate:

- Latent dimensions.
- Reconstruction error.
- Training time.
- Downstream clustering.
- Representation stability.

Do not conclude that one method is universally better based on a single dataset.

---

# PART XIII — COMMON MISTAKES

# 57. MISTAKES TO AVOID

1. Assuming PCA always improves model performance.
2. Forgetting feature scaling when features have incompatible scales.
3. Confusing feature selection with feature extraction.
4. Assuming explained variance represents all useful information.
5. Treating t-SNE distances as reliable global distances.
6. Assuming UMAP always reveals true clusters.
7. Using too few components without investigating information loss.
8. Fitting PCA before splitting training and test data.
9. Ignoring sparse matrix structure.
10. Using Kernel PCA without considering computational cost.
11. Ignoring random initialization.
12. Comparing algorithms without consistent preprocessing.
13. Assuming autoencoders always learn useful representations.
14. Treating a visually attractive embedding as proof of model quality.
15. Reducing RAG embeddings without evaluating retrieval quality.
16. Ignoring reconstruction quality.
17. Forgetting to document hyperparameters.
18. Using labels during an unsupervised experiment without explaining the role of those labels.
19. Ignoring out-of-sample transformation requirements.
20. Confusing dimensionality reduction with data compression in every context.

---

# PART XIV — FINAL EXAMINATION

# 58. SECTION A — CONCEPTUAL QUESTIONS

1. What is dimensionality reduction?
2. Why is dimensionality reduction important?
3. Explain the curse of dimensionality.
4. What is a feature?
5. Explain feature selection.
6. Explain feature extraction.
7. What is the difference between linear and nonlinear dimensionality reduction?
8. What is PCA?
9. What is a principal component?
10. Why do we center data?
11. What is a covariance matrix?
12. What is an eigenvector?
13. What is an eigenvalue?
14. What is explained variance?
15. What is cumulative explained variance?
16. What is SVD?
17. What is Incremental PCA?
18. What is Kernel PCA?
19. What is t-SNE?
20. What is UMAP?
21. What is a manifold?
22. What is geodesic distance?
23. What is Isomap?
24. What is LLE?
25. What is multidimensional scaling?
26. What is random projection?
27. What is representation learning?
28. What is an autoencoder?
29. What is a latent representation?
30. What is an embedding?

# 59. SECTION B — MATHEMATICAL QUESTIONS

1. Write the mathematical form of a dataset matrix.
2. Derive the mean-centering formula.
3. Write the standardization equation.
4. Explain the covariance matrix.
5. Write the eigenvalue equation.
6. Calculate explained variance.
7. Calculate cumulative explained variance.
8. Explain the PCA projection formula.
9. Write the SVD decomposition.
10. Explain the relationship between PCA and SVD.
11. Explain the RBF kernel.
12. Explain the t-SNE KL divergence objective.
13. Explain the concept of geodesic distance.
14. Write the cosine similarity formula.
15. Write the autoencoder reconstruction objective.

# 60. SECTION C — PYTHON QUESTIONS

1. Load the digits dataset.
2. Standardize the features.
3. Apply PCA.
4. Plot cumulative explained variance.
5. Implement PCA from scratch.
6. Calculate eigenvalues and eigenvectors.
7. Apply SVD.
8. Implement Incremental PCA.
9. Apply Kernel PCA.
10. Implement t-SNE.
11. Implement UMAP.
12. Apply Isomap.
13. Apply LLE.
14. Implement random projection.
15. Train a simple autoencoder.
16. Extract latent representations.
17. Compare two-dimensional visualizations.
18. Evaluate neighbourhood preservation.
19. Build a dimensionality reduction pipeline.
20. Save experimental results.

# 61. SECTION D — ENGINEERING THINKING

### Question 1

You have a dataset containing 2,000 features.

What factors would you investigate before selecting a dimensionality reduction algorithm?

### Question 2

Your PCA model retains 95% of the variance but classification accuracy decreases.

Why might this happen?

### Question 3

Your t-SNE visualization shows five separate groups.

Can you conclude that the original dataset contains five genuine clusters?

Explain.

### Question 4

You have 10 million observations.

Would ordinary PCA always be your first choice?

Discuss Incremental PCA, sampling and computational constraints.

### Question 5

You are building a RAG application using high-dimensional text embeddings.

Would you immediately reduce all embeddings to two dimensions before storing them?

Explain the difference between visualization and production retrieval.

### Question 6

A basic autoencoder produces a low reconstruction error but poor downstream classification.

What could explain this?

---

# PART XV — LESSON COMPLETION CHECKLIST

# 62. YOUR LEARNING CHECKLIST

## Foundations

- [ ] Understand dimensionality reduction.
- [ ] Understand high-dimensional data.
- [ ] Understand the curse of dimensionality.
- [ ] Distinguish feature selection and feature extraction.
- [ ] Understand linear and nonlinear methods.

## PCA

- [ ] Understand mean centering.
- [ ] Understand standardization.
- [ ] Understand covariance.
- [ ] Understand eigenvalues.
- [ ] Understand eigenvectors.
- [ ] Calculate explained variance.
- [ ] Implement PCA from scratch.
- [ ] Implement PCA using Scikit-Learn.
- [ ] Understand reconstruction.

## Advanced methods

- [ ] Understand SVD.
- [ ] Understand Truncated SVD.
- [ ] Understand Incremental PCA.
- [ ] Understand Kernel PCA.
- [ ] Understand t-SNE.
- [ ] Understand UMAP.
- [ ] Understand Isomap.
- [ ] Understand LLE.
- [ ] Understand MDS.
- [ ] Understand Random Projection.

## Representation learning

- [ ] Understand embeddings.
- [ ] Understand latent spaces.
- [ ] Understand autoencoders.
- [ ] Understand variational autoencoders.
- [ ] Understand representation learning.
- [ ] Connect representations to LLMs.
- [ ] Connect representations to RAG.

## Engineering

- [ ] Complete all 12 laboratories.
- [ ] Complete Project 01.
- [ ] Complete Project 02.
- [ ] Complete Project 03.
- [ ] Complete Project 04.
- [ ] Document experiments.
- [ ] Complete the final examination.
- [ ] Push completed work to GitHub.

---

# PART XVI — FINAL ENGINEERING SUMMARY

# 63. WHAT HAVE WE LEARNED?

In this lesson, we moved from basic dimensionality reduction toward advanced representation learning.

We studied several mathematical and computational techniques.

| Technique | Main purpose |
|---|---|
| PCA | Capture major linear variance directions |
| SVD | Decompose matrices |
| Truncated SVD | Produce lower-rank representations |
| Incremental PCA | Process data in batches |
| Kernel PCA | Capture nonlinear relationships |
| t-SNE | Visualize local neighbourhood structure |
| UMAP | Learn nonlinear low-dimensional representations |
| Isomap | Preserve manifold geodesic relationships |
| LLE | Preserve local reconstruction relationships |
| MDS | Preserve pairwise dissimilarities |
| Random Projection | Reduce dimensions efficiently |
| Autoencoders | Learn representations through reconstruction |
| VAEs | Learn probabilistic latent representations |

## 63.1 The bigger picture

We have now established an important connection:

```text
PYTHON
   |
   v
DATA PROCESSING
   |
   v
MATHEMATICS
   |
   v
MACHINE LEARNING
   |
   v
DIMENSIONALITY REDUCTION
   |
   v
REPRESENTATION LEARNING
   |
   v
DEEP LEARNING
   |
   v
EMBEDDINGS
   |
   v
LLMs
   |
   v
RAG SYSTEMS
   |
   v
INTELLIGENT AI APPLICATIONS
```

These are connected disciplines, but each has its own methods and engineering requirements.

Understanding these connections will help us build more sophisticated AI systems.

---

# 64. WHAT COMES NEXT?

## LESSON 13 — ADVANCED FEATURE ENGINEERING AND FEATURE SELECTION

Our next lesson will focus on transforming raw data into more informative features and identifying which features contribute useful information to a machine learning task.

We will investigate:

1. Advanced feature engineering.
2. Feature selection strategies.
3. Filter methods.
4. Wrapper methods.
5. Embedded methods.
6. Mutual information.
7. Recursive Feature Elimination.
8. L1 regularization for feature selection.
9. Feature importance.
10. Permutation importance.
11. Feature interaction.
12. Polynomial features.
13. Handling categorical features.
14. Feature selection with pipelines.
15. Preventing data leakage.
16. Comparing feature selection and dimensionality reduction.
17. End-to-end feature engineering projects.

This will connect our work from Lessons 3, 12 and earlier supervised learning lessons.

---

# FINAL MESSAGE

Remember something important:

**Reducing the number of dimensions is not the same as preserving useful information.**

A successful machine learning engineer must understand what information is retained, what information is discarded and whether the resulting representation is suitable for the intended task.

Do not focus only on producing beautiful graphs.

Focus on the mathematics, the assumptions, the experiments and the engineering decisions behind those graphs.

We are not simply learning Python libraries.

We are learning how to design intelligent systems.

<p align="center">

## LEARN · UNDERSTAND · IMPLEMENT · EXPERIMENT · BUILD

### AI SYSTEMS ENGINEERING — 14 MONTHS

**LESSON 12 — COMPLETED WHEN YOU CAN EXPLAIN IT, IMPLEMENT IT AND DEFEND YOUR RESULTS.**

</p>

---