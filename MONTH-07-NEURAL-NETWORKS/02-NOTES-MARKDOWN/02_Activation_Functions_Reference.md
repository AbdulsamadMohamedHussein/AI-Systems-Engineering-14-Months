# 02 - ACTIVATION FUNCTIONS REFERENCE

## 1. Introduction

Activation functions transform the outputs of neural
network layers.

Without nonlinear activation functions, a network made
only of linear transformations remains mathematically
equivalent to one linear transformation.

Nonlinearity enables networks to learn complex patterns.

## 2. General neuron equation

\[
z=\sum_{i=1}^{n}w_ix_i+b
\]

\[
a=f(z)
\]

Here, f represents the activation function.

## 3. Sigmoid

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

Range:

\[
0<\sigma(x)<1
\]

Derivative:

\[
\sigma'(x)=\sigma(x)(1-\sigma(x))
\]

Uses:
- Binary classification output layers.
- Probability-like outputs.

Limitations:
- Saturation.
- Small gradients for extreme inputs.
- Not generally preferred for deep hidden layers.

## 4. Hyperbolic tangent

\[
\tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}
\]

Range:

\[
-1<\tanh(x)<1
\]

Derivative:

\[
\tanh'(x)=1-\tanh^2(x)
\]

It is zero-centred, but can also saturate.

## 5. ReLU

\[
ReLU(x)=\max(0,x)
\]

Derivative, away from zero:

\[
ReLU'(x)=
\begin{cases}
0 & x<0\\
1 & x>0
\end{cases}
\]

Advantages:
- Computationally simple.
- Often effective in hidden layers.
- Does not saturate on its positive side.

Limitation:
- Neurons may become inactive for negative inputs.

## 6. Leaky ReLU

\[
f(x)=
\begin{cases}
x & x>0\\
\alpha x & x\leq0
\end{cases}
\]

The parameter alpha determines the negative slope.

## 7. GELU

\[
GELU(x)=x\Phi(x)
\]

Phi represents the standard normal cumulative
distribution function.

GELU is widely used in Transformer architectures.

## 8. SiLU / Swish

\[
SiLU(x)=x\sigma(x)
\]

It combines an input with its sigmoid gate.

## 9. Softmax

For a vector of logits:

\[
Softmax(z_i)=
\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

The resulting values sum to one.

It is commonly used in multiclass classification.

## 10. Comparison

| Function | Range | Common application |
|---|---|---|
| Sigmoid | (0,1) | Binary output |
| Tanh | (-1,1) | Some recurrent networks |
| ReLU | [0,infinity) | Hidden layers |
| Leaky ReLU | Unbounded | Hidden layers |
| GELU | Unbounded | Transformers |
| SiLU | Unbounded | Modern deep networks |
| Softmax | (0,1) | Multiclass output |

## 11. Architecture diagram

```mermaid
flowchart TD
 A[Weighted sum z] --> B{Activation}
 B --> C[Sigmoid]
 B --> D[ReLU]
 B --> E[Tanh]
 B --> F[GELU]
 B --> G[SiLU]
 B --> H[Softmax]
```

## 12. Python experiment

```python
import numpy as np

x = np.linspace(-5, 5, 11)

sigmoid = 1 / (1 + np.exp(-x))
relu = np.maximum(0, x)
tanh = np.tanh(x)

def silu(v):
    return v / (1 + np.exp(-v))

print("Input:", x)
print("Sigmoid:", sigmoid)
print("ReLU:", relu)
print("Tanh:", tanh)
print("SiLU:", silu(x))

logits = np.array([2.0, 1.0, 0.1])
exp_values = np.exp(logits - np.max(logits))
probabilities = exp_values / exp_values.sum()

print("Softmax:", probabilities)
```

## 13. Practical exercises

1. Calculate sigmoid for x = 0.
2. Calculate ReLU for -3, 0 and 4.
3. Compare sigmoid and tanh.
4. Explain the dying ReLU problem.
5. Calculate a three-class softmax.
6. Plot five activation functions.
7. Explain why hidden layers need nonlinearities.

## 14. Key takeaway

Activation functions introduce nonlinear behaviour.
The appropriate function depends on the architecture,
task and numerical properties of the model.