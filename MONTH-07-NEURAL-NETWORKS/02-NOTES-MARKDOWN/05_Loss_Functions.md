# 05 - LOSS FUNCTIONS IN DEEP LEARNING

## 1. Introduction

A loss function measures the discrepancy between
a model prediction and the target.

Training attempts to minimize the loss.

## 2. Mean Squared Error

\[
MSE=\frac1n\sum_{i=1}^{n}(\hat y_i-y_i)^2
\]

Large errors receive a stronger penalty because
the differences are squared.

Commonly used in regression.

## 3. Mean Absolute Error

\[
MAE=\frac1n\sum_{i=1}^{n}|\hat y_i-y_i|
\]

MAE measures average absolute prediction error.

It is less sensitive to extreme errors than MSE.

## 4. Binary cross-entropy

\[
L=-[y\log(p)+(1-y)\log(1-p)]
\]

Where:
- y = binary target.
- p = predicted probability.

Commonly used for binary classification.

## 5. Categorical cross-entropy

\[
L=-\sum_{i=1}^{C}y_i\log(p_i)
\]

Used for multiclass classification with one
correct class per example.

## 6. Sparse categorical cross-entropy

Similar objective to categorical cross-entropy,
but class labels are supplied as integer indices.

## 7. Huber loss

\[
L_\delta(e)=
\begin{cases}
\frac12e^2 & |e|\leq\delta\\
\delta(|e|-\frac12\delta) & |e|>\delta
\end{cases}
\]

Combines squared and absolute error behaviour.

## 8. Choosing a loss

| Task | Possible loss |
|---|---|
| Regression | MSE |
| Regression with outliers | MAE or Huber |
| Binary classification | Binary cross-entropy |
| Multiclass classification | Categorical cross-entropy |
| Integer class labels | Sparse categorical cross-entropy |

## 9. Prediction and loss diagram

```mermaid
flowchart TD
 A[Input] --> B[Neural network]
 B --> C[Prediction]
 D[True target] --> E[Loss function]
 C --> E
 E --> F[Loss value]
 F --> G[Backpropagation]
```

## 10. Python demonstration

```python
import torch

predictions = torch.tensor([
    [0.8, 0.2],
    [0.3, 0.7]
])

targets = torch.tensor([0, 1])

loss_function = torch.nn.CrossEntropyLoss()

# CrossEntropyLoss expects raw logits.
logits = torch.tensor([
    [2.0, 0.5],
    [0.3, 1.8]
])

loss = loss_function(logits, targets)

print("Classification loss:", loss.item())

regression_prediction = torch.tensor([2.5, 3.5])
regression_target = torch.tensor([3.0, 3.0])

mse = torch.nn.MSELoss()

print(
    "Regression loss:",
    mse(regression_prediction, regression_target).item()
)
```

## 11. Important distinction

PyTorch CrossEntropyLoss expects logits, not
already-softmax-normalized probabilities.

Binary classification workflows also have
a numerically stable logits-based loss.

## 12. Practical exercises

1. Calculate MSE manually.
2. Calculate MAE manually.
3. Explain binary cross-entropy.
4. Compare Huber and MSE.
5. Select a loss for regression.
6. Select a loss for multiclass classification.
7. Investigate why logits are used.

## 13. Key takeaway

The loss function defines what the model is
being trained to improve.