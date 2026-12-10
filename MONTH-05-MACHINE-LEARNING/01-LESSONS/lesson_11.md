# 🧠 LESSON 11 — ADVANCED UNSUPERVISED LEARNING

## FROM BASIC CLUSTERING TO ADVANCED PATTERN DISCOVERY

![Machine Learning](https://img.shields.io/badge/Machine_Learning-Advanced-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11%2B-yellow?style=for-the-badge)
![Unsupervised Learning](https://img.shields.io/badge/Unsupervised-Learning-purple?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In_Progress-brightgreen?style=for-the-badge)

**AI SYSTEMS ENGINEERING — 14-MONTH PROFESSIONAL LEARNING PROGRAMME**

**LEARN · UNDERSTAND · MATHEMATICS · IMPLEMENT · EXPERIMENT · EVALUATE**

---

# TABLE OF CONTENTS

1. Introduction
2. Learning Objectives
3. Revision: What We Already Know
4. Understanding Advanced Unsupervised Learning
5. Why Traditional Clustering Is Not Always Enough
6. Density-Based Clustering
7. DBSCAN Algorithm
8. Mathematical Foundations of DBSCAN
9. Understanding Epsilon and Minimum Samples
10. DBSCAN Implementation with Python
11. DBSCAN Parameter Optimization
12. Hierarchical Clustering
13. Agglomerative Clustering
14. Divisive Clustering
15. Dendrograms and Their Interpretation
16. Distance Metrics
17. Ward Linkage
18. Gaussian Mixture Models
19. Probability Distributions
20. Expectation-Maximization Algorithm
21. GMM Mathematical Foundations
22. GMM Implementation
23. Comparing K-Means and GMM
24. Advanced Anomaly Detection
25. Isolation Forest
26. Local Outlier Factor
27. One-Class SVM
28. Comparing Anomaly Detection Algorithms
29. Cluster Evaluation
30. Silhouette Score
31. Davies-Bouldin Index
32. Calinski-Harabasz Index
33. Choosing the Right Algorithm
34. Feature Scaling and Dimensionality
35. Advanced Visualization
36. Real-World Applications
37. Connection to Artificial Intelligence
38. Connection to Deep Learning
39. Connection to LLMs and RAG
40. Complete Python Engineering Laboratory
41. Four Practical Projects
42. Experimentation and Documentation
43. Common Mistakes
44. Performance Optimization
45. Final Assessment
46. Lesson Summary

---

# PART 01 — INTRODUCTION

## 1.1 What are we learning?

Welcome to Lesson 11 of our Machine Learning Engineering programme.

In the previous lessons, we developed the foundations of machine learning.

We learned how to:

- Understand machine learning.
- Build an end-to-end machine learning pipeline.
- Clean and preprocess datasets.
- Perform feature engineering.
- Understand regression and classification.
- Implement supervised learning algorithms.
- Evaluate and validate models.
- Understand ensemble learning.
- Apply regularization and improve generalization.
- Perform feature selection and dimensionality reduction.

Now we are entering another important stage.

We will study advanced unsupervised learning.

Unsupervised learning is particularly useful when we have large datasets but do not have predefined target labels.

Imagine receiving a dataset containing 100,000 customers.

You know their:
- Age.
- Purchase history.
- Spending patterns.
- Product preferences.
- Shopping frequency.
- Average transaction value.

However, nobody has classified these customers into groups.

You want a machine learning algorithm to discover meaningful groups automatically.

This is one of the central applications of unsupervised learning.

## 1.2 Why advanced unsupervised learning matters

Real-world datasets are rarely perfectly organized.

They may contain:

- Overlapping groups.
- Irregular cluster shapes.
- Different population densities.
- Unknown numbers of clusters.
- Noisy observations.
- Unusual observations.
- Complex probability distributions.

Basic clustering algorithms cannot always handle these situations effectively.

Advanced algorithms provide additional approaches.

For example:

| Problem | Algorithm |
|---|---|
| Irregularly shaped clusters | DBSCAN |
| Nested group structures | Hierarchical clustering |
| Overlapping probability distributions | Gaussian Mixture Models |
| Unusual observations | Isolation Forest |
| Local density anomalies | Local Outlier Factor |
| Complex decision boundaries | One-Class SVM |

Our goal is not simply to memorize algorithms.

Our goal is to understand why they work, when they work, how they fail and how to implement them.

---

# PART 02 — LEARNING OBJECTIVES

## 2.1 What you should achieve

By the end of this lesson, you should be able to:

1. Explain advanced unsupervised learning.
2. Identify situations where K-Means is unsuitable.
3. Explain density-based clustering.
4. Implement DBSCAN using scikit-learn.
5. Understand hierarchical clustering and dendrograms.
6. Implement agglomerative clustering.
7. Explain Gaussian Mixture Models.
8. Understand the Expectation-Maximization algorithm.
9. Implement GMM using Python.
10. Explain Isolation Forest and Local Outlier Factor.
11. Perform advanced anomaly detection.
12. Evaluate clustering results.
13. Compare different clustering algorithms.
14. Build reproducible experiments.
15. Develop an unsupervised learning project.

## 2.2 Our learning philosophy

We will follow the same engineering methodology throughout this programme.

**Understand → Derive → Implement → Experiment → Evaluate → Document**

Every algorithm will be studied through five dimensions:

1. Conceptual explanation.
2. Mathematical foundations.
3. Python implementation.
4. Experiments and visualization.
5. Engineering interpretation.

---

# PART 03 — REVISION: WHAT WE ALREADY KNOW

## 3.1 Supervised versus unsupervised learning

Supervised learning uses labeled examples.

For example:

| Hours studied | Exam result |
|---:|---|
| 2 | Fail |
| 5 | Pass |
| 7 | Pass |
| 1 | Fail |

The model learns a relationship between inputs and known targets.

Unsupervised learning works differently.

Imagine:

| Customer | Monthly spending | Visits |
|---|---:|---:|
| A | 100 | 2 |
| B | 900 | 15 |
| C | 120 | 3 |
| D | 850 | 14 |

There are no group labels.

The algorithm discovers similarities and differences.

## 3.2 The unsupervised learning workflow

```mermaid
flowchart TD
    A[Raw Dataset] --> B[Data Cleaning]
    B --> C[Feature Engineering]
    C --> D[Feature Scaling]
    D --> E[Algorithm Selection]
    E --> F[Model Training]
    F --> G[Cluster Analysis]
    G --> H[Evaluation]
    H --> I[Interpretation]
    I --> J[Documentation]
```

## 3.3 Why we need advanced methods

Consider two different datasets.

Dataset A contains round, separated clusters.

Dataset B contains two curved, interlocking shapes.

K-Means is suitable for many situations involving compact clusters.

However, it can struggle with irregularly shaped clusters.

This is where density-based clustering becomes valuable.

---

# PART 04 — DENSITY-BASED CLUSTERING

## 4.1 What is density-based clustering?

Density-based clustering groups observations according to how densely they are distributed in feature space.

Instead of asking:

"Which observations are closest to a cluster centre?"

It asks:

"Which observations belong to sufficiently dense regions?"

This is an important conceptual difference.

Density-based clustering can identify irregularly shaped clusters and distinguish noise from meaningful observations.

## 4.2 Understanding density

Imagine 500 observations distributed across a two-dimensional graph.

Some regions contain many observations close together.

Other regions contain only a few observations.

A density-based algorithm identifies dense regions and connects observations that satisfy its density conditions.

The result may contain:

- Cluster 1.
- Cluster 2.
- Cluster 3.
- Noise observations.

Noise observations do not satisfy the algorithm's cluster membership conditions.

## 4.3 What makes density-based clustering different?

| Property | K-Means | DBSCAN |
|---|---|---|
| Requires predefined cluster count | Yes | No |
| Identifies noise | No native noise class | Yes |
| Irregular cluster shapes | Limited | Strong capability |
| Density differences | Can struggle | Can struggle |
| Cluster centres | Yes | Not required |
| Main parameters | K | Epsilon and minimum samples |

Important: DBSCAN can struggle when different clusters have substantially different densities. We will study this limitation later.

---

# PART 05 — DBSCAN

## 5.1 What is DBSCAN?

DBSCAN stands for:

**Density-Based Spatial Clustering of Applications with Noise.**

It is an unsupervised clustering algorithm that groups observations based on local density.

It was introduced to identify clusters of arbitrary shapes while separating noise.

DBSCAN uses two important parameters:

1. Epsilon (eps).
2. Minimum samples (min_samples).

These parameters determine whether a region is sufficiently dense.

## 5.2 Understanding epsilon

Epsilon defines the neighbourhood radius around an observation.

Suppose epsilon equals 0.5.

The algorithm examines observations within the specified distance.

Conceptually:

```text
                epsilon radius

                   . . .
               .  .  .  .
             .      A      .
               .  .  .  .
                   . . .
```

Observation A is the central observation.

Other observations inside the radius form its neighbourhood.

## 5.3 Understanding minimum samples

Minimum samples specifies the minimum number of observations required within the neighbourhood for an observation to qualify as a core point.

For example:

```python
eps = 0.5
min_samples = 5
```

An observation with at least five observations in its neighbourhood, counting itself, qualifies as a core point under this configuration.

## 5.4 Three types of observations

DBSCAN classifies observations into three categories.

### A. Core points

A core point has at least the required number of observations in its epsilon neighbourhood.

### B. Border points

A border point is located within the neighbourhood of a core point but does not independently satisfy the core-point density requirement.

### C. Noise points

A noise point does not belong to a density-connected cluster under the algorithm's rules.

```mermaid
flowchart TD
    A[Observation] --> B{Enough neighbours?}
    B -->|Yes| C[Core Point]
    B -->|No| D{Within a core point neighbourhood?}
    D -->|Yes| E[Border Point]
    D -->|No| F[Noise Point]
```

## 5.5 Mathematical foundations

Let the dataset be:

\[
D = \{x_1,x_2,\ldots,x_n\}
\]

The epsilon neighbourhood of an observation \(x_i\) is:

\[
N_{\epsilon}(x_i)=
\{x_j\in D:d(x_i,x_j)\leq\epsilon\}
\]

Where:

- \(x_i\): current observation.
- \(x_j\): another observation.
- \(d\): distance function.
- \(\epsilon\): neighbourhood radius.

A point is a core point if:

\[
|N_{\epsilon}(x_i)|\geq MinPts
\]

The exact result depends on the chosen distance metric and parameter settings.

## 5.6 Distance calculation

For two-dimensional observations:

\[
x=(x_1,x_2)
\]

\[
y=(y_1,y_2)
\]

Euclidean distance is:

\[
d(x,y)=
\sqrt{(x_1-y_1)^2+(x_2-y_2)^2}
\]

Python implementation:

```python
import numpy as np

def euclidean_distance(a, b):
    return np.sqrt(np.sum((a - b) ** 2))

point_a = np.array([2, 3])
point_b = np.array([5, 7])

distance = euclidean_distance(point_a, point_b)

print("Distance:", distance)
```

Expected result:

```text
Distance: 5.0
```

## 5.7 Building our first DBSCAN model

Install the required libraries:

```bash
pip install numpy pandas matplotlib seaborn scikit-learn scipy
```

Create:

`04-PYTHON-CODE/13_dbscan_fundamentals.py`

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

X, _ = make_moons(
    n_samples=600,
    noise=0.08,
    random_state=42
)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = DBSCAN(
    eps=0.25,
    min_samples=5
)

labels = model.fit_predict(X_scaled)

plt.figure(figsize=(10, 7))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap="viridis",
    s=25
)

plt.title("DBSCAN Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.show()

print("Clusters:", len(set(labels)) - (-1 in labels))
print("Noise points:", np.sum(labels == -1))
```

### What should you observe?

The algorithm attempts to discover the two curved structures.

Unlike K-Means, DBSCAN does not assume that every cluster must be approximately spherical.

Experiment with:

```python
eps = 0.15
eps = 0.25
eps = 0.35
eps = 0.50
```

Observe how the cluster structure changes.

## 5.8 DBSCAN parameter optimization

There is no universally correct epsilon value.

We need to experiment.

One technique is the k-distance graph.

```python
import matplotlib.pyplot as plt

from sklearn.neighbors import NearestNeighbors

neighbors = NearestNeighbors(
    n_neighbors=5
)

neighbors.fit(X_scaled)

distances, indices = neighbors.kneighbors(X_scaled)

k_distances = np.sort(distances[:, -1])

plt.figure(figsize=(10, 6))

plt.plot(k_distances)

plt.title("DBSCAN k-Distance Graph")
plt.xlabel("Observations")
plt.ylabel("Distance to Fifth Nearest Neighbour")

plt.grid(True)
plt.show()
```

The curve may help identify a transition between relatively dense and sparse regions.

It is a diagnostic aid, not an automatic guarantee of optimal parameters.

## 5.9 Advantages of DBSCAN

- Does not require the number of clusters beforehand.
- Can identify irregularly shaped clusters.
- Can classify noise.
- Useful for spatial and geographical datasets.
- Does not require cluster-centre calculations.

## 5.10 Limitations of DBSCAN

- Sensitive to epsilon.
- Sensitive to minimum samples.
- Can struggle with varying cluster densities.
- Distance calculations become challenging in high-dimensional spaces.
- Results depend on the selected distance metric.

---

# PART 06 — HIERARCHICAL CLUSTERING

## 6.1 What is hierarchical clustering?

Hierarchical clustering creates a hierarchy of groups.

Instead of immediately producing one fixed clustering solution, it builds a tree-like structure representing relationships between observations.

This structure is called a dendrogram.

Hierarchical clustering is particularly useful when we want to investigate relationships at different levels of granularity.

## 6.2 Two major approaches

### Agglomerative clustering

Bottom-up approach.

1. Start with individual observations.
2. Identify the closest groups.
3. Merge them.
4. Repeat until the required structure is obtained.

### Divisive clustering

Top-down approach.

1. Start with one large group.
2. Divide it into smaller groups.
3. Continue dividing.
4. Stop according to a specified condition.

Our practical focus will be agglomerative clustering.

## 6.3 Understanding the merging process

Imagine five observations:

```text
A     B          C     D          E
```

Initially, each observation forms its own cluster.

The algorithm calculates distances and merges nearby observations.

```text
Step 1:

(A,B)      (C,D)      (E)

Step 2:

(A,B)      (C,D,E)

Step 3:

(A,B,C,D,E)
```

The exact sequence depends on the distance metric and linkage method.

## 6.4 Linkage methods

Linkage determines how distances between clusters are calculated.

### Single linkage

Uses the shortest distance between observations belonging to different clusters.

\[
D(A,B)=\min_{a\in A,b\in B}d(a,b)
\]

### Complete linkage

Uses the largest distance between observations belonging to different clusters.

\[
D(A,B)=\max_{a\in A,b\in B}d(a,b)
\]

### Average linkage

Uses the average pairwise distance.

\[
D(A,B)=
\frac{1}{|A||B|}
\sum_{a\in A}\sum_{b\in B}d(a,b)
\]

### Ward linkage

Merges clusters in a way that minimizes the increase in within-cluster variance.

Ward linkage is commonly used with Euclidean distances.

## 6.5 Implementing hierarchical clustering

Create:

`04-PYTHON-CODE/14_hierarchical_clustering.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import dendrogram, linkage

X, _ = make_blobs(
    n_samples=100,
    centers=4,
    cluster_std=1.0,
    random_state=42
)

X_scaled = StandardScaler().fit_transform(X)

Z = linkage(
    X_scaled,
    method="ward"
)

plt.figure(figsize=(13, 7))

dendrogram(
    Z,
    truncate_mode="level",
    p=5
)

plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Observations or Cluster Groups")
plt.ylabel("Merge Distance")

plt.show()
```

## 6.6 Understanding dendrograms

A dendrogram represents the sequence of cluster mergers.

The vertical axis indicates the distance at which groups are merged.

A horizontal cut through the dendrogram can produce different numbers of clusters.

A higher cut generally produces fewer clusters.

A lower cut generally produces more clusters.

The cut should be selected based on the data and the purpose of the analysis, not appearance alone.

## 6.7 When should we use hierarchical clustering?

Useful applications include:

- Biological taxonomy.
- Document grouping.
- Customer segmentation.
- Gene-expression analysis.
- Scientific data exploration.
- Similarity analysis.

## 6.8 Limitations

- Can become computationally expensive for large datasets.
- Early merging decisions are generally not reversed.
- Sensitive to distance and linkage choices.
- Can be difficult to interpret for very large datasets.

---

# PART 07 — GAUSSIAN MIXTURE MODELS

## 7.1 What is a Gaussian Mixture Model?

A Gaussian Mixture Model (GMM) assumes that the observed data is generated from a combination of multiple probability distributions.

Each component represents a Gaussian distribution.

Unlike ordinary hard clustering, GMM provides probabilistic membership.

An observation may have different probabilities of belonging to different clusters.

For example:

| Observation | Cluster 1 | Cluster 2 |
|---|---:|---:|
| A | 0.95 | 0.05 |
| B | 0.60 | 0.40 |
| C | 0.15 | 0.85 |

Observation B has uncertain membership.

This is a powerful difference.

## 7.2 Understanding Gaussian distributions

A Gaussian distribution is also called a normal distribution.

Its mathematical form is:

\[
p(x)=
\frac{1}{\sqrt{2\pi\sigma^2}}
\exp\left(
-\frac{(x-\mu)^2}{2\sigma^2}
\right)
\]

Where:

- \(\mu\): mean.
- \(\sigma^2\): variance.
- \(x\): observation.

A Gaussian distribution is characterized by its mean and variance.

For multivariate data, we use a covariance matrix.

## 7.3 GMM mathematical foundation

A Gaussian mixture model can be expressed as:

\[
p(x)=
\sum_{k=1}^{K}
\pi_k
\mathcal{N}(x|\mu_k,\Sigma_k)
\]

Where:

- \(K\): number of Gaussian components.
- \(\pi_k\): mixing coefficient.
- \(\mu_k\): mean vector.
- \(\Sigma_k\): covariance matrix.
- \(\mathcal{N}\): Gaussian probability density.

The mixing coefficients satisfy:

\[
\sum_{k=1}^{K}\pi_k=1
\]

and:

\[
\pi_k\geq 0
\]

## 7.4 K-Means versus GMM

| Property | K-Means | GMM |
|---|---|---|
| Membership | Hard assignment | Probabilistic |
| Main objective | Minimize within-cluster distances | Maximize likelihood |
| Cluster shape | Voronoi-based partitions | Gaussian covariance structures |
| Overlapping groups | Limited representation | Probabilistic representation |
| Parameters | Centroids | Means, covariances, weights |

GMM is not automatically superior. Its suitability depends on whether a Gaussian mixture is a reasonable representation of the data.

## 7.5 Expectation-Maximization algorithm

GMM commonly uses the Expectation-Maximization (EM) algorithm.

EM alternates between two operations.

### E-step: Expectation

Estimate the probability that each observation belongs to each Gaussian component.

These probabilities are called responsibilities.

### M-step: Maximization

Update the parameters of the Gaussian distributions using the responsibilities.

The process repeats until convergence or a stopping condition is reached.

```mermaid
flowchart TD
    A[Initialize Gaussian Parameters] --> B[E-Step]
    B --> C[Calculate Responsibilities]
    C --> D[M-Step]
    D --> E[Update Means Covariances Weights]
    E --> F{Converged?}
    F -->|No| B
    F -->|Yes| G[Final Mixture Model]
```

## 7.6 GMM implementation

Create:

`04-PYTHON-CODE/15_gaussian_mixture_models.py`

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler

X, _ = make_blobs(
    n_samples=600,
    centers=3,
    cluster_std=1.4,
    random_state=42
)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

gmm = GaussianMixture(
    n_components=3,
    covariance_type="full",
    random_state=42,
    n_init=5
)

gmm.fit(X_scaled)

labels = gmm.predict(X_scaled)

probabilities = gmm.predict_proba(X_scaled)

plt.figure(figsize=(10, 7))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap="viridis",
    s=25
)

plt.title("Gaussian Mixture Model")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.show()

print("Converged:", gmm.converged_)
print("Iterations:", gmm.n_iter_)
print("BIC:", gmm.bic(X_scaled))
print("AIC:", gmm.aic(X_scaled))

print("First observation probabilities:")
print(probabilities[0])
```

## 7.7 Selecting the number of components

GMM requires us to select the number of components.

Two common model-selection criteria are:

### Akaike Information Criterion

\[
AIC=2p-2\ln(L)
\]

### Bayesian Information Criterion

\[
BIC=p\ln(n)-2\ln(L)
\]

Where:

- \(p\): number of estimated parameters.
- \(n\): number of observations.
- \(L\): maximized likelihood.

Lower AIC or BIC values indicate a preferred model among the candidates being compared under the respective criterion.

```python
from sklearn.mixture import GaussianMixture

results = []

for k in range(1, 9):

    model = GaussianMixture(
        n_components=k,
        random_state=42,
        n_init=5
    )

    model.fit(X_scaled)

    results.append({
        "components": k,
        "AIC": model.aic(X_scaled),
        "BIC": model.bic(X_scaled)
    })

for result in results:
    print(result)
```

---

# PART 08 — ADVANCED ANOMALY DETECTION

## 8.1 What is an anomaly?

An anomaly is an observation that differs substantially from expected patterns.

Examples:

- An unusual financial transaction.
- An abnormal sensor measurement.
- Unexpected network traffic.
- A manufacturing defect.
- An unusual customer behaviour pattern.

Anomaly detection is closely related to unsupervised learning because labels are often unavailable.

However, not every anomaly detector is strictly unsupervised. Some methods use labelled examples or semi-supervised assumptions.

## 8.2 Types of anomalies

### Point anomalies

An individual observation is unusual.

### Contextual anomalies

An observation is unusual within a particular context.

For example, a temperature may be normal in summer but unusual in winter.

### Collective anomalies

A group or sequence of observations is unusual even if individual observations appear normal.

## 8.3 Isolation Forest

Isolation Forest identifies anomalies by isolating observations through randomly selected features and split values.

Anomalies are often easier to isolate because they are relatively unusual.

The algorithm uses multiple isolation trees.

Observations that require shorter average path lengths to become isolated are more likely to be anomalous.

### Mathematical intuition

The anomaly score is related to average path length.

A common formulation is:

\[
s(x,n)=2^{-\frac{E[h(x)]}{c(n)}}
\]

Where:

- \(E[h(x)]\): average path length.
- \(c(n)\): normalization factor.
- \(n\): sample size.

Higher scores generally indicate stronger anomaly evidence in the original Isolation Forest formulation.

## 8.4 Isolation Forest implementation

Create:

`04-PYTHON-CODE/16_isolation_forest.py`

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest
from sklearn.datasets import make_blobs

X, _ = make_blobs(
    n_samples=500,
    centers=2,
    random_state=42
)

rng = np.random.default_rng(42)

outliers = rng.uniform(
    low=-10,
    high=10,
    size=(30, 2)
)

X_all = np.vstack([X, outliers])

model = IsolationForest(
    n_estimators=200,
    contamination=0.06,
    random_state=42
)

predictions = model.fit_predict(X_all)

normal = X_all[predictions == 1]
anomalies = X_all[predictions == -1]

plt.figure(figsize=(10, 7))

plt.scatter(
    normal[:, 0],
    normal[:, 1],
    label="Normal",
    s=25
)

plt.scatter(
    anomalies[:, 0],
    anomalies[:, 1],
    label="Anomalies",
    marker="x",
    s=60
)

plt.title("Isolation Forest Anomaly Detection")
plt.legend()
plt.show()

print("Detected anomalies:", len(anomalies))
```

Important:

The `contamination` parameter is an assumption about the expected proportion of anomalies. It should not be selected blindly.

---

# PART 09 — LOCAL OUTLIER FACTOR

## 9.1 What is LOF?

Local Outlier Factor (LOF) identifies observations that have substantially lower local density than their neighbours.

This makes it useful when local density matters more than global distance.

Imagine two regions:

- Region A is densely populated.
- Region B is relatively sparse.

An observation might be normal in Region B but unusual in Region A.

A purely global distance-based approach might struggle to understand this difference.

LOF compares local density.

## 9.2 Mathematical intuition

LOF considers:

1. The k-distance of an observation.
2. Its reachability distance.
3. Its local reachability density.
4. Its density relative to neighbouring observations.

Conceptually:

\[
LOF_k(p)=
\frac{
\sum_{o\in N_k(p)}
\frac{lrd_k(o)}{lrd_k(p)}
}{
|N_k(p)|
}
\]

Where:

- \(N_k(p)\): neighbourhood of observation \(p\).
- \(lrd_k\): local reachability density.

A score around 1 generally indicates similar local density to neighbouring observations.

Larger values can indicate local outlier behaviour.

## 9.3 LOF implementation

Create:

`04-PYTHON-CODE/17_local_outlier_factor.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.neighbors import LocalOutlierFactor

X, _ = make_blobs(
    n_samples=500,
    centers=3,
    cluster_std=[0.5, 1.0, 1.5],
    random_state=42
)

model = LocalOutlierFactor(
    n_neighbors=20,
    contamination=0.05
)

predictions = model.fit_predict(X)

normal = X[predictions == 1]
outliers = X[predictions == -1]

plt.figure(figsize=(10, 7))

plt.scatter(
    normal[:, 0],
    normal[:, 1],
    label="Normal"
)

plt.scatter(
    outliers[:, 0],
    outliers[:, 1],
    marker="x",
    label="Outliers"
)

plt.title("Local Outlier Factor")
plt.legend()
plt.show()

print("Outliers:", len(outliers))
```

## 9.4 One-Class SVM

One-Class Support Vector Machine learns a boundary around the majority of the training observations.

Observations outside that learned boundary can be identified as unusual.

It can be useful for anomaly detection when a representative sample of normal observations is available.

Important parameters include:

- `kernel`
- `gamma`
- `nu`

Python implementation:

```python
from sklearn.svm import OneClassSVM
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler

X, _ = make_blobs(
    n_samples=400,
    centers=1,
    cluster_std=1.0,
    random_state=42
)

X = StandardScaler().fit_transform(X)

model = OneClassSVM(
    kernel="rbf",
    gamma="scale",
    nu=0.05
)

predictions = model.fit_predict(X)

print("Normal:", (predictions == 1).sum())
print("Anomalies:", (predictions == -1).sum())
```

---

# PART 10 — CLUSTER EVALUATION

## 10.1 Why do we need evaluation?

An algorithm producing clusters does not automatically mean those clusters are useful.

We need to investigate:

- Are the clusters compact?
- Are the groups separated?
- Are the results stable?
- Are the clusters interpretable?
- Are the results useful for the application?

This is why clustering evaluation is essential.

## 10.2 Silhouette Score

The silhouette score measures how similar an observation is to its own cluster compared with other clusters.

\[
s(i)=\frac{b(i)-a(i)}{\max(a(i),b(i))}
\]

Where:

- \(a(i)\): average distance to observations in the same cluster.
- \(b(i)\): lowest average distance to another cluster.

The score ranges approximately from -1 to 1.

Interpretation:

| Score | General interpretation |
|---|---|
| Near 1 | Strong separation |
| Near 0 | Overlapping boundaries |
| Below 0 | Possible inappropriate assignment |

Python:

```python
from sklearn.metrics import silhouette_score

score = silhouette_score(
    X_scaled,
    labels
)

print("Silhouette Score:", score)
```

Do not calculate it blindly. It requires at least two clusters and fewer clusters than observations. Noise handling must also be considered.

## 10.3 Davies-Bouldin Index

The Davies-Bouldin Index evaluates similarity between clusters.

Lower values are generally preferred.

```python
from sklearn.metrics import davies_bouldin_score

score = davies_bouldin_score(
    X_scaled,
    labels
)

print("Davies-Bouldin Index:", score)
```

## 10.4 Calinski-Harabasz Index

The Calinski-Harabasz Index compares between-cluster dispersion with within-cluster dispersion.

Higher values are generally preferred.

```python
from sklearn.metrics import calinski_harabasz_score

score = calinski_harabasz_score(
    X_scaled,
    labels
)

print("Calinski-Harabasz Index:", score)
```

## 10.5 Important evaluation warning

These metrics are not universal measures of clustering quality.

For example:

- Silhouette score favours certain cluster structures.
- Davies-Bouldin depends on the geometry of clusters.
- Calinski-Harabasz may favour particular compact structures.
- DBSCAN noise points require special consideration.
- GMM probability assignments provide information that hard labels discard.

Use evaluation metrics together with visual inspection, domain knowledge and stability analysis.

---

# PART 11 — COMPARING ADVANCED ALGORITHMS

| Algorithm | Main strength | Main limitation |
|---|---|---|
| DBSCAN | Irregular clusters and noise | Varying densities |
| Hierarchical | Multilevel structure | Computational cost |
| GMM | Probabilistic membership | Gaussian assumptions |
| Isolation Forest | Efficient anomaly isolation | Parameter sensitivity |
| LOF | Local density anomalies | Neighbourhood sensitivity |
| One-Class SVM | Flexible decision boundaries | Scaling and tuning |

## 11.1 Algorithm selection framework

```mermaid
flowchart TD
    A[Understand Dataset] --> B{Main Objective?}
    B -->|Find Dense Groups| C[DBSCAN]
    B -->|Understand Hierarchy| D[Hierarchical Clustering]
    B -->|Probabilistic Groups| E[Gaussian Mixture Model]
    B -->|Find Unusual Points| F[Anomaly Detection]
    F --> G[Isolation Forest]
    F --> H[LOF]
    F --> I[One-Class SVM]
    C --> J[Evaluate]
    D --> J
    E --> J
    G --> J
    H --> J
    I --> J
```

---

# PART 12 — ADVANCED ENGINEERING CONSIDERATIONS

## 12.1 Feature scaling

Distance-based algorithms are affected by feature scales.

Consider:

- Annual income: 20,000–200,000.
- Customer visits: 1–50.

Without scaling, income may dominate Euclidean distance.

Standardization:

\[
z=\frac{x-\mu}{\sigma}
\]

Python:

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)
```

Fit the scaler only on the training data when working with a train/test workflow.

## 12.2 High-dimensional data

Distance-based methods can become less informative as dimensionality increases.

This is related to the curse of dimensionality.

Possible strategies include:

- Feature selection.
- PCA.
- Appropriate distance metrics.
- Domain-informed feature engineering.
- Dimensionality reduction before clustering.

Remember that dimensionality reduction may remove information important to a particular clustering task.

## 12.3 Reproducibility

Every experiment should record:

- Dataset.
- Preprocessing method.
- Feature list.
- Algorithm.
- Parameters.
- Random seed.
- Evaluation metrics.
- Execution time.
- Observations.

We are learning to become engineers, not merely users of machine learning libraries.

---

# PART 13 — REAL-WORLD APPLICATIONS

## 13.1 Customer segmentation

A company can discover groups of customers with similar purchasing behaviour.

Potential features:

- Purchase frequency.
- Total expenditure.
- Average order value.
- Time since last purchase.

Algorithms:

- DBSCAN.
- Hierarchical clustering.
- GMM.

## 13.2 Fraud detection

Financial institutions can use anomaly detection to identify unusual transactions for further investigation.

Potential methods:

- Isolation Forest.
- LOF.
- One-Class SVM.

A flagged transaction is not automatically fraudulent. It requires appropriate verification.

## 13.3 Manufacturing

Factories can analyse machine sensor data.

Unusual patterns may indicate:

- Equipment degradation.
- Sensor malfunction.
- Unexpected operating conditions.
- Potential maintenance requirements.

## 13.4 Healthcare research

Unsupervised learning can help researchers investigate patient subgroups and patterns in complex datasets.

Applications require careful validation, privacy protections and clinical interpretation.

## 13.5 Cybersecurity

Anomaly detection can help identify unusual network behaviour and potential security events.

---

# PART 14 — CONNECTION TO THE REST OF AI

## 14.1 Machine Learning and Deep Learning

Traditional unsupervised algorithms often operate directly on engineered numerical features.

Deep learning can learn representations from more complex data.

For example:

- Autoencoders can learn compressed representations.
- Variational autoencoders learn probabilistic latent representations.
- Contrastive learning can produce useful representations.
- Deep clustering combines representation learning and clustering objectives.

This creates a bridge between traditional machine learning and modern representation learning.

## 14.2 Connection to LLMs

Large Language Models can generate embeddings representing text.

These embeddings can be used for:

- Document clustering.
- Topic discovery.
- Semantic grouping.
- Duplicate detection.
- Knowledge organization.

For example, we could embed 10,000 documents and apply clustering to discover groups of related subjects.

## 14.3 Connection to RAG

Retrieval-Augmented Generation systems use external information to improve the responses of language models.

Unsupervised learning can support RAG through:

- Document grouping.
- Topic discovery.
- Corpus organization.
- Identifying duplicate documents.
- Discovering unusual or poorly represented documents.

A practical example:

```text
Documents
    |
    v
Text Processing
    |
    v
Embedding Generation
    |
    v
Vector Representations
    |
    v
Clustering and Organization
    |
    v
Vector Database
    |
    v
Retrieval
    |
    v
LLM
    |
    v
Grounded Answer
```

Clustering is an optional organizational component, not a mandatory step in every RAG system.

---

# PART 15 — COMPLETE ENGINEERING LABORATORY

## 15.1 Laboratory objective

We will build a comparative unsupervised learning experiment.

Our dataset will contain synthetic observations with different structures.

We will investigate:

1. DBSCAN.
2. Hierarchical clustering.
3. Gaussian Mixture Models.
4. Isolation Forest.
5. Clustering evaluation.

## 15.2 Project structure

```text
MONTH-05-MACHINE-LEARNING/
|
+-- 04-PYTHON-CODE/
|   |
|   +-- 13_dbscan_fundamentals.py
|   +-- 14_hierarchical_clustering.py
|   +-- 15_gaussian_mixture_models.py
|   +-- 16_isolation_forest.py
|   +-- 17_local_outlier_factor.py
|   +-- 18_one_class_svm.py
|   +-- 19_clustering_evaluation.py
|   +-- 20_algorithm_comparison.py
|
+-- 05-PROJECTS/
|   |
|   +-- 01-DBSCAN-CLUSTERING/
|   +-- 02-HIERARCHICAL-CLUSTERING/
|   +-- 03-GMM-ANALYSIS/
|   +-- 04-ADVANCED-ANOMALY-DETECTION/
|
+-- 08-EXPERIMENTS/
|
+-- 07-ASSESSMENTS/
|
+-- MONTH_05_COMPLETION_TRACKER.md
```

## 15.3 Comprehensive comparison experiment

Create:

`04-PYTHON-CODE/20_algorithm_comparison.py`

```python
import time
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler

from sklearn.cluster import DBSCAN, AgglomerativeClustering
from sklearn.mixture import GaussianMixture

from sklearn.metrics import silhouette_score

X, _ = make_blobs(
    n_samples=600,
    centers=4,
    cluster_std=1.1,
    random_state=42
)

X = StandardScaler().fit_transform(X)

models = {
    "DBSCAN": DBSCAN(
        eps=0.35,
        min_samples=5
    ),

    "Hierarchical": AgglomerativeClustering(
        n_clusters=4,
        linkage="ward"
    ),

    "GMM": GaussianMixture(
        n_components=4,
        random_state=42
    )
}

results = []

for name, model in models.items():

    start = time.perf_counter()

    if name == "GMM":
        labels = model.fit_predict(X)
    else:
        labels = model.fit_predict(X)

    duration = time.perf_counter() - start

    unique = set(labels)
    cluster_count = len(unique - {-1})

    score = None

    if cluster_count >= 2:

        mask = labels != -1

        if mask.sum() > cluster_count:
            score = silhouette_score(
                X[mask],
                labels[mask]
            )

    results.append({
        "Algorithm": name,
        "Clusters": cluster_count,
        "Silhouette": score,
        "Execution Time": duration
    })

results_df = pd.DataFrame(results)

print(results_df)

results_df.to_csv(
    "unsupervised_comparison.csv",
    index=False
)
```

Important: This is an introductory comparison, not a perfectly controlled benchmark. The algorithms have different assumptions and DBSCAN may identify a different number of clusters. A rigorous comparison should also consider parameter tuning, stability and cluster structure.

---

# PART 16 — FOUR ENGINEERING PROJECTS

## PROJECT 1 — DBSCAN CLUSTERING ENGINE

**Objective:** Build an application that identifies irregularly shaped clusters.

Tasks:

1. Generate or obtain a dataset.
2. Inspect the data.
3. Perform preprocessing.
4. Scale numerical features.
5. Implement DBSCAN.
6. Tune epsilon.
7. Tune minimum samples.
8. Visualize clusters.
9. Identify noise.
10. Document findings.

Deliverables:

- Python source code.
- Cluster visualization.
- Parameter experiment table.
- Technical report.

## PROJECT 2 — HIERARCHICAL CUSTOMER SEGMENTATION

**Objective:** Discover customer groups and hierarchical relationships.

Tasks:

1. Prepare customer data.
2. Select relevant features.
3. Standardize features.
4. Calculate linkage.
5. Generate a dendrogram.
6. Select a clustering cut.
7. Interpret groups.
8. Compare linkage strategies.

Deliverables:

- Dendrogram.
- Cluster assignments.
- Customer profile table.
- Final report.

## PROJECT 3 — GAUSSIAN MIXTURE ANALYSIS

**Objective:** Investigate probabilistic cluster membership.

Tasks:

1. Prepare the dataset.
2. Fit several GMM configurations.
3. Compare covariance types.
4. Examine responsibilities.
5. Calculate AIC.
6. Calculate BIC.
7. Compare component counts.
8. Visualize probability distributions.

Deliverables:

- GMM implementation.
- Probability table.
- Model comparison.
- Experiment report.

## PROJECT 4 — ADVANCED ANOMALY DETECTION

**Objective:** Develop an anomaly detection pipeline.

Tasks:

1. Prepare normal and unusual observations.
2. Implement Isolation Forest.
3. Implement LOF.
4. Implement One-Class SVM.
5. Compare anomaly scores.
6. Investigate false positives.
7. Examine sensitivity to parameters.
8. Document the final findings.

Deliverables:

- Three anomaly detection implementations.
- Comparison charts.
- Anomaly report.
- Engineering documentation.

---

# PART 17 — EXPERIMENTATION AND DOCUMENTATION

For every experiment, use the following structure:

| Field | Description |
|---|---|
| Experiment ID | Unique identifier |
| Dataset | Dataset name |
| Algorithm | Algorithm selected |
| Parameters | Configuration |
| Preprocessing | Scaling and transformations |
| Metrics | Evaluation results |
| Execution time | Runtime |
| Findings | Observations |
| Limitations | Identified weaknesses |

Never report only the best result.

Explain why it was obtained and whether it is meaningful for the problem.

---

# PART 18 — COMMON MISTAKES

1. Assuming every dataset has spherical clusters.
2. Applying DBSCAN without scaling.
3. Selecting epsilon without investigation.
4. Treating every noise observation as an error.
5. Assuming GMM always produces better clusters.
6. Ignoring the covariance structure.
7. Misinterpreting dendrograms.
8. Comparing clustering algorithms using only one metric.
9. Ignoring high-dimensional distance problems.
10. Assuming detected anomalies are necessarily fraudulent or defective.
11. Ignoring the influence of preprocessing.
12. Reporting clustering results without explaining their practical meaning.

---

# PART 19 — FINAL ASSESSMENT

## SECTION A — CONCEPTUAL QUESTIONS

1. What is advanced unsupervised learning?
2. Why can K-Means struggle with irregularly shaped clusters?
3. What does DBSCAN stand for?
4. What is epsilon?
5. What is minimum samples?
6. Explain core, border and noise points.
7. What is hierarchical clustering?
8. Explain agglomerative clustering.
9. What is a dendrogram?
10. What is Gaussian Mixture Modeling?
11. What is probabilistic cluster membership?
12. Explain the EM algorithm.
13. What is Isolation Forest?
14. How does LOF differ from Isolation Forest?
15. What is One-Class SVM?

## SECTION B — MATHEMATICAL QUESTIONS

1. Derive the Euclidean distance formula.
2. Explain the epsilon neighbourhood.
3. Explain the DBSCAN core-point condition.
4. Explain single linkage.
5. Explain complete linkage.
6. Explain Ward linkage.
7. Write the Gaussian probability density function.
8. Explain the GMM mixture equation.
9. Explain the responsibility calculation.
10. Interpret the silhouette score.

## SECTION C — PYTHON PRACTICALS

1. Implement DBSCAN.
2. Visualize a dendrogram.
3. Implement a Gaussian Mixture Model.
4. Compare GMM component counts using BIC.
5. Implement Isolation Forest.
6. Implement Local Outlier Factor.
7. Compare anomaly detection methods.
8. Calculate clustering evaluation metrics.
9. Save experimental results to CSV.
10. Produce a reproducible experiment.

## SECTION D — ENGINEERING THINKING

1. A dataset contains irregularly shaped groups. Which algorithm would you investigate first, and why?
2. A dataset contains groups with substantially different densities. What limitation should you investigate?
3. A customer may partially belong to two segments. Which model offers probabilistic membership?
4. A factory wants to identify unusual sensor behaviour. Which anomaly detection methods could be evaluated?
5. How could clustering help organize documents before building a RAG system?

---

# PART 20 — LESSON COMPLETION CHECKLIST

- [ ] Understand advanced unsupervised learning.
- [ ] Understand DBSCAN.
- [ ] Derive the DBSCAN neighbourhood condition.
- [ ] Implement DBSCAN.
- [ ] Understand hierarchical clustering.
- [ ] Interpret dendrograms.
- [ ] Understand linkage methods.
- [ ] Understand Gaussian distributions.
- [ ] Understand Gaussian Mixture Models.
- [ ] Understand Expectation-Maximization.
- [ ] Implement GMM.
- [ ] Understand Isolation Forest.
- [ ] Implement LOF.
- [ ] Understand One-Class SVM.
- [ ] Evaluate clustering results.
- [ ] Compare algorithms.
- [ ] Complete four engineering projects.
- [ ] Document experiments.
- [ ] Complete the final examination.

---

# FINAL MESSAGE

Advanced unsupervised learning teaches us to discover patterns that are not explicitly provided in a dataset.

We are moving beyond simply fitting algorithms.

We are learning how to investigate complex data, identify meaningful structures, understand uncertainty, detect unusual observations and develop reliable machine learning systems.

Remember:

**An algorithm producing clusters is not the same as an algorithm discovering useful knowledge.**

Our responsibility as machine learning engineers is to establish whether the discovered patterns are meaningful, reproducible and useful.

**NEXT: LESSON 12 — DIMENSIONALITY REDUCTION AND REPRESENTATION LEARNING**

In the next lesson, we will build on our previous PCA knowledge and explore more advanced ways to represent high-dimensional data, including nonlinear dimensionality reduction and manifold learning.

We are building the foundations of a real AI Systems Engineer.

**LEARN · IMPLEMENT · EXPERIMENT · BUILD · DOCUMENT**