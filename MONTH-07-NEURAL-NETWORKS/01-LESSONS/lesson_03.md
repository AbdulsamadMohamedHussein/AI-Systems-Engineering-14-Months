
# 🧠 DAY 03 — ACTIVATION FUNCTIONS IN NEURAL NETWORKS

<p align="center">
  <img src="https://img.shields.io/badge/AI%20SYSTEMS-ENGINEERING-00A6ED?style=for-the-badge">
  <img src="https://img.shields.io/badge/MONTH-07-purple?style=for-the-badge">
  <img src="https://img.shields.io/badge/DAY-03-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/LEVEL-INTERMEDIATE-orange?style=for-the-badge">
</p>

<p align="center">
  <strong>THE MATHEMATICS THAT MAKES NEURAL NETWORKS LEARN</strong>
</p>

<p align="center">
  From simple artificial neurons to modern Deep Learning,
  Transformers and Large Language Models.
</p>

---

# 📚 TABLE OF CONTENTS

1. Introduction
2. What Is an Activation Function?
3. Why Neural Networks Need Activation Functions
4. The Artificial Neuron
5. Understanding Weighted Sums
6. Linear Functions
7. Nonlinear Functions
8. Sigmoid Activation
9. ReLU Activation
10. Leaky ReLU
11. Tanh Activation
12. Softmax Activation
13. Activation Function Comparison
14. Mathematical Foundations
15. Neural Network Architecture
16. Python Implementations
17. Visual Experiments
18. Practical Applications
19. Deep Learning Connections
20. Exercises and Assessments

---

# 1. 🎯 LEARNING OBJECTIVES

By the end of this lesson, you should be able to:

- Define an activation function.
- Explain why activation functions are necessary.
- Understand the relationship between weights, bias and activation.
- Calculate the output of an artificial neuron.
- Explain linear and nonlinear transformations.
- Implement sigmoid activation using Python.
- Implement ReLU and Leaky ReLU.
- Understand tanh and softmax.
- Compare different activation functions.
- Understand activation functions in deep neural networks.
- Explain their importance in computer vision.
- Understand their applications in NLP and LLMs.
- Explain how activation functions participate in neural network training.

---

# 2. 🌍 INTRODUCTION

Artificial intelligence systems are built using mathematical
operations, algorithms and computational structures.

One of the most important structures in modern AI is the
**Artificial Neural Network (ANN).**

Neural networks are inspired by simplified mathematical models
of biological neurons.

However, a neural network does not become powerful simply
because it contains many neurons.

It needs a mechanism that allows it to learn complex patterns.

That mechanism is strongly connected to nonlinear activation
functions.

Consider these applications:

| Application | Neural Network Task |
|---|---|
| Face recognition | Identify faces in images |
| Speech recognition | Convert speech into text |
| Medical imaging | Recognize image patterns |
| Machine translation | Translate languages |
| Recommendation systems | Predict user preferences |
| Autonomous systems | Interpret environmental data |
| LLMs | Process and generate language |
| Fraud detection | Identify suspicious patterns |

Activation functions help neural networks represent
complex relationships in data.

---

# 3. 🧩 WHAT IS AN ACTIVATION FUNCTION?

An activation function is a mathematical function applied
to the weighted input of a neuron.

Its purpose is to transform the neuron's input into an output.

The basic mathematical expression is:

\[
a = f(z)
\]

Where:

- \(a\) = activation output
- \(f\) = activation function
- \(z\) = weighted input

The weighted input is calculated as:

\[
z = w_1x_1+w_2x_2+\cdots+w_nx_n+b
\]

Where:

- \(x\) = input values
- \(w\) = weights
- \(b\) = bias
- \(n\) = number of input features

The neuron first calculates the weighted sum.

It then applies an activation function.

The result becomes the neuron's output.

## Basic neuron diagram

```mermaid
flowchart LR
    A[Input X1] --> D[Weighted Sum]
    B[Input X2] --> D
    C[Input X3] --> D
    D --> E[Add Bias]
    E --> F[Activation Function]
    F --> G[Neuron Output]
```

This is the fundamental structure of an artificial neuron.

---

# 4. ⚡ WHY DO NEURAL NETWORKS NEED ACTIVATION FUNCTIONS?

Imagine a neural network containing many layers.

Each layer performs a mathematical transformation.

Without nonlinear activation functions, stacking ordinary
linear layers does not give the network the ability to
represent arbitrary nonlinear relationships.

Consider:

\[
f(x)=2x+3
\]

And another linear transformation:

\[
g(x)=4x+5
\]

Combining them:

\[
g(f(x))=4(2x+3)+5
\]

\[
=8x+17
\]

The result is still a linear function.

Even if we stack many linear layers, their combined operation
can still be represented by one linear transformation.

This limits what the network can learn.

## What nonlinear activation changes

A nonlinear function allows the network to represent more
complex relationships.

Examples include:

- Curved decision boundaries.
- Complex image patterns.
- Language relationships.
- Nonlinear feature interactions.
- Complicated classification boundaries.

## Visual comparison

```mermaid
flowchart TD
    A[Input Data] --> B[Linear Layer]
    B --> C[Linear Layer]
    C --> D[Linear Output]
    D --> E[Limited Representation]

    F[Input Data] --> G[Linear Layer]
    G --> H[Nonlinear Activation]
    H --> I[Linear Layer]
    I --> J[Nonlinear Activation]
    J --> K[Complex Representation]
```

**Key principle:** Nonlinear activation functions allow
neural networks to learn nonlinear relationships.

---

# 5. 🧠 THE ARTIFICIAL NEURON

An artificial neuron is a mathematical processing unit.

It receives inputs, multiplies them by weights, adds a bias
and applies an activation function.

Consider three inputs:

\[
x_1=0.8
\]

\[
x_2=0.4
\]

\[
x_3=0.9
\]

And three weights:

\[
w_1=0.5
\]

\[
w_2=0.3
\]

\[
w_3=0.7
\]

Bias:

\[
b=0.2
\]

The weighted sum becomes:

\[
z=(0.8)(0.5)+(0.4)(0.3)+(0.9)(0.7)+0.2
\]

\[
z=0.4+0.12+0.63+0.2
\]

\[
\boxed{z=1.35}
\]

If we use sigmoid activation:

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

Then:

\[
\sigma(1.35)\approx0.7941
\]

The neuron produces an output of approximately:

\[
\boxed{0.7941}
\]

## Neuron architecture

```mermaid
flowchart LR
    X1["x1 = 0.8"] --> W["Multiply by weights"]
    X2["x2 = 0.4"] --> W
    X3["x3 = 0.9"] --> W
    W --> S["Weighted sum"]
    S --> B["Add bias = 0.2"]
    B --> Z["z = 1.35"]
    Z --> A["Sigmoid"]
    A --> O["Output = 0.7941"]
```

---

# 6. 📐 UNDERSTANDING WEIGHTS

Weights determine the influence of individual inputs.

A larger positive weight increases the contribution
of its associated input.

A negative weight decreases the contribution.

A weight close to zero indicates a small contribution.

Example:

| Input | Weight | Contribution |
|---|---:|---:|
| 0.8 | 0.5 | 0.40 |
| 0.4 | 0.3 | 0.12 |
| 0.9 | 0.7 | 0.63 |

Total weighted contribution:

\[
0.40+0.12+0.63=1.15
\]

Adding the bias:

\[
1.15+0.20=1.35
\]

Weights are learned during neural network training.

They are not normally chosen manually in a trained
production model.

---

# 7. ⚖️ UNDERSTANDING BIAS

Bias is an additional trainable parameter.

It allows a neuron to shift its activation response.

The neuron calculates:

\[
z=\sum_{i=1}^{n}w_ix_i+b
\]

Without bias, the transformation may be unnecessarily
restricted.

Bias provides additional flexibility to the model.

For example:

\[
z=2x+1
\]

The value 1 is the bias.

If the bias changes:

\[
z=2x-3
\]

The output relationship shifts.

Bias and weights are generally optimized together
during neural network training.

---

# 8. 📊 LINEAR FUNCTIONS

A linear function represents a relationship with
a constant rate of change.

A common example is:

\[
f(x)=mx+c
\]

Where:

- \(m\) = slope
- \(c\) = intercept

Example:

\[
f(x)=2x+1
\]

| x | f(x) |
|---:|---:|
| -2 | -3 |
| -1 | -1 |
| 0 | 1 |
| 1 | 3 |
| 2 | 5 |

A linear transformation is useful, but a network consisting
only of linear transformations has limited representational
power.

---

# 9. 🌊 NONLINEAR FUNCTIONS

A nonlinear function cannot generally be represented
as a single linear transformation.

Examples:

- Sigmoid
- ReLU
- Tanh
- Softmax
- GELU

Nonlinear activation functions allow neural networks
to construct complex representations from simpler operations.

## Linear versus nonlinear

```mermaid
flowchart TD
    A[Mathematical Transformation]
    A --> B[Linear]
    A --> C[Nonlinear]
    B --> D[Constant slope]
    C --> E[Variable response]
    D --> F[Limited composition]
    E --> G[Complex pattern learning]
```

---

# 10. 🔵 SIGMOID ACTIVATION FUNCTION

The sigmoid function is one of the classical activation
functions used in neural networks.

Its formula is:

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

The output is always between zero and one.

\[
0<\sigma(x)<1
\]

This makes sigmoid useful when a model needs a
probability-like output for binary classification.

## Important properties

1. Output range is between 0 and 1.
2. The function is smooth.
3. Its output increases as its input increases.
4. Its derivative is easy to calculate.
5. It can suffer from vanishing gradients for large
   positive or negative inputs.

## Sigmoid examples

| Input | Approximate Output |
|---:|---:|
| -5 | 0.0067 |
| -3 | 0.0474 |
| -1 | 0.2689 |
| 0 | 0.5000 |
| 1 | 0.7311 |
| 3 | 0.9526 |
| 5 | 0.9933 |

## Sigmoid architecture

```mermaid
flowchart LR
    A[Input z] --> B["Sigmoid Function"]
    B --> C["Output between 0 and 1"]
    C --> D["Binary Classification"]
```

## Sigmoid derivative

The derivative is:

\[
\sigma'(x)=\sigma(x)(1-\sigma(x))
\]

This derivative is important during backpropagation.

It describes how the sigmoid output changes
when its input changes.

## Where sigmoid is useful

- Binary classification output layers.
- Probability estimation.
- Logistic regression.
- Some recurrent neural network gates.
- Certain neural network architectures.

**Important:** Sigmoid is not usually the default
hidden-layer activation in modern deep networks.

---

# 11. 🟠 RECTIFIED LINEAR UNIT (ReLU)

ReLU stands for Rectified Linear Unit.

It is one of the most widely used activation functions
in traditional deep neural networks.

Its mathematical definition is:

\[
ReLU(x)=\max(0,x)
\]

This means:

- Negative inputs become zero.
- Positive inputs remain unchanged.
- Zero remains zero.

## ReLU examples

| Input | Output |
|---:|---:|
| -5 | 0 |
| -3 | 0 |
| -1 | 0 |
| 0 | 0 |
| 1 | 1 |
| 3 | 3 |
| 5 | 5 |

## ReLU diagram

```mermaid
flowchart TD
    A[Input x] --> B{Is x positive?}
    B -->|Yes| C[Return x]
    B -->|No| D[Return 0]
    C --> E[Output]
    D --> E
```

## Advantages

- Computationally inexpensive.
- Simple implementation.
- Helps reduce some vanishing-gradient problems.
- Often effective in hidden layers.
- Produces sparse activations for negative inputs.

## Limitations

ReLU can suffer from the dying ReLU problem.

A neuron may become inactive when it repeatedly
receives negative inputs and its gradient becomes zero.

This can prevent that neuron from recovering
during ordinary gradient-based updates.

---

# 12. 🟡 LEAKY ReLU

Leaky ReLU is a modification of ReLU.

It allows a small negative output when the input
is below zero.

Its formula is:

\[
LeakyReLU(x)=
\begin{cases}
x & x>0\\
\alpha x & x\leq0
\end{cases}
\]

Where alpha is a small positive value.

For example:

\[
\alpha=0.01
\]

## Examples

| Input | ReLU | Leaky ReLU |
|---:|---:|---:|
| -5 | 0 | -0.05 |
| -3 | 0 | -0.03 |
| -1 | 0 | -0.01 |
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 3 | 3 | 3 |
| 5 | 5 | 5 |

Leaky ReLU preserves a small gradient for negative inputs.

This can help reduce the dying ReLU problem.

---

# 13. 🟣 TANH ACTIVATION FUNCTION

Tanh stands for hyperbolic tangent.

Its mathematical formula is:

\[
\tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}
\]

Its output range is:

\[
-1<\tanh(x)<1
\]

Unlike sigmoid, tanh is zero-centered.

## Tanh examples

| Input | Approximate Output |
|---:|---:|
| -3 | -0.9951 |
| -2 | -0.9640 |
| -1 | -0.7616 |
| 0 | 0 |
| 1 | 0.7616 |
| 2 | 0.9640 |
| 3 | 0.9951 |

## Important properties

- Output is between -1 and 1.
- The function is smooth.
- It is zero-centered.
- It can suffer from vanishing gradients.
- It has historically been used in recurrent networks.

Its derivative is:

\[
\tanh'(x)=1-\tanh^2(x)
\]

---

# 14. 🔴 SOFTMAX ACTIVATION FUNCTION

Softmax converts a vector of numerical scores
into a probability distribution.

Its formula is:

\[
Softmax(z_i)=
\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

The resulting probabilities sum to one.

\[
\sum_i p_i=1
\]

## Example

Imagine a classification model produces:

| Class | Score |
|---|---:|
| Cat | 2.0 |
| Dog | 1.0 |
| Bird | 0.1 |

Softmax converts the scores into normalized probabilities.

The model can then select the class with the highest
predicted probability.

## Softmax architecture

```mermaid
flowchart TD
    A[Input Features] --> B[Neural Network]
    B --> C[Raw Scores / Logits]
    C --> D[Softmax]
    D --> E[Cat Probability]
    D --> F[Dog Probability]
    D --> G[Bird Probability]
    E --> H[Predicted Class]
    F --> H
    G --> H
```

Softmax is commonly used in multiclass classification
output layers.

It is also important in the output computation
of many language models.

---

# 15. 📊 ACTIVATION FUNCTION COMPARISON

| Function | Output Range | Common Use |
|---|---|---|
| Sigmoid | (0, 1) | Binary output |
| ReLU | [0, infinity) | Hidden layers |
| Leaky ReLU | Unbounded | Hidden layers |
| Tanh | (-1, 1) | Some recurrent networks |
| Softmax | Probability vector | Multiclass output |
| GELU | Unbounded | Transformer networks |
| SiLU | Unbounded | Modern neural networks |

No single activation function is best for every
neural network architecture.

The correct choice depends on the task, model
architecture and training behavior.

---

# 16. 🏗️ HOW ACTIVATION FUNCTIONS FIT INTO DEEP LEARNING

A deep neural network contains multiple layers.

Each layer transforms information.

A simplified network looks like this:

```mermaid
flowchart LR
    A[Input Layer] --> B[Hidden Layer 1]
    B --> C[ReLU]
    C --> D[Hidden Layer 2]
    D --> E[ReLU]
    E --> F[Hidden Layer 3]
    F --> G[ReLU]
    G --> H[Output Layer]
```

Each hidden layer learns representations from
the information passed by earlier layers.

Activation functions introduce nonlinear transformations
between these layers.

---

# 17. 🤖 CONNECTION TO MACHINE LEARNING

Machine learning algorithms learn relationships
from data.

Neural networks are one family of machine learning models.

Activation functions help neural networks represent
nonlinear decision boundaries.

For example, a simple classification task might involve
predicting whether an email is spam.

The network receives features such as:

- Number of suspicious words.
- Sender characteristics.
- Message length.
- Link frequency.
- Other extracted features.

The network processes those inputs through layers
and generates a prediction.

Activation functions help it learn relationships
between the features.

---

# 18. 🧠 CONNECTION TO DEEP LEARNING

Deep learning uses neural networks with multiple layers.

These networks can learn hierarchical representations.

For example, in image recognition:

- Early layers may learn edges.
- Intermediate layers may learn shapes.
- Deeper layers may learn object-related patterns.

Activation functions help these layers build
nonlinear representations.

This is one reason they are fundamental
to modern deep learning.

---

# 19. 🔬 THE MATHEMATICS OF ACTIVATION FUNCTIONS

Understanding activation functions requires understanding
their mathematical behavior.

Three important concepts are:

1. Function output.
2. Derivative.
3. Gradient.

A function describes how an input is transformed.

A derivative describes how quickly its output changes.

A gradient describes the direction and rate of change
of a function with respect to its parameters.

These concepts are fundamental to neural network training.

## 19.1 Understanding a derivative

Consider:

\[
f(x)=x^2
\]

Its derivative is:

\[
f'(x)=2x
\]

If:

\[
x=3
\]

Then:

\[
f'(3)=6
\]

This tells us that the slope of the function at x = 3
is 6.

In neural networks, derivatives help determine how
parameters should change during training.

## 19.2 Why derivatives matter

During training, a neural network:

1. Receives input data.
2. Produces predictions.
3. Calculates prediction errors.
4. Calculates gradients.
5. Updates weights and biases.
6. Repeats the process.

Activation function derivatives participate in
calculating gradients through the network.

---

# 20. 📐 SIGMOID DERIVATIVE IN DETAIL

The sigmoid function is:

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

Its derivative is:

\[
\sigma'(x)=\sigma(x)(1-\sigma(x))
\]

This expression is particularly useful because
the derivative can be calculated using the sigmoid output.

## Worked example

Suppose:

\[
\sigma(x)=0.8
\]

Then:

\[
\sigma'(x)=0.8(1-0.8)
\]

\[
=0.8(0.2)
\]

\[
\boxed{0.16}
\]

The derivative is 0.16.

## Maximum derivative

The sigmoid derivative reaches its maximum
when the sigmoid output is 0.5.

\[
\sigma'(x)=0.5(1-0.5)
\]

\[
\boxed{0.25}
\]

This maximum derivative is relatively small.

For very large positive or negative inputs,
the derivative approaches zero.

This behavior contributes to the vanishing gradient
problem in deep neural networks.

---

# 21. 🟠 ReLU DERIVATIVE

ReLU is defined as:

\[
ReLU(x)=\max(0,x)
\]

Its derivative is:

\[
ReLU'(x)=
\begin{cases}
0 & x<0\\
1 & x>0
\end{cases}
\]

At exactly zero, the mathematical derivative is not
uniquely defined.

Deep learning frameworks use a defined subgradient
convention at that point.

## Examples

| Input | ReLU Output | Derivative |
|---:|---:|---:|
| -4 | 0 | 0 |
| -2 | 0 | 0 |
| -1 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 2 | 1 |
| 4 | 4 | 1 |

ReLU has a constant gradient of 1 for positive inputs.

This helps avoid the small-gradient behavior
associated with sigmoid in its positive region.

However, negative inputs have a zero gradient.

This can contribute to inactive neurons.

---

# 22. 🟡 TANH DERIVATIVE

The tanh function is:

\[
\tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}
\]

Its derivative is:

\[
\tanh'(x)=1-\tanh^2(x)
\]

## Worked example

Suppose:

\[
\tanh(x)=0.6
\]

Then:

\[
\tanh'(x)=1-(0.6)^2
\]

\[
=1-0.36
\]

\[
\boxed{0.64}
\]

The derivative is 0.64.

When tanh approaches -1 or 1,
its derivative approaches zero.

This is another source of vanishing gradients.

---

# 23. ⚠️ THE VANISHING GRADIENT PROBLEM

The vanishing gradient problem occurs when gradients
become extremely small as they propagate backward
through multiple network layers.

This can make it difficult for early layers
to learn effectively.

## Why does it happen?

During backpropagation, gradients are multiplied
by derivatives from different layers.

Consider a simplified example:

\[
0.2 \times 0.2 \times 0.2 \times 0.2
\]

\[
=0.0016
\]

After repeated multiplication by small values,
the gradient becomes very small.

## Visual explanation

```mermaid
flowchart TD
    A[Output Layer] --> B[Gradient 0.2]
    B --> C[Gradient 0.04]
    C --> D[Gradient 0.008]
    D --> E[Gradient 0.0016]
    E --> F[Very Small Gradient]
```

## Effects

- Early layers may learn slowly.
- Training can become difficult.
- Parameter updates may become very small.
- Deep networks may struggle to capture long-range
  dependencies.

## Common approaches to reducing the problem

1. ReLU-family activations.
2. Appropriate weight initialization.
3. Normalization techniques.
4. Residual connections.
5. Suitable network architectures.
6. Carefully designed optimization methods.

No single technique completely eliminates
every vanishing-gradient problem.

---

# 24. 💥 THE EXPLODING GRADIENT PROBLEM

The exploding gradient problem occurs when gradients
become excessively large during backpropagation.

For example:

\[
3 \times 3 \times 3 \times 3
\]

\[
=81
\]

Repeated multiplication by large values can
produce unstable gradients.

## Effects

- Unstable training.
- Large parameter updates.
- Numerical overflow.
- Oscillating loss values.
- Poor convergence.

## Common solutions

- Gradient clipping.
- Appropriate initialization.
- Normalization.
- Learning-rate adjustment.
- Improved architecture design.

## Comparison

| Problem | Gradient Behavior | Effect |
|---|---|---|
| Vanishing | Extremely small | Slow learning |
| Exploding | Extremely large | Unstable learning |

---

# 25. 🧠 GELU ACTIVATION FUNCTION

GELU means Gaussian Error Linear Unit.

It is widely associated with Transformer architectures.

Its exact mathematical definition is:

\[
GELU(x)=x\Phi(x)
\]

Where \(\Phi(x)\) represents the cumulative distribution
function of the standard normal distribution.

An equivalent expression is:

\[
GELU(x)=
\frac{x}{2}
\left[
1+\operatorname{erf}
\left(\frac{x}{\sqrt{2}}\right)
\right]
\]

## Important characteristics

- Smooth activation.
- Allows negative outputs.
- Does not simply discard every negative input.
- Used in many Transformer architectures.
- Provides a smooth nonlinear transformation.

## GELU versus ReLU

| Feature | GELU | ReLU |
|---|---|---|
| Smooth | Yes | No at zero |
| Negative outputs | Possible | No |
| Computational cost | Higher | Lower |
| Transformer use | Common | Also used |
| Formula | More complex | Simple |

## Conceptual architecture

```mermaid
flowchart TD
    A[Input Embeddings] --> B[Transformer Block]
    B --> C[Feed Forward Network]
    C --> D[GELU Activation]
    D --> E[Linear Projection]
    E --> F[Next Transformer Operation]
```

GELU is commonly used in the feed-forward sublayers
of Transformer models.

---

# 26. 🌊 SILU ACTIVATION FUNCTION

SiLU means Sigmoid Linear Unit.

It is defined as:

\[
SiLU(x)=x\sigma(x)
\]

Where:

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

Therefore:

\[
SiLU(x)=\frac{x}{1+e^{-x}}
\]

SiLU is also known as the Swish activation
when the scaling parameter is set to 1.

## Important characteristics

- Smooth nonlinear function.
- Allows some negative outputs.
- Can produce better optimization behavior
  in certain architectures.
- Used in several modern deep learning models.

## Example

Suppose:

\[
x=2
\]

Then:

\[
\sigma(2)\approx0.8808
\]

Therefore:

\[
SiLU(2)=2(0.8808)
\]

\[
\boxed{SiLU(2)\approx1.7616}
\]

---

# 27. 🔄 SWISH ACTIVATION FUNCTION

Swish is defined as:

\[
Swish(x)=x\sigma(\beta x)
\]

Where beta is a parameter.

When:

\[
\beta=1
\]

Swish becomes equivalent to SiLU.

## Characteristics

- Smooth.
- Non-monotonic for some parameter values.
- Allows negative outputs.
- Has a learnable or adjustable scaling parameter
  in some implementations.

## Comparison with ReLU

ReLU completely removes negative inputs.

Swish retains some negative information.

This difference may be useful in certain deep
neural network architectures.

---

# 28. 🧪 ELU ACTIVATION FUNCTION

ELU means Exponential Linear Unit.

Its formula is:

\[
ELU(x)=
\begin{cases}
x & x>0\\
\alpha(e^x-1) & x\leq0
\end{cases}
\]

Where alpha is a positive parameter.

## Characteristics

- Linear for positive inputs.
- Smooth exponential behavior for negative inputs.
- Allows negative outputs.
- Can help reduce the zero-output behavior
  of ordinary ReLU.

ELU can be useful in some neural network architectures.

However, its exponential computation is more expensive
than the basic ReLU operation.

---

# 29. 🟣 PRELU ACTIVATION FUNCTION

PReLU means Parametric Rectified Linear Unit.

It extends Leaky ReLU by making the negative slope
a learnable parameter.

Its formula is:

\[
PReLU(x)=
\begin{cases}
x & x>0\\
ax & x\leq0
\end{cases}
\]

Where a is learned during training.

## Comparison

| Activation | Negative Slope |
|---|---|
| ReLU | 0 |
| Leaky ReLU | Fixed small value |
| PReLU | Trainable value |

PReLU provides additional flexibility.

However, it also introduces additional trainable
parameters.

---

# 30. 🧩 MISH ACTIVATION FUNCTION

Mish is a smooth, non-monotonic activation function.

Its formula is:

\[
Mish(x)=x\tanh(softplus(x))
\]

Where:

\[
softplus(x)=\ln(1+e^x)
\]

Mish has a smooth response and allows negative outputs.

It has been investigated and used in some computer
vision architectures.

Its computation is more expensive than ReLU.

---

# 31. 📊 ACTIVATION FUNCTION MASTER COMPARISON

| Function | Smooth | Negative Outputs | Typical Application |
|---|---|---|---|
| Sigmoid | Yes | No | Binary output |
| ReLU | No at zero | No | Hidden layers |
| Leaky ReLU | No at zero | Yes | Hidden layers |
| Tanh | Yes | Yes | Recurrent networks |
| Softmax | Yes | No | Multiclass output |
| GELU | Yes | Yes | Transformers |
| SiLU | Yes | Yes | Modern deep learning |
| ELU | Yes | Yes | Neural networks |
| PReLU | No at zero | Yes | Computer vision |
| Mish | Yes | Yes | Some vision models |

---

# 32. 📈 ACTIVATION FUNCTION VISUALIZATION

The following Mermaid diagrams illustrate
the general behavior of several activation functions.

## 32.1 Sigmoid behavior

```mermaid
xychart-beta
    title "Sigmoid Function"
    x-axis ["-5", "-3", "-1", "0", "1", "3", "5"]
    y-axis "Output" 0 --> 1
    line [0.007, 0.047, 0.269, 0.5, 0.731, 0.953, 0.993]
```

## 32.2 ReLU behavior

```mermaid
xychart-beta
    title "ReLU Function"
    x-axis ["-5", "-3", "-1", "0", "1", "3", "5"]
    y-axis "Output" 0 --> 5
    line [0, 0, 0, 0, 1, 3, 5]
```

## 32.3 Tanh behavior

```mermaid
xychart-beta
    title "Tanh Function"
    x-axis ["-3", "-2", "-1", "0", "1", "2", "3"]
    y-axis "Output" -1 --> 1
    line [-0.995, -0.964, -0.762, 0, 0.762, 0.964, 0.995]
```

## 32.4 Leaky ReLU behavior

```mermaid
xychart-beta
    title "Leaky ReLU Function"
    x-axis ["-5", "-3", "-1", "0", "1", "3", "5"]
    y-axis "Output" -1 --> 5
    line [-0.05, -0.03, -0.01, 0, 1, 3, 5]
```

These are illustrative sampled values rather than
continuous mathematical plots.

---

# 33. 🔗 ACTIVATION FUNCTIONS AND BACKPROPAGATION

Backpropagation is the process used to calculate
how model parameters contribute to prediction error.

It applies the chain rule of calculus.

Consider:

\[
z=wx+b
\]

\[
a=f(z)
\]

\[
L=(a-y)^2
\]

Where:

- x = input
- w = weight
- b = bias
- a = predicted output
- y = expected output
- L = loss

The derivative of the loss with respect to the weight is:

\[
\frac{\partial L}{\partial w}
=
\frac{\partial L}{\partial a}
\cdot
\frac{\partial a}{\partial z}
\cdot
\frac{\partial z}{\partial w}
\]

Since:

\[
\frac{\partial L}{\partial a}=2(a-y)
\]

\[
\frac{\partial a}{\partial z}=f'(z)
\]

\[
\frac{\partial z}{\partial w}=x
\]

We obtain:

\[
\boxed{
\frac{\partial L}{\partial w}
=
2(a-y)f'(z)x
}
\]

This equation shows why activation derivatives
are important during training.

---

# 34. 🏗️ THE COMPLETE NEURAL NETWORK TRAINING CYCLE

```mermaid
flowchart TD
    A[Training Dataset] --> B[Forward Propagation]
    B --> C[Weighted Sum]
    C --> D[Activation Functions]
    D --> E[Predictions]
    E --> F[Loss Calculation]
    F --> G[Backpropagation]
    G --> H[Gradient Calculation]
    H --> I[Optimizer]
    I --> J[Update Weights and Biases]
    J --> B
```

The process repeats across training iterations
until the model reaches an acceptable performance level.

---

# 35. 🧠 CONNECTION TO TRANSFORMERS AND LLMS

Modern Transformer architectures use several
activation functions.

The choice depends on the architecture.

Examples include:

- GELU in many Transformer feed-forward networks.
- ReLU in some Transformer variants.
- SwiGLU in several modern language model architectures.
- SiLU in some gated neural network designs.

## Simplified Transformer feed-forward block

```mermaid
flowchart TD
    A[Input Representation] --> B[Linear Transformation]
    B --> C[Activation or Gated Operation]
    C --> D[Second Linear Transformation]
    D --> E[Output Representation]
```

## Why this matters for LLMs

Large Language Models contain neural network layers
with billions of learned parameters in some cases.

Activation functions help these layers transform
information.

They are part of the computational process that allows
models to learn complex representations of language.

However, activation functions alone do not create
language understanding.

LLM performance also depends on:

- Training data.
- Transformer architecture.
- Attention mechanisms.
- Tokenization.
- Optimization.
- Model size.
- Training methodology.
- Evaluation and alignment.

---

# 36. 🎓 PROFESSIONAL KNOWLEDGE CHECK

Before moving to practical implementation,
make sure you understand these concepts.

- [ ] I can define an activation function.
- [ ] I understand the weighted sum.
- [ ] I can explain the role of bias.
- [ ] I understand linear and nonlinear functions.
- [ ] I can calculate sigmoid outputs.
- [ ] I understand the ReLU derivative.
- [ ] I can explain the vanishing gradient problem.
- [ ] I can explain the exploding gradient problem.
- [ ] I understand GELU and SiLU.
- [ ] I can distinguish Swish from ReLU.
- [ ] I understand backpropagation.
- [ ] I understand the connection to Transformers.

---

# 37. 🚀 PART 2 SUMMARY

In this section, we explored:

1. Derivatives and gradients.
2. Sigmoid derivatives.
3. ReLU derivatives.
4. Tanh derivatives.
5. Vanishing gradients.
6. Exploding gradients.
7. GELU.
8. SiLU.
9. Swish.
10. ELU.
11. PReLU.
12. Mish.
13. Activation function comparison.
14. Activation graphs.
15. Backpropagation.
16. Transformer and LLM applications.

The central lesson:

**Activation functions are essential mathematical
components that allow neural networks to learn
complex nonlinear representations.**

---
