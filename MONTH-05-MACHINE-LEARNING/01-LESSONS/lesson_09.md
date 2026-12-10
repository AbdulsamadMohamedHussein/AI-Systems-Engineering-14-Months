# 🧠 LESSON 09 — REGULARIZATION AND GENERALIZATION

## From Overfitting Control to Reliable Machine Learning Systems

**Programme:** AI Systems Engineering — 14-Month Professional Programme  
**Module:** Month 05 — Machine Learning Engineering  
**Level:** Intermediate to Advanced  
**Language:** Python 3.x  
**Core Libraries:** NumPy, Pandas, Matplotlib, Scikit-learn  
**Advanced Concepts:** Optimization, Statistical Learning, Model Complexity, Regularization  
**Status:** Active Learning

---

# TABLE OF CONTENTS

1. Introduction to Regularization and Generalization
2. Why Generalization Matters
3. Understanding Overfitting
4. Understanding Underfitting
5. The Three Model Learning Scenarios
6. Training Error vs Validation Error
7. The Generalization Gap
8. Mathematical Foundations of Generalization
9. Model Complexity
10. The Bias-Variance Trade-off
11. Introduction to Regularization
12. Why Regularization Works
13. Loss Functions and Regularization Penalties
14. L1 Regularization
15. L2 Regularization
16. Ridge Regression
17. Lasso Regression
18. Elastic Net Regularization
19. Comparing L1, L2 and Elastic Net
20. Regularization in Logistic Regression
21. Regularization in Neural Networks
22. Weight Decay
23. Dropout
24. Early Stopping
25. Data Augmentation and Generalization
26. Regularization in Decision Trees
27. Regularization in Random Forests
28. Regularization in Gradient Boosting
29. Hyperparameter Selection
30. Cross-Validation for Regularization
31. Learning Curves
32. Validation Curves
33. Detecting Overfitting Experimentally
34. Feature Selection and Regularization
35. Multicollinearity and Regularization
36. Data Leakage and Generalization
37. Generalization in Imbalanced Datasets
38. Generalization in High-Dimensional Data
39. Practical Python Laboratories
40. Complete Regularization Project
41. Professional Model Evaluation
42. Common Engineering Mistakes
43. Final Assignments
44. Final Examination
45. Lesson Completion Checklist
46. Preparation for Lesson 10

---

# PART 01 — INTRODUCTION TO REGULARIZATION AND GENERALIZATION

## 1.1 Welcome to Lesson 09

Welcome to Lesson 09 of our Machine Learning Engineering programme.

In the previous lessons, we learned how to:

- Understand machine learning.
- Build end-to-end machine learning workflows.
- Clean and prepare datasets.
- Perform feature engineering.
- Train supervised learning algorithms.
- Perform unsupervised learning.
- Evaluate and validate predictive models.
- Build ensemble learning systems.

We now need to address a fundamental challenge.

A model can achieve excellent performance on its training data but perform poorly when it receives new observations.

This is one of the most important problems in machine learning.

Imagine that we train a model to predict house prices.

Our training dataset contains 10,000 houses.

The model studies:

- House size.
- Number of bedrooms.
- Number of bathrooms.
- Location.
- Property age.
- Building type.
- Historical selling prices.

After training, the model achieves an almost perfect score on the training dataset.

However, when we test it on new houses, its predictions become inaccurate.

What happened?

The model may have learned the specific characteristics and noise of the training observations instead of learning the underlying relationships that generalize to new properties.

This problem is called **overfitting**.

To understand how to prevent it, we must understand two connected concepts:

**Generalization:** The ability of a model to perform well on previously unseen data.

**Regularization:** A collection of techniques that control model complexity or training behaviour to help improve generalization.

These two concepts are central to professional machine learning engineering.

## 1.2 What will we accomplish?

By the end of this lesson, you should be able to:

1. Explain overfitting and underfitting.
2. Understand generalization mathematically.
3. Understand model complexity.
4. Explain the bias-variance trade-off.
5. Understand regularization penalties.
6. Implement L1 regularization.
7. Implement L2 regularization.
8. Train Ridge Regression models.
9. Train Lasso Regression models.
10. Implement Elastic Net.
11. Compare regularization techniques.
12. Understand regularization in Logistic Regression.
13. Understand dropout and weight decay in neural networks.
14. Apply early stopping.
15. Control tree-based model complexity.
16. Use cross-validation to select regularization strengths.
17. Interpret learning curves.
18. Detect overfitting experimentally.
19. Build reliable machine learning pipelines.
20. Complete a professional regularization project.

---

# PART 02 — WHY GENERALIZATION MATTERS

## 2.1 Understanding the real purpose of machine learning

The purpose of machine learning is not simply to memorize historical observations.

The purpose is to learn patterns that can help make predictions about observations that have not yet been seen.

Suppose we train a model using historical weather information.

Our dataset contains:

| Temperature | Humidity | Pressure | Rain |
|---:|---:|---:|---|
| 25 | 70 | 1010 | Yes |
| 30 | 45 | 1015 | No |
| 22 | 85 | 1005 | Yes |
| 28 | 50 | 1013 | No |

The model learns relationships between the features and the target.

Later, we provide a new observation:

```python
temperature = 24
humidity = 80
pressure = 1007
```

The model must predict whether rain is likely.

This observation may not have appeared in the original training dataset.

A useful model must generalize beyond the examples it memorized.

## 2.2 Memorization versus learning

Consider two hypothetical models.

**Model A:**

- Training accuracy: 99%.
- Validation accuracy: 65%.

**Model B:**

- Training accuracy: 91%.
- Validation accuracy: 89%.

Which model is better?

Model B is generally more promising because its performance is much more consistent on unseen observations.

Model A may have memorized details specific to the training data.

The difference illustrates why training performance alone is insufficient.

## 2.3 Generalization architecture

```mermaid
flowchart TD
    A[Original Dataset] --> B[Training Data]
    A --> C[Validation Data]
    A --> D[Testing Data]
    B --> E[Model Training]
    E --> F[Model Selection]
    C --> F
    F --> G[Final Model]
    G --> H[Independent Test Evaluation]
    H --> I[Generalization Assessment]
```

Each dataset has a different purpose.

| Dataset | Purpose |
|---|---|
| Training | Estimate model parameters |
| Validation | Select models and hyperparameters |
| Testing | Estimate final performance on held-out data |

The test set should not repeatedly influence model selection.

---

# PART 03 — UNDERSTANDING OVERFITTING

## 3.1 What is overfitting?

Overfitting happens when a model learns the training observations too specifically.

It may learn:

- Genuine relationships.
- Random noise.
- Unimportant fluctuations.
- Accidental correlations.
- Dataset-specific irregularities.

As a result, it performs well on the training data but poorly on new data.

## 3.2 Example: Polynomial Regression

Imagine that the true relationship between two variables is approximately quadratic.

However, we train a polynomial model with degree 20.

The model has substantial flexibility.

It may pass extremely close to individual training observations while producing unstable predictions between observations.

This is an example of excessive model complexity.

## 3.3 Visualizing overfitting

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

X = np.linspace(-3, 3, 30)

y = (
    2 * X**2
    + 3 * X
    + 5
    + rng.normal(0, 2, size=len(X))
)

plt.figure(figsize=(10, 6))

plt.scatter(
    X,
    y,
    label="Training observations"
)

plt.xlabel("Input")
plt.ylabel("Target")

plt.title("Noisy Training Data")

plt.legend()
plt.grid(alpha=0.3)
plt.show()
```

The scatter plot shows observations generated from an underlying relationship with added noise.

A highly flexible model may try to fit the noise as well as the underlying relationship.

## 3.4 Polynomial models with different complexity

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(42)

X = np.linspace(-3, 3, 25).reshape(-1, 1)

y = (
    2 * X.ravel()**2
    + 3 * X.ravel()
    + 5
    + rng.normal(0, 2, size=len(X))
)

X_plot = np.linspace(-3.2, 3.2, 300).reshape(-1, 1)

degrees = [1, 2, 5, 15]

fig, axes = plt.subplots(
    2,
    2,
    figsize=(13, 9)
)

for ax, degree in zip(axes.ravel(), degrees):

    model = make_pipeline(
        PolynomialFeatures(degree=degree),
        LinearRegression()
    )

    model.fit(X, y)

    predictions = model.predict(X_plot)

    ax.scatter(X, y, label="Training data")

    ax.plot(
        X_plot,
        predictions,
        label=f"Degree {degree}"
    )

    ax.set_title(f"Polynomial Degree: {degree}")
    ax.legend()
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()
```

Observe how the model becomes more flexible as polynomial degree increases.

Higher polynomial degree does not automatically mean better generalization.

## 3.5 Common causes of overfitting

1. Too many model parameters.
2. Excessive model complexity.
3. Too little training data.
4. Noisy training observations.
5. Too many irrelevant features.
6. Excessive training.
7. Poor feature selection.
8. Data leakage.
9. Insufficient regularization.
10. Inappropriate hyperparameter selection.

---

# PART 04 — UNDERSTANDING UNDERFITTING

## 4.1 What is underfitting?

Underfitting occurs when a model is too simple to capture important patterns in the data.

The model cannot learn the underlying relationship sufficiently well.

For example, suppose the true relationship is nonlinear:

\[
y=3x^2+2x+5
\]

If we fit a simple linear model:

\[
y=wx+b
\]

the model may fail to capture the quadratic relationship.

The model is too restrictive.

## 4.2 Symptoms of underfitting

- High training error.
- High validation error.
- Poor predictive performance.
- Insufficient model flexibility.
- Important patterns remain unexplained.

## 4.3 How can we address underfitting?

Possible approaches:

- Use a more expressive model.
- Add useful features.
- Introduce nonlinear transformations.
- Reduce excessive regularization.
- Improve feature engineering.
- Increase model capacity where appropriate.

Remember: increasing model complexity is not always the correct solution. First verify that the underlying features and data are appropriate.

---

# PART 05 — THE THREE MODEL LEARNING SCENARIOS

There are three important learning scenarios.

## 5.1 Underfitting

```text
TRAINING ERROR: HIGH
VALIDATION ERROR: HIGH
```

The model is too simple or has not learned enough.

## 5.2 Good generalization

```text
TRAINING ERROR: LOW
VALIDATION ERROR: LOW
```

The model has learned useful patterns and performs consistently on unseen data.

## 5.3 Overfitting

```text
TRAINING ERROR: VERY LOW
VALIDATION ERROR: HIGH
```

The model performs exceptionally well on training observations but does not generalize adequately.

## 5.4 Comparison table

| Scenario | Training error | Validation error |
|---|---|---|
| Underfitting | High | High |
| Good fit | Low | Low |
| Overfitting | Very low | High |

These are diagnostic patterns, not absolute rules. Interpretation depends on the problem, metrics, data distribution and baseline performance.

---

# PART 06 — TRAINING ERROR VS VALIDATION ERROR

## 6.1 Understanding the difference

Training error measures how poorly a fitted model predicts observations used during training.

Validation error measures performance on separate observations that were not used to fit the model.

A large difference between these errors can indicate overfitting.

## 6.2 Python experiment

```python
import numpy as np

from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error

X, y = make_regression(
    n_samples=500,
    n_features=1,
    noise=20,
    random_state=42
)

X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

for degree in [1, 2, 5, 10, 20]:

    model = make_pipeline(
        PolynomialFeatures(degree=degree),
        LinearRegression()
    )

    model.fit(X_train, y_train)

    train_predictions = model.predict(X_train)
    val_predictions = model.predict(X_val)

    train_error = mean_squared_error(
        y_train,
        train_predictions
    )

    val_error = mean_squared_error(
        y_val,
        val_predictions
    )

    print(
        f"Degree: {degree:2d} | "
        f"Train MSE: {train_error:.3f} | "
        f"Validation MSE: {val_error:.3f}"
    )
```

Important: The dataset above is generated from a linear regression process, so higher-degree models are unnecessary and may become unstable.

## 6.3 The generalization gap

The generalization gap describes the difference between training performance and performance on unseen data.

For an error metric:

\[
Generalization\ Gap
=
E_{validation}-E_{training}
\]

For example:

\[
E_{training}=5
\]

\[
E_{validation}=25
\]

Then:

\[
Gap=25-5=20
\]

A large positive gap may indicate overfitting.

However, a gap should always be interpreted alongside absolute error values.

A model with training error 100 and validation error 105 has a small gap but may still be a poor model.

---

# PART 07 — MATHEMATICAL FOUNDATIONS OF GENERALIZATION

## 7.1 The learning objective

A machine learning model attempts to learn a function:

\[
f_\theta(x)
\]

Where:

- \(x\): Input features.
- \(\theta\): Model parameters.
- \(f_\theta\): Prediction function.

For regression, we may minimize squared error:

\[
L(\theta)=
\frac{1}{n}
\sum_{i=1}^{n}
(y_i-f_\theta(x_i))^2
\]

The training algorithm searches for parameters that minimize this objective.

But minimizing training loss does not necessarily minimize future prediction error.

This is the central challenge of generalization.

## 7.2 Empirical risk

Empirical risk is the average loss measured on the available training observations.

\[
R_{emp}(f)=
\frac{1}{n}
\sum_{i=1}^{n}
L(y_i,f(x_i))
\]

The goal is to find a model with low empirical risk while also maintaining good performance on the underlying data distribution.

## 7.3 Expected risk

Expected risk is the average loss over the underlying data-generating distribution.

\[
R(f)=
E_{(X,Y)\sim P}
[L(Y,f(X))]
\]

We cannot normally calculate this exactly because the complete data distribution is unknown.

We estimate generalization performance using suitable held-out data and validation procedures.

## 7.4 Why regularization enters the equation

Instead of minimizing only training loss, we can penalize excessive model complexity.

A general regularized objective is:

\[
J(\theta)=
L(\theta)+\lambda\Omega(\theta)
\]

Where:

- \(L(\theta)\): Training loss.
- \(\lambda\): Regularization strength.
- \(\Omega(\theta)\): Complexity penalty.

This is the foundation of many regularization techniques.

---

# PART 08 — MODEL COMPLEXITY

## 8.1 What is model complexity?

Model complexity describes how flexible a model is in representing relationships between input features and target variables.

A simple linear model has limited flexibility.

A polynomial model with many degrees has greater flexibility.

A deep neural network may have millions of trainable parameters.

A decision tree with unrestricted depth may create highly detailed decision boundaries.

Greater complexity can help capture complicated patterns, but it can also increase overfitting risk.

## 8.2 Examples of model complexity

| Model | Complexity control |
|---|---|
| Linear Regression | Number of features and transformations |
| Polynomial Regression | Polynomial degree |
| Decision Tree | Maximum depth and minimum leaf size |
| Random Forest | Tree depth, leaf size and feature sampling |
| Neural Network | Layers, units and regularization |
| Gradient Boosting | Tree depth, learning rate and number of stages |

## 8.3 Complexity experiment

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X, y = make_classification(
    n_samples=2000,
    n_features=15,
    n_informative=10,
    n_redundant=3,
    random_state=42
)

X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

for depth in [1, 2, 3, 5, 10, 20, None]:

    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    model.fit(X_train, y_train)

    train_accuracy = accuracy_score(
        y_train,
        model.predict(X_train)
    )

    val_accuracy = accuracy_score(
        y_val,
        model.predict(X_val)
    )

    print(
        f"Depth: {str(depth):5s} | "
        f"Train: {train_accuracy:.3f} | "
        f"Validation: {val_accuracy:.3f}"
    )
```

Study the relationship between tree depth and validation performance.

---

# PART 09 — THE BIAS-VARIANCE TRADE-OFF

## 9.1 Understanding bias

Bias represents systematic error introduced by assumptions or limitations in the learning procedure.

A model with high bias may be unable to represent the true relationship adequately.

Example:

Using a linear model to approximate a strongly nonlinear relationship.

## 9.2 Understanding variance

Variance represents sensitivity to changes in the training dataset.

A high-variance model may learn substantially different functions when trained on different samples.

Deep decision trees can exhibit high variance.

## 9.3 Irreducible noise

Some uncertainty comes from the data itself.

For example, two properties with very similar recorded features may still sell at different prices because of unobserved characteristics.

No model can eliminate all uncertainty.

## 9.4 Bias-variance decomposition

For squared-error regression under the standard assumptions:

\[
E[(Y-\hat f(X))^2]
=
Bias(\hat f(X))^2
+
Var(\hat f(X))
+
\sigma^2
\]

Where \(\sigma^2\) represents irreducible noise.

The engineering challenge is to balance the model's flexibility with its ability to generalize.

## 9.5 Practical interpretation

| Model behaviour | Bias | Variance |
|---|---|---|
| Excessively simple | High | Often low |
| Appropriate complexity | Balanced | Balanced |
| Excessively flexible | Often low | Often high |

Regularization is one approach to managing this trade-off.

---

# PART 10 — INTRODUCTION TO REGULARIZATION

## 10.1 What is regularization?

Regularization is a set of techniques that discourage undesirable model complexity or training behaviour.

In many linear models, this is accomplished by adding a penalty to the loss function.

Consider ordinary linear regression:

\[
J(w,b)=
\frac{1}{n}
\sum_{i=1}^{n}
(y_i-\hat y_i)^2
\]

A regularized version can be written as:

\[
J(w,b)=
\frac{1}{n}
\sum_{i=1}^{n}
(y_i-\hat y_i)^2
+
\lambda\Omega(w)
\]

The regularization penalty discourages excessively large coefficients.

The bias term is often excluded from the penalty.

## 10.2 What does lambda mean?

Lambda controls the strength of regularization.

A small lambda means weaker regularization.

A large lambda means stronger regularization.

Consider:

\[
J=L+\lambda\Omega(w)
\]

If:

\[
\lambda=0
\]

Then:

\[
J=L
\]

There is no regularization penalty.

If lambda becomes very large, the model is increasingly constrained.

Too much regularization can cause underfitting.

Too little regularization may leave overfitting unresolved.

## 10.3 Visual interpretation

```text
LOW REGULARIZATION
        |
        v
Greater model flexibility
        |
        v
Potential overfitting


MODERATE REGULARIZATION
        |
        v
Controlled model complexity
        |
        v
Potentially better generalization


EXCESSIVE REGULARIZATION
        |
        v
Restricted model flexibility
        |
        v
Potential underfitting
```

---

# PART 11 — L1 REGULARIZATION

## 11.1 What is L1 regularization?

L1 regularization adds the absolute values of model coefficients to the objective function.

Its penalty is:

\[
\Omega(w)=
\sum_{j=1}^{p}|w_j|
\]

The regularized objective becomes:

\[
J(w)=
L(w)+\lambda\sum_{j=1}^{p}|w_j|
\]

L1 regularization is associated with Lasso Regression.

## 11.2 Why is L1 important?

One important characteristic of L1 regularization is that it can drive some coefficients exactly to zero.

For example:

```text
Original coefficients:

Feature 1:  4.50
Feature 2:  2.10
Feature 3:  0.05
Feature 4: -3.20
Feature 5:  0.01


After L1 regularization:

Feature 1:  3.80
Feature 2:  1.50
Feature 3:  0.00
Feature 4: -2.70
Feature 5:  0.00
```

The two coefficients that became zero no longer contribute to the linear prediction.

This makes L1 useful for sparse solutions and coefficient-based feature selection.

However, feature selection under L1 can be unstable when several features are strongly correlated.

## 11.3 L1 mathematical example

Suppose the coefficient vector is:

\[
w=[3,-2,0.5]
\]

Then the L1 penalty is:

\[
|3|+|-2|+|0.5|
\]

\[
=3+2+0.5
\]

\[
=5.5
\]

If lambda is 0.1:

\[
Penalty=0.1(5.5)=0.55
\]

The regularization penalty is added to the original loss.

## 11.4 Python: Lasso Regression

```python
from sklearn.linear_model import Lasso
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

X, y = make_regression(
    n_samples=1000,
    n_features=20,
    n_informative=8,
    noise=15,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = Lasso(
    alpha=0.1,
    max_iter=10000
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(
    "Test MSE:",
    mean_squared_error(y_test, predictions)
)

print("Coefficients:")
print(model.coef_)
```

In Scikit-learn, `alpha` controls the penalty strength.

The precise scaling of the objective differs from the simplified mathematical convention, so always interpret alpha according to the library's implementation.

---

# PART 12 — L2 REGULARIZATION

## 12.1 What is L2 regularization?

L2 regularization adds the squared coefficients to the objective function.

Its penalty is:

\[
\Omega(w)=
\sum_{j=1}^{p}w_j^2
\]

The objective becomes:

\[
J(w)=
L(w)+\lambda\sum_{j=1}^{p}w_j^2
\]

L2 regularization is commonly associated with Ridge Regression.

## 12.2 Why use L2?

L2 regularization discourages large coefficients.

Unlike L1, it generally shrinks coefficients towards zero without making them exactly zero.

This can be useful when many features contribute to the prediction.

## 12.3 Mathematical example

Suppose:

\[
w=[3,-2,0.5]
\]

The L2 penalty is:

\[
3^2+(-2)^2+(0.5)^2
\]

\[
=9+4+0.25
\]

\[
=13.25
\]

For lambda equal to 0.1:

\[
Penalty=0.1(13.25)
\]

\[
=1.325
\]

## 12.4 Python: Ridge Regression

```python
from sklearn.linear_model import Ridge
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

X, y = make_regression(
    n_samples=1000,
    n_features=20,
    n_informative=10,
    noise=15,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = Ridge(alpha=1.0)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(
    "Test MSE:",
    mean_squared_error(y_test, predictions)
)

print("Coefficients:")
print(model.coef_)
```

---

# PART 13 — RIDGE REGRESSION

## 13.1 Understanding Ridge Regression

Ridge Regression is linear regression with an L2 penalty.

It is useful when:

- Many features contribute to the target.
- Predictors are correlated.
- Ordinary least squares produces unstable coefficients.
- We want to control coefficient magnitude.

The mathematical objective is:

\[
J(w)=
\sum_{i=1}^{n}
(y_i-X_iw)^2
+
\lambda\sum_{j=1}^{p}w_j^2
\]

For a common formulation, its closed-form solution is:

\[
\hat w=
(X^TX+\lambda I)^{-1}X^Ty
\]

This expression assumes an appropriate treatment of the intercept and a compatible feature representation.

## 13.2 Understanding the matrix equation

- \(X\): Feature matrix.
- \(X^T\): Transpose of the feature matrix.
- \(y\): Target vector.
- \(I\): Identity matrix.
- \(\lambda\): Regularization strength.

The regularization term helps stabilize the solution when predictors are highly correlated or the matrix is poorly conditioned.

## 13.3 Ridge experiment

```python
import numpy as np

from sklearn.datasets import make_regression
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error

X, y = make_regression(
    n_samples=1000,
    n_features=15,
    noise=20,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

alphas = [0.001, 0.01, 0.1, 1, 10, 100]

for alpha in alphas:

    model = make_pipeline(
        StandardScaler(),
        Ridge(alpha=alpha)
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mse = mean_squared_error(y_test, predictions)

    print(f"Alpha: {alpha:7.3f} | MSE: {mse:.3f}")
```

Notice that we standardize features inside a pipeline.

This is important because regularization penalties depend on coefficient magnitudes, and feature scales can influence those magnitudes.

---

# PART 14 — LASSO REGRESSION

## 14.1 Understanding Lasso

Lasso stands for Least Absolute Shrinkage and Selection Operator.

It combines linear regression with L1 regularization.

Its objective can be expressed as:

\[
J(w)=
\frac{1}{2n}
\sum_{i=1}^{n}
(y_i-\hat y_i)^2
+
\lambda\sum_{j=1}^{p}|w_j|
\]

The exact scaling of the loss and penalty depends on the implementation.

## 14.2 Lasso and feature selection

Suppose we have 30 input features.

Only 8 features contain useful predictive information.

Lasso may shrink coefficients associated with less useful features to exactly zero.

This can create a sparse model.

However, Lasso does not guarantee that it will always identify the truly relevant features, particularly with correlated predictors or limited data.

## 14.3 Python: Inspecting selected coefficients

```python
import numpy as np
import pandas as pd

from sklearn.datasets import make_regression
from sklearn.linear_model import Lasso
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

X, y, true_coefficients = make_regression(
    n_samples=1000,
    n_features=30,
    n_informative=8,
    noise=10,
    coef=True,
    random_state=42
)

model = make_pipeline(
    StandardScaler(),
    Lasso(alpha=0.1, max_iter=10000)
)

model.fit(X, y)

coefficients = model.named_steps["lasso"].coef_

results = pd.DataFrame({
    "Feature": [
        f"Feature_{i}" for i in range(X.shape[1])
    ],
    "Coefficient": coefficients
})

results["Selected"] = results["Coefficient"] != 0

print(results)

print(
    "\nNumber of selected features:",
    results["Selected"].sum()
)
```

This experiment demonstrates coefficient sparsity.

---

# PART 15 — ELASTIC NET REGULARIZATION

## 15.1 What is Elastic Net?

Elastic Net combines L1 and L2 regularization.

Its objective can be expressed as:

\[
J(w)=
L(w)+
\lambda_1\sum_j|w_j|
+
\lambda_2\sum_jw_j^2
\]

Another common parameterization uses a total penalty strength and an L1 ratio.

Elastic Net is useful when we want:

- Sparse solutions.
- Coefficient shrinkage.
- More stable behaviour with correlated features.
- A compromise between Lasso and Ridge.

## 15.2 The L1 ratio

In Scikit-learn, Elastic Net uses `l1_ratio`.

- `l1_ratio=1`: Lasso-like penalty.
- `l1_ratio=0`: Ridge-like penalty.
- Between 0 and 1: Combination of L1 and L2.

## 15.3 Python implementation

```python
from sklearn.linear_model import ElasticNet
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error

X, y = make_regression(
    n_samples=1500,
    n_features=25,
    n_informative=10,
    noise=20,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = make_pipeline(
    StandardScaler(),
    ElasticNet(
        alpha=0.1,
        l1_ratio=0.5,
        max_iter=10000
    )
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(
    "Elastic Net MSE:",
    mean_squared_error(y_test, predictions)
)
```

---

# PART 16 — COMPARING L1, L2 AND ELASTIC NET

| Property | L1 | L2 | Elastic Net |
|---|---|---|---|
| Penalty | Absolute values | Squared values | Combination |
| Shrinks coefficients | Yes | Yes | Yes |
| Can produce exact zeros | Yes | Generally no | Yes |
| Feature selection | Yes | Not inherently | Yes |
| Correlated features | Can select one unpredictably | Often distributes weights | Can encourage grouped behaviour |
| Example | Lasso | Ridge | ElasticNet |

## 16.1 Visual comparison

```python
import matplotlib.pyplot as plt
import numpy as np

methods = [
    "L1",
    "L2",
    "Elastic Net"
]

example_coefficients = {
    "L1": [2.4, 0, 1.1, 0, -1.8],
    "L2": [2.0, 0.3, 0.9, 0.2, -1.5],
    "Elastic Net": [2.2, 0, 1.0, 0, -1.6]
}

fig, axes = plt.subplots(
    1,
    3,
    figsize=(14, 4)
)

for ax, method in zip(axes, methods):

    values = example_coefficients[method]

    ax.bar(
        range(len(values)),
        values
    )

    ax.set_title(f"{method} Regularization")
    ax.set_xlabel("Feature")
    ax.set_ylabel("Coefficient")
    ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()
```

The values above are illustrative, not fitted experimental results.

---

# PART 17 — REGULARIZATION IN LOGISTIC REGRESSION

## 17.1 Why regularize Logistic Regression?

Logistic Regression can overfit when:

- There are many features.
- The dataset is small.
- Features are highly correlated.
- Some features strongly separate the classes.
- The model has excessive coefficient magnitudes.

Regularization helps control coefficient size.

## 17.2 Python implementation

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, f1_score

X, y = make_classification(
    n_samples=2000,
    n_features=40,
    n_informative=12,
    n_redundant=10,
    random_state=42
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

for C in [0.001, 0.01, 0.1, 1, 10, 100]:

    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(
            C=C,
            max_iter=3000,
            solver="lbfgs"
        )
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(
        f"C={C:7.3f} | "
        f"Accuracy={accuracy_score(y_test, predictions):.3f} | "
        f"F1={f1_score(y_test, predictions):.3f}"
    )
```

Important:

In Scikit-learn Logistic Regression, `C` is the inverse of regularization strength.

Therefore:

- Smaller C means stronger regularization.
- Larger C means weaker regularization.

This is the opposite direction from the usual interpretation of alpha in Ridge and Lasso.

---

# PART 18 — REGULARIZATION IN NEURAL NETWORKS

Regularization is not limited to traditional machine learning.

Deep learning also uses regularization to control model behaviour.

We will explore three important techniques.

## 18.1 Weight decay

Weight decay discourages excessively large network weights.

A common L2-regularized objective is:

\[
J(\theta)=
L(\theta)+
\lambda\sum_j\theta_j^2
\]

Weight decay is commonly used with neural network optimizers.

Be aware that coupled L2 regularization and decoupled weight decay are not identical for every optimizer. AdamW, for example, implements decoupled weight decay.

## 18.2 Dropout

Dropout is a neural network regularization technique.

During training, it randomly disables a proportion of activations.

This discourages the network from relying excessively on particular activation pathways.

For example:

```text
WITHOUT DROPOUT

Neuron 1  Neuron 2  Neuron 3  Neuron 4
   |         |         |         |
   v         v         v         v
All active during training


WITH DROPOUT

Neuron 1  Neuron 2  Neuron 3  Neuron 4
   |         X         |         X
   v                   v
Some activations temporarily disabled
```

The dropout mask changes during training.

At inference time, standard implementations use the complete network with the appropriate scaling handled by the dropout operation.

## 18.3 Python: Dropout with PyTorch

```python
import torch
import torch.nn as nn

class RegularizedNetwork(nn.Module):

    def __init__(self, input_size):

        super().__init__()

        self.network = nn.Sequential(

            nn.Linear(input_size, 128),

            nn.ReLU(),

            nn.Dropout(p=0.3),

            nn.Linear(128, 64),

            nn.ReLU(),

            nn.Dropout(p=0.2),

            nn.Linear(64, 1)

        )

    def forward(self, x):

        return self.network(x)


model = RegularizedNetwork(input_size=20)

print(model)
```

The dropout probability specifies the fraction of activations dropped during training.

## 18.4 Early stopping

Early stopping monitors validation performance during training.

If validation performance stops improving, training can be stopped.

This helps prevent the model from continuing to fit training-specific patterns.

Conceptually:

```text
EPOCH 01: Training loss decreases
EPOCH 02: Training loss decreases
EPOCH 03: Validation loss decreases
EPOCH 04: Validation loss decreases
EPOCH 05: Validation loss increases
EPOCH 06: Validation loss increases

STOP TRAINING
RESTORE BEST VALIDATION CHECKPOINT
```

The actual stopping rule should normally allow a defined patience period rather than stopping immediately after one worse epoch.

## 18.5 Early stopping with Scikit-learn

```python
from sklearn.ensemble import HistGradientBoostingClassifier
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

model = HistGradientBoostingClassifier(
    learning_rate=0.1,
    max_iter=300,
    early_stopping=True,
    validation_fraction=0.15,
    n_iter_no_change=15,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(
    "Accuracy:",
    accuracy_score(y_test, predictions)
)

print(
    "Iterations used:",
    model.n_iter_
)
```

---

# PART 19 — DATA AUGMENTATION AND GENERALIZATION

Data augmentation creates additional training variations from existing observations.

It is particularly important in image, audio and text applications.

Examples:

**Computer vision**

- Small rotations.
- Cropping.
- Flipping where label-preserving.
- Brightness changes.
- Contrast changes.

**Audio**

- Background noise.
- Time shifts.
- Pitch changes where appropriate.
- Time masking.

**Text**

- Carefully controlled paraphrasing.
- Token masking.
- Back translation.
- Other label-preserving transformations.

Not every transformation is valid.

For example, flipping a medical image may change its anatomical interpretation, and changing words in a legal document may change its meaning.

Augmentation must preserve the task's intended label and meaning.

---

# PART 20 — REGULARIZATION IN DECISION TREES

Decision trees can become overly complex.

A deep tree may create many branches and memorize training observations.

Common controls include:

- `max_depth`
- `min_samples_split`
- `min_samples_leaf`
- `max_leaf_nodes`
- `ccp_alpha`

## 20.1 Cost-complexity pruning

A simplified pruning objective is:

\[
R_\alpha(T)=R(T)+\alpha|T|
\]

Where:

- \(R(T)\): Tree prediction error or impurity-based criterion.
- \(|T|\): Number of terminal nodes.
- \(\alpha\): Complexity penalty.

Larger alpha encourages smaller trees.

## 20.2 Python experiment

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X, y = make_classification(
    n_samples=2000,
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

for alpha in [0, 0.001, 0.005, 0.01, 0.02]:

    model = DecisionTreeClassifier(
        ccp_alpha=alpha,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(
        f"Alpha={alpha:.3f} | "
        f"Accuracy={accuracy_score(y_test, predictions):.3f} | "
        f"Leaves={model.get_n_leaves()}"
    )
```

---

# PART 21 — REGULARIZATION IN RANDOM FORESTS

Random Forests already use ensemble strategies that can reduce variance.

However, they can still benefit from complexity controls.

Important parameters:

| Parameter | Function |
|---|---|
| max_depth | Restricts tree depth |
| min_samples_leaf | Controls minimum leaf size |
| min_samples_split | Controls splitting |
| max_features | Controls candidate feature count |
| max_samples | Controls bootstrap sample size |

A Random Forest should still be evaluated on held-out observations.

Do not assume that the ensemble automatically eliminates overfitting.

---

# PART 22 — REGULARIZATION IN GRADIENT BOOSTING

Boosting models can overfit when too many complex learners are added.

Important controls include:

- Learning rate.
- Number of boosting rounds.
- Tree depth.
- Minimum child size.
- L1 regularization.
- L2 regularization.
- Row sampling.
- Feature sampling.
- Early stopping.

A smaller learning rate combined with more boosting rounds can sometimes improve generalization, but this must be tested.

---

# PART 23 — HYPERPARAMETER SELECTION

Regularization strength is a hyperparameter.

We should select it using appropriate validation procedures.

## 23.1 Grid Search

```python
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", Ridge())
])

parameter_grid = {
    "model__alpha": [
        0.001,
        0.01,
        0.1,
        1,
        10,
        100
    ]
}

search = GridSearchCV(
    pipeline,
    parameter_grid,
    scoring="neg_mean_squared_error",
    cv=5,
    n_jobs=-1
)

search.fit(X_train, y_train)

print("Best alpha:", search.best_params_)
print("Best CV score:", search.best_score_)
```

## 23.2 Randomized Search

Randomized Search evaluates a selected number of randomly sampled hyperparameter combinations.

It is particularly useful when the search space is large.

```python
from sklearn.model_selection import RandomizedSearchCV
from sklearn.ensemble import RandomForestClassifier
from scipy.stats import randint

model = RandomForestClassifier(
    random_state=42,
    n_jobs=-1
)

parameter_distributions = {
    "n_estimators": randint(100, 500),
    "max_depth": [None, 5, 10, 15, 20],
    "min_samples_split": randint(2, 15),
    "min_samples_leaf": randint(1, 8)
}

search = RandomizedSearchCV(
    estimator=model,
    param_distributions=parameter_distributions,
    n_iter=25,
    scoring="f1",
    cv=5,
    random_state=42,
    n_jobs=-1
)

search.fit(X_train, y_train)

print(search.best_params_)
```

---

# PART 24 — CROSS-VALIDATION FOR REGULARIZATION

Cross-validation helps estimate model performance across multiple training and validation partitions.

For example, in five-fold cross-validation:

1. Divide the training dataset into five folds.
2. Train on four folds.
3. Validate on the remaining fold.
4. Repeat five times.
5. Average the validation results.

```mermaid
flowchart TD
    A[Training Dataset] --> B[Fold 1]
    A --> C[Fold 2]
    A --> D[Fold 3]
    A --> E[Fold 4]
    A --> F[Fold 5]
    B --> G[Cross Validation]
    C --> G
    D --> G
    E --> G
    F --> G
    G --> H[Average Validation Score]
```

## 24.1 Python implementation

```python
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.datasets import make_regression

X, y = make_regression(
    n_samples=1000,
    n_features=15,
    noise=20,
    random_state=42
)

for alpha in [0.01, 0.1, 1, 10, 100]:

    model = make_pipeline(
        StandardScaler(),
        Ridge(alpha=alpha)
    )

    scores = cross_val_score(
        model,
        X,
        y,
        cv=5,
        scoring="neg_mean_squared_error"
    )

    mse_scores = -scores

    print(
        f"Alpha: {alpha:6.2f} | "
        f"Mean CV MSE: {mse_scores.mean():.3f}"
    )
```

For real projects, use an appropriate splitting strategy, especially when observations have temporal, grouped or spatial dependencies.

---

# PART 25 — LEARNING CURVES

## 25.1 What are learning curves?

Learning curves show how model performance changes as the amount of training data increases.

They help us investigate:

- Overfitting.
- Underfitting.
- Data limitations.
- Whether more training observations may help.

A typical learning curve compares training and validation scores across training-set sizes.

## 25.2 Python implementation

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import learning_curve
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = make_classification(
    n_samples=2000,
    n_features=15,
    random_state=42
)

model = make_pipeline(
    StandardScaler(),
    RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
)

sizes, train_scores, validation_scores = learning_curve(
    model,
    X,
    y,
    train_sizes=[0.1, 0.2, 0.4, 0.6, 0.8, 1.0],
    cv=StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    ),
    scoring="accuracy",
    n_jobs=-1
)

plt.figure(figsize=(10, 6))

plt.plot(
    sizes,
    train_scores.mean(axis=1),
    marker="o",
    label="Training accuracy"
)

plt.plot(
    sizes,
    validation_scores.mean(axis=1),
    marker="o",
    label="Validation accuracy"
)

plt.xlabel("Number of Training Observations")
plt.ylabel("Accuracy")
plt.title("Learning Curves")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

## 25.3 How to interpret learning curves

**High training score, low validation score**

Possible overfitting.

**Low training score, low validation score**

Possible underfitting.

**Both scores improving as data increases**

More data may help the model.

**Both scores converge at a satisfactory level**

The model may be generalizing reasonably well.

---

# PART 26 — VALIDATION CURVES

Validation curves show how performance changes when we vary one hyperparameter.

For example, we can study how Random Forest depth affects accuracy.

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import validation_curve

X, y = make_classification(
    n_samples=2000,
    n_features=15,
    random_state=42
)

depths = [1, 2, 3, 5, 10, 15, 20, None]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

train_scores, validation_scores = validation_curve(
    model,
    X,
    y,
    param_name="max_depth",
    param_range=depths,
    cv=5,
    scoring="accuracy",
    n_jobs=-1
)

plt.figure(figsize=(10, 6))

plt.plot(
    range(len(depths)),
    train_scores.mean(axis=1),
    marker="o",
    label="Training"
)

plt.plot(
    range(len(depths)),
    validation_scores.mean(axis=1),
    marker="o",
    label="Validation"
)

plt.xticks(
    range(len(depths)),
    [str(d) for d in depths]
)

plt.xlabel("Maximum Tree Depth")
plt.ylabel("Accuracy")
plt.title("Random Forest Validation Curve")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

---

# PART 27 — FEATURE SELECTION AND REGULARIZATION

Feature selection identifies which input variables should be retained for a model.

L1 regularization can perform coefficient-based feature selection.

However, there are other approaches:

- Filter methods.
- Mutual information.
- Statistical tests.
- Recursive Feature Elimination.
- Model-based selection.
- Permutation importance.

Feature selection must happen inside the training and validation process.

Do not use information from the test dataset to select features.

## 27.1 Python: SelectFromModel

```python
from sklearn.feature_selection import SelectFromModel
from sklearn.linear_model import Lasso
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_regression

X, y = make_regression(
    n_samples=1000,
    n_features=30,
    n_informative=8,
    noise=15,
    random_state=42
)

model = make_pipeline(
    StandardScaler(),
    SelectFromModel(
        Lasso(alpha=0.1, max_iter=10000)
    )
)

model.fit(X, y)

selector = model.named_steps["selectfrommodel"]

print("Original features:", X.shape[1])
print("Selected features:", selector.get_support().sum())
```

---

# PART 28 — MULTICOLLINEARITY AND REGULARIZATION

## 28.1 What is multicollinearity?

Multicollinearity occurs when two or more input variables are strongly correlated.

For example:

- House size in square feet.
- House size in square metres.

These variables provide overlapping information.

In ordinary least squares regression, strong multicollinearity can make coefficient estimates unstable.

## 28.2 Why Ridge helps

Ridge regularization penalizes large coefficients.

It can stabilize estimation when features are highly correlated.

Lasso may select one feature from a group of correlated predictors, but which one it selects can be unstable.

Elastic Net can sometimes provide more stable grouped behaviour.

## 28.3 Python experiment

```python
import numpy as np

from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(42)

X1 = rng.normal(size=1000)

X2 = X1 * 0.95 + rng.normal(
    scale=0.1,
    size=1000
)

X3 = rng.normal(size=1000)

X = np.column_stack([X1, X2, X3])

y = (
    5 * X1
    + 5 * X2
    + 2 * X3
    + rng.normal(scale=2, size=1000)
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

ordinary = make_pipeline(
    StandardScaler(),
    LinearRegression()
)

ridge = make_pipeline(
    StandardScaler(),
    Ridge(alpha=10)
)

ordinary.fit(X_train, y_train)
ridge.fit(X_train, y_train)

print(
    "OLS coefficients:",
    ordinary.named_steps["linearregression"].coef_
)

print(
    "Ridge coefficients:",
    ridge.named_steps["ridge"].coef_
)
```

---

# PART 29 — DATA LEAKAGE AND GENERALIZATION

Data leakage occurs when information that should not be available during model training or selection influences the learning process.

Examples include:

- Using test data during preprocessing.
- Scaling the entire dataset before splitting.
- Using future information to predict past events.
- Including target-derived information as an input feature.
- Performing feature selection before splitting data.
- Generating stacking meta-features incorrectly.

## 29.1 The correct approach

Use Scikit-learn pipelines so that transformations are fitted within each training fold.

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import cross_val_score

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", Ridge(alpha=1.0))
])

scores = cross_val_score(
    pipeline,
    X,
    y,
    cv=5,
    scoring="neg_mean_squared_error"
)

print("Mean CV MSE:", -scores.mean())
```

This ensures the scaler is fitted separately inside each training fold.

For time-series data, ordinary random cross-validation is often inappropriate. Use a time-aware splitting strategy.

---

# PART 30 — GENERALIZATION IN HIGH-DIMENSIONAL DATA

High-dimensional datasets have many input features.

For example:

- Medical imaging.
- Gene expression.
- Text classification.
- Computer vision.
- Financial datasets.

A dataset may have thousands of features but relatively few observations.

This creates a serious risk of overfitting.

Regularization is particularly important in these settings.

Useful approaches include:

- L1 regularization.
- L2 regularization.
- Elastic Net.
- Feature selection.
- Dimensionality reduction.
- Cross-validation.
- Additional representative training data.

This also connects directly to our previous Lesson 05 on clustering and dimensionality reduction.

---

# PART 31 — COMPLETE PRACTICAL LABORATORY

## Laboratory 01 — Compare Ordinary Regression, Ridge, Lasso and Elastic Net

**Objective:** Understand how regularization changes model coefficients and predictive performance.

### Step 1: Import libraries

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_regression

from sklearn.model_selection import train_test_split

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import (
    LinearRegression,
    Ridge,
    Lasso,
    ElasticNet
)

from sklearn.metrics import mean_squared_error, r2_score
```

### Step 2: Generate a dataset

```python
X, y = make_regression(
    n_samples=2000,
    n_features=30,
    n_informative=10,
    noise=25,
    random_state=42
)
```

### Step 3: Split the dataset

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

### Step 4: Define models

```python
models = {

    "Linear Regression": LinearRegression(),

    "Ridge": Ridge(alpha=1.0),

    "Lasso": Lasso(
        alpha=0.1,
        max_iter=10000
    ),

    "Elastic Net": ElasticNet(
        alpha=0.1,
        l1_ratio=0.5,
        max_iter=10000
    )

}
```

### Step 5: Train and evaluate

```python
results = []

for name, estimator in models.items():

    pipeline = make_pipeline(
        StandardScaler(),
        estimator
    )

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    mse = mean_squared_error(
        y_test,
        predictions
    )

    r2 = r2_score(
        y_test,
        predictions
    )

    results.append({
        "Model": name,
        "MSE": mse,
        "R2": r2
    })

results_df = pd.DataFrame(results)

print(results_df.sort_values("MSE"))
```

### Step 6: Visualize the comparison

```python
results_df.set_index("Model")["MSE"].plot(
    kind="bar",
    figsize=(10, 6),
    title="Regularization Model Comparison"
)

plt.ylabel("Mean Squared Error")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()
```

### Step 7: Interpret the results

Answer:

1. Which model achieved the lowest test MSE?
2. Which model produced the highest R²?
3. Did Lasso eliminate any coefficients?
4. How did Ridge influence coefficient magnitudes?
5. Did Elastic Net perform differently?
6. Did regularization improve performance compared with ordinary regression?

Do not assume which model will win before running the experiment.

---

# PART 32 — COMPLETE ENGINEERING PROJECT

## PROJECT 01 — BUILD A GENERALIZABLE PREDICTIVE SYSTEM

### Project objective

Build a machine learning system that compares different model complexity and regularization strategies.

### Dataset

Use a synthetic regression dataset initially.

Later, repeat the experiment using a suitable real-world dataset.

### Required models

1. Linear Regression.
2. Ridge Regression.
3. Lasso Regression.
4. Elastic Net.
5. Polynomial Regression.
6. Decision Tree Regression.
7. Random Forest Regression.
8. Gradient Boosting Regression.

### Required experiments

**Experiment A: Model complexity**

Compare polynomial degrees.

**Experiment B: Regularization strength**

Compare multiple alpha values.

**Experiment C: Feature scaling**

Compare model behaviour with and without standardization.

**Experiment D: Cross-validation**

Select regularization parameters using cross-validation.

**Experiment E: Learning curves**

Study whether more training data improves performance.

**Experiment F: Error analysis**

Compare residual distributions.

### Final deliverables

- Complete Python implementation.
- Data preprocessing pipeline.
- Training and validation procedures.
- Hyperparameter search.
- Learning curves.
- Validation curves.
- Model comparison table.
- Residual analysis.
- Final evaluation report.
- Explanation of model selection.

---

# PART 33 — PROFESSIONAL PROJECT STRUCTURE

Organize your work as follows:

```text
MONTH-05-MACHINE-LEARNING/
|
|-- 01-LESSONS/
|   |-- lesson_01.md
|   |-- lesson_02.md
|   |-- lesson_03.md
|   |-- lesson_04.md
|   |-- lesson_05.md
|   |-- lesson_06.md
|   |-- lesson_07.md
|   |-- lesson_08.md
|   |-- lesson_09.md
|
|-- 04-PYTHON-CODE/
|   |-- regularization/
|       |-- 01_overfitting_demo.py
|       |-- 02_underfitting_demo.py
|       |-- 03_bias_variance.py
|       |-- 04_ridge_regression.py
|       |-- 05_lasso_regression.py
|       |-- 06_elastic_net.py
|       |-- 07_logistic_regularization.py
|       |-- 08_polynomial_regularization.py
|       |-- 09_dropout_pytorch.py
|       |-- 10_early_stopping.py
|       |-- 11_learning_curves.py
|       |-- 12_validation_curves.py
|       |-- 13_cross_validation.py
|       |-- 14_feature_selection.py
|       |-- 15_multicollinearity.py
|       |-- 16_model_comparison.py
|       |-- 17_generalization_project.py
|
|-- 05-PROJECTS/
|   |-- 01-REGULARIZATION-ENGINEERING/
|       |-- data/
|       |-- notebooks/
|       |-- src/
|       |-- models/
|       |-- reports/
|       |-- README.md
|
|-- 07-ASSESSMENTS/
|   |-- lesson_09_quiz.md
|   |-- lesson_09_assignment.md
|
|-- 08-EXPERIMENTS/
|   |-- experiment_01_overfitting.md
|   |-- experiment_02_ridge_lasso.md
|   |-- experiment_03_elastic_net.md
|   |-- experiment_04_learning_curves.md
|
|-- MONTH_05_COMPLETION_TRACKER.md
```

---

# PART 34 — COMMON ENGINEERING MISTAKES

Avoid the following mistakes:

1. Assuming training accuracy is sufficient.
2. Confusing validation performance with test performance.
3. Applying standardization before splitting the data.
4. Forgetting to scale features for many regularized linear models.
5. Confusing Ridge alpha with Logistic Regression C.
6. Assuming L1 always selects the correct features.
7. Assuming L2 produces zero coefficients.
8. Using excessive regularization.
9. Ignoring correlated predictors.
10. Ignoring class imbalance.
11. Selecting hyperparameters using the test set.
12. Using inappropriate cross-validation for time-series data.
13. Treating feature importance as proof of causation.
14. Assuming dropout is necessary for every neural network.
15. Assuming more training data always solves every overfitting problem.

---

# PART 35 — FINAL ASSIGNMENTS

## Assignment 01 — Conceptual Understanding

Answer the following:

1. What is generalization?
2. What is overfitting?
3. What is underfitting?
4. What is regularization?
5. Why can a model perform well on training data but poorly on testing data?
6. Explain model complexity.
7. Explain the bias-variance trade-off.
8. What is the generalization gap?
9. Why do we use validation data?
10. What is the purpose of early stopping?

## Assignment 02 — Mathematical Understanding

Explain and derive:

1. Empirical risk.
2. Expected risk.
3. The regularized objective function.
4. The L1 penalty.
5. The L2 penalty.
6. The Ridge Regression solution.
7. The Elastic Net objective.
8. The bias-variance decomposition.
9. The generalization gap.
10. The relationship between regularization strength and model flexibility.

## Assignment 03 — Python Implementation

Implement:

1. Overfitting visualization.
2. Underfitting visualization.
3. Polynomial regression.
4. Ridge Regression.
5. Lasso Regression.
6. Elastic Net.
7. Logistic Regression regularization.
8. Cross-validation.
9. Learning curves.
10. Validation curves.
11. Feature selection.
12. Early stopping.
13. A complete model comparison framework.

## Assignment 04 — Critical Thinking

Discuss:

- Can a model have low training error and still be poor?
- Why can too much regularization cause underfitting?
- Why does L1 regularization create sparse coefficients?
- Why does L2 generally preserve small nonzero coefficients?
- Why is feature scaling important for regularized linear models?
- Why is cross-validation useful?
- Can regularization completely eliminate overfitting?
- Why can more data sometimes improve generalization?
- How does data leakage produce misleading evaluation results?
- Why should the test dataset be used only for final evaluation?

---

# PART 36 — FINAL EXAMINATION

### Section A — Fundamentals

1. Define generalization.
2. Explain overfitting.
3. Explain underfitting.
4. Compare the three model learning scenarios.
5. Define regularization.
6. Explain the generalization gap.
7. Explain model complexity.

### Section B — Mathematics

8. Explain empirical risk and expected risk.
9. Derive the L1 regularization objective.
10. Derive the L2 regularization objective.
11. Explain the Ridge Regression solution.
12. Explain the Elastic Net penalty.
13. Explain the bias-variance decomposition.
14. Explain the influence of lambda.

### Section C — Algorithms

15. Explain Ridge Regression.
16. Explain Lasso Regression.
17. Explain Elastic Net.
18. Explain regularized Logistic Regression.
19. Explain dropout.
20. Explain weight decay.
21. Explain early stopping.
22. Explain cost-complexity pruning.

### Section D — Engineering

23. Build a Ridge Regression pipeline.
24. Build a Lasso Regression pipeline.
25. Compare regularization strengths.
26. Perform cross-validation.
27. Produce learning curves.
28. Produce validation curves.
29. Detect overfitting.
30. Build a complete generalization-focused machine learning system.

---

# PART 37 — LESSON COMPLETION CHECKLIST

Before moving to Lesson 10, make sure you can:

- [ ] Explain generalization.
- [ ] Explain overfitting.
- [ ] Explain underfitting.
- [ ] Identify the three learning scenarios.
- [ ] Compare training and validation error.
- [ ] Calculate the generalization gap.
- [ ] Explain model complexity.
- [ ] Understand the bias-variance trade-off.
- [ ] Explain regularization mathematically.
- [ ] Understand L1 regularization.
- [ ] Understand L2 regularization.
- [ ] Implement Ridge Regression.
- [ ] Implement Lasso Regression.
- [ ] Implement Elastic Net.
- [ ] Compare regularization methods.
- [ ] Regularize Logistic Regression.
- [ ] Understand neural network dropout.
- [ ] Understand weight decay.
- [ ] Implement early stopping.
- [ ] Control decision tree complexity.
- [ ] Understand regularization in ensemble models.
- [ ] Perform cross-validation.
- [ ] Generate learning curves.
- [ ] Generate validation curves.
- [ ] Detect data leakage.
- [ ] Complete the regularization engineering project.

---

# PART 38 — LESSON SUMMARY

In Lesson 09, we studied one of the most important principles in machine learning engineering: generalization.

We learned that a model should not simply memorize the training dataset. It should learn useful patterns that remain effective when new observations are introduced.

We explored:

**Overfitting:** Learning training-specific details that do not generalize.

**Underfitting:** Failing to learn important patterns because the model is too restricted.

**Generalization:** Predictive performance on unseen observations.

**Regularization:** Controlling model complexity and training behaviour to improve generalization.

We implemented three major regularization approaches:

1. L1 — Lasso.
2. L2 — Ridge.
3. Elastic Net — Combination of L1 and L2.

We also studied dropout, weight decay, early stopping, pruning, cross-validation, learning curves and validation curves.

Most importantly, we learned that a successful machine learning system must be evaluated on data that was not used to fit or select the model.

---

# PART 39 — WHAT COMES NEXT?

## LESSON 10 — SUPPORT VECTOR MACHINES (SVM)

Our next lesson will introduce Support Vector Machines, a powerful supervised machine learning algorithm used for classification and regression.

We will explore:

- What is a Support Vector Machine?
- The geometry of classification.
- Decision boundaries.
- Hyperplanes.
- Support vectors.
- Maximum-margin classification.
- Hard-margin SVM.
- Soft-margin SVM.
- Margin optimization.
- Hinge loss.
- The mathematical formulation of SVM.
- Linear SVM.
- Nonlinear SVM.
- Kernel methods.
- Linear kernel.
- Polynomial kernel.
- Radial Basis Function (RBF) kernel.
- Kernel trick.
- SVM classification.
- Support Vector Regression.
- C and gamma hyperparameters.
- Feature scaling.
- Hyperparameter optimization.
- Cross-validation.
- SVM limitations.
- Practical Python laboratories.
- A complete SVM classification project.

### Our next engineering milestone

We will move from controlling model complexity to understanding how a machine learning algorithm constructs an optimal decision boundary.

We will connect geometry, linear algebra, optimization and statistical learning.

**END OF LESSON 09**

AI SYSTEMS ENGINEERING — 14-MONTH PROFESSIONAL PROGRAMME

LEARN · UNDERSTAND · IMPLEMENT · EXPERIMENT · EVALUATE · ENGINEER