# 04 - NEURAL NETWORK OPTIMIZATION ALGORITHMS

## 1. Introduction

Optimization algorithms update model parameters
to minimize an objective function.

The objective is commonly a loss function.

## 2. Gradient descent

\[
\theta_{t+1}=\theta_t-\eta\nabla L(\theta_t)
\]

Where:
- Theta = model parameters.
- Eta = learning rate.
- Gradient = direction of increasing loss.

## 3. Batch gradient descent

Uses the complete training dataset for each update.

Advantages:
- Stable gradient estimate.

Disadvantages:
- Expensive for large datasets.

## 4. Stochastic gradient descent

Uses one training example per update.

Advantages:
- Frequent updates.
- Lower memory requirements.

Disadvantages:
- Noisy updates.

## 5. Mini-batch gradient descent

Uses a subset of training examples.

This is widely used in deep learning.

## 6. Momentum

Momentum accumulates information from previous gradients.

\[
v_t=\beta v_{t-1}+g_t
\]

\[
\theta_t=\theta_{t-1}-\eta v_t
\]

The coefficient beta controls momentum.

## 7. RMSprop

RMSprop maintains an exponentially weighted
average of squared gradients.

\[
s_t=\beta s_{t-1}+(1-\beta)g_t^2
\]

\[
\theta_t=
\theta_{t-1}-
\frac{\eta g_t}{\sqrt{s_t}+\epsilon}
\]

## 8. Adam

Adam combines momentum and adaptive scaling.

First moment:

\[
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t
\]

Second moment:

\[
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2
\]

Bias correction:

\[
\hat m_t=\frac{m_t}{1-\beta_1^t}
\]

\[
\hat v_t=\frac{v_t}{1-\beta_2^t}
\]

Update:

\[
\theta_t=
\theta_{t-1}
-\eta\frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon}
\]

## 9. Comparison

| Algorithm | Main characteristic |
|---|---|
| SGD | Basic gradient updates |
| Momentum | Uses gradient history |
| RMSprop | Adaptive squared-gradient scaling |
| Adam | Combines first and second moments |
| AdamW | Decoupled weight decay |

## 10. Optimization workflow

```mermaid
flowchart TD
 A[Initialize parameters] --> B[Forward pass]
 B --> C[Calculate loss]
 C --> D[Backpropagation]
 D --> E[Calculate gradients]
 E --> F[Optimizer update]
 F --> G{Stop?}
 G -->|No| B
 G -->|Yes| H[Evaluate model]
```

## 11. Learning rate

A learning rate that is too large may cause
unstable optimization.

A learning rate that is too small may cause
slow convergence.

Learning-rate scheduling changes the rate
during training.

## 12. Python demonstration

```python
import torch

parameter = torch.nn.Parameter(
    torch.tensor([5.0])
)

optimizer = torch.optim.Adam(
    [parameter],
    lr=0.1
)

for epoch in range(100):
    optimizer.zero_grad()

    loss = (parameter - 2.0).pow(2).mean()

    loss.backward()
    optimizer.step()

print("Learned parameter:", parameter.item())
print("Final loss:", loss.item())
```

## 13. Practical exercises

1. Implement basic gradient descent.
2. Compare SGD and Adam.
3. Change the learning rate.
4. Observe convergence.
5. Investigate Momentum.
6. Explain Adam bias correction.
7. Compare Adam and AdamW.

## 14. Key takeaway

An optimizer controls how network parameters
change during training.