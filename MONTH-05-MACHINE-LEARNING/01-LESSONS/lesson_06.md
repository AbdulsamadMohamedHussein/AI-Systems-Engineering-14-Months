# LESSON 06 — MODEL EVALUATION AND VALIDATION

![Machine Learning](https://img.shields.io/badge/MACHINE_LEARNING-MODEL_EVALUATION-blue?style=for-the-badge&logo=python)
![Python](https://img.shields.io/badge/PYTHON-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Level](https://img.shields.io/badge/LEVEL-INTERMEDIATE-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-IN_PROGRESS-success?style=for-the-badge)

<div align="center">

# MACHINE LEARNING ENGINEERING

### LESSON 06 — MODEL EVALUATION & VALIDATION

**UNDERSTAND · TRAIN · TEST · MEASURE · IMPROVE**

*Building machine learning systems that perform reliably on data they have never seen.*

</div>

---

# TABLE OF CONTENTS

1. Introduction
2. Why Model Evaluation Matters
3. Learning Objectives
4. What Is Model Evaluation?
5. Training Data, Validation Data and Test Data
6. Understanding Generalization
7. Overfitting and Underfitting
8. Bias and Variance
9. Regression Evaluation Metrics
10. Classification Evaluation Metrics
11. Confusion Matrix
12. Precision and Recall
13. F1 Score
14. ROC Curve and AUC
15. Cross-Validation
16. Data Leakage
17. Model Comparison
18. Python Implementation
19. Practical Laboratories
20. Real-World Applications
21. Engineering Projects
22. Exercises
23. Assessment
24. Glossary
25. Completion Checklist

---

# 01 — INTRODUCTION

Machine learning is not simply about training a model.

A model can train successfully and still be completely unreliable.

Imagine developing a system that predicts house prices.

You provide it with thousands of historical house records. The algorithm learns relationships between house size, location, number of bedrooms and selling price.

During training, the model appears to perform extremely well.

But when you give it information about a completely new house, its prediction is inaccurate.

What happened?

The model learned patterns that did not generalize well to new data.

This is why machine learning engineers need model evaluation.

**Model evaluation helps us determine whether a machine learning model has learned useful patterns and whether those patterns work on unseen data.**

## 1.1 The central question

Every machine learning engineer must ask:

> Does my model actually work, or does it only perform well on the examples it has already seen?

We answer this question through:

- Evaluation metrics.
- Validation techniques.
- Testing procedures.
- Cross-validation.
- Error analysis.
- Generalization testing.

## 1.2 Where this lesson fits into AI

```mermaid
flowchart TD
    A[Artificial Intelligence] --> B[Machine Learning]
    B --> C[Model Training]
    C --> D[Model Evaluation]
    D --> E[Model Validation]
    E --> F[Model Improvement]
    F --> G[Deployment]
    G --> H[Monitoring]
```

Model evaluation is an essential bridge between developing a model and using it in a real application.

---

# 02 — WHY MODEL EVALUATION MATTERS

Imagine two students taking an examination.

Student A memorizes the answers to a particular practice examination.

Student B understands the concepts and can solve new questions.

Both might achieve excellent results on the practice examination.

However, when they encounter unfamiliar questions, Student B is more likely to perform consistently.

Machine learning has a similar problem.

A model must learn underlying patterns rather than simply memorize its training examples.

## 2.1 Five reasons evaluation is important

### 1. Measuring performance

We need numerical evidence showing how well a model performs.

### 2. Detecting overfitting

A model might perform exceptionally well on training data but poorly on new data.

### 3. Comparing algorithms

We need a fair method of determining whether one model performs better than another.

### 4. Improving reliability

Evaluation helps us identify weaknesses and improve our machine learning pipeline.

### 5. Making deployment decisions

A model should not be deployed simply because its training process completed successfully.

It should satisfy appropriate performance and reliability requirements.

## 2.2 Real-world example

Suppose we develop an email classification system.

Its task is to classify emails into:

- Spam.
- Not spam.

Our model makes 1,000 predictions.

We need to determine:

- How many predictions were correct?
- How many spam emails were missed?
- How many legitimate emails were incorrectly classified?
- How consistently does the model perform?

These questions lead us to classification metrics.

---

# 03 — LEARNING OBJECTIVES

By completing this lesson, you should be able to:

## Theoretical objectives

- Define model evaluation.
- Explain training, validation and testing datasets.
- Understand generalization.
- Explain overfitting and underfitting.
- Understand bias and variance.
- Differentiate regression and classification evaluation.
- Explain precision, recall and F1 score.
- Understand confusion matrices.
- Explain cross-validation.
- Identify data leakage.

## Mathematical objectives

- Calculate Mean Absolute Error.
- Calculate Mean Squared Error.
- Calculate Root Mean Squared Error.
- Calculate accuracy.
- Calculate precision.
- Calculate recall.
- Calculate F1 score.
- Interpret ROC and AUC.

## Programming objectives

- Use Python for model evaluation.
- Implement evaluation metrics using NumPy.
- Use Scikit-learn evaluation functions.
- Generate confusion matrices.
- Visualize model performance.
- Compare machine learning algorithms.
- Create reproducible experiments.

## Engineering objectives

- Design a reliable evaluation pipeline.
- Separate training and testing data.
- Prevent data leakage.
- Document experiments.
- Compare models using appropriate metrics.

---

# 04 — WHAT IS MODEL EVALUATION?

Model evaluation is the process of measuring how well a trained machine learning model performs on data.

The evaluation process compares:

1. Actual values.
2. Predicted values.

For example:

| House | Actual Price | Predicted Price |
|---|---:|---:|
| A | 100,000 | 105,000 |
| B | 150,000 | 145,000 |
| C | 200,000 | 210,000 |
| D | 250,000 | 240,000 |

The model does not predict every price perfectly.

However, we can measure the size of its errors.

This gives us evidence about its performance.

## 4.1 Actual values versus predicted values

Let:

- \(y_i\) represent the actual value.
- \(\hat{y}_i\) represent the predicted value.
- \(n\) represent the number of observations.

The prediction error is:

\[
e_i = y_i-\hat{y}_i
\]

Example:

Actual price = 100,000

Predicted price = 105,000

\[
e = 100000-105000=-5000
\]

The prediction is 5,000 above the actual value.

Understanding prediction errors is the foundation of model evaluation.

---

# 05 — TRAINING, VALIDATION AND TEST DATA

This is one of the most important concepts in machine learning.

We should not use the same dataset for every stage of model development.

Instead, we divide our available data into separate datasets.

## 5.1 Training dataset

The training dataset teaches the model.

The algorithm uses this data to learn patterns and estimate its parameters.

For example:

A house-price model learns relationships between:

- House size.
- Number of rooms.
- Location.
- Age of property.
- Selling price.

## 5.2 Validation dataset

The validation dataset helps us make development decisions.

We can use it to:

- Compare algorithms.
- Tune hyperparameters.
- Select model configurations.
- Detect overfitting during development.

## 5.3 Test dataset

The test dataset provides a final evaluation of the selected model.

It should remain separate from the model-development decisions.

Do not repeatedly tune your model against the test dataset.

Otherwise, your test results may become misleading.

## 5.4 Dataset division

A common illustrative division is:

| Dataset | Percentage |
|---|---:|
| Training | 70% |
| Validation | 15% |
| Testing | 15% |

These percentages are not universal rules.

The appropriate division depends on dataset size, structure and the application.

## 5.5 Dataset workflow

```mermaid
flowchart TD
    A[Complete Dataset] --> B[Data Cleaning]
    B --> C[Data Splitting]
    C --> D[Training Dataset]
    C --> E[Validation Dataset]
    C --> F[Test Dataset]
    D --> G[Train Model]
    G --> H[Evaluate on Validation Data]
    H --> I[Select Model]
    I --> J[Final Test Evaluation]
    J --> K[Deployment Decision]
```

## 5.6 Python implementation

First, install the required libraries:

```bash
pip install numpy pandas matplotlib scikit-learn seaborn
```

Now create:

`01_dataset_splitting.py`

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load an example machine learning dataset
iris = load_iris()

X = iris.data
y = iris.target

# Separate the training data
# from the remaining data
X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Divide the remaining data
# into validation and testing sets
X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)

print("TRAINING DATA")
print(X_train.shape)

print("\nVALIDATION DATA")
print(X_val.shape)

print("\nTEST DATA")
print(X_test.shape)

print("\nDataset splitting completed!")
```

### Understand the code

`load_iris()` loads an example classification dataset.

`X` contains the input features.

`y` contains the target classes.

`train_test_split()` divides the dataset.

`random_state=42` makes the random splitting reproducible.

`stratify=y` helps preserve class proportions when splitting classification data.

### Your observation

Run the program and record:

- Number of training observations.
- Number of validation observations.
- Number of testing observations.
- Number of features.

---

# 06 — UNDERSTANDING GENERALIZATION

Generalization is the ability of a machine learning model to perform well on previously unseen data drawn from the intended problem distribution.

This is one of the most important goals of machine learning.

A model should not simply memorize examples.

It should learn relationships that are useful beyond its training dataset.

## 6.1 Memorization versus learning

Imagine showing a model thousands of pictures of cats.

A weak approach would memorize individual pictures.

A stronger approach would learn useful visual patterns:

- Shapes.
- Textures.
- Ear structures.
- Facial patterns.
- Other relevant visual features.

When the model sees a new cat image, it should use what it learned to make a prediction.

This is generalization.

## 6.2 Generalization error

A model's generalization error describes how its predictions perform beyond the training examples.

In practice, we estimate this performance using an appropriately separated evaluation dataset.

The training score alone cannot establish that a model generalizes.

## 6.3 Important warning

A test dataset is useful only when it represents the intended application sufficiently well.

For example, a model trained using historical financial records may perform poorly when economic conditions change significantly.

This is a distribution-shift problem.

A good machine learning engineer must understand both the evaluation metric and the data being evaluated.

---

# 07 — OVERFITTING AND UNDERFITTING

Two fundamental machine learning problems are overfitting and underfitting.

## 7.1 What is overfitting?

Overfitting happens when a model learns the training examples too closely, including patterns that do not generalize.

Typical symptoms:

- Very high training performance.
- Much weaker validation performance.
- Sensitivity to small changes in data.
- Poor predictions on unseen observations.

Example:

A model memorizes the characteristics of its training emails instead of learning general patterns associated with spam.

## 7.2 What is underfitting?

Underfitting happens when a model is too limited to learn the important relationships in the data.

Typical symptoms:

- Poor training performance.
- Poor validation performance.
- Oversimplified decision boundaries.
- Important patterns remain unexplained.

## 7.3 Visual comparison

```mermaid
flowchart TD
    A[Model Learning] --> B{Model Behaviour}
    B --> C[Underfitting]
    B --> D[Good Generalization]
    B --> E[Overfitting]
    C --> F[Too Simple]
    D --> G[Useful Learned Patterns]
    E --> H[Too Closely Fits Training Data]
```

## 7.4 How to improve overfitting

Depending on the problem:

- Collect more representative training data.
- Reduce model complexity.
- Apply regularization.
- Use suitable data augmentation.
- Apply cross-validation.
- Remove leakage and irrelevant features.

## 7.5 How to improve underfitting

Possible approaches:

- Increase model capacity.
- Improve feature representation.
- Reduce excessive regularization.
- Train an appropriate model for longer.
- Investigate missing relationships.

Never assume that making a model more complex automatically makes it better.

---

# 08 — BIAS AND VARIANCE

Bias and variance help explain why models may fail to generalize.

## 8.1 Bias

Bias describes systematic error associated with simplifying assumptions made by a learning algorithm.

A model with excessive bias may be unable to capture important relationships.

## 8.2 Variance

Variance describes how sensitive a model's learned behaviour is to changes in the training dataset.

A model with excessive variance may learn unstable patterns.

## 8.3 Bias-variance relationship

```mermaid
flowchart TD
    A[Model Complexity] --> B[Bias]
    A --> C[Variance]
    B --> D[Generalization Behaviour]
    C --> D
    D --> E[Evaluation on Unseen Data]
```

The goal is not simply to minimize one quantity independently.

We want a model that captures meaningful patterns without becoming excessively sensitive to its training examples.

---

# 09 — REGRESSION EVALUATION METRICS

Regression predicts continuous numerical values.

Examples include:

- House prices.
- Temperature.
- Sales revenue.
- Energy consumption.
- Delivery duration.

We need metrics designed for numerical prediction errors.

## 9.1 Mean Absolute Error (MAE)

MAE calculates the average absolute difference between actual and predicted values.

Formula:

\[
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
\]

Example:

Actual values:

```python
actual = [100, 200, 300]
```

Predictions:

```python
predicted = [110, 190, 280]
```

Absolute errors:

```text
10, 10, 20
```

Therefore:

\[
MAE=\frac{10+10+20}{3}
\]

\[
MAE=13.33
\]

Interpretation:

The model's average absolute prediction error is approximately 13.33 units.

## 9.2 Mean Squared Error (MSE)

MSE calculates the average squared prediction error.

Formula:

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

Using our example:

\[
MSE=\frac{10^2+10^2+20^2}{3}
\]

\[
MSE=\frac{600}{3}=200
\]

MSE gives larger errors more influence because errors are squared.

## 9.3 Root Mean Squared Error (RMSE)

RMSE is the square root of MSE.

\[
RMSE=\sqrt{MSE}
\]

For our example:

\[
RMSE=\sqrt{200}
\]

\[
RMSE\approx14.14
\]

RMSE uses the same units as the target variable.

## 9.4 Python implementation

Create:

`02_regression_metrics.py`

```python
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error
)

actual = np.array([100, 200, 300])

predicted = np.array([110, 190, 280])

mae = mean_absolute_error(
    actual,
    predicted
)

mse = mean_squared_error(
    actual,
    predicted
)

rmse = np.sqrt(mse)

print("REGRESSION EVALUATION")
print("---------------------")

print(f"MAE: {mae:.2f}")
print(f"MSE: {mse:.2f}")
print(f"RMSE: {rmse:.2f}")
```

## 9.5 When should we use each metric?

| Metric | Useful interpretation |
|---|---|
| MAE | Average absolute error |
| MSE | Squared error, emphasizing large mistakes |
| RMSE | Error expressed in original target units |

No metric is universally best.

Choose metrics based on the problem and the consequences of prediction errors.

---

# 10 — CLASSIFICATION EVALUATION METRICS

Classification predicts categories.

Examples:

- Spam or not spam.
- Fraudulent or legitimate.
- Cat, dog or bird.
- Positive or negative.
- Disease class predictions.

Classification requires different evaluation techniques from regression.

We begin with the confusion matrix.

---

# 11 — THE CONFUSION MATRIX

A confusion matrix compares predicted classes with actual classes.

For binary classification, it contains four outcomes.

| | Predicted Positive | Predicted Negative |
|---|---|---|
| Actual Positive | True Positive | False Negative |
| Actual Negative | False Positive | True Negative |

## 11.1 True Positive (TP)

The model correctly predicts a positive class.

## 11.2 True Negative (TN)

The model correctly predicts a negative class.

## 11.3 False Positive (FP)

The model predicts positive when the actual class is negative.

## 11.4 False Negative (FN)

The model predicts negative when the actual class is positive.

Understanding these four values is essential before calculating classification metrics.

## 11.5 Python example

```python
from sklearn.metrics import confusion_matrix

actual = [1, 1, 0, 0, 1, 0, 1, 0]

predicted = [1, 0, 0, 0, 1, 1, 1, 0]

matrix = confusion_matrix(
    actual,
    predicted
)

print(matrix)
```

Expected result:

```text
[[3 1]
 [1 3]]
```

The matrix follows the class order:

```text
[[TN FP]
 [FN TP]]
```

For this example:

- True negatives: 3
- False positives: 1
- False negatives: 1
- True positives: 3

---

# 12 — PRECISION AND RECALL

These metrics answer different questions.

## 12.1 Precision

Precision answers:

**Of all the positive predictions made by the model, how many were actually positive?**

Formula:

\[
Precision=\frac{TP}{TP+FP}
\]

## 12.2 Recall

Recall answers:

**Of all the actual positive examples, how many did the model correctly identify?**

Formula:

\[
Recall=\frac{TP}{TP+FN}
\]

## 12.3 Example

Suppose:

- TP = 80
- FP = 20
- FN = 10

Precision:

\[
\frac{80}{80+20}=0.8
\]

Precision = 80%.

Recall:

\[
\frac{80}{80+10}=0.8889
\]

Recall = 88.89%.

## 12.4 Why the distinction matters

Consider a spam filter.

High precision means that emails classified as spam are usually spam.

High recall means that the filter identifies most of the actual spam emails.

Depending on the application, one metric may matter more than the other.

---

# 13 — F1 SCORE

The F1 score combines precision and recall using their harmonic mean.

Formula:

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

It is useful when we want to consider both precision and recall together.

Example:

Precision = 0.80

Recall = 0.90

\[
F1=2\times\frac{0.8\times0.9}{0.8+0.9}
\]

\[
F1\approx0.8471
\]

F1 score = 84.71%.

Important:

F1 does not automatically solve class imbalance. Always inspect the class distribution and per-class performance.

---

# 14 — ROC CURVE AND AUC

The Receiver Operating Characteristic (ROC) curve examines classification performance across different decision thresholds.

It plots:

- True Positive Rate.
- False Positive Rate.

True Positive Rate:

\[
TPR=\frac{TP}{TP+FN}
\]

False Positive Rate:

\[
FPR=\frac{FP}{FP+TN}
\]

AUC means Area Under the ROC Curve.

It summarizes how well a model ranks positive examples above negative examples across thresholds.

An AUC near 1 indicates strong ranking discrimination.

An AUC around 0.5 indicates performance comparable to random ranking under the usual binary interpretation.

AUC should not be interpreted in isolation, particularly when classes are highly imbalanced.

---

# 15 — CROSS-VALIDATION

Cross-validation helps us estimate model performance using multiple training and validation splits.

A common method is K-Fold Cross-Validation.

The dataset is divided into K subsets.

The model is trained K times.

Each time, one subset is used for validation and the others are used for training.

```mermaid
flowchart TD
    A[Dataset] --> B[Divide into 5 Folds]
    B --> C[Fold 1 Validation]
    B --> D[Fold 2 Validation]
    B --> E[Fold 3 Validation]
    B --> F[Fold 4 Validation]
    B --> G[Fold 5 Validation]
    C --> H[Calculate Scores]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I[Calculate Mean and Variation]
```

## 15.1 Python implementation

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()

X = iris.data
y = iris.target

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

print("Cross-validation scores:")
print(scores)

print("Mean accuracy:")
print(scores.mean())

print("Standard deviation:")
print(scores.std())
```

The mean estimates average performance across the folds.

The standard deviation helps describe variation between folds.

For grouped or time-dependent data, ordinary K-Fold may be inappropriate. Use a splitting strategy that respects the data structure.

---

# 16 — DATA LEAKAGE

Data leakage happens when information unavailable at the intended prediction time improperly influences model training or evaluation.

It can produce misleadingly strong performance estimates.

Examples:

- Using future information to predict past events.
- Including target-derived information in the features.
- Fitting preprocessing transformations on the complete dataset before splitting.
- Allowing duplicate or related records to appear across training and testing sets.

## 16.1 Preventing leakage

Use a properly designed pipeline.

Fit transformations using training data only.

Keep the final test set isolated.

Understand when each feature would actually be available in production.

Example using Scikit-learn:

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression())
])
```

When this pipeline is fitted during cross-validation, the scaler is fitted separately on each training fold.

This helps prevent preprocessing leakage.

---

# 17 — MODEL COMPARISON

A machine learning engineer should not select a model simply because it is popular.

We compare models using:

- Appropriate metrics.
- Consistent data splits.
- Reproducible configurations.
- Computational requirements.
- Interpretability.
- Robustness.
- Application constraints.

For example:

| Algorithm | Accuracy | Training Cost | Interpretability |
|---|---|---|---|
| Logistic Regression | Measure experimentally | Usually low | Relatively high |
| Decision Tree | Measure experimentally | Usually low | Relatively high |
| Random Forest | Measure experimentally | Moderate | Moderate |
| Support Vector Machine | Measure experimentally | Data-dependent | Depends on kernel |

The table describes qualitative expectations, not benchmark results.

Always run your own controlled experiments.

---

# 18 — PYTHON ENGINEERING LABORATORY

Now we combine the concepts.

Create:

`03_complete_evaluation_pipeline.py`

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)

# 1. Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# 2. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 3. Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# 4. Train model
model.fit(X_train, y_train)

# 5. Predict unseen test observations
predictions = model.predict(X_test)

# 6. Calculate metrics
accuracy = accuracy_score(
    y_test,
    predictions
)

precision = precision_score(
    y_test,
    predictions,
    average="macro"
)

recall = recall_score(
    y_test,
    predictions,
    average="macro"
)

f1 = f1_score(
    y_test,
    predictions,
    average="macro"
)

# 7. Display results
print("\nMODEL EVALUATION REPORT")
print("=" * 35)

print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1 Score:  {f1:.4f}")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        target_names=iris.target_names
    )
)

# 8. Visualize confusion matrix
ConfusionMatrixDisplay.from_predictions(
    y_test,
    predictions,
    display_labels=iris.target_names,
    cmap="Blues"
)

plt.title("Machine Learning Evaluation")
plt.tight_layout()
plt.show()
```

Run:

```bash
python 03_complete_evaluation_pipeline.py
```

Study every result.

Do not simply copy and run the program.

Understand what each metric tells you about your model.

---

# 19 — LESSON 06 PRACTICAL ASSIGNMENTS

## Assignment 1: Regression evaluation

Build a house-price prediction experiment.

Requirements:

- Load a regression dataset.
- Split the dataset.
- Train a regression model.
- Calculate MAE.
- Calculate MSE.
- Calculate RMSE.
- Explain the differences.

## Assignment 2: Classification evaluation

Build an email classification experiment.

Requirements:

- Use a suitable labelled dataset.
- Train a classification model.
- Generate predictions.
- Calculate accuracy.
- Calculate precision.
- Calculate recall.
- Calculate F1 score.
- Generate a confusion matrix.

## Assignment 3: Cross-validation

Compare two classification algorithms using the same cross-validation strategy.

Record:

- Mean score.
- Standard deviation.
- Training time.
- Important limitations.

## Assignment 4: Data leakage investigation

Create an example of incorrect preprocessing.

Then correct it using a Scikit-learn Pipeline.

Explain why the corrected implementation is more reliable.

---

# 20 — ENGINEERING QUALITY CHECKLIST

Before declaring an evaluation complete:

- [ ] Training and test data are separated.
- [ ] Data leakage has been investigated.
- [ ] Appropriate evaluation metrics are selected.
- [ ] The evaluation dataset represents the intended application.
- [ ] Model performance is reproducible.
- [ ] Important failure cases are documented.
- [ ] Class imbalance is considered.
- [ ] Cross-validation is used where appropriate.
- [ ] Limitations are recorded.
- [ ] The final test set remains isolated from model selection.

---

# 21 — KEY TAKEAWAYS

1. Training performance does not establish generalization.
2. Validation data supports model-development decisions.
3. Test data provides a final independent performance estimate.
4. Overfitting and underfitting are different problems.
5. MAE, MSE and RMSE measure regression errors.
6. Precision and recall answer different classification questions.
7. F1 combines precision and recall.
8. Cross-validation provides repeated evaluation splits.
9. Data leakage can make performance estimates misleading.
10. Model selection requires evidence and appropriate metrics.

---

# 22 — LESSON COMPLETION

**Lesson:** 06

**Subject:** Model Evaluation and Validation

**Status:** In Progress

## Your engineering notebook

**What I learned:**

Write your own explanation.

**What I implemented:**

List the Python experiments you completed.

**What confused me:**

Identify concepts requiring revision.

**What I need to practise:**

List the areas where you need more exercises.

**My technical conclusion:**

Explain why evaluation is essential before deploying a machine learning model.

---

<div align="center">

## THINK LIKE AN ENGINEER

### A TRAINED MODEL IS NOT NECESSARILY A GOOD MODEL.

**MEASURE ITS PERFORMANCE. TEST ITS LIMITATIONS. VERIFY ITS GENERALIZATION.**

MACHINE LEARNING ENGINEERING — MONTH 05

**END OF LESSON 06**

</div>
---

# 23 — ADVANCED MODEL EVALUATION

Welcome to the advanced section.

So far, we have learned how to measure machine learning performance.

Now we will investigate a deeper engineering question:

**How do we determine why a model performs the way it does, and how can we systematically improve it?**

Professional machine learning engineers do not simply train models and look at accuracy.

They investigate:

- Learning behaviour.
- Model complexity.
- Hyperparameters.
- Decision thresholds.
- Dataset quality.
- Statistical uncertainty.
- Computational efficiency.
- Reproducibility.

These concepts are essential when developing real-world machine learning applications.

---

# 24 — LEARNING CURVES

## 24.1 What is a learning curve?

A learning curve is a graph that shows how model performance changes as the amount of training data increases.

It can help us investigate whether a model is suffering from high bias or high variance.

Imagine training the same algorithm using:

- 100 observations.
- 500 observations.
- 1,000 observations.
- 5,000 observations.
- 10,000 observations.

We measure training and validation performance at each stage.

Then we visualize the results.

## 24.2 Why learning curves matter

Learning curves help answer questions such as:

1. Does the model benefit from additional training data?
2. Is the model overfitting?
3. Is the model underfitting?
4. Are training and validation performances converging?
5. Would a more complex model be worth investigating?

## 24.3 Understanding learning curve patterns

### Pattern A: High bias

Both training and validation performance are poor.

Adding more training observations might not solve the fundamental problem.

We may need a better model or more useful features.

### Pattern B: High variance

Training performance is strong, but validation performance is considerably weaker.

More representative data or regularization may help.

### Pattern C: Good generalization

Training and validation performance are both strong and reasonably close.

The model appears to generalize well under the evaluation conditions.

## 24.4 Python laboratory

Create:

`04_learning_curves.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import learning_curve
from sklearn.ensemble import RandomForestClassifier

import numpy as np

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Calculate learning curves
sizes, train_scores, validation_scores = learning_curve(
    model,
    X,
    y,
    cv=5,
    scoring="accuracy",
    train_sizes=np.linspace(0.1, 1.0, 10),
    random_state=42
)

# Calculate average performance
train_mean = train_scores.mean(axis=1)

validation_mean = validation_scores.mean(axis=1)

# Plot
plt.figure(figsize=(10, 6))

plt.plot(
    sizes,
    train_mean,
    marker="o",
    label="Training Score"
)

plt.plot(
    sizes,
    validation_mean,
    marker="o",
    label="Validation Score"
)

plt.xlabel("Number of Training Observations")

plt.ylabel("Accuracy")

plt.title("Machine Learning Learning Curve")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.show()
```

## 24.5 Your investigation

Run the program.

Record:

- How does training performance change?
- How does validation performance change?
- Are the two curves close?
- Does additional data appear useful?
- What limitations does this experiment have?

Remember that learning curves depend on the model, dataset, metric and cross-validation strategy.

---

# 25 — HYPERPARAMETER TUNING

## 25.1 What are hyperparameters?

Hyperparameters are configuration values selected before or during the model-development process.

They control aspects of model learning.

They are different from model parameters, which are learned from training data.

Consider a Random Forest classifier.

Its hyperparameters include:

- Number of trees.
- Maximum tree depth.
- Minimum samples per split.
- Minimum samples per leaf.
- Number of features considered at each split.

## 25.2 Parameters versus hyperparameters

| Parameters | Hyperparameters |
|---|---|
| Learned during model training | Configured before fitting |
| Derived from training data | Selected through experimentation |
| Example: linear regression coefficients | Example: regularization strength |
| Example: neural network weights | Example: learning rate |

Understanding this distinction is essential.

## 25.3 Why tune hyperparameters?

Different configurations can produce different model behaviour.

For example:

A very deep decision tree might capture complex relationships but become sensitive to the training data.

A shallow tree might be easier to interpret but fail to capture important patterns.

Hyperparameter tuning helps investigate appropriate configurations.

## 25.4 Grid Search

Grid Search evaluates combinations of specified hyperparameter values.

Example:

```python
from sklearn.datasets import load_iris

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import GridSearchCV

iris = load_iris()

X = iris.data
y = iris.target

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

print("\nBest cross-validation score:")
print(search.best_score_)
```

### What happens?

1. We define a model.
2. We specify possible configurations.
3. Grid Search evaluates the combinations.
4. Cross-validation measures performance.
5. The search identifies the best configuration according to the selected metric.

Important: this example demonstrates the tuning process. For a final unbiased evaluation, perform tuning using training data only and evaluate the selected configuration on a separate untouched test set.

## 25.5 Randomized Search

Grid Search evaluates every specified combination.

Randomized Search samples a specified number of configurations from parameter distributions or lists.

It can be more computationally efficient when the search space is large.

```python
from sklearn.datasets import load_iris

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import RandomizedSearchCV

from scipy.stats import randint

iris = load_iris()

X = iris.data
y = iris.target

model = RandomForestClassifier(
    random_state=42
)

parameter_distributions = {
    "n_estimators": randint(50, 300),
    "max_depth": [None, 3, 5, 10, 15],
    "min_samples_split": randint(2, 12)
}

search = RandomizedSearchCV(
    model,
    param_distributions=parameter_distributions,
    n_iter=20,
    cv=5,
    scoring="accuracy",
    random_state=42,
    n_jobs=-1
)

search.fit(X, y)

print(search.best_params_)

print(search.best_score_)
```

## 25.6 Engineering considerations

Hyperparameter tuning has costs.

Consider:

- Training time.
- Number of configurations.
- Dataset size.
- Available computing resources.
- Evaluation metric.
- Risk of overfitting to validation results.

Do not assume that a larger search always produces a better model.

---

# 26 — DECISION THRESHOLD OPTIMIZATION

## 26.1 What is a decision threshold?

Many classification models produce probabilities or scores.

A decision threshold determines how those scores become predicted classes.

For a binary classification example:

```text
Probability >= threshold → Positive
Probability < threshold  → Negative
```

A common default threshold is 0.5.

However, 0.5 is not necessarily the best threshold for every application.

## 26.2 Example

Imagine a fraud detection model.

It predicts:

```text
Transaction A: 0.92
Transaction B: 0.73
Transaction C: 0.41
Transaction D: 0.18
```

With a threshold of 0.5:

```text
A → Positive
B → Positive
C → Negative
D → Negative
```

If we change the threshold to 0.3:

```text
A → Positive
B → Positive
C → Positive
D → Negative
```

The model now identifies more transactions as positive.

This may increase recall, but it can also increase false positives.

## 26.3 Python implementation

```python
import numpy as np

from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)

actual = np.array([
    1, 1, 1, 0, 0, 0, 1, 0
])

probabilities = np.array([
    0.90, 0.75, 0.60, 0.80,
    0.40, 0.20, 0.55, 0.10
])

thresholds = [0.3, 0.4, 0.5, 0.6, 0.7]

for threshold in thresholds:

    predictions = (
        probabilities >= threshold
    ).astype(int)

    precision = precision_score(
        actual,
        predictions,
        zero_division=0
    )

    recall = recall_score(
        actual,
        predictions,
        zero_division=0
    )

    f1 = f1_score(
        actual,
        predictions,
        zero_division=0
    )

    print(f"\nThreshold: {threshold}")

    print(f"Precision: {precision:.3f}")

    print(f"Recall: {recall:.3f}")

    print(f"F1: {f1:.3f}")
```

## 26.4 Important engineering lesson

Threshold selection should reflect the application's requirements.

For example:

- Medical screening may prioritize sensitivity.
- Spam filtering may balance false positives and false negatives.
- Fraud detection may consider investigation costs.
- Access-control systems may have strict security requirements.

The threshold should be selected using appropriate validation data and application-specific cost considerations.

---

# 27 — IMBALANCED DATASETS

## 27.1 What is class imbalance?

Class imbalance occurs when one class contains substantially more observations than another.

Example:

A fraud dataset:

| Class | Observations |
|---|---:|
| Legitimate | 9,900 |
| Fraudulent | 100 |

Fraud represents only 1% of the dataset.

## 27.2 Why accuracy can be misleading

Imagine a model that predicts every transaction as legitimate.

Its accuracy would be:

\[
Accuracy=\frac{9900}{10000}
\]

\[
Accuracy=99\%
\]

That sounds impressive.

However, the model detects zero fraudulent transactions.

This illustrates why accuracy must be interpreted in context.

## 27.3 Better evaluation techniques

Depending on the application, investigate:

- Precision.
- Recall.
- F1 score.
- Balanced accuracy.
- Precision-Recall curves.
- ROC-AUC.
- Per-class metrics.
- Confusion matrices.

## 27.4 Class weighting

Some algorithms allow class weights to influence how errors from different classes affect learning.

Example:

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    class_weight="balanced",
    random_state=42
)
```

This does not guarantee improved performance.

You must evaluate the resulting model.

## 27.5 Oversampling and undersampling

Oversampling increases the representation of minority classes in the training data.

Undersampling reduces the representation of majority classes.

These methods must be applied carefully.

**Never resample the complete dataset before splitting into training and testing sets.**

That can create leakage.

When using cross-validation, resampling should happen inside each training fold, commonly through an appropriate imbalanced-learn pipeline.

---

# 28 — STATISTICAL THINKING IN MODEL EVALUATION

Model performance is not always a single fixed number.

It can vary because of:

- Random train/test splits.
- Different training samples.
- Model initialization.
- Data collection conditions.
- Sampling variation.

Therefore, machine learning engineers should think statistically.

## 28.1 Mean performance

Suppose five experiments produce these accuracy values:

```python
scores = [0.89, 0.91, 0.88, 0.90, 0.92]
```

Mean:

\[
\bar{x}=\frac{\sum_{i=1}^{n}x_i}{n}
\]

Python:

```python
import numpy as np

scores = np.array([
    0.89,
    0.91,
    0.88,
    0.90,
    0.92
])

print("Mean:", scores.mean())

print("Standard deviation:", scores.std())
```

## 28.2 Standard deviation

Standard deviation describes the spread of observations around their mean.

A low standard deviation suggests that the measured scores are relatively close together.

A high standard deviation suggests more variation.

It does not, by itself, prove that a model is reliable.

We must also examine the experimental design and the representativeness of the data.

## 28.3 Comparing models fairly

Suppose:

Model A has mean accuracy of 90%.

Model B has mean accuracy of 91%.

Can we immediately conclude that Model B is better?

No.

We need to investigate:

- Dataset consistency.
- Evaluation procedure.
- Variation between experiments.
- Statistical uncertainty.
- Computational cost.
- Practical importance of the difference.

A small numerical difference is not automatically a meaningful engineering improvement.

---

# 29 — REPRODUCIBLE MACHINE LEARNING EXPERIMENTS

Reproducibility means being able to repeat an experiment under documented conditions and obtain sufficiently consistent results.

It is essential for professional machine learning development.

## 29.1 What should we record?

Every experiment should document:

1. Dataset version.
2. Data preprocessing.
3. Train/validation/test split.
4. Model architecture.
5. Hyperparameters.
6. Random seed.
7. Software versions.
8. Evaluation metrics.
9. Training duration.
10. Results and limitations.

## 29.2 Example experiment configuration

Create:

`experiment_config.py`

```python
RANDOM_SEED = 42

TEST_SIZE = 0.20

CROSS_VALIDATION_FOLDS = 5

MODEL_NAME = "RandomForestClassifier"

MODEL_PARAMETERS = {
    "n_estimators": 100,
    "max_depth": None,
    "random_state": RANDOM_SEED
}

EVALUATION_METRICS = [
    "accuracy",
    "precision_macro",
    "recall_macro",
    "f1_macro"
]
```

Separating configuration from implementation makes experiments easier to maintain.

## 29.3 Experiment logging

Create:

`experiment_logger.py`

```python
import json

from datetime import datetime

def save_experiment(
    model_name,
    parameters,
    metrics,
    filename="experiment_results.json"
):

    experiment = {
        "timestamp": datetime.now().isoformat(),

        "model": model_name,

        "parameters": parameters,

        "metrics": metrics
    }

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            experiment,
            file,
            indent=4
        )

    print("Experiment saved successfully.")


save_experiment(
    model_name="RandomForestClassifier",

    parameters={
        "n_estimators": 100,
        "max_depth": None
    },

    metrics={
        "accuracy": 0.95,
        "f1": 0.94
    }
)
```

The metric values above are illustrative, not measured results.

In a real experiment, populate them with actual evaluation outputs.

---

# 30 — MODEL EVALUATION PIPELINE ARCHITECTURE

Now let's connect everything.

A professional evaluation pipeline should have a clear sequence.

```mermaid
flowchart TD
    A[Dataset Collection] --> B[Data Validation]
    B --> C[Data Preprocessing]
    C --> D[Train Validation Test Split]
    D --> E[Model Training]
    E --> F[Hyperparameter Tuning]
    F --> G[Cross Validation]
    G --> H[Model Selection]
    H --> I[Final Test Evaluation]
    I --> J[Error Analysis]
    J --> K[Experiment Documentation]
    K --> L{Meets Requirements?}
    L -->|No| M[Investigate and Improve]
    M --> E
    L -->|Yes| N[Deployment Review]
```

This architecture separates experimentation from final testing.

It also creates a documented process for deciding whether a model is suitable for deployment.

---

# 31 — ADVANCED ENGINEERING PROJECT

## PROJECT: MACHINE LEARNING MODEL EVALUATION PLATFORM

### Project objective

Build a Python application that trains, evaluates and compares multiple machine learning models.

The application should generate a structured evaluation report.

### Required models

- Logistic Regression.
- Decision Tree.
- Random Forest.
- Support Vector Machine.

### Required features

- Dataset loading.
- Data validation.
- Train/test splitting.
- Cross-validation.
- Accuracy calculation.
- Precision calculation.
- Recall calculation.
- F1 calculation.
- Confusion matrices.
- Learning curves.
- Model comparison.
- Experiment logging.

### Suggested directory structure

```text
MODEL-EVALUATION-PLATFORM/
│
├── README.md
│
├── requirements.txt
│
├── data/
│   └── README.md
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── train.py
│   ├── evaluation.py
│   ├── visualization.py
│   └── experiment_logger.py
│
├── experiments/
│   └── results/
│
├── tests/
│   ├── test_data_loader.py
│   └── test_evaluation.py
│
└── main.py
```

### Project acceptance criteria

- [ ] Four algorithms can be evaluated.
- [ ] Dataset splitting is reproducible.
- [ ] Evaluation metrics are calculated correctly.
- [ ] Cross-validation is implemented.
- [ ] Confusion matrices are generated.
- [ ] Model comparison is documented.
- [ ] Experiments are saved.
- [ ] No test-set leakage occurs.
- [ ] The README explains how to run the application.

---

# 32 — ADVANCED KNOWLEDGE CHECK

Answer these questions without looking at the explanations.

1. What information does a learning curve provide?
2. What is the difference between a model parameter and a hyperparameter?
3. How does Grid Search work?
4. When might Randomized Search be preferable?
5. Why might a threshold of 0.5 be inappropriate?
6. Why is accuracy misleading on some imbalanced datasets?
7. What is class weighting?
8. Why must resampling happen only inside training data?
9. What does standard deviation tell us about model performance?
10. Why is reproducibility important?
11. What is the difference between model selection and final model testing?
12. How would you investigate a model with strong training performance but weak validation performance?
13. Why should evaluation metrics reflect the real-world application?
14. How can cross-validation improve the reliability of performance estimates?
15. Why is a small improvement in accuracy not necessarily a meaningful improvement?

---

# 33 — PART 2 COMPLETION CHECKLIST

- [ ] Understand learning curves.
- [ ] Generate learning curves using Python.
- [ ] Explain hyperparameters.
- [ ] Implement Grid Search.
- [ ] Implement Randomized Search.
- [ ] Understand classification thresholds.
- [ ] Experiment with different thresholds.
- [ ] Explain class imbalance.
- [ ] Understand class weighting.
- [ ] Calculate mean and standard deviation.
- [ ] Understand reproducible experiments.
- [ ] Build an experiment logger.
- [ ] Understand evaluation pipeline architecture.
- [ ] Complete the advanced project.

---

<div align="center">

# ENGINEERING MINDSET

**DON'T JUST TRAIN A MODEL.**

**UNDERSTAND ITS BEHAVIOUR.**

**MEASURE ITS PERFORMANCE.**

**INVESTIGATE ITS FAILURES.**

**IMPROVE IT WITH EVIDENCE.**

### LESSON 06 — PART 2 COMPLETE

</div>
---

# 34 — ADVANCED ERROR ANALYSIS

## 34.1 What is error analysis?

Error analysis is the systematic investigation of incorrect predictions made by a machine learning model.

A model can achieve a good overall score and still fail in important situations.

For example, imagine an email classification model:

| Email | Actual | Predicted | Result |
|---|---|---|---|
| A | Spam | Spam | Correct |
| B | Normal | Normal | Correct |
| C | Spam | Normal | Incorrect |
| D | Normal | Spam | Incorrect |
| E | Spam | Spam | Correct |

The model makes mistakes on emails C and D.

Instead of simply recording the accuracy, we investigate why those mistakes happened.

## 34.2 Why error analysis matters

It helps us discover:

- Missing features.
- Incorrect labels.
- Poor data quality.
- Difficult examples.
- Class imbalance.
- Distribution shifts.
- Model limitations.
- Preprocessing problems.

## 34.3 Types of prediction errors

### False positives

The model predicts a positive class when the actual class is negative.

### False negatives

The model predicts a negative class when the actual class is positive.

### Regression errors

The model predicts a numerical value that differs from the actual value.

### Systematic errors

The model repeatedly makes similar mistakes for particular groups or conditions.

## 34.4 Python error analysis laboratory

Create:

`05_error_analysis.py`

```python
import pandas as pd

from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import confusion_matrix

# Load dataset
iris = load_iris()

X = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

y = iris.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Create error analysis table
results = X_test.copy()

results["actual"] = y_test

results["predicted"] = predictions

results["correct"] = (
    results["actual"] == results["predicted"]
)

# Display incorrect predictions
errors = results[
    results["correct"] == False
]

print("ERROR ANALYSIS")

print(errors)

print("\nTotal observations:", len(results))

print("Incorrect predictions:", len(errors))

print("Correct predictions:", results["correct"].sum())

# Confusion matrix
print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)
```

### Engineering investigation

After running the program, answer:

1. How many predictions were incorrect?
2. Which observations were classified incorrectly?
3. Were the incorrect observations similar?
4. Could additional features help?
5. Could data quality explain the mistakes?

Remember: the Iris dataset is small and illustrative. Real error analysis requires investigating representative data from the intended application.

---

# 35 — PROBABILITY CALIBRATION

## 35.1 What is probability calibration?

Some classification models provide predicted probabilities.

For example:

```text
Observation A: 0.95
Observation B: 0.80
Observation C: 0.60
Observation D: 0.20
```

These values represent the model's estimated probabilities for a particular class.

But an important question remains:

**Do the predicted probabilities correspond to observed frequencies?**

A model is well calibrated when predictions assigned a particular probability tend to occur at approximately that frequency across suitable groups of observations.

For example, among many predictions assigned a probability near 0.80, approximately 80% should be positive for a well-calibrated model.

This is a population-level interpretation, not a guarantee about an individual prediction.

## 35.2 Why calibration matters

Consider a risk prediction system.

Two models might rank observations similarly but produce different probability estimates.

If the application uses probabilities to make decisions, calibration becomes important.

Applications include:

- Credit risk estimation.
- Fraud detection.
- Medical risk prediction.
- Demand forecasting systems.
- Decision-support applications.

## 35.3 Calibration versus classification accuracy

Accuracy measures how often predicted classes are correct.

Calibration examines whether predicted probabilities agree with observed frequencies.

They measure different properties.

A model can have good accuracy and poor calibration.

Likewise, a calibrated model is not necessarily highly accurate.

## 35.4 Python calibration laboratory

Create:

`06_probability_calibration.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.calibration import (
    CalibrationDisplay,
    CalibratedClassifierCV
)

# Generate illustrative binary classification data
X, y = make_classification(
    n_samples=2000,
    n_features=10,
    n_informative=6,
    n_redundant=2,
    random_state=42
)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Base classifier
base_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

base_model.fit(X_train, y_train)

# Calibrated classifier
calibrated_model = CalibratedClassifierCV(
    estimator=RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),
    method="sigmoid",
    cv=5
)

calibrated_model.fit(X_train, y_train)

# Visualize calibration
fig, ax = plt.subplots(figsize=(9, 6))

CalibrationDisplay.from_estimator(
    base_model,
    X_test,
    y_test,
    n_bins=10,
    ax=ax,
    name="Original Random Forest"
)

CalibrationDisplay.from_estimator(
    calibrated_model,
    X_test,
    y_test,
    n_bins=10,
    ax=ax,
    name="Calibrated Random Forest"
)

plt.title("Probability Calibration")

plt.tight_layout()

plt.show()
```

## 35.5 Calibration methods

Two common methods are:

**Platt scaling / sigmoid calibration**

Fits a sigmoid transformation to model scores.

**Isotonic regression**

Uses a more flexible non-parametric approach to calibrate predictions.

Isotonic regression generally requires sufficient calibration data to avoid overfitting.

## 35.6 Important engineering lesson

Calibration should be evaluated using appropriate validation data.

Do not fit calibration transformations using the final test set.

Calibration also does not eliminate dataset shift or guarantee that future predictions remain calibrated.

---

# 36 — PRECISION-RECALL CURVES

## 36.1 What is a Precision-Recall curve?

A Precision-Recall curve examines the relationship between precision and recall across different classification thresholds.

It is especially useful when the positive class is relatively rare.

Recall measures how many actual positive observations are detected.

Precision measures how many predicted positive observations are actually positive.

Changing the threshold affects both.

## 36.2 Understanding the trade-off

A lower threshold often increases recall but can reduce precision.

A higher threshold often increases precision but can reduce recall.

The actual behaviour depends on the model and dataset.

## 36.3 Python implementation

Create:

`07_precision_recall_curve.py`

```python
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    PrecisionRecallDisplay,
    average_precision_score
)

# Generate imbalanced data
X, y = make_classification(
    n_samples=3000,
    n_features=15,
    n_informative=8,
    n_redundant=3,
    weights=[0.95, 0.05],
    random_state=42
)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train classifier
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Obtain positive-class probabilities
probabilities = model.predict_proba(X_test)[:, 1]

# Calculate average precision
average_precision = average_precision_score(
    y_test,
    probabilities
)

print(
    "Average Precision:",
    round(average_precision, 4)
)

# Display curve
PrecisionRecallDisplay.from_predictions(
    y_test,
    probabilities
)

plt.title("Precision-Recall Curve")

plt.tight_layout()

plt.show()
```

## 36.4 Average Precision

Average Precision summarizes the precision-recall relationship across thresholds using a weighted summary of precision values.

It is useful for comparing ranking performance in many imbalanced classification problems.

It should not be confused with simply taking the arithmetic mean of precision values.

## 36.5 ROC-AUC versus Average Precision

| Metric | What it summarizes |
|---|---|
| ROC-AUC | Ranking discrimination using TPR and FPR |
| Average Precision | Precision-recall performance |
| Accuracy | Overall proportion of correct classifications |
| F1 | Harmonic mean of precision and recall |

The appropriate choice depends on the problem, particularly the class distribution and consequences of different errors.

---

# 37 — CONFIDENCE INTERVALS

## 37.1 Why do we need confidence intervals?

Suppose a model achieves 90% accuracy on a test dataset.

Does that mean its true future accuracy is exactly 90%?

No.

The measured score depends on the particular observations used for testing.

A confidence interval helps describe statistical uncertainty around an estimated quantity under specified assumptions.

## 37.2 Example

Imagine estimating a model's accuracy using a representative test sample.

A confidence interval may provide a range of plausible values for the underlying accuracy.

The interval depends on:

- Sample size.
- Observed results.
- Statistical method.
- Independence assumptions.
- Sampling design.

A confidence interval is not a guarantee that the model will achieve a score inside that range on every future dataset.

## 37.3 Wilson interval example

For a binary correctness indicator under independent Bernoulli sampling, a Wilson interval is one useful method for estimating uncertainty around a proportion.

Install:

```bash
pip install statsmodels
```

Create:

`08_accuracy_confidence_interval.py`

```python
from statsmodels.stats.proportion import proportion_confint

correct_predictions = 90

total_predictions = 100

accuracy = (
    correct_predictions / total_predictions
)

lower, upper = proportion_confint(
    count=correct_predictions,
    nobs=total_predictions,
    alpha=0.05,
    method="wilson"
)

print("Observed accuracy:", accuracy)

print("Lower confidence bound:", lower)

print("Upper confidence bound:", upper)

print(
    "95% Wilson confidence interval:",
    (lower, upper)
)
```

## 37.4 Why sample size matters

Consider two models:

Model A is evaluated on 100 observations.

Model B is evaluated on 10,000 observations.

Both achieve 90% accuracy.

The uncertainty associated with their estimates may differ considerably.

Larger representative samples generally provide more precise estimates of a population proportion.

However, a large biased dataset does not automatically provide a reliable estimate.

---

# 38 — NESTED CROSS-VALIDATION

## 38.1 What is nested cross-validation?

Nested cross-validation uses two levels of cross-validation.

The inner loop performs model selection or hyperparameter tuning.

The outer loop estimates performance on data that was not used for those inner-loop decisions.

This helps reduce optimistic performance estimates caused by repeatedly selecting configurations using the same validation information.

## 38.2 Architecture

```mermaid
flowchart TD
    A[Complete Development Dataset] --> B[Outer Cross Validation]
    B --> C[Outer Training Fold]
    B --> D[Outer Evaluation Fold]
    C --> E[Inner Cross Validation]
    E --> F[Hyperparameter Search]
    F --> G[Select Configuration]
    G --> H[Fit on Outer Training Fold]
    H --> I[Evaluate on Outer Evaluation Fold]
    I --> J[Aggregate Outer Scores]
```

## 38.3 Python implementation

Create:

`09_nested_cross_validation.py`

```python
from sklearn.datasets import load_iris

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import (
    GridSearchCV,
    cross_val_score,
    StratifiedKFold
)

iris = load_iris()

X = iris.data
y = iris.target

# Base estimator
model = RandomForestClassifier(
    random_state=42
)

# Hyperparameter search space
parameters = {
    "n_estimators": [50, 100],
    "max_depth": [None, 3, 5]
}

# Inner cross-validation
inner_cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

# Outer cross-validation
outer_cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=123
)

# Search object
search = GridSearchCV(
    estimator=model,
    param_grid=parameters,
    cv=inner_cv,
    scoring="accuracy",
    n_jobs=-1
)

# Nested cross-validation
scores = cross_val_score(
    search,
    X,
    y,
    cv=outer_cv,
    scoring="accuracy",
    n_jobs=-1
)

print("Outer fold scores:")

print(scores)

print("\nMean nested CV score:")

print(scores.mean())

print("\nStandard deviation:")

print(scores.std())
```

## 38.4 When is nested cross-validation useful?

It is especially useful when:

- Comparing models with extensive tuning.
- Estimating performance after model selection.
- Working with relatively limited datasets.
- Conducting rigorous experiments.

It can be computationally expensive.

For very large datasets, carefully designed holdout validation may be more practical.

---

# 39 — TEMPORAL VALIDATION

## 39.1 What is temporal validation?

Temporal validation is used when observations have a time order.

Examples:

- Stock market forecasting.
- Weather prediction.
- Energy demand.
- Website traffic.
- Sales forecasting.
- Equipment failure prediction.

In these problems, randomly splitting the dataset can create unrealistic evaluation conditions.

The model may learn from information that would not have been available at prediction time.

## 39.2 Chronological splitting

Suppose we have records from 2020 to 2025.

A chronological approach might use:

```text
TRAINING:
2020 — 2023

VALIDATION:
2024

TESTING:
2025
```

This better represents predicting future observations using historical information.

The exact split should depend on the application and the amount of available data.

## 39.3 Time-series validation

```mermaid
flowchart LR
    A[Historical Data] --> B[Training Period]
    B --> C[Validation Period]
    C --> D[Testing Period]
    D --> E[Future Prediction]
```

## 39.4 Python implementation

Create:

`10_temporal_validation.py`

```python
import numpy as np

import pandas as pd

from sklearn.model_selection import TimeSeriesSplit

# Create illustrative chronological dataset
dates = pd.date_range(
    start="2020-01-01",
    periods=100,
    freq="D"
)

data = pd.DataFrame({
    "date": dates,
    "value": np.arange(100)
})

X = data[["value"]]

# Time series cross-validation
splitter = TimeSeriesSplit(
    n_splits=5
)

for fold, (train_index, test_index) in enumerate(
    splitter.split(X),
    start=1
):

    train_data = data.iloc[train_index]

    test_data = data.iloc[test_index]

    print(f"\nFOLD {fold}")

    print(
        "Training:",
        train_data["date"].min(),
        "to",
        train_data["date"].max()
    )

    print(
        "Testing:",
        test_data["date"].min(),
        "to",
        test_data["date"].max()
    )
```

## 39.5 Important considerations

Temporal evaluation must respect the information available at prediction time.

Consider:

- Future information leakage.
- Delayed labels.
- Seasonality.
- Changing data distributions.
- Forecasting horizon.
- Rolling or expanding windows.

Random K-Fold cross-validation is generally inappropriate when it violates the time structure of the problem.

---

# 40 — MODEL ROBUSTNESS

## 40.1 What is robustness?

Robustness describes how consistently a model performs under reasonable variations in its input data or operating conditions.

A model that performs well on one clean dataset may behave differently when:

- Data contains missing values.
- Input distributions change.
- Measurement errors occur.
- New categories appear.
- Data collection conditions change.

## 40.2 Robustness testing

We can investigate:

1. Performance across different data subsets.
2. Sensitivity to missing values.
3. Sensitivity to noisy features.
4. Performance across relevant groups.
5. Performance over different time periods.

## 40.3 Python example

Create:

`11_robustness_testing.py`

```python
import numpy as np

from sklearn.datasets import load_iris

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score

iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Normal test data
normal_predictions = model.predict(X_test)

normal_accuracy = accuracy_score(
    y_test,
    normal_predictions
)

# Create a small illustrative input perturbation
rng = np.random.default_rng(42)

noise = rng.normal(
    loc=0,
    scale=0.05,
    size=X_test.shape
)

X_perturbed = X_test + noise

perturbed_predictions = model.predict(
    X_perturbed
)

perturbed_accuracy = accuracy_score(
    y_test,
    perturbed_predictions
)

print("Normal accuracy:", normal_accuracy)

print("Perturbed accuracy:", perturbed_accuracy)

print(
    "Difference:",
    normal_accuracy - perturbed_accuracy
)
```

This is a basic sensitivity experiment, not a complete robustness certification.

Always ensure that perturbations are realistic for the application.

---

# 41 — MODEL PERFORMANCE MONITORING

Evaluation does not stop after deployment.

A model may perform well during development and deteriorate when real-world data changes.

This is why deployed machine learning systems require monitoring.

## 41.1 What should we monitor?

- Prediction distributions.
- Input feature distributions.
- Missing data rates.
- Prediction latency.
- Error rates.
- Delayed ground-truth performance.
- Data quality.
- Changes in class proportions.

## 41.2 Data drift

Data drift refers to changes in the distribution of model inputs.

Example:

A retail forecasting model is trained using customer purchasing behaviour from previous years.

Customer behaviour changes.

The model may now receive inputs with different statistical characteristics.

## 41.3 Concept drift

Concept drift refers to changes in the relationship between inputs and the target.

Example:

The relationship between product demand and customer behaviour changes because of market conditions.

These are different problems and require different investigation strategies.

## 41.4 Monitoring architecture

```mermaid
flowchart TD
    A[Deployed Model] --> B[Incoming Data]
    B --> C[Prediction]
    C --> D[Prediction Logs]
    D --> E[Monitoring System]
    E --> F[Data Quality Checks]
    E --> G[Drift Detection]
    E --> H[Performance Evaluation]
    F --> I[Engineering Review]
    G --> I
    H --> I
    I --> J[Maintain or Improve Model]
```

## 41.5 Important distinction

A model's accuracy cannot always be calculated immediately after deployment.

Many applications receive their ground-truth labels later.

For example, a fraud detection system may not know whether a transaction was genuinely fraudulent until an investigation is completed.

Therefore, monitoring must distinguish immediate operational metrics from delayed predictive-performance metrics.

---

# 42 — PROFESSIONAL MODEL EVALUATION REPORT

Every serious machine learning experiment should produce a report.

A report helps other engineers understand what was done and why.

## 42.1 Report structure

### 1. Project information

- Project name.
- Experiment identifier.
- Date.
- Engineer.
- Dataset version.

### 2. Dataset information

- Number of observations.
- Number of features.
- Target variable.
- Class distribution.
- Missing values.
- Data limitations.

### 3. Methodology

- Data splitting method.
- Preprocessing pipeline.
- Algorithm.
- Hyperparameters.
- Validation strategy.

### 4. Performance

- Accuracy.
- Precision.
- Recall.
- F1 score.
- Confusion matrix.
- Appropriate additional metrics.

### 5. Error analysis

- Important failure patterns.
- False positives.
- False negatives.
- Data-quality issues.

### 6. Limitations

- Dataset size.
- Sampling limitations.
- Potential distribution shift.
- Computational limitations.

### 7. Conclusion

Explain whether the model satisfies the intended requirements.

Do not claim production readiness based only on one evaluation score.

---

# 43 — COMPLETE ADVANCED PROJECT

# PROJECT: PROFESSIONAL MODEL EVALUATION SYSTEM

## Project objective

Build a reusable Python application that evaluates machine learning models through a structured and reproducible pipeline.

This project combines the concepts from Parts 1, 2 and 3.

## 43.1 Required functionality

### Dataset management

- Load datasets.
- Inspect dimensions.
- Identify missing values.
- Inspect target distributions.

### Model training

- Logistic Regression.
- Decision Tree.
- Random Forest.
- Support Vector Machine.

### Evaluation

- Accuracy.
- Precision.
- Recall.
- F1 score.
- Confusion matrix.
- ROC-AUC where appropriate.
- Average Precision where appropriate.

### Advanced evaluation

- Cross-validation.
- Hyperparameter tuning.
- Learning curves.
- Error analysis.
- Probability calibration.
- Threshold investigation.

### Reporting

- Generate experiment records.
- Save metrics.
- Produce visualizations.
- Document model limitations.

## 43.2 Suggested project structure

```text
PROFESSIONAL-MODEL-EVALUATION/
│
├── README.md
│
├── requirements.txt
│
├── config/
│   └── settings.py
│
├── data/
│   └── README.md
│
├── src/
│   ├── __init__.py
│   │
│   ├── data/
│   │   ├── loader.py
│   │   └── validation.py
│   │
│   ├── models/
│   │   ├── logistic_regression.py
│   │   ├── decision_tree.py
│   │   ├── random_forest.py
│   │   └── svm.py
│   │
│   ├── evaluation/
│   │   ├── metrics.py
│   │   ├── cross_validation.py
│   │   ├── calibration.py
│   │   ├── error_analysis.py
│   │   └── robustness.py
│   │
│   ├── visualization/
│   │   ├── confusion_matrix.py
│   │   ├── learning_curves.py
│   │   └── precision_recall.py
│   │
│   └── reporting/
│       └── experiment_report.py
│
├── experiments/
│   └── results/
│
├── tests/
│   ├── test_metrics.py
│   ├── test_models.py
│   └── test_validation.py
│
├── main.py
│
└── requirements.txt
```

## 43.3 Requirements

```text
numpy
pandas
matplotlib
seaborn
scikit-learn
scipy
statsmodels
pytest
```

Install:

```bash
pip install -r requirements.txt
```

## 43.4 Project milestones

| Milestone | Deliverable |
|---|---|
| 1 | Dataset loader |
| 2 | Data validation |
| 3 | Model training |
| 4 | Evaluation metrics |
| 5 | Cross-validation |
| 6 | Hyperparameter tuning |
| 7 | Error analysis |
| 8 | Calibration |
| 9 | Visualization |
| 10 | Experiment reporting |

## 43.5 Final acceptance criteria

- [ ] All four algorithms can be trained.
- [ ] Training and testing are separated.
- [ ] Preprocessing is performed without leakage.
- [ ] Evaluation metrics are calculated.
- [ ] Cross-validation is implemented.
- [ ] Hyperparameter tuning is documented.
- [ ] Error analysis is available.
- [ ] Calibration is investigated.
- [ ] Results are reproducible.
- [ ] Reports can be saved.
- [ ] Unit tests are included.
- [ ] README documentation is complete.

---

# 44 — ADVANCED EXAMINATION

Answer these questions in your engineering notebook.

## Section A — Concepts

1. Define error analysis.
2. Why can a good accuracy score hide important model failures?
3. Explain probability calibration.
4. Differentiate classification accuracy from calibration.
5. What is a Precision-Recall curve?
6. When is Average Precision useful?
7. What does a confidence interval communicate?
8. What is nested cross-validation?
9. Why is temporal validation important?
10. Explain robustness in machine learning.

## Section B — Technical reasoning

11. Why might two models with similar accuracy have very different practical usefulness?
12. How would you investigate a model with high recall but low precision?
13. Why should a calibration method be fitted without using the final test set?
14. How can nested cross-validation help with model selection?
15. Why is ordinary random splitting dangerous for time-dependent prediction?
16. How can input drift affect a deployed model?
17. What is the difference between data drift and concept drift?
18. Why is monitoring different from offline evaluation?

## Section C — Programming

19. Implement error analysis using Pandas.
20. Generate a calibration curve.
21. Plot a Precision-Recall curve.
22. Calculate a confidence interval for a proportion.
23. Implement nested cross-validation.
24. Create chronological data splits.
25. Build an experiment report generator.

---

# 45 — LESSON 06 FINAL COMPLETION CHECKLIST

## Foundations

- [ ] Understand model evaluation.
- [ ] Understand training, validation and test data.
- [ ] Understand generalization.
- [ ] Explain overfitting and underfitting.
- [ ] Understand bias and variance.

## Evaluation metrics

- [ ] Calculate MAE.
- [ ] Calculate MSE.
- [ ] Calculate RMSE.
- [ ] Calculate accuracy.
- [ ] Calculate precision.
- [ ] Calculate recall.
- [ ] Calculate F1 score.
- [ ] Interpret confusion matrices.
- [ ] Understand ROC-AUC.

## Advanced techniques

- [ ] Understand learning curves.
- [ ] Implement hyperparameter tuning.
- [ ] Investigate classification thresholds.
- [ ] Evaluate imbalanced datasets.
- [ ] Understand statistical uncertainty.
- [ ] Implement reproducible experiments.
- [ ] Perform error analysis.
- [ ] Understand probability calibration.
- [ ] Generate Precision-Recall curves.
- [ ] Understand confidence intervals.
- [ ] Implement nested cross-validation.
- [ ] Understand temporal validation.
- [ ] Investigate model robustness.
- [ ] Understand production monitoring.

## Engineering project

- [ ] Create project directory.
- [ ] Implement dataset loading.
- [ ] Train multiple algorithms.
- [ ] Compare evaluation results.
- [ ] Generate visualizations.
- [ ] Record experiments.
- [ ] Write documentation.
- [ ] Complete unit tests.

---

# 46 — FINAL ENGINEERING REFLECTION

Before moving to Lesson 07, answer the following questions.

**1. What is the most important thing I learned?**

Write your explanation.

**2. Which evaluation metric do I understand best?**

Explain why.

**3. Which concept was most difficult?**

Identify what requires additional practice.

**4. What did I implement independently?**

List the programs you wrote without copying the complete solution.

**5. What did my experiments reveal?**

Document actual observations rather than invented results.

**6. What would I improve in my evaluation pipeline?**

Describe your engineering decisions.

**7. Can I explain why a trained model might fail in production?**

Give examples.

---

<div align="center">

# LESSON 06 — COMPLETION

### MODEL EVALUATION & VALIDATION

**FROM BASIC METRICS TO PROFESSIONAL EVALUATION ENGINEERING**

You have now studied the foundations of:

- Model performance.
- Generalization.
- Validation.
- Error analysis.
- Probability calibration.
- Statistical evaluation.
- Cross-validation.
- Robustness.
- Production monitoring.

## REMEMBER

**A MODEL IS NOT READY JUST BECAUSE IT CAN MAKE PREDICTIONS.**

**IT MUST BE EVALUATED, UNDERSTOOD, TESTED AND MONITORED.**

---

**AI SYSTEMS ENGINEERING**

**MONTH 05 — MACHINE LEARNING**

**LESSON 06 — END**

</div>
