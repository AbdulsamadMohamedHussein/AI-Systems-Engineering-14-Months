# LESSON 08 — ENSEMBLE LEARNING

## From Individual Machine Learning Models to Powerful Predictive Systems

**Programme:** AI Systems Engineering — 14-Month Professional Programme  
**Module:** Month 05 — Machine Learning Engineering  
**Level:** Intermediate to Advanced  
**Language:** Python 3.x  
**Core Libraries:** NumPy, Pandas, Matplotlib, Scikit-learn  
**Advanced Libraries:** XGBoost, LightGBM, CatBoost  
**Status:** Active Learning

---

# TABLE OF CONTENTS

1. Introduction to Ensemble Learning
2. Why Do We Need Ensemble Learning?
3. The Fundamental Idea of Combining Models
4. Single Models vs Ensemble Models
5. Understanding Model Diversity
6. Bias, Variance and Ensemble Learning
7. The Mathematics of Ensemble Learning
8. Majority Voting
9. Hard Voting and Soft Voting
10. Averaging and Weighted Averaging
11. Bagging — Bootstrap Aggregating
12. Bootstrap Sampling
13. Decision Trees as Ensemble Components
14. Random Forest
15. How Random Forest Works Internally
16. Feature Randomness and Tree Diversity
17. Random Forest Mathematics
18. Random Forest Classification
19. Random Forest Regression
20. Out-of-Bag Evaluation
21. Feature Importance
22. Extra Trees
23. Boosting Fundamentals
24. Sequential Learning
25. AdaBoost
26. Gradient Boosting
27. Loss Functions in Boosting
28. Gradient Descent and Boosting
29. XGBoost
30. LightGBM
31. CatBoost
32. Bagging vs Boosting
33. Stacking
34. Blending
35. Ensemble Model Evaluation
36. Hyperparameter Optimization
37. Preventing Overfitting
38. Computational Cost and Efficiency
39. Handling Imbalanced Datasets
40. Practical Machine Learning Laboratories
41. Complete Classification Project
42. Complete Regression Project
43. Advanced Engineering Applications
44. Ensemble Learning in Modern AI Systems
45. Professional Coding Standards
46. Debugging and Common Mistakes
47. Practical Assignments
48. Final Examination
49. Lesson Summary
50. Preparation for Lesson 09

---

# PART 01 — INTRODUCTION TO ENSEMBLE LEARNING

## 1.1 What are we learning?

Welcome to Lesson 08.

In the previous lesson, we studied individual supervised machine learning algorithms, including:

- Linear Regression
- Logistic Regression
- K-Nearest Neighbors
- Decision Trees
- Naive Bayes
- Support Vector Machines

Each algorithm approaches prediction differently.

For example:

A Decision Tree makes predictions by following a sequence of decisions.

A Logistic Regression model estimates probabilities using a mathematical function.

A K-Nearest Neighbors model compares a new observation with nearby training observations.

A Support Vector Machine searches for a decision boundary that separates classes.

All these algorithms can produce useful predictions. However, individual models can make mistakes.

An important question therefore emerges:

**Can we combine several models so that the resulting system makes better predictions than an individual model?**

The answer is yes, under suitable conditions.

This is the central idea of ensemble learning.

## 1.2 Definition of ensemble learning

Ensemble learning is a machine learning approach in which multiple predictive models are combined to produce a collective prediction.

Instead of depending entirely on one model, an ensemble uses several models to make a decision.

The individual models are often called:

- Base learners
- Weak learners
- Component models
- Ensemble members

The final combined system is called an ensemble model.

An ensemble may combine:

- Multiple decision trees.
- Different machine learning algorithms.
- Multiple versions of the same algorithm.
- Models trained on different samples.
- Models trained using different features.

The objective is to improve predictive performance, stability or robustness.

## 1.3 A simple real-world example

Imagine you want to predict whether a customer will purchase a product.

You build three independent predictive models.

| Model | Prediction |
|---|---|
| Decision Tree | Purchase |
| Logistic Regression | Purchase |
| KNN | No purchase |

If you use majority voting, the final prediction is:

**Purchase.**

The ensemble uses the combined opinions of the three models.

However, this does not automatically guarantee a better result. If all models make similar mistakes, combining them might provide little benefit.

That leads us to one of the most important concepts in this lesson: diversity.

## 1.4 Ensemble architecture

```mermaid
flowchart TD
    A[Training Dataset] --> B[Model 1]
    A --> C[Model 2]
    A --> D[Model 3]
    B --> E[Ensemble Combiner]
    C --> E
    D --> E
    E --> F[Final Prediction]
```

The architecture has three important stages:

1. Individual models learn from training data.
2. Their predictions are collected.
3. A combination strategy generates the final prediction.

## 1.5 Why is ensemble learning important?

Ensemble learning is important because real-world datasets are often complicated.

A single model may struggle with:

- Complex relationships.
- Noisy observations.
- Unstable decision boundaries.
- High-dimensional features.
- Different patterns across subgroups.
- Nonlinear relationships.

Combining models can help reduce some of these limitations.

Applications include:

- Fraud detection.
- Credit-risk assessment.
- Medical image classification.
- Customer churn prediction.
- Demand forecasting.
- Industrial anomaly detection.
- Predictive maintenance.
- Recommendation systems.

An ensemble is not necessarily the best solution for every problem. A simpler model may be preferable when interpretability, latency or computational cost is especially important.

---

# PART 02 — WHY DO WE NEED ENSEMBLE LEARNING?

## 2.1 The problem with relying on one model

Suppose we train a Decision Tree to classify whether a customer will purchase a product.

The model learns patterns from historical examples.

However, a small change in the training dataset may produce a noticeably different tree.

This is particularly relevant to decision trees because they can be sensitive to the training observations.

Imagine training three decision trees:

| Tree | Training sample | Prediction |
|---|---|---|
| Tree A | Dataset A | Purchase |
| Tree B | Dataset B | No purchase |
| Tree C | Dataset C | Purchase |

Each tree learns slightly different patterns.

Instead of relying on one tree, we can combine them.

The collective prediction may become more stable.

## 2.2 The three major ideas

Ensemble learning is closely connected to three statistical concepts:

1. Bias.
2. Variance.
3. Diversity.

### Bias

Bias describes systematic error caused by assumptions or limitations in a learning algorithm.

A model with high bias may be too simple to capture important patterns.

For example, a linear model may struggle with a highly nonlinear relationship.

### Variance

Variance describes how sensitive a model is to changes in its training dataset.

A high-variance model may learn substantially different patterns when trained on different samples.

Decision trees can exhibit high variance, particularly when they are deep.

### Diversity

Diversity describes how differently the component models behave.

If all models make exactly the same predictions and errors, combining them offers little opportunity for improvement.

If models make different errors, a suitable combination strategy may improve the final prediction.

## 2.3 The bias-variance perspective

The expected prediction error can be understood through the decomposition:

\[
E[(Y-\hat f(X))^2]
=
Bias^2+\text{Variance}+\text{Noise}
\]

Where:

- \(Y\): Actual target value.
- \(\hat f(X)\): Model prediction.
- Bias: Systematic prediction error.
- Variance: Sensitivity to training data.
- Noise: Irreducible uncertainty.

This decomposition is particularly useful for understanding regression under standard assumptions.

Different ensemble methods affect bias and variance differently.

| Technique | Main purpose |
|---|---|
| Bagging | Primarily reduce variance |
| Random Forest | Reduce variance through bagging and feature randomness |
| Boosting | Sequentially improve predictive performance and often reduce bias |
| Stacking | Learn how to combine different models |

These are general tendencies, not guarantees.

---

# PART 03 — MODEL DIVERSITY

## 3.1 What is model diversity?

Model diversity means that individual models do not behave identically.

Consider four models predicting the same target.

```text
MODEL A: Purchase
MODEL B: Purchase
MODEL C: No purchase
MODEL D: Purchase
```

The models disagree in one prediction.

That disagreement creates an opportunity for a voting strategy to combine their outputs.

However, diversity alone is insufficient. Models must also provide useful predictive information.

A collection of completely inaccurate models will not automatically become accurate simply because their predictions differ.

## 3.2 Sources of diversity

We can create diversity by changing:

**Training observations**

Different models can train on different samples of the original dataset.

**Features**

Models can use different subsets of available features.

**Algorithms**

We can combine Decision Trees, Logistic Regression, SVM and other algorithms.

**Hyperparameters**

Models can use different depths, learning rates or regularization strengths.

**Random initialization**

Some learning algorithms produce different results under different random seeds.

## 3.3 Correlation between model errors

An important mathematical idea is that the errors of different models may be correlated.

Suppose we combine \(M\) models with equal weights.

If their errors have equal variance \(\sigma^2\) and equal pairwise correlation \(\rho\), then the variance of their average errors is:

\[
Var(\bar{\epsilon})
=
\sigma^2\left(
\rho+\frac{1-\rho}{M}
\right)
\]

This equation is extremely important.

It shows that increasing the number of models can reduce the uncorrelated portion of the error.

However, the correlated portion remains.

If every model makes nearly identical errors, the benefits of adding more models become limited.

**Engineering lesson:** The goal is not merely to create many models. The goal is to create useful models whose errors are not excessively correlated.

---

# PART 04 — MATHEMATICAL FOUNDATIONS

## 4.1 Understanding prediction combination

For regression, suppose we have three models:

\[
f_1(x),f_2(x),f_3(x)
\]

Their predictions are:

\[
f_1(x)=100
\]

\[
f_2(x)=110
\]

\[
f_3(x)=105
\]

The average prediction is:

\[
\hat y=
\frac{100+110+105}{3}
\]

\[
\hat y=105
\]

This is a simple ensemble.

## 4.2 Weighted averaging

Not all models necessarily have the same predictive quality.

We can assign different weights.

\[
\hat y=
w_1f_1(x)+w_2f_2(x)+w_3f_3(x)
\]

Subject to:

\[
w_1+w_2+w_3=1
\]

Suppose:

- Model 1 predicts 100.
- Model 2 predicts 110.
- Model 3 predicts 105.

And their weights are:

- \(w_1=0.5\)
- \(w_2=0.3\)
- \(w_3=0.2\)

Then:

\[
\hat y=
0.5(100)+0.3(110)+0.2(105)
\]

\[
\hat y=103
\]

The first model contributes more strongly.

Weights should be selected using appropriate validation data rather than chosen simply because one model appears better on training data.

## 4.3 Classification voting

For classification, models may produce class predictions or probabilities.

Suppose three models predict:

```text
Model 1: Class A
Model 2: Class A
Model 3: Class B
```

Majority voting gives:

\[
\hat y=\operatorname{mode}(A,A,B)
\]

Therefore:

\[
\hat y=A
\]

This is called hard voting.

Soft voting instead combines class probabilities.

---

# PART 05 — HARD VOTING AND SOFT VOTING

## 5.1 Hard voting

Hard voting combines the final class predictions of individual classifiers.

Mathematically:

\[
\hat y=
\operatorname{mode}
\left(
h_1(x),h_2(x),...,h_M(x)
\right)
\]

Example:

```python
predictions = [
    "Purchase",
    "Purchase",
    "No Purchase",
    "Purchase",
    "No Purchase"
]

from collections import Counter

counts = Counter(predictions)

final_prediction = counts.most_common(1)[0][0]

print("Final prediction:", final_prediction)
```

Expected output:

```text
Final prediction: Purchase
```

Hard voting is straightforward, but it does not consider how confident each model is.

## 5.2 Soft voting

Soft voting combines predicted probabilities.

Suppose three models predict the probability of a customer purchasing a product:

| Model | Purchase probability |
|---|---:|
| Model 1 | 0.90 |
| Model 2 | 0.80 |
| Model 3 | 0.20 |

Average probability:

\[
P(Purchase)=\frac{0.90+0.80+0.20}{3}
\]

\[
P(Purchase)=0.6333
\]

If the classification threshold is 0.5, the final prediction is Purchase.

Soft voting can use more information than hard voting, but probability estimates should be sufficiently calibrated and comparable.

## 5.3 Python implementation

```python
import numpy as np

probabilities = np.array([
    [0.90, 0.10],
    [0.80, 0.20],
    [0.20, 0.80]
])

average_probabilities = probabilities.mean(axis=0)

predicted_class = np.argmax(average_probabilities)

print("Average probabilities:", average_probabilities)
print("Predicted class:", predicted_class)
```

Expected output:

```text
Average probabilities: [0.63333333 0.36666667]
Predicted class: 0
```

Here, class 0 represents Purchase.

---

# PART 06 — BAGGING: BOOTSTRAP AGGREGATING

## 6.1 What is bagging?

Bagging stands for Bootstrap Aggregating.

It is an ensemble technique that trains multiple models using different bootstrap samples of the original training dataset.

The individual predictions are then combined.

The central objective is to improve stability and reduce variance.

Bagging is particularly useful with unstable learning algorithms such as deep decision trees.

## 6.2 Understanding bootstrap sampling

Bootstrap sampling means drawing observations from a dataset with replacement.

Suppose our original dataset contains:

```text
A B C D E
```

One bootstrap sample might be:

```text
A C C E B
```

Another might be:

```text
D D A B E
```

Notice that some observations appear multiple times, while others may not appear in a particular sample.

Each bootstrap sample generally has the same number of observations as the original dataset.

## 6.3 Bagging architecture

```mermaid
flowchart TD
    A[Original Training Dataset] --> B[Bootstrap Sample 1]
    A --> C[Bootstrap Sample 2]
    A --> D[Bootstrap Sample 3]
    B --> E[Decision Tree 1]
    C --> F[Decision Tree 2]
    D --> G[Decision Tree 3]
    E --> H[Aggregation]
    F --> H
    G --> H
    H --> I[Final Prediction]
```

## 6.4 Python: bootstrap sampling from scratch

```python
import numpy as np

data = np.array([10, 20, 30, 40, 50])

rng = np.random.default_rng(42)

sample = rng.choice(
    data,
    size=len(data),
    replace=True
)

print("Original dataset:", data)
print("Bootstrap sample:", sample)
```

Explanation:

- `data` contains the original observations.
- `size=len(data)` requests five observations.
- `replace=True` allows repeated selections.
- `default_rng(42)` provides reproducibility.

## 6.5 Why does bagging reduce variance?

Suppose several models are trained on different bootstrap samples.

Their predictions may differ because each model sees a slightly different training dataset.

When their predictions are averaged, some individual fluctuations can cancel.

This is why bagging is especially useful for high-variance models.

However, bagging does not guarantee a reduction in bias.

## 6.6 Bagging with Scikit-learn

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import BaggingClassifier
from sklearn.metrics import accuracy_score

X, y = make_classification(
    n_samples=2000,
    n_features=12,
    n_informative=8,
    n_redundant=2,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

base_model = DecisionTreeClassifier(
    random_state=42
)

bagging_model = BaggingClassifier(
    estimator=base_model,
    n_estimators=100,
    max_samples=0.8,
    bootstrap=True,
    random_state=42,
    n_jobs=-1
)

bagging_model.fit(X_train, y_train)

predictions = bagging_model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Bagging accuracy:", accuracy)
```

Note: The `estimator` argument is used in modern Scikit-learn versions. Older versions may use `base_estimator`.

---

# PART 07 — RANDOM FOREST

## 7.1 What is Random Forest?

Random Forest is one of the most widely used ensemble learning algorithms.

It combines multiple decision trees.

Each tree is trained using a bootstrap sample, and feature randomness is introduced when selecting candidate splits.

The individual trees make predictions, which are combined to produce the final result.

For classification, the forest generally uses voting.

For regression, it generally averages the tree predictions.

## 7.2 Why is it called Random Forest?

The name has two parts.

**Random:** Randomness is introduced through bootstrap samples and feature selection.

**Forest:** Many decision trees form the ensemble.

One decision tree is a tree.

Many appropriately randomized decision trees form a forest.

## 7.3 Random Forest architecture

```mermaid
flowchart TD
    A[Training Dataset] --> B[Bootstrap Sample 1]
    A --> C[Bootstrap Sample 2]
    A --> D[Bootstrap Sample 3]
    B --> E[Randomized Decision Tree 1]
    C --> F[Randomized Decision Tree 2]
    D --> G[Randomized Decision Tree 3]
    E --> H[Forest Aggregation]
    F --> H
    G --> H
    H --> I[Final Prediction]
```

## 7.4 How Random Forest works

The process can be explained in eight stages.

1. Start with a training dataset.
2. Create bootstrap samples.
3. Train a decision tree on each sample.
4. At each split, consider a randomly selected subset of features.
5. Select the best split from the candidate features.
6. Grow the trees according to the configured stopping rules.
7. Collect predictions from all trees.
8. Aggregate predictions.

The feature-selection mechanism is particularly important because it helps reduce correlation between trees.

## 7.5 Classification example

Suppose a forest contains five trees.

Their predictions are:

```text
Tree 1: Class A
Tree 2: Class B
Tree 3: Class A
Tree 4: Class A
Tree 5: Class B
```

Voting:

- Class A: 3 votes.
- Class B: 2 votes.

Final prediction:

Class A.

Mathematically:

\[
\hat y=
\operatorname{mode}
\{T_1(x),T_2(x),...,T_M(x)\}
\]

## 7.6 Regression example

Suppose five trees predict house prices:

```text
Tree 1: 250,000
Tree 2: 260,000
Tree 3: 245,000
Tree 4: 255,000
Tree 5: 265,000
```

The forest prediction is:

\[
\hat y=
\frac{250000+260000+245000+255000+265000}{5}
\]

\[
\hat y=255000
\]

The result is the average prediction.

## 7.7 Important Random Forest hyperparameters

| Hyperparameter | Meaning |
|---|---|
| n_estimators | Number of trees |
| max_depth | Maximum tree depth |
| min_samples_split | Minimum observations needed to split |
| min_samples_leaf | Minimum observations in a leaf |
| max_features | Number or proportion of features considered at each split |
| bootstrap | Whether bootstrap samples are used |
| max_samples | Number or fraction of observations sampled |
| class_weight | Class weighting strategy |
| random_state | Random seed |
| n_jobs | Parallel processing configuration |

## 7.8 Python: Random Forest classification

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

X, y = make_classification(
    n_samples=3000,
    n_features=15,
    n_informative=10,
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

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1,
    max_features="sqrt",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))
print(confusion_matrix(y_test, predictions))
```

## 7.9 Python: Random Forest regression

```python
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

X, y = make_regression(
    n_samples=3000,
    n_features=10,
    noise=15,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=None,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("MAE:", mae)
print("RMSE:", rmse)
```

## 7.10 Random Forest feature importance

A Random Forest can estimate feature importance using the reduction in impurity contributed by each feature across the trees.

```python
import pandas as pd
import matplotlib.pyplot as plt

importance = pd.Series(
    model.feature_importances_,
    index=[f"Feature_{i}" for i in range(X.shape[1])]
)

importance = importance.sort_values(ascending=False)

importance.plot(
    kind="bar",
    figsize=(12, 5),
    title="Random Forest Feature Importance"
)

plt.ylabel("Importance")
plt.tight_layout()
plt.show()
```

Important limitation:

Impurity-based importance can favour variables with many possible split points. It can also be misleading when features are strongly correlated.

Permutation importance is a useful complementary technique.

---

# PART 08 — EXTRA TREES

## 8.1 What are Extremely Randomized Trees?

Extra Trees, short for Extremely Randomized Trees, is another tree-based ensemble algorithm.

It is related to Random Forest but introduces additional randomness into the split-selection process.

Random Forest generally selects the best split among randomly selected candidate features.

Extra Trees introduces randomness into the split thresholds as well, then selects the best among those randomized candidates.

The precise behaviour also depends on the bootstrap configuration.

## 8.2 Python implementation

```python
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X, y = make_classification(
    n_samples=2000,
    n_features=12,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = ExtraTreesClassifier(
    n_estimators=150,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Extra Trees accuracy:",
      accuracy_score(y_test, predictions))
```

Extra Trees can be computationally efficient and may perform well on many tabular datasets, but performance must be evaluated experimentally.

---

# PART 09 — BOOSTING FUNDAMENTALS

## 9.1 What is boosting?

Boosting is an ensemble learning strategy in which models are trained sequentially or through an additive optimization process.

Unlike ordinary bagging, where component models can often be trained independently, boosting builds a sequence of learners that progressively improve the overall prediction.

The general idea is:

- Build an initial model.
- Identify what the current model does poorly.
- Add another learner that improves the prediction.
- Repeat the process.
- Combine the learners into a final model.

Boosting is particularly important for structured and tabular data.

## 9.2 Bagging versus boosting

| Property | Bagging | Boosting |
|---|---|---|
| Training | Usually parallel | Sequential or stage-wise |
| Main mechanism | Bootstrap sampling | Iterative improvement |
| Main tendency | Reduce variance | Improve predictive fit |
| Base models | Often independent | Dependent on previous stages |
| Example | Random Forest | AdaBoost, Gradient Boosting |

## 9.3 Boosting architecture

```mermaid
flowchart TD
    A[Training Data] --> B[Initial Model]
    B --> C[Evaluate Current Errors]
    C --> D[Train Next Learner]
    D --> E[Update Ensemble]
    E --> F{More boosting rounds?}
    F -->|Yes| C
    F -->|No| G[Final Ensemble]
```

---

# PART 10 — ADABOOST

## 10.1 What is AdaBoost?

AdaBoost stands for Adaptive Boosting.

It is a boosting algorithm that combines weak learners into a stronger ensemble.

A common introductory example uses decision stumps.

A decision stump is a decision tree with only one split.

AdaBoost increases the importance of observations that previous learners classified incorrectly.

Subsequent learners therefore pay greater attention to difficult observations.

## 10.2 Understanding sample weights

Imagine a classification dataset with five observations.

Initially, each observation has equal weight:

\[
w_i=\frac{1}{5}=0.2
\]

A weak learner is trained.

Suppose it misclassifies one observation.

AdaBoost adjusts sample weights so that difficult observations receive greater emphasis in the next training stage.

This process repeats.

## 10.3 AdaBoost mathematics

For a binary classification setting, the weighted error of learner \(t\) can be written as:

\[
\epsilon_t=
\frac{
\sum_{i=1}^{N}w_i I(y_i\neq h_t(x_i))
}{
\sum_{i=1}^{N}w_i
}
\]

Where:

- \(N\): Number of observations.
- \(w_i\): Weight of observation \(i\).
- \(y_i\): Actual class.
- \(h_t(x_i)\): Prediction from learner \(t\).
- \(I\): Indicator function.

A common learner weight is:

\[
\alpha_t=
\frac{1}{2}
\ln\left(
\frac{1-\epsilon_t}{\epsilon_t}
\right)
\]

For a learner with a lower weighted error, the resulting learner weight is larger.

The original AdaBoost algorithm uses specific assumptions and update rules. Multiclass and library implementations may use different formulations.

## 10.4 Python implementation

```python
from sklearn.ensemble import AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X, y = make_classification(
    n_samples=2000,
    n_features=10,
    n_informative=7,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

stump = DecisionTreeClassifier(
    max_depth=1,
    random_state=42
)

model = AdaBoostClassifier(
    estimator=stump,
    n_estimators=100,
    learning_rate=0.5,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("AdaBoost accuracy:",
      accuracy_score(y_test, predictions))
```

---

# PART 11 — GRADIENT BOOSTING

## 11.1 Understanding Gradient Boosting

Gradient Boosting is an ensemble method that builds an additive predictive model by optimizing a loss function.

Each new learner is trained to improve the current ensemble.

In many common implementations, decision trees are used as weak learners.

The key difference from the basic AdaBoost explanation is that Gradient Boosting uses gradients of a loss function to guide the improvement process.

This makes the framework flexible.

It can support:

- Regression.
- Classification.
- Different loss functions.
- Different prediction objectives.

## 11.2 The additive model

The ensemble can be expressed as:

\[
F_M(x)=F_0(x)+
\sum_{m=1}^{M}\eta h_m(x)
\]

Where:

- \(F_0(x)\): Initial prediction.
- \(h_m(x)\): Learner added at boosting stage \(m\).
- \(M\): Number of boosting stages.
- \(\eta\): Learning rate.

The learning rate controls how strongly each learner contributes.

A smaller learning rate often requires more boosting stages.

## 11.3 Gradient descent connection

Gradient descent updates model parameters in a direction that reduces a loss function.

The general parameter update is:

\[
\theta_{t+1}
=
\theta_t-\eta\nabla_\theta L(\theta_t)
\]

Gradient Boosting extends this optimization intuition to function space.

Instead of updating only a fixed vector of parameters, it adds functions that approximate directions of improvement.

## 11.4 Residual intuition

For squared-error regression, a new learner can be fitted to the current residuals:

\[
r_i=y_i-F(x_i)
\]

Where:

- \(y_i\): Actual value.
- \(F(x_i)\): Current ensemble prediction.
- \(r_i\): Residual.

The new learner attempts to predict these residuals.

The ensemble then updates:

\[
F_{\text{new}}(x)
=
F_{\text{old}}(x)+\eta h(x)
\]

This residual interpretation is especially useful for understanding squared-error Gradient Boosting.

For other loss functions, the algorithm uses negative gradients or related pseudo-residuals.

## 11.5 Python implementation

```python
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

X, y = make_classification(
    n_samples=3000,
    n_features=15,
    n_informative=10,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = GradientBoostingClassifier(
    n_estimators=150,
    learning_rate=0.05,
    max_depth=3,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(classification_report(y_test, predictions))
```

## 11.6 Important hyperparameters

| Hyperparameter | Purpose |
|---|---|
| n_estimators | Number of boosting stages |
| learning_rate | Contribution of each learner |
| max_depth | Maximum depth of individual trees |
| min_samples_split | Minimum observations required for splitting |
| min_samples_leaf | Minimum observations in a leaf |
| subsample | Fraction of observations used for each stage |
| loss | Optimization objective |

---

# PART 12 — XGBOOST

## 12.1 What is XGBoost?

XGBoost stands for Extreme Gradient Boosting.

It is an optimized gradient boosting implementation designed for efficient and scalable predictive modelling.

It became widely used in machine learning competitions and practical tabular-data applications.

Important capabilities include:

- Regularized objective functions.
- Tree-based boosting.
- Efficient split finding.
- Missing-value handling.
- Parallel computation in important parts of tree construction.
- Different prediction objectives.
- Training and inference optimizations.

## 12.2 Why is XGBoost important?

Traditional Gradient Boosting provides the core optimization framework.

XGBoost extends this with engineering and mathematical improvements.

A simplified regularized objective can be written as:

\[
Obj=
\sum_{i=1}^{n}l(y_i,\hat y_i)
+
\sum_{k=1}^{K}\Omega(f_k)
\]

Where:

- \(l\): Prediction loss.
- \(y_i\): Actual target.
- \(\hat y_i\): Predicted target.
- \(f_k\): Tree added to the ensemble.
- \(\Omega\): Regularization term.
- \(K\): Number of trees.

A simplified tree complexity penalty is:

\[
\Omega(f)=
\gamma T+
\frac{1}{2}\lambda
\sum_{j=1}^{T}w_j^2
\]

Where:

- \(T\): Number of leaves.
- \(w_j\): Leaf score.
- \(\gamma\): Penalty associated with adding leaves.
- \(\lambda\): L2 regularization coefficient.

This illustrates how XGBoost controls model complexity.

## 12.3 Installing XGBoost

```bash
pip install xgboost
```

## 12.4 XGBoost classification

```python
from xgboost import XGBClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

X, y = make_classification(
    n_samples=3000,
    n_features=15,
    n_informative=10,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

model = XGBClassifier(
    n_estimators=200,
    max_depth=4,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    reg_lambda=1.0,
    eval_metric="logloss",
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(classification_report(y_test, predictions))
```

## 12.5 Important XGBoost hyperparameters

| Hyperparameter | Explanation |
|---|---|
| n_estimators | Number of boosting rounds |
| max_depth | Maximum tree depth |
| learning_rate | Boosting step size |
| subsample | Row sampling proportion |
| colsample_bytree | Feature sampling proportion |
| min_child_weight | Minimum child-node Hessian weight |
| gamma | Minimum loss reduction for a split |
| reg_alpha | L1 regularization |
| reg_lambda | L2 regularization |

Remember that a high number of trees does not automatically produce a better model.

Use validation data and suitable stopping criteria.

---

# PART 13 — LIGHTGBM

## 13.1 What is LightGBM?

LightGBM is a gradient boosting framework developed for efficient training on large and structured datasets.

It uses histogram-based techniques and a leaf-wise tree growth strategy in its standard tree learner.

This can make training efficient, but leaf-wise growth can also increase overfitting risk if model complexity is not controlled.

## 13.2 Important characteristics

- Histogram-based split finding.
- Efficient handling of large datasets.
- Leaf-wise tree growth.
- Feature and data sampling options.
- Support for classification and regression.
- GPU support in suitable configurations.

## 13.3 Installation

```bash
pip install lightgbm
```

## 13.4 Python implementation

```python
from lightgbm import LGBMClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

X, y = make_classification(
    n_samples=4000,
    n_features=20,
    n_informative=12,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = LGBMClassifier(
    n_estimators=200,
    learning_rate=0.05,
    num_leaves=20,
    max_depth=-1,
    random_state=42,
    verbosity=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(classification_report(y_test, predictions))
```

## 13.5 Important LightGBM hyperparameters

- n_estimators
- learning_rate
- num_leaves
- max_depth
- min_child_samples
- subsample
- colsample_bytree
- reg_alpha
- reg_lambda

The relationship between `num_leaves`, `max_depth` and sample size is important when controlling model complexity.

---

# PART 14 — CATBOOST

## 14.1 What is CatBoost?

CatBoost is a gradient boosting framework designed to work effectively with categorical features as well as numerical features.

It includes techniques to reduce prediction shift and target leakage risks associated with categorical feature processing.

Its ordered boosting and categorical feature processing are important design characteristics.

## 14.2 Why is it useful?

Real-world datasets frequently contain categorical variables such as:

- Country.
- Product category.
- Customer segment.
- Department.
- Payment method.
- Device type.

CatBoost can process categorical features directly when configured appropriately.

## 14.3 Installation

```bash
pip install catboost
```

## 14.4 Python implementation

```python
from catboost import CatBoostClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd

data = pd.DataFrame({
    "age": [22, 35, 45, 29, 52, 31, 40, 26],
    "income": [25000, 60000, 80000, 40000, 90000, 45000, 75000, 30000],
    "city": [
        "A", "B", "A", "C",
        "B", "C", "A", "B"
    ],
    "purchased": [0, 1, 1, 0, 1, 0, 1, 0]
})

X = data.drop(columns="purchased")
y = data["purchased"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

model = CatBoostClassifier(
    iterations=100,
    depth=4,
    learning_rate=0.05,
    verbose=False,
    random_seed=42
)

model.fit(
    X_train,
    y_train,
    cat_features=["city"]
)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
```

This is a small demonstration dataset for understanding the API, not evidence of real-world predictive performance.

---

# PART 15 — STACKING AND BLENDING

## 15.1 What is stacking?

Stacking, also called stacked generalization, combines different base models using another model called a meta-model.

For example:

- Logistic Regression.
- Random Forest.
- Support Vector Machine.
- Gradient Boosting.

Their predictions become inputs to a second-level model.

The meta-model learns how to combine the base predictions.

## 15.2 Architecture

```mermaid
flowchart TD
    A[Training Data] --> B[Logistic Regression]
    A --> C[Random Forest]
    A --> D[Gradient Boosting]
    B --> E[Out-of-Fold Predictions]
    C --> E
    D --> E
    E --> F[Meta Model]
    F --> G[Final Prediction]
```

## 15.3 Why out-of-fold predictions matter

A major danger in stacking is data leakage.

If a meta-model is trained using predictions from base models that were fitted on the same observations, it may learn overly optimistic patterns.

A safer approach is to generate out-of-fold predictions.

The process is:

1. Divide training data into folds.
2. Train each base model on some folds.
3. Predict on the held-out fold.
4. Repeat until each observation has an out-of-fold prediction.
5. Train the meta-model using these predictions.
6. Refit base models on the full training data for inference.

## 15.4 Python implementation

```python
from sklearn.ensemble import (
    StackingClassifier,
    RandomForestClassifier,
    GradientBoostingClassifier
)

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X, y = make_classification(
    n_samples=3000,
    n_features=15,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

base_models = [
    ("rf", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )),
    ("gb", GradientBoostingClassifier(
        random_state=42
    )),
    ("svm", SVC(
        probability=True,
        random_state=42
    ))
]

stacking_model = StackingClassifier(
    estimators=base_models,
    final_estimator=LogisticRegression(),
    cv=5,
    stack_method="auto",
    n_jobs=-1
)

stacking_model.fit(X_train, y_train)

predictions = stacking_model.predict(X_test)

print(
    "Stacking accuracy:",
    accuracy_score(y_test, predictions)
)
```

## 15.5 What is blending?

Blending is related to stacking.

Instead of generating meta-features using full out-of-fold predictions, blending typically reserves a separate validation subset.

Base models train on one portion of the data and generate predictions on the reserved subset.

A meta-model learns from those predictions.

The trade-off is that blending reserves data for the meta-model, while cross-validated stacking can use the training data more efficiently.

---

# PART 16 — BAGGING VS BOOSTING VS STACKING

| Characteristic | Bagging | Boosting | Stacking |
|---|---|---|---|
| Main idea | Combine independently trained models | Sequentially improve an ensemble | Learn to combine different models |
| Training relationship | Usually independent | Stage-dependent | Base models plus meta-model |
| Typical models | Trees | Trees | Different algorithms |
| Main advantage | Stability | Strong predictive fit | Flexible model combination |
| Main risk | Correlated learners | Overfitting and tuning sensitivity | Data leakage and complexity |
| Example | Random Forest | XGBoost | StackingClassifier |

---

# PART 17 — ENSEMBLE EVALUATION

## 17.1 Why evaluation is essential

An ensemble with 500 trees is not automatically better than one with 50 trees.

A model must be evaluated on observations that were not used to fit it.

We already studied model evaluation in Lesson 06.

Here we apply those principles to comparing individual models and ensembles.

## 17.2 Evaluation metrics

For classification:

- Accuracy.
- Precision.
- Recall.
- F1 score.
- ROC-AUC.
- PR-AUC.
- Confusion matrix.
- Log loss.

For regression:

- MAE.
- MSE.
- RMSE.
- R².

The appropriate metric depends on the problem and the consequences of different prediction errors.

## 17.3 Compare multiple models

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
import pandas as pd

X, y = make_classification(
    n_samples=3000,
    n_features=15,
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
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=150,
        random_state=42
    )
}

results = []

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "F1": f1_score(y_test, predictions)
    })

results_df = pd.DataFrame(results)

print(results_df.sort_values("F1", ascending=False))
```

## 17.4 Visualizing model comparison

```python
import matplotlib.pyplot as plt

results_df.set_index("Model")["Accuracy"].plot(
    kind="bar",
    figsize=(10, 5),
    title="Individual Model and Ensemble Comparison"
)

plt.ylabel("Accuracy")
plt.ylim(0, 1)
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()
```

Do not assume Random Forest will always outperform Logistic Regression. The experiment must determine which model performs best on the selected dataset.

---

# PART 18 — HYPERPARAMETER OPTIMIZATION

## 18.1 Why tune ensemble models?

Ensemble models contain several hyperparameters that influence complexity, predictive performance and computational cost.

For Random Forest, we might investigate:

- Number of trees.
- Maximum depth.
- Minimum leaf size.
- Maximum features.

For boosting, we might investigate:

- Learning rate.
- Number of estimators.
- Tree depth.
- Regularization.
- Sampling proportions.

## 18.2 Grid Search

Grid Search evaluates combinations from a predefined parameter grid.

```python
from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    random_state=42,
    n_jobs=-1
)

parameter_grid = {
    "n_estimators": [100, 200],
    "max_depth": [None, 10, 20],
    "min_samples_split": [2, 5],
    "min_samples_leaf": [1, 2]
}

search = GridSearchCV(
    estimator=model,
    param_grid=parameter_grid,
    scoring="f1",
    cv=5,
    n_jobs=-1
)

search.fit(X_train, y_train)

print("Best parameters:", search.best_params_)
print("Best CV score:", search.best_score_)
```

Grid Search can be expensive when many combinations are included.

Randomized Search and Bayesian optimization are alternatives that we will investigate in more depth in Lesson 12.

---

# PART 19 — PREVENTING OVERFITTING

Ensemble methods can still overfit.

Important strategies include:

1. Use a proper training, validation and test split.
2. Control decision tree depth.
3. Increase minimum leaf size when appropriate.
4. Tune learning rate.
5. Use regularization.
6. Apply subsampling.
7. Monitor validation performance.
8. Use early stopping where supported.
9. Avoid data leakage.
10. Compare against simpler baselines.

A complex ensemble should justify its complexity through measurable improvement.

---

# PART 20 — PRACTICAL ENGINEERING PROJECTS

## PROJECT 01 — CUSTOMER PURCHASE PREDICTION

**Objective:** Predict whether a customer will purchase a product.

Algorithms:

- Logistic Regression.
- Decision Tree.
- Random Forest.
- AdaBoost.
- Gradient Boosting.
- XGBoost.

Deliverables:

- Dataset inspection.
- Data preprocessing.
- Feature engineering.
- Model training.
- Ensemble comparison.
- Evaluation report.
- Feature importance analysis.

## PROJECT 02 — HOUSE PRICE PREDICTION

**Objective:** Estimate property prices using numerical and categorical features.

Algorithms:

- Linear Regression.
- Decision Tree Regressor.
- Random Forest Regressor.
- Gradient Boosting Regressor.
- XGBoost Regressor.

Deliverables:

- Data cleaning.
- Feature encoding.
- Regression models.
- Error analysis.
- MAE and RMSE comparison.
- Prediction visualization.

## PROJECT 03 — FRAUD DETECTION

**Objective:** Identify potentially fraudulent transactions.

Important considerations:

- Class imbalance.
- Precision and recall.
- PR-AUC.
- Threshold selection.
- False positives.
- False negatives.
- Cost-sensitive evaluation.

The goal is not simply to maximize accuracy. Fraud datasets can contain very few positive examples, making accuracy misleading.

## PROJECT 04 — MODEL COMPARISON FRAMEWORK

Build a reusable Python framework that:

- Accepts a dataset.
- Splits the data.
- Trains multiple models.
- Evaluates performance.
- Records metrics.
- Compares computational cost.
- Saves the best model based on a predefined validation metric.

---

# PART 21 — PROFESSIONAL PROJECT STRUCTURE

Use this directory structure for the main ensemble learning project:

```text
MONTH-05-MACHINE-LEARNING/
|
|-- 01-LESSONS/
|   |-- lesson_08.md
|
|-- 04-PYTHON-CODE/
|   |-- ensemble_learning/
|       |-- 01_voting_classifier.py
|       |-- 02_bootstrap_sampling.py
|       |-- 03_bagging_classifier.py
|       |-- 04_random_forest_classifier.py
|       |-- 05_random_forest_regression.py
|       |-- 06_extra_trees.py
|       |-- 07_adaboost.py
|       |-- 08_gradient_boosting.py
|       |-- 09_xgboost.py
|       |-- 10_lightgbm.py
|       |-- 11_catboost.py
|       |-- 12_stacking.py
|       |-- 13_model_comparison.py
|       |-- 14_hyperparameter_tuning.py
|       |-- requirements.txt
|
|-- 05-PROJECTS/
|   |-- 01-CUSTOMER-PURCHASE-PREDICTION/
|   |-- 02-HOUSE-PRICE-PREDICTION/
|   |-- 03-FRAUD-DETECTION/
|   |-- 04-ENSEMBLE-COMPARISON/
|
|-- 07-ASSESSMENTS/
|   |-- lesson_08_quiz.md
|   |-- lesson_08_assignment.md
|
|-- 08-EXPERIMENTS/
|   |-- ensemble_experiment_01.md
|   |-- ensemble_experiment_02.md
|
|-- MONTH_05_COMPLETION_TRACKER.md
```

---

# PART 22 — REQUIRED PYTHON ENVIRONMENT

Install the core libraries:

```bash
pip install numpy pandas matplotlib scikit-learn scipy joblib
```

Install the advanced boosting libraries:

```bash
pip install xgboost lightgbm catboost
```

Check the installed versions:

```python
import numpy
import pandas
import sklearn
import xgboost
import lightgbm
import catboost

print("NumPy:", numpy.__version__)
print("Pandas:", pandas.__version__)
print("Scikit-learn:", sklearn.__version__)
print("XGBoost:", xgboost.__version__)
print("LightGBM:", lightgbm.__version__)
print("CatBoost:", catboost.__version__)
```

---

# PART 23 — COMMON MISTAKES

Avoid these mistakes:

1. Assuming more trees always produce better predictions.
2. Assuming all ensemble methods work in the same way.
3. Ignoring model diversity.
4. Using the test set repeatedly for model selection.
5. Evaluating imbalanced classification with accuracy alone.
6. Ignoring probability calibration.
7. Allowing leakage in stacking.
8. Using inappropriate metrics.
9. Ignoring computational costs.
10. Assuming feature importance proves causality.
11. Ignoring data quality.
12. Failing to compare with a simple baseline.

---

# PART 24 — ASSIGNMENTS

## Assignment 01 — Conceptual Understanding

Answer:

1. What is ensemble learning?
2. Why combine multiple models?
3. What is model diversity?
4. Explain bias and variance.
5. What is bootstrap sampling?
6. Why is bagging useful?
7. How does Random Forest differ from a single Decision Tree?
8. What is boosting?
9. Explain the difference between AdaBoost and Gradient Boosting.
10. What is stacking?

## Assignment 02 — Mathematical Understanding

Derive or explain:

1. The variance of an average of independent models.
2. The effect of correlation on ensemble variance.
3. Weighted averaging.
4. Majority voting.
5. The weighted error used in AdaBoost.
6. The additive model in Gradient Boosting.
7. The regularized objective used in XGBoost.

## Assignment 03 — Python Engineering

Implement:

1. Bootstrap sampling from scratch.
2. Majority voting from scratch.
3. Averaging multiple regression predictions.
4. Bagging with Decision Trees.
5. Random Forest classification.
6. Random Forest regression.
7. AdaBoost classification.
8. Gradient Boosting.
9. Stacking.
10. A complete model comparison framework.

## Assignment 04 — Critical Thinking

Discuss:

- When might Logistic Regression be preferable to Random Forest?
- Why can highly correlated models provide limited ensemble benefits?
- Why might boosting overfit?
- Why is stacking vulnerable to leakage?
- Why should predictive performance and computational cost both be considered?

---

# PART 25 — FINAL EXAMINATION

**Section A: Fundamentals**

1. Define ensemble learning.
2. Explain the difference between bagging and boosting.
3. Describe Random Forest architecture.
4. Explain Extra Trees.
5. Define model diversity.

**Section B: Mathematics**

6. Explain bias-variance decomposition.
7. Derive the weighted average prediction.
8. Explain bootstrap sampling mathematically.
9. Explain the AdaBoost learner weight.
10. Explain Gradient Boosting's additive formulation.

**Section C: Algorithms**

11. Explain how Random Forest selects features.
12. Explain how AdaBoost updates sample weights.
13. Explain how Gradient Boosting uses gradients.
14. Compare XGBoost, LightGBM and CatBoost.
15. Explain stacking.

**Section D: Engineering**

16. Build a Random Forest classifier.
17. Build a Gradient Boosting classifier.
18. Compare five ensemble approaches.
19. Perform hyperparameter tuning.
20. Produce a reproducible model evaluation report.

---

# PART 26 — LESSON COMPLETION CHECKLIST

Before proceeding to Lesson 09, I should be able to:

- [ ] Explain ensemble learning.
- [ ] Explain bias, variance and diversity.
- [ ] Understand majority voting.
- [ ] Understand soft voting.
- [ ] Implement averaging and weighted averaging.
- [ ] Explain bootstrap sampling.
- [ ] Implement bagging.
- [ ] Explain Random Forest internally.
- [ ] Train Random Forest classifiers.
- [ ] Train Random Forest regressors.
- [ ] Understand feature importance limitations.
- [ ] Explain Extra Trees.
- [ ] Explain boosting.
- [ ] Implement AdaBoost.
- [ ] Understand Gradient Boosting mathematics.
- [ ] Implement XGBoost.
- [ ] Understand LightGBM.
- [ ] Understand CatBoost.
- [ ] Explain stacking and blending.
- [ ] Prevent data leakage.
- [ ] Compare ensemble models.
- [ ] Tune ensemble hyperparameters.
- [ ] Complete at least one engineering project.

---

# PART 27 — LESSON SUMMARY

In Lesson 08, we studied the transition from individual predictive models to combined predictive systems.

The central insight is that multiple useful models can sometimes produce a stronger and more stable predictor when their errors are sufficiently complementary.

We covered four major ensemble families:

1. Voting and averaging.
2. Bagging.
3. Boosting.
4. Stacking.

We also studied important practical algorithms:

- Random Forest.
- Extra Trees.
- AdaBoost.
- Gradient Boosting.
- XGBoost.
- LightGBM.
- CatBoost.

We connected these algorithms to mathematical ideas involving bias, variance, correlation, optimization, regularization and predictive aggregation.

Most importantly, we learned that engineering a good ensemble is not about simply increasing the number of models.

It requires appropriate data preparation, sound validation, model diversity, careful hyperparameter selection, and evaluation against a meaningful baseline.

---

# PART 28 — WHAT COMES NEXT?

## LESSON 09 — REGULARIZATION AND GENERALIZATION

Our next lesson will explore how machine learning models control complexity and learn patterns that generalize to unseen observations.

We will study:

- Why overfitting occurs.
- Model complexity.
- L1 regularization.
- L2 regularization.
- Elastic Net.
- Ridge Regression.
- Lasso Regression.
- Regularization in Logistic Regression.
- Regularization in tree-based models.
- The relationship between regularization and bias-variance.
- Cross-validation for regularization selection.
- Practical Python implementations.
- Regularization experiments.
- A complete engineering project.

**Our goal:** Understand how to build models that do not simply memorize training data, but learn patterns that remain useful on new data.

END OF LESSON 08.

AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME

LEARN · UNDERSTAND · IMPLEMENT · EXPERIMENT · EVALUATE · BUILD