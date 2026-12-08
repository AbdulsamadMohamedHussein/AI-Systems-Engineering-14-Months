# LESSON 08: TRAINING, VALIDATION, TESTING AND GENERALIZATION

**Programme:** Month 07 – Neural Network Engineering  
**Lesson:** 08  
**Level:** Beginner to Intermediate  
**Primary Language:** Python  
**Main Libraries:** NumPy, Matplotlib, Scikit-learn, PyTorch  
**Topic:** Neural Network Training and Model Evaluation

---

# 1. LEARNING OBJECTIVES

By the end of this lesson, you should be able to:

1. Explain how neural networks learn from training data.
2. Understand the difference between training, validation and testing datasets.
3. Explain model generalization.
4. Identify overfitting and underfitting.
5. Understand the bias-variance trade-off.
6. Interpret training and validation loss curves.
7. Understand data splitting and data leakage.
8. Calculate basic model evaluation metrics.
9. Implement a training and evaluation workflow using Python.
10. Visualize model performance using Matplotlib.

---

# 2. INTRODUCTION TO MODEL TRAINING

A neural network is not automatically intelligent when its architecture is created.

A network initially contains parameters, including weights and biases, that determine how it processes information.

Training is the process through which these parameters are adjusted using examples.

The objective is to minimize prediction errors and enable the model to identify meaningful patterns.

A simplified training process consists of:

1. Input data enters the network.
2. Forward propagation produces predictions.
3. A loss function measures prediction errors.
4. Backpropagation calculates gradients.
5. An optimizer updates weights and biases.
6. The process repeats over multiple training iterations.

## 2.1 Mathematical foundation

Let the neural network be represented by:

\[
\hat{y}=f(x;\theta)
\]

Where:

- \(x\) = input features.
- \(\hat{y}\) = predicted output.
- \(f\) = neural network function.
- \(\theta\) = trainable parameters.

The parameters consist of weights and biases:

\[
\theta=\{W,b\}
\]

The training objective is to minimize a loss function:

\[
\theta^*=\arg\min_{\theta}L(\theta)
\]

For a dataset containing \(N\) observations:

\[
L(\theta)=\frac{1}{N}\sum_{i=1}^{N}
\ell(y_i,\hat{y}_i)
\]

Here, \(\ell\) represents the individual prediction loss.

The network learns by repeatedly adjusting its parameters to reduce this objective.

---

# 3. THE THREE IMPORTANT DATASETS

One of the most important principles in machine learning is separating data according to its purpose.

A dataset is commonly divided into three parts.

| Dataset | Purpose | Used for |
|---|---|---|
| Training | Learn model parameters | Weight and bias updates |
| Validation | Evaluate development performance | Model selection and hyperparameter tuning |
| Testing | Estimate final performance | Final evaluation |

## 3.1 Training dataset

The training dataset provides examples from which the network learns.

For example, imagine building a model that recognizes handwritten digits.

The training dataset contains:

- Images of handwritten digits.
- Numerical pixel values.
- Correct digit labels.

The model compares its predictions with the correct labels and updates its parameters.

Training data directly influences the learned weights and biases.

## 3.2 Validation dataset

The validation dataset helps evaluate the model during development.

It does not normally update the network's weights directly.

Instead, it helps engineers make decisions about:

- Learning rate.
- Number of hidden layers.
- Number of neurons.
- Batch size.
- Regularization.
- Training duration.
- Model architecture.

For example, suppose two models produce:

| Model | Training Accuracy | Validation Accuracy |
|---|---:|---:|
| Model A | 99% | 72% |
| Model B | 94% | 91% |

Model A performs better on its training data, but Model B performs better on validation data.

Model B may therefore be a better candidate for generalization.

## 3.3 Testing dataset

The test dataset is reserved for final evaluation.

It should not be used repeatedly to select architectures or tune hyperparameters.

Repeatedly making decisions based on test performance can indirectly overfit the development process to the test set.

The test dataset provides an estimate of how well the selected model performs on previously unseen examples.

---

# 4. DATASET SPLITTING

A common approach is to divide a dataset into:

- 70% training.
- 15% validation.
- 15% testing.

These proportions are examples, not universal requirements.

Other possible arrangements include:

- 80% training, 10% validation, 10% testing.
- 60% training, 20% validation, 20% testing.

The appropriate split depends on dataset size, data characteristics and experimental requirements.

## 4.1 Dataset splitting diagram

```mermaid
flowchart TD
    A["Complete Dataset: 100%"] --> B["Data Splitting"]
    B --> C["Training: 70%"]
    B --> D["Validation: 15%"]
    B --> E["Testing: 15%"]

    C --> F["Learn Weights and Biases"]
    D --> G["Tune Hyperparameters"]
    E --> H["Final Evaluation"]

    F --> I["Trained Model"]
    G --> I
    I --> H
```

## 4.2 Python implementation

```python
from sklearn.model_selection import train_test_split

# First separate the test dataset
X_train_val, X_test, y_train_val, y_test = train_test_split(
    X, y,
    test_size=0.15,
    random_state=42
)

# Separate training and validation data
X_train, X_val, y_train, y_val = train_test_split(
    X_train_val,
    y_train_val,
    test_size=0.1765,
    random_state=42
)

print("Training:", len(X_train))
print("Validation:", len(X_val))
print("Testing:", len(X_test))
```

The second split creates approximately 15% validation data relative to the original dataset.

Using `random_state=42` makes the split reproducible for the same data and environment.

For classification tasks, consider using stratified splitting to preserve class proportions.

---

# 5. UNDERSTANDING GENERALIZATION

Generalization is the ability of a trained neural network to make accurate predictions on new examples that were not used during training.

A model should learn useful relationships rather than simply memorize its training examples.

Consider a handwritten digit recognition system.

A poorly generalized model might recognize only the exact writing styles present in its training dataset.

A well-generalized model should recognize different handwriting styles, sizes and reasonable variations.

## 5.1 Mathematical interpretation

Let:

\[
R_{train}(\theta)
\]

represent the model's average training risk.

Similarly:

\[
R_{test}(\theta)
\]

represents its performance on unseen test observations.

A model with good generalization should achieve relatively low training and test errors.

The generalization gap can be expressed as:

\[
G=R_{test}(\theta)-R_{train}(\theta)
\]

A large positive gap may indicate that the model performs substantially better on training examples than unseen examples.

However, a small gap does not automatically mean the model is good. Both errors could be high.

---

# 6. UNDERFITTING

Underfitting occurs when a model is too simple, insufficiently trained or otherwise unable to learn the important patterns in its dataset.

Characteristics include:

- High training error.
- High validation error.
- Poor predictive performance.
- Insufficient model capacity or unsuitable training configuration.

Example:

Suppose a model is trained to predict a complicated nonlinear relationship using an excessively simple linear model.

The model may fail to capture the underlying relationship.

## 6.1 Ways to address underfitting

1. Increase model capacity where justified.
2. Improve input features.
3. Train for additional epochs when appropriate.
4. Review learning-rate settings.
5. Reduce excessive regularization.
6. Investigate whether the training data contains sufficient information.

---

# 7. OVERFITTING

Overfitting occurs when a model learns the training examples too specifically and fails to generalize well.

For example:

| Measurement | Accuracy |
|---|---:|
| Training | 98% |
| Validation | 72% |
| Testing | 70% |

This pattern suggests possible overfitting.

The network performs very well on training data but struggles with new examples.

## 7.1 Causes of overfitting

- Insufficient training data.
- Excessively complex models.
- Too many training epochs.
- Noisy or misleading features.
- Insufficient regularization.
- Data leakage or an unsuitable evaluation procedure.

## 7.2 Techniques to reduce overfitting

### A. Early stopping

Stop training when validation performance stops improving.

### B. Dropout

Randomly deactivate selected neurons during training.

### C. L1 regularization

Add a penalty based on the absolute values of model parameters.

\[
L_{total}=L_{data}+\lambda\sum_i|w_i|
\]

### D. L2 regularization

Add a penalty based on squared parameter values.

\[
L_{total}=L_{data}+\lambda\sum_iw_i^2
\]

### E. Data augmentation

Create realistic variations of training examples.

For image classification, this may include suitable rotations, translations and cropping.

Augmentation must preserve the correct label and should only be applied to training data.

---

# 8. UNDERFITTING VS GOOD FIT VS OVERFITTING

```mermaid
flowchart TD
    A["Evaluate Model Performance"] --> B{"Training Error?"}
    B -->|"High"| C["Possible Underfitting"]
    B -->|"Low"| D{"Validation Error?"}
    D -->|"High"| E["Possible Overfitting"]
    D -->|"Low"| F["Potentially Good Generalization"]

    C --> G["Review Model Capacity and Training"]
    E --> H["Consider Regularization and More Data"]
    F --> I["Perform Final Test Evaluation"]
```

## 8.1 Learning curve interpretation

A learning curve shows how training and validation performance changes across epochs.

Typical patterns:

- Training and validation loss both remain high: possible underfitting.
- Training loss decreases while validation loss increases: possible overfitting.
- Both losses decrease and remain reasonably close: potentially good learning.

The exact interpretation depends on the dataset and evaluation metric.

---

# 9. TRAINING AND VALIDATION LOSS

Loss measures the difference between predictions and target values.

For regression, Mean Squared Error is commonly used:

\[
MSE=\frac{1}{N}\sum_{i=1}^{N}(y_i-\hat y_i)^2
\]

For binary classification, binary cross-entropy is:

\[
L=-\frac{1}{N}\sum_{i=1}^{N}
[y_i\log(p_i)+(1-y_i)\log(1-p_i)]
\]

Where:

- \(y_i\) = actual label.
- \(p_i\) = predicted probability.
- \(N\) = number of observations.

A loss curve helps engineers understand whether training is progressing effectively.

## 9.1 Example learning curves

```mermaid
xychart-beta
    title "Illustrative Training and Validation Loss"
    x-axis "Epoch" [1, 2, 3, 4, 5, 6, 7, 8]
    y-axis "Loss" 0 --> 1.2
    line [1.1, 0.8, 0.6, 0.45, 0.35, 0.28, 0.23, 0.20]
    line [1.15, 0.9, 0.7, 0.55, 0.48, 0.50, 0.58, 0.70]
```

The first line represents training loss.

The second represents validation loss.

Notice that training loss continues decreasing while validation loss eventually increases.

This is a common illustration of overfitting.

---

# 10. BIAS-VARIANCE TRADE-OFF

The bias-variance trade-off describes two important sources of model prediction error.

## 10.1 Bias

Bias is associated with errors arising from overly restrictive assumptions or insufficient model flexibility.

High bias can lead to underfitting.

## 10.2 Variance

Variance describes sensitivity to changes in the training data.

A high-variance model may learn patterns that do not generalize consistently.

## 10.3 Conceptual decomposition

Under appropriate statistical assumptions:

\[
Expected\ Error
=
Bias^2+Variance+Irreducible\ Noise
\]

This expression is a conceptual foundation for understanding model complexity.

It is particularly associated with squared-error regression under suitable assumptions.

The objective is not to eliminate every source of error, but to build a model with an appropriate balance.

---

# 11. DATA LEAKAGE

Data leakage occurs when information that would not legitimately be available during model training or prediction influences the learning or evaluation process.

This can produce misleadingly optimistic performance.

Examples:

1. Using test labels during model development.
2. Scaling the complete dataset before splitting it.
3. Allowing duplicate records to appear across training and testing.
4. Using future information to predict past events.
5. Performing feature selection using test-set outcomes.

## 11.1 Correct preprocessing

Fit preprocessing transformations using training data only.

Then apply the learned transformations to validation and testing data.

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_val_scaled = scaler.transform(X_val)

X_test_scaled = scaler.transform(X_test)
```

Notice the difference:

- `fit_transform()` learns and applies the transformation.
- `transform()` applies an already learned transformation.

For more complex workflows, use a Scikit-learn Pipeline to help prevent preprocessing leakage.

---

# 12. MODEL EVALUATION METRICS

Accuracy is not always sufficient to evaluate classification models.

For binary classification, consider four possible outcomes.

| Actual | Predicted | Outcome |
|---|---|---|
| 1 | 1 | True Positive |
| 0 | 0 | True Negative |
| 0 | 1 | False Positive |
| 1 | 0 | False Negative |

## 12.1 Accuracy

\[
Accuracy=\frac{TP+TN}{TP+TN+FP+FN}
\]

Accuracy measures the proportion of correct predictions.

## 12.2 Precision

\[
Precision=\frac{TP}{TP+FP}
\]

Precision measures how many positive predictions were actually positive.

## 12.3 Recall

\[
Recall=\frac{TP}{TP+FN}
\]

Recall measures how many actual positive examples were correctly identified.

## 12.4 F1-score

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

F1 combines precision and recall through their harmonic mean.

## 12.5 Regression metrics

Mean Absolute Error:

\[
MAE=\frac{1}{N}\sum_{i=1}^{N}|y_i-\hat y_i|
\]

Root Mean Squared Error:

\[
RMSE=\sqrt{\frac{1}{N}\sum_{i=1}^{N}(y_i-\hat y_i)^2}
\]

These metrics measure prediction errors in regression problems.

---

# 13. PYTHON PRACTICAL: COMPLETE MODEL EVALUATION

Create or open:

`04-PYTHON-CODE/lesson_08.py`

The program should:

1. Generate a sample classification dataset.
2. Divide the data into training, validation and testing.
3. Scale the features without leaking information.
4. Train a neural network.
5. Evaluate validation performance.
6. Display accuracy and classification metrics.
7. Plot training and validation loss.
8. Compare model performance.

## 13.1 Required libraries

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from sklearn.neural_network import MLPClassifier
```

## 13.2 Generate a dataset

```python
X, y = make_classification(
    n_samples=2000,
    n_features=10,
    n_informative=7,
    n_redundant=2,
    n_classes=2,
    random_state=42
)
```

## 13.3 Split the data

```python
X_train_val, X_test, y_train_val, y_test = train_test_split(
    X, y,
    test_size=0.15,
    random_state=42,
    stratify=y
)

X_train, X_val, y_train, y_val = train_test_split(
    X_train_val,
    y_train_val,
    test_size=0.1765,
    random_state=42,
    stratify=y_train_val
)
```

## 13.4 Scale the features

```python
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_val = scaler.transform(X_val)
X_test = scaler.transform(X_test)
```

## 13.5 Train the neural network

```python
model = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    activation="relu",
    solver="adam",
    learning_rate_init=0.001,
    max_iter=300,
    early_stopping=True,
    validation_fraction=0.15,
    random_state=42
)

model.fit(X_train, y_train)
```

Note: Scikit-learn's `MLPClassifier` uses its own internal validation split for early stopping. The explicitly separated validation dataset can be used for additional evaluation and model comparison.

## 13.6 Evaluate the model

```python
val_predictions = model.predict(X_val)

print("Validation Accuracy:",
      accuracy_score(y_val, val_predictions))

print("Precision:",
      precision_score(y_val, val_predictions))

print("Recall:",
      recall_score(y_val, val_predictions))

print("F1 Score:",
      f1_score(y_val, val_predictions))
```

After model selection, evaluate the selected model once on the reserved test dataset.

```python
test_predictions = model.predict(X_test)

print("Final Test Accuracy:",
      accuracy_score(y_test, test_predictions))
```

## 13.7 Visualize training loss

```python
plt.figure(figsize=(10, 5))

plt.plot(
    model.loss_curve_,
    label="Training Loss"
)

plt.title("Neural Network Training Loss")
plt.xlabel("Training Iteration")
plt.ylabel("Loss")

plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("day08_training_loss.png", dpi=200)
plt.show()
```

## 13.8 Visualize the confusion matrix

```python
cm = confusion_matrix(y_test, test_predictions)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm
)

display.plot(cmap="Blues")

plt.title("Test Set Confusion Matrix")
plt.tight_layout()

plt.savefig("day08_confusion_matrix.png", dpi=200)
plt.show()
```

---

# 14. EARLY STOPPING

Early stopping is a training technique that prevents unnecessary training when validation performance stops improving.

The general procedure is:

1. Train the model.
2. Evaluate validation loss.
3. Save the best-performing parameters.
4. Monitor validation performance.
5. Stop when improvement does not occur for a specified patience period.
6. Restore the best parameters.

Example:

```python
best_validation_loss = float("inf")
patience = 5
```

If validation loss fails to improve for five consecutive evaluations, training may stop.

Early stopping can reduce overfitting and save computational resources.

---

# 15. PRACTICAL ENGINEERING APPLICATIONS

The concepts in this lesson are important in real-world systems.

### Computer vision

A model should recognize objects in images it has never encountered.

### Medical image analysis

Evaluation must account for class imbalance and the consequences of false positives and false negatives.

### Financial forecasting

Training, validation and testing should respect chronological order to prevent future information from leaking into the past.

### Natural language processing

Models should generalize to different expressions, vocabulary and previously unseen text.

### Recommendation systems

Models should be evaluated using suitable unseen interactions and carefully designed temporal or user-based splits.

### Large Language Models

Training, validation and testing are essential for measuring language-model performance, instruction following, robustness and generalization.

---

# 16. PRACTICAL EXERCISES

Complete the following exercises using Python.

**Exercise 1:** Generate a classification dataset containing 1,000 observations.

**Exercise 2:** Divide the dataset into 70% training, 15% validation and 15% testing.

**Exercise 3:** Scale the data correctly.

**Exercise 4:** Train a neural network with one hidden layer.

**Exercise 5:** Increase the hidden-layer size and compare performance.

**Exercise 6:** Plot the training loss.

**Exercise 7:** Calculate accuracy, precision, recall and F1-score.

**Exercise 8:** Generate a confusion matrix.

**Exercise 9:** Investigate the effect of different training durations.

**Exercise 10:** Explain the difference between overfitting and underfitting using your experimental results.

---

# 17. KNOWLEDGE ASSESSMENT

Answer these questions without copying the explanations.

1. What is neural network training?
2. What is the purpose of a training dataset?
3. Why do we need validation data?
4. What is the purpose of a test dataset?
5. Define generalization.
6. Explain overfitting.
7. Explain underfitting.
8. What is the generalization gap?
9. What is data leakage?
10. Explain the bias-variance trade-off.
11. What is early stopping?
12. Why is accuracy insufficient for some classification problems?
13. What is the difference between precision and recall?
14. Why should preprocessing transformations be fitted using training data?
15. Why should test data remain separate during model development?

---

# 18. COMPLETION CHECKLIST

- [ ] Understand the neural network training process.
- [ ] Understand training, validation and test datasets.
- [ ] Explain generalization.
- [ ] Identify overfitting and underfitting.
- [ ] Understand bias and variance.
- [ ] Explain data leakage.
- [ ] Calculate classification metrics.
- [ ] Implement dataset splitting in Python.
- [ ] Train an MLP classifier.
- [ ] Generate training-loss visualizations.
- [ ] Evaluate a model using a confusion matrix.
- [ ] Complete the practical exercises.

---

# 19. KEY TAKEAWAYS

Training teaches a neural network to learn patterns from examples.

Validation helps engineers make informed development decisions.

Testing provides an independent estimate of final model performance.

Generalization determines whether the model can perform effectively on previously unseen data.

Overfitting occurs when a model performs substantially better on training data than unseen data.

Underfitting occurs when a model fails to learn important patterns.

Data leakage can make evaluation results misleading.

**A successful neural network is not simply one that memorizes training examples. It is one that learns useful patterns and generalizes to new data.**

---

# 20. NEXT LESSON

**LESSON 09 — REGULARIZATION TECHNIQUES: DROPOUT, L1, L2 AND EARLY STOPPING**

We will explore how neural network engineers control overfitting, improve generalization and develop more reliable deep-learning models.

**Programme:** Month 07 – Neural Network Engineering

**Learning philosophy:**

UNDERSTAND → DERIVE → IMPLEMENT → EXPERIMENT → VISUALIZE → EVALUATE → DOCUMENT → PUBLISH

