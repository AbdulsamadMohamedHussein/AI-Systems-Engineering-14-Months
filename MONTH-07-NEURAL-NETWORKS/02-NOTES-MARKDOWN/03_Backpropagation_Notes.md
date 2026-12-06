# 03 - BACKPROPAGATION AND GRADIENTS

## 1. Introduction

Backpropagation is an algorithm for calculating
how the loss changes with respect to network parameters.

It applies the chain rule systematically through
the computational graph.

## 2. Forward propagation

A simple neuron:

\[
z=wx+b
\]

\[
\hat y=\sigma(z)
\]

The prediction is compared with the target.

## 3. Loss calculation

For a single regression example:

\[
L=\frac{1}{2}(\hat y-y)^2
\]

The objective is to reduce the loss.

## 4. Computational graph

```mermaid
flowchart LR
 A[x] --> C[Multiply by w]
 B[w] --> C
 C --> D[Add bias]
 E[b] --> D
 D --> F[Activation]
 F --> G[Prediction]
 G --> H[Loss]
```

## 5. Derivation

Let:

\[
z=wx+b
\]

\[
\hat y=\sigma(z)
\]

\[
L=\frac12(\hat y-y)^2
\]

Using the chain rule:

\[
\frac{\partial L}{\partial w}
=
\frac{\partial L}{\partial\hat y}
\frac{\partial\hat y}{\partial z}
\frac{\partial z}{\partial w}
\]

First:

\[
\frac{\partial L}{\partial\hat y}=\hat y-y
\]

Second:

\[
\frac{\partial\hat y}{\partial z}
=\hat y(1-\hat y)
\]

Third:

\[
\frac{\partial z}{\partial w}=x
\]

Therefore:

\[
\frac{\partial L}{\partial w}
=
(\hat y-y)\hat y(1-\hat y)x
\]

For the bias:

\[
\frac{\partial L}{\partial b}
=
(\hat y-y)\hat y(1-\hat y)
\]

## 6. Gradient descent update

\[
w_{new}=w_{old}-\eta\frac{\partial L}{\partial w}
\]

\[
b_{new}=b_{old}-\eta\frac{\partial L}{\partial b}
\]

Eta represents the learning rate.

## 7. Backward pass

```mermaid
flowchart TD
 A[Calculate prediction] --> B[Calculate loss]
 B --> C[Calculate output gradient]
 C --> D[Apply chain rule]
 D --> E[Calculate weight gradients]
 E --> F[Calculate bias gradients]
 F --> G[Update parameters]
```

## 8. Python demonstration

```python
import math

x = 2.0
target = 1.0
weight = 0.5
bias = 0.1
learning_rate = 0.1

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

z = weight * x + bias
prediction = sigmoid(z)

loss = 0.5 * (prediction - target) ** 2

gradient = (
    (prediction - target)
    * prediction
    * (1 - prediction)
)

dw = gradient * x
db = gradient

weight -= learning_rate * dw
bias -= learning_rate * db

print("Prediction:", prediction)
print("Loss:", loss)
print("Weight gradient:", dw)
print("Bias gradient:", db)
print("Updated weight:", weight)
print("Updated bias:", bias)
```

## 9. Important concepts

### Vanishing gradients

Gradients become very small as they propagate
through certain deep network configurations.

### Exploding gradients

Gradients become excessively large and may
destabilize training.

### Gradient clipping

A technique that limits gradient magnitude.

### Computational graph

A representation of operations and dependencies
used during differentiation.

## 10. Practical exercises

1. Derive the gradient for a single linear neuron.
2. Derive the sigmoid derivative.
3. Calculate one gradient update manually.
4. Explain the chain rule.
5. Explain vanishing gradients.
6. Investigate gradient clipping.
7. Implement a two-layer backward pass.

## 11. Key takeaway

Backpropagation calculates gradients.
An optimizer uses those gradients to update parameters.