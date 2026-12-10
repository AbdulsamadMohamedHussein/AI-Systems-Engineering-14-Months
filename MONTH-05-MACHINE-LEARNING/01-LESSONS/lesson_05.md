# 🧠 LESSON 05 — UNSUPERVISED LEARNING: CLUSTERING, DIMENSIONALITY REDUCTION AND ANOMALY DETECTION

<p align="center">

![Month](https://img.shields.io/badge/MONTH-05-blue?style=for-the-badge)
![Lesson](https://img.shields.io/badge/LESSON-05-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NUMPY-NUMERICAL_COMPUTING-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/SCIKIT--LEARN-MACHINE_LEARNING-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/STATUS-IN_PROGRESS-16A34A?style=for-the-badge)

</p>

<p align="center">

# UNSUPERVISED MACHINE LEARNING

### Discovering Hidden Patterns, Structures and Relationships in Data

**14-MONTH PROFESSIONAL AI SYSTEMS ENGINEERING PROGRAMME**

</p>

<p align="center">

**EXPLORE · DISCOVER · CLUSTER · REDUCE · DETECT · EXPERIMENT**

</p>

<p align="center">

*Teaching machines to discover patterns without being given the answers.*

</p>

---

# 📚 TABLE OF CONTENTS

1. Introduction to Unsupervised Learning
2. Learning Objectives
3. What Is Unsupervised Learning?
4. Supervised vs Unsupervised Learning
5. Labeled and Unlabeled Data
6. Real-World Applications
7. Mathematical Foundations
8. Similarity and Distance
9. Euclidean Distance
10. Manhattan Distance
11. Minkowski Distance
12. Cosine Similarity
13. Feature Scaling
14. Introduction to Clustering
15. K-Means Clustering
16. K-Means Mathematical Foundations
17. Centroids
18. Assignment and Update Steps
19. K-Means Initialization
20. K-Means++ 
21. Choosing the Number of Clusters
22. Elbow Method
23. Silhouette Score
24. Limitations of K-Means
25. Hierarchical Clustering
26. Agglomerative Clustering
27. Divisive Clustering
28. Linkage Methods
29. Dendrograms
30. DBSCAN
31. Density-Based Clustering
32. Epsilon and Minimum Samples
33. Core, Border and Noise Points
34. Gaussian Mixture Models
35. Probability-Based Clustering
36. Expectation-Maximization
37. Soft vs Hard Clustering
38. Clustering Evaluation
39. Adjusted Rand Index
40. Normalized Mutual Information
41. Introduction to Dimensionality Reduction
42. Why Reduce Dimensions?
43. Curse of Dimensionality
44. Principal Component Analysis
45. Covariance Matrices
46. Eigenvalues
47. Eigenvectors
48. Explained Variance
49. PCA Implementation
50. PCA Visualization
51. Incremental PCA
52. t-SNE
53. UMAP
54. PCA vs t-SNE vs UMAP
55. Anomaly Detection
56. Outliers vs Anomalies
57. Isolation Forest
58. Local Outlier Factor
59. One-Class SVM
60. Anomaly Detection Evaluation
61. Feature Visualization
62. Clustering Pipelines
63. Model Persistence
64. Production Unsupervised Learning Architecture
65. Python Laboratory 01 — K-Means
66. Python Laboratory 02 — Elbow Method
67. Python Laboratory 03 — Silhouette Analysis
68. Python Laboratory 04 — Hierarchical Clustering
69. Python Laboratory 05 — DBSCAN
70. Python Laboratory 06 — Gaussian Mixture Models
71. Python Laboratory 07 — PCA
72. Python Laboratory 08 — t-SNE
73. Python Laboratory 09 — Anomaly Detection
74. Python Laboratory 10 — Isolation Forest
75. Python Laboratory 11 — LOF
76. Python Laboratory 12 — Complete Unsupervised Pipeline
77. Engineering Project 01 — Customer Segmentation
78. Engineering Project 02 — Anomaly Detection System
79. Engineering Project 03 — Complete Unsupervised Learning Engine
80. Common Engineering Mistakes
81. Professional Engineering Practices
82. Knowledge Assessment
83. Practical Assignments
84. Seven-Day Study Schedule
85. Final Engineering Checklist
86. Lesson Summary
87. Professional Learning Resources

---

# PART 01 — INTRODUCTION

## 1.1 Welcome to Unsupervised Learning

Welcome to Lesson 05 of your Machine Learning engineering journey.

In previous lessons, we explored how machines learn from data.

In Lesson 04, we studied supervised learning.

We gave algorithms:

- Input features.
- Correct target values.
- Labeled training examples.

The algorithm learned to predict the expected outputs.

But there is another approach.

Imagine receiving a dataset containing 100,000 customer records.

Each record contains:

- Age.
- Annual income.
- Purchase frequency.
- Average spending.
- Website activity.
- Number of previous purchases.

However, nobody has assigned customer categories.

There are no labels saying:

- Premium customer.
- Regular customer.
- Inactive customer.
- New customer.

Can a machine discover groups of customers with similar characteristics?

Yes.

This is one of the main applications of unsupervised learning.

## 1.2 The central idea

Unsupervised learning uses data without supplied target labels to discover patterns, relationships, structures or unusual observations.

The algorithm is not given the correct category for every observation.

Instead, it analyzes the structure of the input data.

The objective depends on the algorithm.

Examples include:

- Discovering customer groups.
- Reducing the number of features.
- Identifying unusual transactions.
- Finding similar documents.
- Discovering hidden data structures.

## 1.3 Visual introduction

<figure>
<img src="https://scikit-learn.org/stable/_images/sphx_glr_plot_cluster_iris_001.png" alt="Clustering visualization" width="100%">
</figure>

Imagine a collection of observations represented as points.

Before clustering, they are simply points in a feature space.

After clustering, an algorithm may discover groups of similar observations.

The algorithm has discovered a possible structure without receiving class labels.

## 1.4 Why is this important?

Modern AI systems process enormous quantities of data.

Not every dataset comes with labels.

Creating labels can be expensive, slow or difficult.

Unsupervised learning provides techniques for exploring and organizing data when labeled answers are unavailable.

It is useful in:

- Customer analytics.
- Cybersecurity.
- Financial monitoring.
- Recommendation systems.
- Scientific research.
- Computer vision.
- Natural language processing.
- Data exploration.

---

# PART 02 — LEARNING OBJECTIVES

## 2.1 Theoretical objectives

By completing this lesson, you should understand:

- Unsupervised learning.
- Clustering.
- Similarity.
- Distance metrics.
- K-Means.
- Hierarchical clustering.
- DBSCAN.
- Gaussian Mixture Models.
- Principal Component Analysis.
- Eigenvalues.
- Eigenvectors.
- t-SNE.
- UMAP.
- Anomaly detection.
- Isolation Forest.
- Local Outlier Factor.

## 2.2 Practical objectives

You will learn to:

1. Load unlabeled datasets.
2. Explore data distributions.
3. Scale numerical features.
4. Discover clusters.
5. Compare clustering algorithms.
6. Evaluate clustering quality.
7. Reduce dimensionality.
8. Visualize high-dimensional data.
9. Detect unusual observations.
10. Build complete unsupervised learning pipelines.

## 2.3 Technologies

| Technology | Purpose |
|---|---|
| Python | Programming |
| NumPy | Numerical operations |
| Pandas | Data manipulation |
| Matplotlib | Visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| SciPy | Scientific computing |
| Joblib | Model persistence |
| UMAP-learn | Nonlinear dimensionality reduction |

---

# PART 03 — WHAT IS UNSUPERVISED LEARNING?

## 3.1 Definition

Unsupervised Learning is a Machine Learning approach in which algorithms analyze input data without being supplied with target labels.

The algorithm attempts to discover useful patterns or structures in the dataset.

Mathematically, we can represent the input dataset as:

\[
X=\{x_1,x_2,\ldots,x_n\}
\]

Where:

- \(X\) is the dataset.
- \(x_i\) represents an observation.
- \(n\) represents the number of observations.

Unlike supervised learning, we do not provide a target vector \(y\) for the learning task.

An unsupervised algorithm attempts to discover some structure:

\[
f(X)\rightarrow Z
\]

Where \(Z\) may represent:

- Cluster assignments.
- Lower-dimensional representations.
- Anomaly scores.
- Latent variables.

The exact meaning of \(Z\) depends on the algorithm.

## 3.2 Simple example

Imagine this dataset:

| Customer | Monthly Spending | Purchases |
|---|---:|---:|
| A | 100 | 2 |
| B | 120 | 3 |
| C | 900 | 15 |
| D | 850 | 14 |
| E | 110 | 2 |
| F | 950 | 16 |

There are no customer labels.

A clustering algorithm may discover:

**Group 1:** Customers with relatively low spending and fewer purchases.

**Group 2:** Customers with relatively high spending and more purchases.

These groups are discovered from the data.

The algorithm does not automatically know what a group means in business terms. A human must interpret the discovered patterns.

## 3.3 Important distinction

Unsupervised learning does not mean that the algorithm understands data like a human.

It means that it uses mathematical objectives to discover patterns without supplied target labels.

---

# PART 04 — SUPERVISED VS UNSUPERVISED LEARNING

## 4.1 Supervised learning

The algorithm receives:

\[
(X,y)
\]

It learns a predictive relationship between features and targets.

Examples:

- Linear Regression.
- Logistic Regression.
- Random Forest Classification.

## 4.2 Unsupervised learning

The algorithm receives:

\[
X
\]

It attempts to discover structures or representations from the observations.

Examples:

- K-Means.
- DBSCAN.
- PCA.
- Gaussian Mixture Models.

## 4.3 Comparison

| Property | Supervised | Unsupervised |
|---|---|---|
| Target labels | Provided | Not provided |
| Main objective | Learn input-output relationship | Discover structure |
| Training examples | Labeled | Unlabeled |
| Regression | Yes | No standard target regression |
| Classification | Yes | Not standard supervised classification |
| Clustering | Not the main task | Common task |
| Dimensionality reduction | Possible | Common task |
| Evaluation | Often compares predictions to labels | Often requires structural or task-specific evaluation |

## 4.4 Visual comparison

```mermaid
flowchart TD
    A["MACHINE LEARNING"] --> B["SUPERVISED"]
    A --> C["UNSUPERVISED"]

    B --> D["LABELED DATA"]
    D --> E["REGRESSION"]
    D --> F["CLASSIFICATION"]

    C --> G["UNLABELED DATA"]
    G --> H["CLUSTERING"]
    G --> I["DIMENSIONALITY REDUCTION"]
    G --> J["ANOMALY DETECTION"]
```

---

# PART 05 — LABELED AND UNLABELED DATA

## 5.1 Labeled dataset

```python
import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, 30, 35],
    "income": [20000, 30000, 40000, 50000],
    "customer_type": [
        "regular",
        "regular",
        "premium",
        "premium"
    ]
})

print(df)
```

The dataset contains a target label.

## 5.2 Unlabeled dataset

```python
import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, 30, 35],
    "income": [20000, 30000, 40000, 50000],
    "orders": [2, 5, 10, 15]
})

print(df)
```

There is no customer-type column.

## 5.3 Prepare features

```python
X = df[
    ["age", "income", "orders"]
]

print(X)
```

These features will be used by an unsupervised algorithm.

---

# PART 06 — REAL-WORLD APPLICATIONS

## 6.1 Customer segmentation

Companies group customers based on similarities.

Example:

- Spending patterns.
- Purchase frequency.
- Product preferences.
- Engagement.

## 6.2 Fraud and anomaly investigation

Financial institutions may use anomaly detection to identify transactions that differ significantly from learned patterns.

An anomaly is not automatically fraud.

It is an observation that deserves further investigation.

## 6.3 Recommendation systems

Unsupervised methods can help discover similarities between:

- Users.
- Products.
- Documents.
- Behaviors.

Other recommendation methods use supervised, ranking or collaborative filtering approaches.

## 6.4 Document organization

Text embeddings can be clustered to discover groups of semantically similar documents.

This is useful in:

- Search systems.
- Knowledge organization.
- Research document discovery.
- Semantic retrieval.

## 6.5 Computer Vision

Dimensionality reduction and clustering can help analyze image features or embeddings.

## 6.6 Cybersecurity

Unsupervised methods can identify unusual network activity, device behavior and system events.

## 6.7 Scientific discovery

Researchers use unsupervised methods to explore patterns in:

- Genomics.
- Astronomy.
- Biology.
- Climate science.
- Medical imaging.

---

# PART 07 — MATHEMATICAL FOUNDATIONS

Unsupervised learning relies heavily on mathematics.

The most important foundations include:

- Linear algebra.
- Statistics.
- Probability.
- Geometry.
- Optimization.
- Distance functions.

## 7.1 Vectors

A vector represents numerical information.

\[
x=
\begin{bmatrix}
2\\
4\\
6
\end{bmatrix}
\]

Python:

```python
import numpy as np

x = np.array([
    2,
    4,
    6
])

print(x)
```

## 7.2 Matrices

A matrix contains multiple vectors.

\[
X=
\begin{bmatrix}
2&4\\
3&5\\
6&8
\end{bmatrix}
\]

Python:

```python
X = np.array([
    [2, 4],
    [3, 5],
    [6, 8]
])

print(X)

print("Shape:", X.shape)
```

## 7.3 Mean

The arithmetic mean is:

\[
\mu=\frac{1}{n}\sum_{i=1}^{n}x_i
\]

Python:

```python
values = np.array([
    10,
    20,
    30,
    40,
    50
])

print(np.mean(values))
```

## 7.4 Variance

Variance measures the average squared deviation from the mean.

\[
\sigma^2=
\frac{1}{n}
\sum_{i=1}^{n}(x_i-\mu)^2
\]

Python:

```python
print(np.var(values))
```

## 7.5 Standard deviation

\[
\sigma=\sqrt{\sigma^2}
\]

Python:

```python
print(np.std(values))
```

These concepts are essential for understanding feature scaling and PCA.

---

# PART 08 — SIMILARITY AND DISTANCE

## 8.1 Why do we need distance?

Clustering algorithms often need to determine how similar observations are.

For example:

Customer A:

\[
A=(20,20000)
\]

Customer B:

\[
B=(22,22000)
\]

Customer C:

\[
C=(60,90000)
\]

A distance function measures separation between observations.

A smaller distance often means greater similarity under the selected metric.

However, the metric must be appropriate for the data.

## 8.2 Euclidean Distance

Euclidean distance is the ordinary straight-line distance.

\[
d(x,y)=
\sqrt{
\sum_{i=1}^{n}(x_i-y_i)^2
}
\]

Python:

```python
import numpy as np

a = np.array([2, 3])

b = np.array([5, 7])

distance = np.linalg.norm(
    a - b
)

print(distance)
```

## 8.3 Manhattan Distance

\[
d(x,y)=
\sum_{i=1}^{n}|x_i-y_i|
\]

Python:

```python
distance = np.sum(
    np.abs(a - b)
)

print(distance)
```

## 8.4 Minkowski Distance

Minkowski distance generalizes several distance metrics.

\[
d(x,y)=
\left(
\sum_{i=1}^{n}
|x_i-y_i|^p
\right)^{1/p}
\]

For \(p=1\), it becomes Manhattan distance.

For \(p=2\), it becomes Euclidean distance.

## 8.5 Cosine Similarity

Cosine similarity measures the angle between two vectors.

\[
CosineSimilarity(A,B)=
\frac{A\cdot B}
{\|A\|\|B\|}
\]

Python:

```python
from sklearn.metrics.pairwise import cosine_similarity

A = [[1, 2, 3]]

B = [[2, 4, 6]]

similarity = cosine_similarity(
    A,
    B
)

print(similarity)
```

Cosine similarity is particularly useful for high-dimensional text representations and embeddings.

## 8.6 Distance metric selection

| Metric | Common application |
|---|---|
| Euclidean | Numerical clustering |
| Manhattan | Grid-like distance structures |
| Minkowski | Generalized distance |
| Cosine | Text and embedding similarity |
| Hamming | Categorical or binary representations |

---

# PART 09 — FEATURE SCALING

## 9.1 Why is scaling important?

Consider two features:

| Customer | Age | Annual Income |
|---|---:|---:|
| A | 20 | 20000 |
| B | 30 | 40000 |
| C | 40 | 60000 |

Income has a much larger numerical scale than age.

A distance-based algorithm may be dominated by income.

Feature scaling helps put numerical features on comparable scales.

## 9.2 Standardization

Standardization transforms a feature using:

\[
z=\frac{x-\mu}{\sigma}
\]

Python:

```python
from sklearn.preprocessing import StandardScaler

import numpy as np

X = np.array([
    [20, 20000],
    [30, 40000],
    [40, 60000]
])

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print(X_scaled)
```

## 9.3 Min-Max Scaling

\[
x'=
\frac{x-x_{min}}
{x_{max}-x_{min}}
\]

Python:

```python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

X_scaled = scaler.fit_transform(X)

print(X_scaled)
```

## 9.4 Important rule

Fit preprocessing transformations on the training data when building a system that will later process unseen data.

Use the same fitted transformation for future observations.

---

# PART 10 — INTRODUCTION TO CLUSTERING

## 10.1 What is clustering?

Clustering is the process of grouping observations based on similarities or a mathematical objective.

The goal is to discover groups that are useful for understanding the dataset.

## 10.2 Example

Imagine customers represented using:

- Income.
- Spending score.

A clustering algorithm may discover:

- Group A: Lower spending and lower income.
- Group B: Higher spending and higher income.
- Group C: Higher income and moderate spending.

These are possible interpretations, not fixed meanings.

## 10.3 Clustering architecture

```mermaid
flowchart TD
    A["UNLABELED DATA"] --> B["DATA INSPECTION"]
    B --> C["FEATURE SELECTION"]
    C --> D["FEATURE SCALING"]
    D --> E["CLUSTERING ALGORITHM"]
    E --> F["CLUSTER ASSIGNMENTS"]
    F --> G["VISUALIZATION"]
    G --> H["INTERPRETATION"]
```

---

# PART 11 — K-MEANS CLUSTERING

## 11.1 What is K-Means?

K-Means is an unsupervised clustering algorithm that divides observations into K clusters by minimizing within-cluster squared distances.

Each cluster is represented by a centroid.

The algorithm repeatedly:

1. Assigns observations to their closest centroid.
2. Updates each centroid using its assigned observations.
3. Repeats until convergence or another stopping condition.

## 11.2 Understanding K

K represents the requested number of clusters.

Example:

\[
K=3
\]

The algorithm attempts to discover three groups.

The correct K is not automatically known.

## 11.3 Mathematical objective

K-Means minimizes:

\[
J=
\sum_{k=1}^{K}
\sum_{x_i\in C_k}
\|x_i-\mu_k\|^2
\]

Where:

- \(K\): number of clusters.
- \(C_k\): cluster k.
- \(x_i\): observation.
- \(\mu_k\): centroid.

## 11.4 Understanding centroids

A centroid is the mean position of the observations assigned to a cluster.

\[
\mu_k=
\frac{1}{|C_k|}
\sum_{x_i\in C_k}x_i
\]

Python:

```python
import numpy as np

points = np.array([
    [2, 4],
    [4, 6],
    [6, 8]
])

centroid = np.mean(
    points,
    axis=0
)

print(centroid)
```

## 11.5 K-Means algorithm steps

**Step 1 — Initialization**

Select initial centroids.

**Step 2 — Assignment**

Assign each observation to its closest centroid.

**Step 3 — Update**

Recalculate centroids using cluster means.

**Step 4 — Repeat**

Continue until convergence or the maximum number of iterations.

## 11.6 K-Means implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.cluster import KMeans

# Generate sample data
X, _ = make_blobs(
    n_samples=300,
    centers=3,
    cluster_std=0.7,
    random_state=42
)

# Create model
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Train
model.fit(X)

# Get cluster assignments
labels = model.labels_

# Get centroids
centroids = model.cluster_centers_

# Visualize
plt.figure(figsize=(9, 6))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels
)

plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    marker="X",
    s=200
)

plt.title("K-Means Clustering")

plt.xlabel("Feature 1")

plt.ylabel("Feature 2")

plt.show()
```

## 11.7 Understanding K-Means++ 

K-Means++ is an initialization strategy designed to spread initial centroids apart more effectively.

Scikit-learn commonly uses K-Means++ initialization by default.

```python
model = KMeans(
    n_clusters=3,
    init="k-means++",
    n_init=10,
    random_state=42
)
```

## 11.8 Advantages

- Simple.
- Efficient on many numerical datasets.
- Easy to interpret.
- Scales reasonably well for many applications.

## 11.9 Limitations

- K must be specified.
- Sensitive to feature scaling.
- Sensitive to outliers.
- Can struggle with irregularly shaped clusters.
- Can produce different results with different initializations.
- Assumes a centroid-based clustering structure.

---

# PART 12 — CHOOSING THE NUMBER OF CLUSTERS

## 12.1 Why is K difficult?

Suppose a dataset contains 10,000 observations.

Should we choose:

- 2 clusters?
- 3 clusters?
- 5 clusters?
- 10 clusters?

There is no universal answer.

We need diagnostic methods.

## 12.2 Elbow Method

The Elbow Method compares the within-cluster sum of squared distances for different K values.

Scikit-learn exposes this quantity as `inertia_`.

Python:

```python
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans

inertias = []

k_values = range(1, 11)

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X)

    inertias.append(
        model.inertia_
    )

plt.figure(figsize=(8, 5))

plt.plot(
    list(k_values),
    inertias,
    marker="o"
)

plt.title("Elbow Method")

plt.xlabel("Number of Clusters")

plt.ylabel("Inertia")

plt.grid(alpha=0.3)

plt.show()
```

The elbow is a point where additional clusters provide diminishing improvement.

It may not always be clearly visible.

## 12.3 Silhouette Score

The silhouette score measures how well an observation fits within its assigned cluster compared with other clusters.

For an observation:

\[
s=\frac{b-a}{\max(a,b)}
\]

Where:

- \(a\): average distance to observations in its own cluster.
- \(b\): smallest average distance to another cluster.

The score ranges from -1 to 1.

Interpretation:

| Score | General interpretation |
|---|---|
| Near 1 | Well-separated assignment |
| Near 0 | Near a cluster boundary |
| Negative | May be assigned to an inappropriate cluster |

Python:

```python
from sklearn.metrics import silhouette_score

from sklearn.cluster import KMeans

model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

labels = model.fit_predict(X)

score = silhouette_score(
    X,
    labels
)

print("Silhouette Score:", score)
```

Silhouette score requires at least two clusters and fewer clusters than observations.

## 12.4 Compare different K values

```python
from sklearn.cluster import KMeans

from sklearn.metrics import silhouette_score

results = {}

for k in range(2, 10):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)

    score = silhouette_score(
        X,
        labels
    )

    results[k] = score

print(results)
```

Do not choose K using a single metric alone. Consider domain knowledge, cluster stability and practical usefulness.

---

# PART 13 — HIERARCHICAL CLUSTERING

## 13.1 What is hierarchical clustering?

Hierarchical clustering creates a hierarchy of clusters.

Unlike K-Means, it can produce a tree-like structure showing how observations or groups are combined.

## 13.2 Two approaches

**Agglomerative clustering**

Starts with individual observations and repeatedly merges clusters.

**Divisive clustering**

Starts with a larger cluster and repeatedly divides it into smaller clusters.

Agglomerative methods are commonly used in Scikit-learn.

## 13.3 Agglomerative clustering

```python
from sklearn.cluster import AgglomerativeClustering

model = AgglomerativeClustering(
    n_clusters=3,
    linkage="ward"
)

labels = model.fit_predict(X)

print(labels)
```

## 13.4 Linkage methods

Linkage determines how the distance between two clusters is calculated.

**Single linkage**

Minimum pairwise distance.

**Complete linkage**

Maximum pairwise distance.

**Average linkage**

Average pairwise distance.

**Ward linkage**

Merges clusters to minimize the increase in within-cluster variance.

## 13.5 Dendrograms

A dendrogram visualizes the hierarchy of cluster merges.

```python
import matplotlib.pyplot as plt

from scipy.cluster.hierarchy import (
    linkage,
    dendrogram
)

from sklearn.datasets import make_blobs

X_sample, _ = make_blobs(
    n_samples=30,
    centers=3,
    random_state=42
)

Z = linkage(
    X_sample,
    method="ward"
)

plt.figure(figsize=(12, 6))

dendrogram(Z)

plt.title("Hierarchical Clustering Dendrogram")

plt.xlabel("Observations")

plt.ylabel("Merge Distance")

plt.show()
```

## 13.6 Advantages

- Produces a hierarchy.
- Does not require K in the same way as K-Means when constructing the tree.
- Can reveal nested grouping structures.

## 13.7 Limitations

- Can be computationally expensive.
- Sensitive to distance and linkage choices.
- Early merge decisions are generally not undone.
- Large datasets can be difficult to visualize.

---

# PART 14 — DBSCAN

## 14.1 What is DBSCAN?

DBSCAN means Density-Based Spatial Clustering of Applications with Noise.

It identifies clusters based on dense regions of observations.

Unlike K-Means, DBSCAN does not require a predetermined number of clusters.

It can also identify observations that do not belong to any discovered cluster.

## 14.2 Important parameters

**Epsilon (`eps`)**

The neighborhood radius.

**Minimum samples (`min_samples`)**

The minimum number of observations required within a neighborhood for a point to qualify as a core point.

## 14.3 Three important point types

**Core point**

Has enough neighboring observations within the epsilon neighborhood.

**Border point**

Does not satisfy the core-point condition but lies within the neighborhood of a core point.

**Noise point**

Is not assigned to a cluster under the DBSCAN procedure.

## 14.4 Mathematical intuition

For a point \(p\), define its epsilon neighborhood:

\[
N_{\epsilon}(p)=
\{q:d(p,q)\leq\epsilon\}
\]

A point is a core point if its neighborhood contains at least the required number of observations, according to the algorithm's counting convention.

## 14.5 DBSCAN implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons

from sklearn.cluster import DBSCAN

from sklearn.preprocessing import StandardScaler

X, _ = make_moons(
    n_samples=400,
    noise=0.06,
    random_state=42
)

X_scaled = StandardScaler().fit_transform(X)

model = DBSCAN(
    eps=0.25,
    min_samples=5
)

labels = model.fit_predict(X_scaled)

plt.figure(figsize=(9, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels
)

plt.title("DBSCAN Clustering")

plt.xlabel("Feature 1")

plt.ylabel("Feature 2")

plt.show()

print("Labels:", set(labels))
```

The label `-1` represents noise observations.

## 14.6 Advantages

- Does not require K.
- Can identify irregularly shaped clusters.
- Can detect noise.
- Useful for spatial and density-based structures.

## 14.7 Limitations

- Sensitive to epsilon.
- Sensitive to minimum samples.
- Struggles when cluster densities vary significantly.
- Distance behavior becomes difficult in high-dimensional spaces.

---

# PART 15 — GAUSSIAN MIXTURE MODELS

## 15.1 What is a Gaussian Mixture Model?

A Gaussian Mixture Model, or GMM, represents a dataset as a mixture of multiple Gaussian probability distributions.

It is a probabilistic clustering approach.

Instead of assigning each observation only to a single cluster, it can estimate the probability that an observation belongs to each component.

## 15.2 Mathematical representation

\[
p(x)=
\sum_{k=1}^{K}
\pi_k
\mathcal{N}(x|\mu_k,\Sigma_k)
\]

Where:

- \(K\): number of components.
- \(\pi_k\): mixture weight.
- \(\mu_k\): component mean.
- \(\Sigma_k\): covariance matrix.
- \(\mathcal{N}\): Gaussian distribution.

The mixture weights are nonnegative and sum to one.

## 15.3 Hard vs soft clustering

Hard clustering:

```text
Observation A -> Cluster 1
```

Soft clustering:

```text
Observation A:

Cluster 1: 0.80
Cluster 2: 0.15
Cluster 3: 0.05
```

These are estimated component-membership probabilities.

## 15.4 Expectation-Maximization

GMMs are commonly fitted using the Expectation-Maximization algorithm.

**Expectation step**

Estimate the responsibilities of mixture components for each observation.

**Maximization step**

Update model parameters using those responsibilities.

Repeat until convergence or the stopping condition is reached.

## 15.5 Python implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.mixture import GaussianMixture

X, _ = make_blobs(
    n_samples=400,
    centers=3,
    cluster_std=1.0,
    random_state=42
)

model = GaussianMixture(
    n_components=3,
    covariance_type="full",
    random_state=42
)

model.fit(X)

labels = model.predict(X)

probabilities = model.predict_proba(X)

plt.figure(figsize=(9, 6))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels
)

plt.title("Gaussian Mixture Model")

plt.show()

print(probabilities[:5])
```

## 15.6 Advantages

- Provides probabilistic assignments.
- Models elliptical cluster structures.
- Supports different covariance structures.
- Can represent overlapping clusters.

## 15.7 Limitations

- Requires a component count or model selection strategy.
- May converge to local optima.
- Sensitive to initialization.
- Assumes the data can be reasonably represented by a Gaussian mixture.

---

# PART 16 — CLUSTERING EVALUATION

## 16.1 Why evaluate clustering?

Clustering is difficult to evaluate because we often do not have correct labels.

We need to assess:

- Cluster compactness.
- Separation.
- Stability.
- Practical usefulness.
- Consistency with domain knowledge.

## 16.2 Internal evaluation

Internal evaluation uses the data and cluster assignments.

Examples:

- Silhouette Score.
- Davies-Bouldin Index.
- Calinski-Harabasz Index.

## 16.3 Davies-Bouldin Index

It compares within-cluster similarity with between-cluster separation.

Lower values are generally preferable.

```python
from sklearn.metrics import davies_bouldin_score

score = davies_bouldin_score(
    X,
    labels
)

print(score)
```

## 16.4 Calinski-Harabasz Index

It compares between-cluster dispersion with within-cluster dispersion.

Higher values are generally preferable.

```python
from sklearn.metrics import calinski_harabasz_score

score = calinski_harabasz_score(
    X,
    labels
)

print(score)
```

## 16.5 External evaluation

Sometimes a dataset has labels that were not used to train the clustering algorithm.

We can use those labels afterward for evaluation.

Examples:

- Adjusted Rand Index.
- Normalized Mutual Information.

This is an evaluation scenario, not ordinary unlabeled training.

## 16.6 Adjusted Rand Index

```python
from sklearn.metrics import adjusted_rand_score

from sklearn.datasets import load_iris

dataset = load_iris()

X = dataset.data

true_labels = dataset.target

from sklearn.cluster import KMeans

model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

predicted_clusters = model.fit_predict(X)

score = adjusted_rand_score(
    true_labels,
    predicted_clusters
)

print("ARI:", score)
```

The labels are used only to assess the discovered clusters.

## 16.7 Normalized Mutual Information

```python
from sklearn.metrics import normalized_mutual_info_score

score = normalized_mutual_info_score(
    true_labels,
    predicted_clusters
)

print("NMI:", score)
```

---

# PART 17 — INTRODUCTION TO DIMENSIONALITY REDUCTION

## 17.1 What is dimensionality?

A dimension can represent a feature in a dataset.

Suppose a dataset contains:

- Age.
- Income.
- Spending.
- Orders.
- Website visits.

It has five input features.

A dataset with 500 numerical features has a much higher dimensionality.

## 17.2 What is dimensionality reduction?

Dimensionality reduction transforms data into a lower-dimensional representation while attempting to preserve selected information or structure.

For example:

\[
X\in\mathbb{R}^{1000\times100}
\]

Can be transformed into:

\[
Z\in\mathbb{R}^{1000\times2}
\]

The new representation has two dimensions instead of 100.

## 17.3 Why reduce dimensions?

- Visualization.
- Noise reduction.
- Feature compression.
- Lower storage requirements.
- Reduced computation.
- Exploration of hidden structure.

## 17.4 Curse of Dimensionality

As the number of dimensions increases, data can become sparse and intuitive distance relationships can become less useful.

This can affect:

- Clustering.
- Nearest-neighbor methods.
- Distance calculations.
- Statistical estimation.

Dimensionality reduction can help, but it does not automatically solve every high-dimensional problem.

---

# PART 18 — PRINCIPAL COMPONENT ANALYSIS

## 18.1 What is PCA?

Principal Component Analysis is a linear dimensionality reduction technique.

It finds orthogonal directions in feature space that capture as much variance as possible.

The first principal component captures the greatest possible variance under the linear projection.

The second captures the greatest remaining variance while being orthogonal to the first.

This continues for subsequent components.

## 18.2 Mathematical foundation

PCA commonly involves:

1. Centering the data.
2. Computing covariance information.
3. Finding eigenvectors and eigenvalues.
4. Ranking components by explained variance.
5. Projecting observations into the selected component space.

## 18.3 Mean centering

\[
X_{centered}=X-\mu
\]

Where \(\mu\) is the feature-wise mean.

## 18.4 Covariance matrix

\[
\Sigma=
\frac{1}{n-1}
X_{centered}^{T}X_{centered}
\]

The covariance matrix describes relationships between features.

## 18.5 Eigenvalues

An eigenvalue describes the amount of variance associated with a principal direction in PCA.

## 18.6 Eigenvectors

An eigenvector defines the direction of a principal component.

The eigenvectors of the covariance matrix provide the principal directions.

## 18.7 Explained variance

The explained variance ratio represents the proportion of total variance accounted for by each principal component.

\[
EVR_i=
\frac{\lambda_i}
{\sum_j\lambda_j}
\]

Where \(\lambda_i\) is the eigenvalue associated with component \(i\).

## 18.8 PCA implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris

from sklearn.preprocessing import StandardScaler

from sklearn.decomposition import PCA

dataset = load_iris()

X = dataset.data

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

pca = PCA(
    n_components=2
)

X_reduced = pca.fit_transform(X_scaled)

print("Original shape:", X.shape)

print("Reduced shape:", X_reduced.shape)

print(
    "Explained variance:",
    pca.explained_variance_ratio_
)

print(
    "Total explained variance:",
    pca.explained_variance_ratio_.sum()
)

plt.figure(figsize=(9, 6))

plt.scatter(
    X_reduced[:, 0],
    X_reduced[:, 1]
)

plt.title("PCA Projection")

plt.xlabel("Principal Component 1")

plt.ylabel("Principal Component 2")

plt.show()
```

## 18.9 Visualize PCA with reference labels

The following example uses labels only for coloring the visualization.

They are not used to fit PCA.

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 6))

plt.scatter(
    X_reduced[:, 0],
    X_reduced[:, 1],
    c=dataset.target
)

plt.title("PCA Visualization of Iris Data")

plt.xlabel("PC1")

plt.ylabel("PC2")

plt.show()
```

## 18.10 Choosing the number of components

```python
from sklearn.decomposition import PCA

pca = PCA()

pca.fit(X_scaled)

cumulative_variance = (
    pca.explained_variance_ratio_.cumsum()
)

print(cumulative_variance)
```

You can use cumulative explained variance as one consideration when selecting the number of components.

## 18.11 Incremental PCA

Incremental PCA processes data in batches and can be useful when the complete dataset is too large for ordinary PCA in memory.

```python
from sklearn.decomposition import IncrementalPCA

ipca = IncrementalPCA(
    n_components=2,
    batch_size=32
)

X_reduced = ipca.fit_transform(
    X_scaled
)

print(X_reduced.shape)
```

---

# PART 19 — t-SNE

## 19.1 What is t-SNE?

t-SNE means t-distributed Stochastic Neighbor Embedding.

It is a nonlinear dimensionality reduction technique commonly used to visualize high-dimensional datasets in two or three dimensions.

It attempts to preserve local neighborhood relationships.

## 19.2 How does it work conceptually?

1. Estimate similarities between observations in high-dimensional space.
2. Create a low-dimensional representation.
3. Estimate similarities in the low-dimensional space.
4. Optimize the representation so the similarity distributions become more consistent.

## 19.3 Important parameter: perplexity

Perplexity influences the effective neighborhood scale considered by t-SNE.

It must be smaller than the number of observations.

## 19.4 Python implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris

from sklearn.preprocessing import StandardScaler

from sklearn.manifold import TSNE

dataset = load_iris()

X = dataset.data

X_scaled = StandardScaler().fit_transform(X)

model = TSNE(
    n_components=2,
    perplexity=30,
    learning_rate="auto",
    init="pca",
    random_state=42
)

X_embedded = model.fit_transform(X_scaled)

plt.figure(figsize=(9, 6))

plt.scatter(
    X_embedded[:, 0],
    X_embedded[:, 1],
    c=dataset.target
)

plt.title("t-SNE Visualization")

plt.xlabel("Dimension 1")

plt.ylabel("Dimension 2")

plt.show()
```

## 19.5 Important limitations

- Computationally expensive on some datasets.
- Sensitive to hyperparameters.
- Results can vary between runs.
- Distances between separated groups should not be interpreted as reliable global distances.
- It is primarily a visualization technique, not a general-purpose feature transformation for arbitrary future data.

---

# PART 20 — UMAP

## 20.1 What is UMAP?

UMAP means Uniform Manifold Approximation and Projection.

It is a nonlinear dimensionality reduction technique based on manifold learning and topological ideas.

It is used for:

- Visualization.
- Exploring high-dimensional embeddings.
- Discovering local structure.
- Some feature-reduction workflows.

## 20.2 Installation

```powershell
pip install umap-learn
```

## 20.3 Python implementation

```python
import matplotlib.pyplot as plt

import umap

from sklearn.datasets import load_iris

from sklearn.preprocessing import StandardScaler

dataset = load_iris()

X = dataset.data

X_scaled = StandardScaler().fit_transform(X)

model = umap.UMAP(
    n_components=2,
    n_neighbors=15,
    min_dist=0.1,
    random_state=42
)

X_embedded = model.fit_transform(X_scaled)

plt.figure(figsize=(9, 6))

plt.scatter(
    X_embedded[:, 0],
    X_embedded[:, 1],
    c=dataset.target
)

plt.title("UMAP Visualization")

plt.xlabel("UMAP 1")

plt.ylabel("UMAP 2")

plt.show()
```

## 20.4 Important parameters

| Parameter | Purpose |
|---|---|
| `n_components` | Output dimensions |
| `n_neighbors` | Neighborhood size |
| `min_dist` | Minimum embedding separation |
| `metric` | Distance metric |
| `random_state` | Reproducibility |

## 20.5 PCA vs t-SNE vs UMAP

| Property | PCA | t-SNE | UMAP |
|---|---|---|---|
| Type | Linear | Nonlinear | Nonlinear |
| Main use | Compression and analysis | Visualization | Visualization and reduction |
| Preserves | Global variance directions | Primarily local neighborhoods | Local structure with broader structural considerations |
| Speed | Often efficient | Can be expensive | Often efficient |
| Interpretability | Principal components | Less direct | Less direct |

---

# PART 21 — ANOMALY DETECTION

## 21.1 What is anomaly detection?

Anomaly detection identifies observations that differ significantly from expected patterns.

Examples:

- Unusual transaction behavior.
- Unexpected network activity.
- Unusual sensor readings.
- Equipment failures.
- Abnormal access patterns.

## 21.2 Outliers vs anomalies

An outlier is an observation that is statistically distant from other observations under a selected representation or measure.

An anomaly is an observation considered unusual or suspicious in a particular application context.

Not every outlier is harmful.

Not every anomaly is fraud.

## 21.3 Anomaly detection architecture

```mermaid
flowchart TD
    A["RAW OBSERVATIONS"] --> B["DATA VALIDATION"]
    B --> C["FEATURE ENGINEERING"]
    C --> D["ANOMALY DETECTION"]
    D --> E["ANOMALY SCORES"]
    E --> F["THRESHOLD OR RANKING"]
    F --> G["INVESTIGATION"]
    G --> H["HUMAN REVIEW"]
```

---

# PART 22 — ISOLATION FOREST

## 22.1 What is Isolation Forest?

Isolation Forest is an anomaly detection algorithm that identifies observations that are easier to isolate through random partitioning.

Its intuition is that unusual observations may require fewer random splits to isolate than typical observations.

## 22.2 Important parameters

- `n_estimators`
- `max_samples`
- `contamination`
- `max_features`
- `random_state`

## 22.3 Python implementation

```python
import numpy as np

import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest

from sklearn.datasets import make_blobs

X, _ = make_blobs(
    n_samples=300,
    centers=2,
    cluster_std=1.0,
    random_state=42
)

model = IsolationForest(
    n_estimators=150,
    contamination=0.05,
    random_state=42
)

predictions = model.fit_predict(X)

normal = predictions == 1

anomalies = predictions == -1

plt.figure(figsize=(9, 6))

plt.scatter(
    X[normal, 0],
    X[normal, 1],
    label="Normal"
)

plt.scatter(
    X[anomalies, 0],
    X[anomalies, 1],
    label="Potential anomalies"
)

plt.title("Isolation Forest")

plt.legend()

plt.show()

print("Potential anomalies:", anomalies.sum())
```

## 22.4 Understanding predictions

Isolation Forest generally returns:

- `1`: inlier.
- `-1`: outlier.

The `contamination` parameter influences the thresholding assumption used to determine outliers.

It should not be treated as proof of the real-world anomaly rate.

---

# PART 23 — LOCAL OUTLIER FACTOR

## 23.1 What is LOF?

Local Outlier Factor measures how isolated an observation is relative to its local neighborhood density.

It compares the local density around an observation with the densities around its neighbors.

## 23.2 Why local density?

Imagine two regions:

- One region contains densely packed observations.
- Another contains relatively sparse observations.

A point may appear unusual relative to its local neighborhood even when its global distance is not particularly large.

LOF is designed to investigate this type of local density difference.

## 23.3 Python implementation

```python
from sklearn.neighbors import LocalOutlierFactor

from sklearn.datasets import make_blobs

X, _ = make_blobs(
    n_samples=300,
    centers=2,
    random_state=42
)

model = LocalOutlierFactor(
    n_neighbors=20,
    contamination=0.05
)

predictions = model.fit_predict(X)

print(predictions)

print(
    "Potential anomalies:",
    (predictions == -1).sum()
)
```

## 23.4 Novelty detection mode

LOF can also be configured for novelty detection on future observations.

```python
from sklearn.neighbors import LocalOutlierFactor

model = LocalOutlierFactor(
    n_neighbors=20,
    novelty=True,
    contamination=0.05
)

model.fit(X)

new_observations = X[:5]

predictions = model.predict(
    new_observations
)

print(predictions)
```

When using novelty mode, fit the model on the reference data and apply it to new observations. Its behavior differs from ordinary training-set outlier detection.

---

# PART 24 — ONE-CLASS SVM

## 24.1 What is One-Class SVM?

One-Class Support Vector Machine is an unsupervised or semi-supervised anomaly detection approach that learns a boundary around a reference dataset.

It can identify observations that fall outside the learned region.

## 24.2 Python implementation

```python
from sklearn.svm import OneClassSVM

from sklearn.preprocessing import StandardScaler

from sklearn.pipeline import Pipeline

model = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "detector",
        OneClassSVM(
            kernel="rbf",
            nu=0.05,
            gamma="scale"
        )
    )
])

model.fit(X)

predictions = model.predict(X)

print(predictions)
```

## 24.3 Important parameter

`nu` controls an upper bound on the fraction of training errors and a lower bound on the fraction of support vectors under the model formulation.

It is not a universal guarantee of the real anomaly rate.

---

# PART 25 — ANOMALY DETECTION EVALUATION

## 25.1 Why is evaluation difficult?

Anomaly detection datasets may contain very few confirmed anomalies.

Sometimes there are no reliable labels.

This makes ordinary accuracy an inadequate evaluation metric.

## 25.2 Useful metrics when labels exist

- Precision.
- Recall.
- F1.
- Average Precision.
- ROC-AUC.
- Precision-Recall AUC.

## 25.3 Evaluate an anomaly detector

```python
from sklearn.metrics import classification_report

from sklearn.metrics import average_precision_score

# Example:
# y_true: 1 = anomaly, 0 = normal
# scores: higher means more anomalous

y_true = [0, 0, 1, 0, 1, 0, 0, 1]

scores = [0.1, 0.2, 0.9, 0.3, 0.8, 0.4, 0.2, 0.95]

threshold = 0.7

predictions = [
    int(score >= threshold)
    for score in scores
]

print(
    classification_report(
        y_true,
        predictions,
        zero_division=0
    )
)

print(
    "Average Precision:",
    average_precision_score(
        y_true,
        scores
    )
)
```

In real systems, select thresholds using validation data and operational costs.

---

# PART 26 — FEATURE VISUALIZATION

## 26.1 Why visualize data?

Visualization helps us investigate:

- Feature distributions.
- Correlations.
- Cluster separation.
- Outliers.
- Dimensionality reduction.
- Data quality.

## 26.2 Scatter plot

```python
import matplotlib.pyplot as plt

plt.scatter(
    X[:, 0],
    X[:, 1]
)

plt.title("Feature Distribution")

plt.xlabel("Feature 1")

plt.ylabel("Feature 2")

plt.show()
```

## 26.3 Correlation matrix

```python
import pandas as pd

import seaborn as sns

import matplotlib.pyplot as plt

df = pd.DataFrame(X)

correlation = df.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Feature Correlation")

plt.show()
```

## 26.4 Pair plots

```python
import seaborn as sns

from sklearn.datasets import load_iris

dataset = load_iris()

df = pd.DataFrame(
    dataset.data,
    columns=dataset.feature_names
)

sns.pairplot(df)

plt.show()
```

Pair plots are useful for smaller feature sets. For large datasets, they can become expensive and visually cluttered.

---

# PART 27 — CLUSTERING PIPELINES

## 27.1 Why use pipelines?

A pipeline combines preprocessing and model steps.

This improves reproducibility and helps ensure the same transformations are applied consistently.

## 27.2 K-Means pipeline

```python
from sklearn.pipeline import Pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.cluster import KMeans

pipeline = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "clustering",
        KMeans(
            n_clusters=3,
            random_state=42,
            n_init=10
        )
    )
])

pipeline.fit(X)
```

## 27.3 Important distinction

A standard Scikit-learn pipeline can fit and transform data.

However, clustering pipelines do not always expose the same prediction behavior as supervised pipelines.

Check the final estimator's available methods before designing your production interface.

---

# PART 28 — MODEL PERSISTENCE

## 28.1 Save a fitted model

```python
import joblib

joblib.dump(
    pipeline,
    "unsupervised_pipeline.joblib"
)

print("Pipeline saved.")
```

## 28.2 Load a fitted model

```python
import joblib

loaded_pipeline = joblib.load(
    "unsupervised_pipeline.joblib"
)

print("Pipeline loaded.")
```

Only load model files from trusted sources because pickle-based serialization can execute code during loading.

## 28.3 Save clustering results

```python
import pandas as pd

results = pd.DataFrame({
    "feature_1": X[:, 0],
    "feature_2": X[:, 1],
    "cluster": labels
})

results.to_csv(
    "clustering_results.csv",
    index=False
)
```

---

# PART 29 — PRODUCTION UNSUPERVISED LEARNING ARCHITECTURE

A professional unsupervised system should include:

- Data ingestion.
- Data validation.
- Feature engineering.
- Scaling.
- Algorithm selection.
- Model training.
- Cluster evaluation.
- Interpretation.
- Model persistence.
- Monitoring.

## Architecture

```mermaid
flowchart TD
    A["DATA SOURCES"] --> B["DATA INGESTION"]
    B --> C["DATA VALIDATION"]
    C --> D["FEATURE ENGINEERING"]
    D --> E["SCALING"]
    E --> F["UNSUPERVISED MODEL"]
    F --> G["CLUSTERS / EMBEDDINGS / SCORES"]
    G --> H["EVALUATION"]
    H --> I["INTERPRETATION"]
    I --> J["MODEL ARTIFACT"]
    J --> K["APPLICATION"]
    K --> L["MONITORING"]
```

## 29.1 Production monitoring

Monitor:

- Input distributions.
- Feature drift.
- Cluster sizes.
- Cluster stability.
- Anomaly rates.
- Prediction latency.
- Data quality.
- Model version.

A cluster discovered today may not represent the same population several months later.

---

# PART 30 — PYTHON LABORATORY 01: K-MEANS CLUSTERING

## Objective

Build a complete K-Means clustering experiment.

Create:

`01_kmeans_clustering.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.preprocessing import StandardScaler

from sklearn.cluster import KMeans

from sklearn.metrics import silhouette_score

# --------------------------------
# 1. GENERATE DATA
# --------------------------------

X, _ = make_blobs(
    n_samples=500,
    centers=4,
    cluster_std=0.8,
    random_state=42
)

# --------------------------------
# 2. SCALE
# --------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# --------------------------------
# 3. CREATE MODEL
# --------------------------------

model = KMeans(
    n_clusters=4,
    init="k-means++",
    n_init=10,
    random_state=42
)

# --------------------------------
# 4. TRAIN
# --------------------------------

labels = model.fit_predict(X_scaled)

# --------------------------------
# 5. CENTROIDS
# --------------------------------

centroids = model.cluster_centers_

print("Centroids:")

print(centroids)

# --------------------------------
# 6. EVALUATION
# --------------------------------

score = silhouette_score(
    X_scaled,
    labels
)

print("Silhouette:", score)

print("Inertia:", model.inertia_)

# --------------------------------
# 7. VISUALIZATION
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels
)

plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    marker="X",
    s=250
)

plt.title("K-Means Clustering")

plt.xlabel("Feature 1")

plt.ylabel("Feature 2")

plt.show()
```

### Tasks

1. Change K.
2. Change cluster standard deviation.
3. Compare silhouette scores.
4. Change initialization.
5. Investigate centroid locations.

---

# PART 31 — PYTHON LABORATORY 02: ELBOW METHOD

Create:

`02_elbow_method.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.preprocessing import StandardScaler

from sklearn.cluster import KMeans

# --------------------------------
# DATA
# --------------------------------

X, _ = make_blobs(
    n_samples=500,
    centers=4,
    random_state=42
)

X = StandardScaler().fit_transform(X)

# --------------------------------
# TEST K VALUES
# --------------------------------

k_values = range(1, 11)

inertias = []

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X)

    inertias.append(
        model.inertia_
    )

# --------------------------------
# VISUALIZATION
# --------------------------------

plt.figure(figsize=(9, 6))

plt.plot(
    list(k_values),
    inertias,
    marker="o"
)

plt.title("Elbow Method")

plt.xlabel("K")

plt.ylabel("Inertia")

plt.grid(alpha=0.3)

plt.show()
```

### Tasks

- Try 2, 3, 4, 5 and 6 clusters.
- Identify the elbow.
- Explain why inertia decreases as K increases.
- Compare the elbow with silhouette analysis.

---

# PART 32 — PYTHON LABORATORY 03: SILHOUETTE ANALYSIS

Create:

`03_silhouette_analysis.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.cluster import KMeans

from sklearn.metrics import silhouette_score

X, _ = make_blobs(
    n_samples=500,
    centers=4,
    random_state=42
)

scores = {}

for k in range(2, 10):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)

    score = silhouette_score(
        X,
        labels
    )

    scores[k] = score

    print(
        f"K={k}: {score:.4f}"
    )

plt.figure(figsize=(9, 5))

plt.plot(
    list(scores.keys()),
    list(scores.values()),
    marker="o"
)

plt.title("Silhouette Score Comparison")

plt.xlabel("Number of Clusters")

plt.ylabel("Silhouette Score")

plt.show()
```

### Tasks

1. Compare K values.
2. Identify the best score.
3. Explain why the highest score is not automatically the best business solution.
4. Compare the results with the Elbow Method.

---

# PART 33 — PYTHON LABORATORY 04: HIERARCHICAL CLUSTERING

Create:

`04_hierarchical_clustering.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.preprocessing import StandardScaler

from sklearn.cluster import AgglomerativeClustering

from scipy.cluster.hierarchy import (
    linkage,
    dendrogram
)

# --------------------------------
# DATA
# --------------------------------

X, _ = make_blobs(
    n_samples=100,
    centers=3,
    random_state=42
)

X = StandardScaler().fit_transform(X)

# --------------------------------
# HIERARCHICAL MODEL
# --------------------------------

model = AgglomerativeClustering(
    n_clusters=3,
    linkage="ward"
)

labels = model.fit_predict(X)

# --------------------------------
# DENDROGRAM
# --------------------------------

Z = linkage(
    X,
    method="ward"
)

plt.figure(figsize=(12, 6))

dendrogram(Z)

plt.title("Hierarchical Dendrogram")

plt.show()

# --------------------------------
# CLUSTER VISUALIZATION
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels
)

plt.title("Agglomerative Clustering")

plt.show()
```

### Tasks

1. Compare different linkage methods.
2. Investigate Ward linkage.
3. Change the number of clusters.
4. Interpret the dendrogram.

---

# PART 34 — PYTHON LABORATORY 05: DBSCAN

Create:

`05_dbscan.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons

from sklearn.preprocessing import StandardScaler

from sklearn.cluster import DBSCAN

from sklearn.metrics import silhouette_score

# --------------------------------
# DATA
# --------------------------------

X, _ = make_moons(
    n_samples=500,
    noise=0.07,
    random_state=42
)

# --------------------------------
# SCALE
# --------------------------------

X_scaled = StandardScaler().fit_transform(X)

# --------------------------------
# MODEL
# --------------------------------

model = DBSCAN(
    eps=0.25,
    min_samples=5
)

labels = model.fit_predict(X_scaled)

# --------------------------------
# RESULTS
# --------------------------------

print("Cluster labels:")

print(set(labels))

print(
    "Noise points:",
    (labels == -1).sum()
)

# --------------------------------
# SILHOUETTE
# --------------------------------

valid_mask = labels != -1

valid_labels = labels[valid_mask]

if len(set(valid_labels)) >= 2:

    score = silhouette_score(
        X_scaled[valid_mask],
        valid_labels
    )

    print("Silhouette:", score)

# --------------------------------
# VISUALIZE
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels
)

plt.title("DBSCAN")

plt.show()
```

### Tasks

1. Change epsilon.
2. Change minimum samples.
3. Count noise observations.
4. Compare with K-Means.
5. Explain why DBSCAN can discover curved clusters.

---

# PART 35 — PYTHON LABORATORY 06: GAUSSIAN MIXTURE MODELS

Create:

`06_gaussian_mixture.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.preprocessing import StandardScaler

from sklearn.mixture import GaussianMixture

# --------------------------------
# DATA
# --------------------------------

X, _ = make_blobs(
    n_samples=500,
    centers=3,
    random_state=42
)

X = StandardScaler().fit_transform(X)

# --------------------------------
# MODEL
# --------------------------------

model = GaussianMixture(
    n_components=3,
    covariance_type="full",
    random_state=42
)

model.fit(X)

# --------------------------------
# PREDICT
# --------------------------------

labels = model.predict(X)

probabilities = model.predict_proba(X)

# --------------------------------
# RESULTS
# --------------------------------

print("AIC:", model.aic(X))

print("BIC:", model.bic(X))

print("Probability samples:")

print(probabilities[:5])

# --------------------------------
# VISUALIZATION
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels
)

plt.title("Gaussian Mixture Model")

plt.show()
```

### Tasks

1. Change component count.
2. Compare covariance types.
3. Investigate AIC.
4. Investigate BIC.
5. Explain soft clustering.

---

# PART 36 — PYTHON LABORATORY 07: PCA

Create:

`07_principal_component_analysis.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris

from sklearn.preprocessing import StandardScaler

from sklearn.decomposition import PCA

# --------------------------------
# DATA
# --------------------------------

dataset = load_iris()

X = dataset.data

# --------------------------------
# SCALING
# --------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# --------------------------------
# PCA
# --------------------------------

pca = PCA(
    n_components=2
)

X_reduced = pca.fit_transform(X_scaled)

# --------------------------------
# RESULTS
# --------------------------------

print(
    "Original:",
    X.shape
)

print(
    "Reduced:",
    X_reduced.shape
)

print(
    "Variance ratios:",
    pca.explained_variance_ratio_
)

print(
    "Total variance:",
    pca.explained_variance_ratio_.sum()
)

# --------------------------------
# VISUALIZATION
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X_reduced[:, 0],
    X_reduced[:, 1],
    c=dataset.target
)

plt.title("Principal Component Analysis")

plt.xlabel("PC1")

plt.ylabel("PC2")

plt.show()
```

### Tasks

1. Compare two and three components.
2. Investigate explained variance.
3. Compare scaled and unscaled data.
4. Explain eigenvectors.
5. Explain dimensionality reduction.

---

# PART 37 — PYTHON LABORATORY 08: t-SNE

Create:

`08_tsne.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits

from sklearn.preprocessing import StandardScaler

from sklearn.manifold import TSNE

# --------------------------------
# DATA
# --------------------------------

dataset = load_digits()

X = dataset.data

y = dataset.target

# --------------------------------
# SCALE
# --------------------------------

X_scaled = StandardScaler().fit_transform(X)

# --------------------------------
# TSNE
# --------------------------------

model = TSNE(
    n_components=2,
    perplexity=30,
    learning_rate="auto",
    init="pca",
    random_state=42
)

X_embedded = model.fit_transform(X_scaled)

# --------------------------------
# VISUALIZATION
# --------------------------------

plt.figure(figsize=(10, 7))

scatter = plt.scatter(
    X_embedded[:, 0],
    X_embedded[:, 1],
    c=y,
    cmap="tab10"
)

plt.title("t-SNE Digit Visualization")

plt.xlabel("Dimension 1")

plt.ylabel("Dimension 2")

plt.colorbar(scatter)

plt.show()
```

### Tasks

1. Change perplexity.
2. Compare visualization results.
3. Investigate computational time.
4. Explain local neighborhood preservation.
5. Explain why visual separation is not proof of perfect clustering.

---

# PART 38 — PYTHON LABORATORY 09: ANOMALY DETECTION

Create:

`09_anomaly_detection.py`

```python
import numpy as np

import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.ensemble import IsolationForest

# --------------------------------
# NORMAL DATA
# --------------------------------

X, _ = make_blobs(
    n_samples=300,
    centers=2,
    random_state=42
)

# --------------------------------
# ADD ARTIFICIAL ANOMALIES
# --------------------------------

rng = np.random.default_rng(42)

anomalies = rng.uniform(
    low=-10,
    high=10,
    size=(15, 2)
)

X_combined = np.vstack([
    X,
    anomalies
])

# --------------------------------
# MODEL
# --------------------------------

model = IsolationForest(
    n_estimators=150,
    contamination=0.05,
    random_state=42
)

predictions = model.fit_predict(
    X_combined
)

# --------------------------------
# RESULTS
# --------------------------------

normal = predictions == 1

abnormal = predictions == -1

print(
    "Potential anomalies:",
    abnormal.sum()
)

# --------------------------------
# VISUALIZATION
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X_combined[normal, 0],
    X_combined[normal, 1],
    label="Normal"
)

plt.scatter(
    X_combined[abnormal, 0],
    X_combined[abnormal, 1],
    label="Potential anomalies"
)

plt.legend()

plt.title("Anomaly Detection")

plt.show()
```

### Tasks

1. Change contamination.
2. Change the number of anomalies.
3. Compare detected and generated anomalies.
4. Explain false positives.
5. Explain false negatives.

---

# PART 39 — PYTHON LABORATORY 10: ISOLATION FOREST

Create:

`10_isolation_forest.py`

```python
import numpy as np

import pandas as pd

from sklearn.ensemble import IsolationForest

from sklearn.preprocessing import StandardScaler

# --------------------------------
# DATA
# --------------------------------

rng = np.random.default_rng(42)

df = pd.DataFrame({
    "amount": rng.normal(
        100,
        20,
        500
    ),

    "frequency": rng.normal(
        5,
        1,
        500
    )
})

# --------------------------------
# SCALING
# --------------------------------

scaler = StandardScaler()

X = scaler.fit_transform(df)

# --------------------------------
# MODEL
# --------------------------------

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

model.fit(X)

# --------------------------------
# DETECTION
# --------------------------------

df["anomaly"] = model.predict(X)

df["anomaly_score"] = model.decision_function(X)

# --------------------------------
# DISPLAY
# --------------------------------

print(
    df.head(10)
)

print(
    df["anomaly"].value_counts()
)

# --------------------------------
# EXPORT
# --------------------------------

df.to_csv(
    "isolation_forest_results.csv",
    index=False
)
```

### Tasks

1. Investigate anomaly scores.
2. Change contamination.
3. Add more features.
4. Compare distributions.
5. Document limitations.

---

# PART 40 — PYTHON LABORATORY 11: LOCAL OUTLIER FACTOR

Create:

`11_local_outlier_factor.py`

```python
import numpy as np

import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs

from sklearn.neighbors import LocalOutlierFactor

# --------------------------------
# DATA
# --------------------------------

X, _ = make_blobs(
    n_samples=300,
    centers=2,
    cluster_std=1.0,
    random_state=42
)

# --------------------------------
# MODEL
# --------------------------------

model = LocalOutlierFactor(
    n_neighbors=20,
    contamination=0.05
)

# --------------------------------
# DETECT
# --------------------------------

predictions = model.fit_predict(X)

normal = predictions == 1

anomalies = predictions == -1

# --------------------------------
# RESULTS
# --------------------------------

print(
    "Potential anomalies:",
    anomalies.sum()
)

# --------------------------------
# VISUALIZATION
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X[normal, 0],
    X[normal, 1],
    label="Normal"
)

plt.scatter(
    X[anomalies, 0],
    X[anomalies, 1],
    label="Potential anomalies"
)

plt.title("Local Outlier Factor")

plt.legend()

plt.show()
```

### Tasks

1. Change neighborhood size.
2. Change contamination.
3. Compare Isolation Forest.
4. Explain local density.
5. Investigate unusual observations.

---

# PART 41 — PYTHON LABORATORY 12: COMPLETE UNSUPERVISED PIPELINE

## Objective

Create a complete reusable clustering workflow.

Create:

`12_complete_unsupervised_pipeline.py`

```python
import pandas as pd

import joblib

import matplotlib.pyplot as plt

from sklearn.datasets import load_iris

from sklearn.preprocessing import StandardScaler

from sklearn.pipeline import Pipeline

from sklearn.cluster import KMeans

from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)

# --------------------------------
# 1. LOAD DATA
# --------------------------------

dataset = load_iris()

X = pd.DataFrame(
    dataset.data,
    columns=dataset.feature_names
)

# --------------------------------
# 2. DATA INSPECTION
# --------------------------------

print("SHAPE")

print(X.shape)

print("\nMISSING VALUES")

print(X.isnull().sum())

print("\nSUMMARY")

print(X.describe())

# --------------------------------
# 3. BUILD PIPELINE
# --------------------------------

pipeline = Pipeline([
    (
        "scaler",
        StandardScaler()
    ),

    (
        "clustering",
        KMeans(
            n_clusters=3,
            n_init=10,
            random_state=42
        )
    )
])

# --------------------------------
# 4. TRAIN
# --------------------------------

pipeline.fit(X)

# --------------------------------
# 5. GET CLUSTERS
# --------------------------------

labels = pipeline.named_steps[
    "clustering"
].labels_

# --------------------------------
# 6. EVALUATE
# --------------------------------

X_scaled = pipeline.named_steps[
    "scaler"
].transform(X)

silhouette = silhouette_score(
    X_scaled,
    labels
)

davies = davies_bouldin_score(
    X_scaled,
    labels
)

calinski = calinski_harabasz_score(
    X_scaled,
    labels
)

print("\nEVALUATION")

print("Silhouette:", silhouette)

print("Davies-Bouldin:", davies)

print("Calinski-Harabasz:", calinski)

# --------------------------------
# 7. SAVE RESULTS
# --------------------------------

results = X.copy()

results["cluster"] = labels

results.to_csv(
    "unsupervised_results.csv",
    index=False
)

# --------------------------------
# 8. SAVE PIPELINE
# --------------------------------

joblib.dump(
    pipeline,
    "unsupervised_pipeline.joblib"
)

# --------------------------------
# 9. RELOAD
# --------------------------------

loaded_pipeline = joblib.load(
    "unsupervised_pipeline.joblib"
)

# --------------------------------
# 10. VISUALIZE
# --------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels
)

plt.title("Complete Unsupervised Pipeline")

plt.show()

print("\nPIPELINE COMPLETE")
```

---

# PART 42 — ENGINEERING PROJECT 01: CUSTOMER SEGMENTATION

## Project objective

Build a system that discovers customer groups using purchasing and behavioral information.

## Dataset features

Suggested features:

- Customer age.
- Annual income.
- Spending score.
- Purchase frequency.
- Average transaction amount.
- Website visits.
- Subscription duration.

## Project structure

```text
CUSTOMER-SEGMENTATION/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_analysis.ipynb
│   ├── 03_kmeans.ipynb
│   └── 04_cluster_evaluation.ipynb
│
├── src/
│   ├── __init__.py
│   │
│   ├── data/
│   │   └── load_data.py
│   │
│   ├── preprocessing/
│   │   └── preprocessing.py
│   │
│   ├── clustering/
│   │   ├── kmeans.py
│   │   ├── dbscan.py
│   │   └── hierarchical.py
│   │
│   ├── evaluation/
│   │   └── metrics.py
│   │
│   └── visualization/
│       └── charts.py
│
├── artifacts/
│
├── reports/
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

## Required algorithms

- K-Means.
- Agglomerative Clustering.
- DBSCAN.
- Gaussian Mixture Models.

## Required evaluation

- Silhouette Score.
- Davies-Bouldin Index.
- Calinski-Harabasz Index.

## Expected deliverables

- Data quality report.
- Feature analysis.
- Cluster comparison.
- Visualization.
- Customer segment descriptions.
- Saved pipeline.
- README documentation.

## Important business question

Do the discovered customer groups provide useful information for the company?

A technically good clustering result is not automatically a useful business segmentation.

---

# PART 43 — ENGINEERING PROJECT 02: ANOMALY DETECTION SYSTEM

## Project objective

Create a system that identifies unusual observations in numerical data.

Possible applications:

- Transaction monitoring.
- Network monitoring.
- Sensor monitoring.
- Equipment monitoring.

## Required algorithms

1. Isolation Forest.
2. Local Outlier Factor.
3. One-Class SVM.

## Required functionality

- Load observations.
- Validate input features.
- Scale appropriate features.
- Train detectors.
- Generate anomaly scores.
- Apply a decision threshold.
- Save results.
- Generate reports.

## Evaluation

When reliable labels are available, calculate:

- Precision.
- Recall.
- F1.
- Average Precision.
- ROC-AUC.

When labels are unavailable, investigate:

- Score distributions.
- Stability.
- Expert review.
- False-positive workload.
- Operational usefulness.

---

# PART 44 — ENGINEERING PROJECT 03: COMPLETE UNSUPERVISED LEARNING ENGINE

## Objective

Build a reusable Machine Learning engineering framework that supports:

- Clustering.
- Dimensionality reduction.
- Anomaly detection.
- Model evaluation.
- Experiment tracking.

## Recommended architecture

```text
UNSUPERVISED-LEARNING-ENGINE/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── notebooks/
│   ├── 01_exploration.ipynb
│   ├── 02_clustering.ipynb
│   ├── 03_dimensionality_reduction.ipynb
│   └── 04_anomaly_detection.ipynb
│
├── src/
│   ├── __init__.py
│   │
│   ├── ingestion/
│   │   └── load_data.py
│   │
│   ├── preprocessing/
│   │   └── scaling.py
│   │
│   ├── clustering/
│   │   ├── kmeans.py
│   │   ├── dbscan.py
│   │   ├── hierarchical.py
│   │   └── gaussian_mixture.py
│   │
│   ├── dimensionality/
│   │   ├── pca.py
│   │   ├── tsne.py
│   │   └── umap_model.py
│   │
│   ├── anomaly_detection/
│   │   ├── isolation_forest.py
│   │   ├── lof.py
│   │   └── one_class_svm.py
│   │
│   ├── evaluation/
│   │   └── metrics.py
│   │
│   ├── visualization/
│   │   └── charts.py
│   │
│   └── persistence/
│       └── artifacts.py
│
├── tests/
│   ├── test_data.py
│   ├── test_clustering.py
│   ├── test_dimensionality.py
│   └── test_anomaly_detection.py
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

## Project checklist

- [ ] Load a real dataset.
- [ ] Inspect the data.
- [ ] Identify missing values.
- [ ] Investigate feature distributions.
- [ ] Scale appropriate features.
- [ ] Implement K-Means.
- [ ] Implement DBSCAN.
- [ ] Implement Hierarchical Clustering.
- [ ] Implement Gaussian Mixture Models.
- [ ] Compare clustering methods.
- [ ] Implement PCA.
- [ ] Implement t-SNE.
- [ ] Experiment with UMAP.
- [ ] Implement Isolation Forest.
- [ ] Implement LOF.
- [ ] Evaluate clustering quality.
- [ ] Generate visualizations.
- [ ] Save model artifacts.
- [ ] Write tests.
- [ ] Document the system.

---

# PART 45 — COMMON ENGINEERING MISTAKES

| Mistake | Why it is a problem | Better approach |
|---|---|---|
| Ignoring feature scales | Distance calculations become distorted | Scale appropriate features |
| Choosing K randomly | Clusters may be inappropriate | Compare several diagnostics |
| Using K-Means on every dataset | Assumptions may not fit the data | Compare algorithms |
| Ignoring outliers | Centroids can be affected | Investigate unusual observations |
| Treating clusters as ground truth | Clusters are discovered structures, not guaranteed categories | Validate their meaning |
| Using PCA without understanding variance | Important information may be lost | Inspect explained variance |
| Treating t-SNE distances as global distances | Misleading interpretations | Focus on appropriate local structure |
| Assuming anomalies are fraud | Unusual does not mean malicious | Require investigation |
| Ignoring validation | Unstable discoveries | Evaluate stability |
| Using labels during clustering | Can introduce leakage into an unsupervised workflow | Keep labels separate |
| Ignoring feature meaning | Poor interpretations | Use domain knowledge |
| Saving only the estimator | Preprocessing may be lost | Save the full pipeline |

---

# PART 46 — PROFESSIONAL ENGINEERING PRACTICES

## 46.1 Reproducibility

Use random seeds where appropriate.

```python
RANDOM_STATE = 42
```

Use the same seed when comparing experimental configurations if reproducibility is important.

## 46.2 Experiment tracking

```python
import json

experiment = {
    "name": "customer_segmentation",
    "algorithm": "KMeans",
    "clusters": 4,
    "initialization": "k-means++",
    "n_init": 10,
    "random_state": 42
}

with open(
    "experiment.json",
    "w"
) as file:

    json.dump(
        experiment,
        file,
        indent=4
    )
```

## 46.3 Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

logger.info("Loading dataset")

logger.info("Preparing features")

logger.info("Scaling numerical features")

logger.info("Training clustering algorithm")

logger.info("Evaluating cluster structure")

logger.info("Saving artifacts")
```

## 46.4 Testing

```python
def test_feature_shape():

    import numpy as np

    X = np.array([
        [1, 2],
        [3, 4],
        [5, 6]
    ])

    assert X.shape == (3, 2)
```

## 46.5 Git workflow

```powershell
git status

git add .

git diff --cached --check

git commit -m "Add Month 05 Lesson 05 Unsupervised Learning"

git push origin main
```

Review changes before committing. Do not commit sensitive data or credentials.

---

# PART 47 — KNOWLEDGE ASSESSMENT

## Section A — Fundamentals

1. What is unsupervised learning?
2. How is it different from supervised learning?
3. What is an unlabeled dataset?
4. What is clustering?
5. What is dimensionality reduction?
6. What is anomaly detection?
7. What are features?
8. What is a distance metric?
9. Why is feature scaling important?
10. What is the curse of dimensionality?

## Section B — Clustering

11. What is K-Means?
12. What is a centroid?
13. What is inertia?
14. What is K-Means++?
15. What is the Elbow Method?
16. What is Silhouette Score?
17. What is hierarchical clustering?
18. What is agglomerative clustering?
19. What is a dendrogram?
20. What is linkage?
21. What is DBSCAN?
22. What is epsilon?
23. What is minimum samples?
24. What is a core point?
25. What is a noise point?
26. What is a Gaussian Mixture Model?
27. What is Expectation-Maximization?
28. What is soft clustering?

## Section C — Mathematics

29. What is Euclidean distance?
30. What is Manhattan distance?
31. What is cosine similarity?
32. What is a vector?
33. What is a matrix?
34. What is variance?
35. What is a covariance matrix?
36. What is an eigenvalue?
37. What is an eigenvector?
38. What is explained variance?

## Section D — Dimensionality Reduction

39. What is PCA?
40. Why do we use PCA?
41. What is a principal component?
42. What is Incremental PCA?
43. What is t-SNE?
44. What is perplexity?
45. What is UMAP?
46. How does PCA differ from t-SNE?
47. How does UMAP differ from PCA?
48. What is information loss?

## Section E — Anomaly Detection

49. What is an anomaly?
50. What is an outlier?
51. What is Isolation Forest?
52. What is Local Outlier Factor?
53. What is One-Class SVM?
54. What is contamination?
55. What is local density?
56. Why can anomalies be difficult to evaluate?
57. What is a false positive?
58. What is a false negative?

## Section F — Engineering

59. What is an unsupervised pipeline?
60. What is clustering stability?
61. Why is reproducibility important?
62. Why should features be investigated before clustering?
63. Why should discovered groups be interpreted carefully?
64. How do you save an unsupervised pipeline?
65. What is data drift?
66. How would you monitor a customer segmentation system?
67. How would you compare two clustering algorithms?
68. How would you design an anomaly detection system?

---

# PART 48 — PRACTICAL ASSIGNMENTS

## Assignment 01 — K-Means

Create a clustering model using a numerical dataset.

Requirements:

- Data inspection.
- Feature scaling.
- K-Means.
- Centroid visualization.
- Elbow Method.
- Silhouette Score.

## Assignment 02 — Hierarchical Clustering

Compare:

- Single linkage.
- Complete linkage.
- Average linkage.
- Ward linkage.

Create dendrograms and document your observations.

## Assignment 03 — DBSCAN

Create a density-based clustering system.

Investigate:

- Epsilon.
- Minimum samples.
- Noise points.
- Cluster shape.

## Assignment 04 — Gaussian Mixture Models

Build a probabilistic clustering system.

Compare:

- Component count.
- Covariance types.
- AIC.
- BIC.

## Assignment 05 — Dimensionality Reduction

Compare:

- PCA.
- t-SNE.
- UMAP.

Explain the strengths and limitations of each.

## Assignment 06 — Anomaly Detection

Compare:

- Isolation Forest.
- LOF.
- One-Class SVM.

Document false positives, false negatives and limitations.

## Assignment 07 — Complete Unsupervised Learning Engine

Build the project from Part 44.

Include:

- Reusable Python modules.
- Tests.
- Visualizations.
- Experiment configuration.
- Saved artifacts.
- Professional README.

---

# PART 49 — SEVEN-DAY STUDY SCHEDULE

| Day | Topics | Practical work |
|---|---|---|
| Day 1 | Unsupervised fundamentals and mathematics | Distance calculations |
| Day 2 | K-Means and cluster selection | K-Means experiments |
| Day 3 | Hierarchical Clustering and DBSCAN | Compare clustering |
| Day 4 | Gaussian Mixture Models | Probabilistic clustering |
| Day 5 | PCA, t-SNE and UMAP | Dimensionality reduction |
| Day 6 | Anomaly Detection | Isolation Forest and LOF |
| Day 7 | Engineering projects | Complete Unsupervised Learning Engine |

## Suggested daily schedule

```text
30 MINUTES  — THEORY

30 MINUTES  — MATHEMATICS

60 MINUTES  — PYTHON IMPLEMENTATION

30 MINUTES  — EXPERIMENTS

30 MINUTES  — DOCUMENTATION
```

---

# PART 50 — FINAL ENGINEERING CHECKLIST

## Fundamentals

- [ ] Understand unsupervised learning.
- [ ] Understand labeled and unlabeled data.
- [ ] Understand distance metrics.
- [ ] Understand feature scaling.
- [ ] Understand clustering.

## Clustering

- [ ] Implement K-Means.
- [ ] Understand centroids.
- [ ] Understand K-Means++.
- [ ] Use the Elbow Method.
- [ ] Calculate Silhouette Score.
- [ ] Implement Hierarchical Clustering.
- [ ] Generate dendrograms.
- [ ] Implement DBSCAN.
- [ ] Implement Gaussian Mixture Models.

## Dimensionality Reduction

- [ ] Understand PCA.
- [ ] Understand covariance.
- [ ] Understand eigenvalues.
- [ ] Understand eigenvectors.
- [ ] Calculate explained variance.
- [ ] Implement Incremental PCA.
- [ ] Implement t-SNE.
- [ ] Implement UMAP.

## Anomaly Detection

- [ ] Understand outliers.
- [ ] Implement Isolation Forest.
- [ ] Implement LOF.
- [ ] Implement One-Class SVM.
- [ ] Understand anomaly scores.
- [ ] Understand evaluation limitations.

## Engineering

- [ ] Build complete pipelines.
- [ ] Save fitted artifacts.
- [ ] Create visualizations.
- [ ] Record experiments.
- [ ] Write tests.
- [ ] Complete all three engineering projects.

---

# PART 51 — PROFESSIONAL LEARNING RESOURCES

| Resource | Learning focus |
|---|---|
| [Scikit-learn](https://scikit-learn.org/stable/) | Machine Learning |
| [Clustering](https://scikit-learn.org/stable/modules/clustering.html) | K-Means, DBSCAN, hierarchical methods |
| [Decomposition](https://scikit-learn.org/stable/modules/decomposition.html) | PCA and dimensionality reduction |
| [Manifold Learning](https://scikit-learn.org/stable/modules/manifold.html) | t-SNE and manifold methods |
| [Novelty and Outlier Detection](https://scikit-learn.org/stable/modules/outlier_detection.html) | Anomaly detection |
| [Gaussian Mixture Models](https://scikit-learn.org/stable/modules/mixture.html) | Probabilistic clustering |
| [SciPy](https://docs.scipy.org/doc/scipy/) | Scientific computing |
| [NumPy](https://numpy.org/doc/) | Linear algebra |
| [UMAP](https://umap-learn.readthedocs.io/) | Nonlinear dimensionality reduction |

---

# PART 52 — LESSON SUMMARY

## What have we learned?

You have explored how algorithms discover structure without being given target labels.

You studied three major areas:

**1. Clustering**

Discovering groups of similar observations.

Algorithms:

- K-Means.
- Hierarchical Clustering.
- DBSCAN.
- Gaussian Mixture Models.

**2. Dimensionality Reduction**

Transforming high-dimensional data into lower-dimensional representations.

Methods:

- PCA.
- Incremental PCA.
- t-SNE.
- UMAP.

**3. Anomaly Detection**

Identifying observations that differ from expected patterns.

Algorithms:

- Isolation Forest.
- Local Outlier Factor.
- One-Class SVM.

You also learned:

- Distance metrics.
- Feature scaling.
- Centroids.
- Eigenvalues.
- Eigenvectors.
- Covariance matrices.
- Explained variance.
- Clustering evaluation.
- Model persistence.
- Production architecture.

## Complete unsupervised learning workflow

```mermaid
flowchart TD
    A["RAW UNLABELED DATA"] --> B["DATA EXPLORATION"]
    B --> C["FEATURE SELECTION"]
    C --> D["PREPROCESSING"]
    D --> E["FEATURE SCALING"]
    E --> F["ALGORITHM SELECTION"]
    F --> G["MODEL FITTING"]
    G --> H["CLUSTERING / REDUCTION / DETECTION"]
    H --> I["EVALUATION"]
    I --> J["INTERPRETATION"]
    J --> K["ARTIFACT PERSISTENCE"]
    K --> L["APPLICATION INTEGRATION"]
```

## Five principles to remember

> 1. UNLABELED DATA CAN STILL CONTAIN VALUABLE STRUCTURE.

> 2. DISTANCE METRICS AND FEATURE SCALING MATTER.

> 3. NO SINGLE CLUSTERING ALGORITHM WORKS FOR EVERY DATASET.

> 4. DIMENSIONALITY REDUCTION ALWAYS REQUIRES CAREFUL INTERPRETATION.

> 5. AN ANOMALY IS A SIGNAL TO INVESTIGATE, NOT AUTOMATIC PROOF OF A PROBLEM.

---

# 🎓 FINAL MESSAGE — THINK LIKE AN UNSUPERVISED LEARNING ENGINEER

You are now learning how to work with data that has no predefined answers.

A professional Machine Learning engineer must be able to:

- Explore unknown datasets.
- Discover meaningful structures.
- Select appropriate clustering methods.
- Evaluate cluster quality.
- Reduce unnecessary dimensions.
- Investigate unusual observations.
- Interpret mathematical results.
- Build reusable data-processing systems.

Do not simply run K-Means and declare that you have discovered customer groups.

Understand why those groups exist mathematically, whether they are stable, and whether they are useful.

**Your job is to discover patterns, test your assumptions and turn data into reliable engineering knowledge.**

---

# 🚀 NEXT LESSON — LESSON 06

# MODEL EVALUATION, SELECTION, OPTIMIZATION AND EXPERIMENT TRACKING

Now that you have learned supervised and unsupervised learning, our next mission is to understand how professional engineers determine whether a Machine Learning model is actually good.

### Upcoming topics

1. Machine Learning Evaluation Fundamentals.
2. Training, Validation and Testing.
3. Data Leakage.
4. Bias and Variance.
5. Cross-Validation.
6. Stratified Cross-Validation.
7. Time-Series Validation.
8. Regression Metrics.
9. Classification Metrics.
10. Clustering Metrics.
11. Model Selection.
12. Hyperparameter Optimization.
13. Grid Search.
14. Randomized Search.
15. Bayesian Optimization Fundamentals.
16. Optuna.
17. Learning Curves.
18. Validation Curves.
19. Error Analysis.
20. Feature Selection.
21. Model Interpretability.
22. Experiment Tracking.
23. MLflow Fundamentals.
24. Reproducible Experiments.
25. Model Comparison.
26. Complete Model Evaluation Framework.
27. Professional ML Evaluation Project.

<p align="center">

## MONTH 05 — MACHINE LEARNING ENGINEERING

### LESSON 05 — UNSUPERVISED LEARNING

**CLUSTERING · DIMENSIONALITY REDUCTION · ANOMALY DETECTION**

*Discovering hidden intelligence in unlabeled data.*

</p>

