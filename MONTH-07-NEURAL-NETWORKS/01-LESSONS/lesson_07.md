# LESSON 07: BACKPROPAGATION — HOW NEURAL NETWORKS LEARN

![Neural Networks](https://img.shields.io/badge/MONTH-07%20NEURAL%20NETWORKS-2563EB?style=for-the-badge)
![Lesson](https://img.shields.io/badge/LESSON-07-8B5CF6?style=for-the-badge)
![Topic](https://img.shields.io/badge/TOPIC-BACKPROPAGATION-16A34A?style=for-the-badge)
![Level](https://img.shields.io/badge/LEVEL-INTERMEDIATE%20TO%20ADVANCED-orange?style=for-the-badge)

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 07 — Neural Networks  
**Lesson:** 07  
**Subject:** Backpropagation and the Mathematics of Neural Network Learning  
**Primary language:** Python  
**Prerequisites:** Python, algebra, functions, derivatives, artificial neurons, activation functions and gradient descent.

---

# TABLE OF CONTENTS

1. Introduction to backpropagation
2. Learning objectives
3. What is backpropagation?
4. Why neural networks need backpropagation
5. Forward propagation versus backward propagation
6. Anatomy of a neural network
7. Mathematical foundations
8. Understanding derivatives
9. The chain rule
10. Computational graphs
11. The forward pass
12. The loss function
13. The backward pass
14. Calculating output-layer gradients
15. Calculating hidden-layer gradients
16. Updating weights and biases
17. A complete numerical example
18. Backpropagation in a two-layer network
19. Backpropagation pseudocode
20. Common mathematical mistakes

---

# 1. INTRODUCTION TO BACKPROPAGATION

Artificial neural networks are computational systems that learn patterns from data.

However, an important question arises:

**How does a neural network actually learn?**

When a neural network makes a prediction, its output may differ from the correct answer.

For example:

- Actual house price: $250,000
- Predicted house price: $210,000
- Prediction error: $40,000

The network needs a mechanism for determining which parameters contributed to the error and how those parameters should change.

This is where backpropagation becomes important.

Backpropagation is an algorithm that calculates how much each weight and bias contributes to a neural network's loss.

It sends information about the prediction error backward through the network, calculating gradients using the chain rule of calculus.

These gradients can then be used by an optimization algorithm such as gradient descent to update the network parameters.

**The central idea:**

1. Make a prediction.
2. Calculate the prediction error.
3. Calculate gradients from the output layer backward.
4. Determine how each parameter contributed to the loss.
5. Update the parameters.
6. Repeat the process.

The objective is to reduce the loss over successive training iterations.

## 1.1 The relationship between learning and backpropagation

A neural network has two important computational directions.

**Forward direction:** Information travels from the input layer toward the output layer.

**Backward direction:** Gradients travel from the loss toward earlier layers.

```mermaid
flowchart TD
    A["Training data"] --> B["Forward propagation"]
    B --> C["Network prediction"]
    C --> D["Loss calculation"]
    D --> E["Backpropagation"]
    E --> F["Calculate gradients"]
    F --> G["Optimizer updates parameters"]
    G --> H{"Training complete?"}
    H -->|"No"| B
    H -->|"Yes"| I["Trained neural network"]
```

## 1.2 Why this lesson matters

Backpropagation is one of the fundamental algorithms behind modern deep learning.

It provides the gradients needed to train many neural network architectures, including:

- Feedforward neural networks.
- Convolutional neural networks.
- Recurrent neural networks.
- Multilayer perceptrons.
- Transformer neural networks.
- Neural language models.
- Deep learning classification systems.
- Neural embedding models.

Modern training systems use sophisticated implementations, but the mathematical foundation remains closely related to the concepts introduced here.

---

# 2. LEARNING OBJECTIVES

By the end of this lesson, you should be able to:

## Theoretical objectives

- Define backpropagation.
- Explain why neural networks need backpropagation.
- Differentiate forward propagation from backward propagation.
- Explain how neural networks calculate prediction errors.
- Understand the role of loss functions.
- Understand derivatives and gradients.
- Explain the chain rule.
- Understand computational graphs.
- Explain how gradients move through network layers.
- Describe how weights and biases are updated.

## Mathematical objectives

- Calculate a neuron's weighted sum.
- Differentiate a simple mathematical function.
- Apply the chain rule.
- Calculate the derivative of sigmoid.
- Calculate gradients for a single neuron.
- Calculate gradients for a simple multilayer network.
- Understand matrix-based gradient calculations.
- Interpret gradient values.

## Practical objectives

- Implement a simple neural network using Python.
- Perform forward propagation.
- Calculate mean squared error.
- Implement backward propagation.
- Update weights and biases.
- Observe training loss.
- Compare predictions before and after training.
- Visualize the training process.

---

# 3. WHAT IS BACKPROPAGATION?

Backpropagation is short for **backward propagation of errors**.

It is a method for efficiently calculating derivatives of a neural network's loss function with respect to its trainable parameters.

The trainable parameters are:

- Weights.
- Biases.

Suppose a neural network has 100,000 weights.

We need to understand how changing each of these weights affects the final loss.

Backpropagation calculates these derivatives efficiently by reusing intermediate calculations from the forward pass.

Mathematically, we want:

\[
\frac{\partial L}{\partial w_i}
\]

Where:

- \(L\) represents the loss.
- \(w_i\) represents a particular weight.
- \(\partial L/\partial w_i\) measures how the loss changes when that weight changes slightly.

We also calculate:

\[
\frac{\partial L}{\partial b_i}
\]

This measures how sensitive the loss is to a particular bias.

## 3.1 Understanding the derivative

Imagine that a model's loss depends on one weight.

\[
L(w)=(w-4)^2
\]

The derivative is:

\[
\frac{dL}{dw}=2(w-4)
\]

Suppose:

\[
w=2
\]

Then:

\[
\frac{dL}{dw}=2(2-4)
\]

\[
\frac{dL}{dw}=-4
\]

The negative derivative tells us that increasing the weight locally decreases the loss.

If we use gradient descent:

\[
w_{\text{new}}=w-\eta\frac{dL}{dw}
\]

For a learning rate of 0.1:

\[
w_{\text{new}}=2-(0.1\times-4)
\]

\[
w_{\text{new}}=2.4
\]

The weight moves toward the minimum of the loss function.

This is the basic relationship between gradients and parameter updates.

## 3.2 Backpropagation is not the optimizer

An important distinction:

| Component | Responsibility |
|---|---|
| Forward propagation | Calculate predictions |
| Loss function | Measure prediction error |
| Backpropagation | Calculate gradients |
| Optimizer | Update parameters using gradients |

Backpropagation calculates the information required for learning.

Gradient descent, Adam and other optimizers use that information to update parameters.

---

# 4. WHY NEURAL NETWORKS NEED BACKPROPAGATION

Consider a network containing:

- Two input neurons.
- Three hidden neurons.
- One output neuron.

Each neuron has trainable parameters.

Changing a weight in an early layer can affect the output of every subsequent layer.

Therefore, it is not enough to calculate only the output error.

We need to understand how the error relates to all the parameters throughout the network.

Backpropagation solves this problem.

## 4.1 A simple learning example

Suppose we want a network to learn whether an image contains a cat.

The input consists of numerical image features.

The network processes those features through multiple layers and produces a prediction.

Suppose the target label is:

\[
y=1
\]

But the network predicts:

\[
\hat y=0.30
\]

The network has made an incorrect prediction.

The loss function measures the difference between the target and prediction.

Backpropagation then calculates the gradients of the loss with respect to the network parameters.

The optimizer uses those gradients to update the parameters.

After many training iterations, the model may learn to produce predictions closer to the correct targets.

## 4.2 The complete learning cycle

```mermaid
flowchart TD
    A["Input image"] --> B["Input layer"]
    B --> C["Hidden layer 1"]
    C --> D["Hidden layer 2"]
    D --> E["Output layer"]
    E --> F["Prediction"]
    F --> G["Loss function"]
    G --> H["Backward gradient calculation"]
    H --> I["Weight and bias gradients"]
    I --> J["Parameter update"]
    J --> B
```

---

# 5. FORWARD PROPAGATION VERSUS BACKWARD PROPAGATION

These two processes work together during neural network training.

## 5.1 Forward propagation

Forward propagation calculates the network output.

For a single neuron:

\[
z=wx+b
\]

Then:

\[
a=f(z)
\]

Where:

- \(x\) is the input.
- \(w\) is the weight.
- \(b\) is the bias.
- \(z\) is the weighted sum.
- \(f\) is the activation function.
- \(a\) is the neuron output.

For a network with multiple layers, the output of one layer becomes the input of the next.

## 5.2 Backward propagation

Backward propagation calculates gradients.

For example:

\[
\frac{\partial L}{\partial w}
\]

This gradient measures how changing the weight affects the final loss.

The calculation proceeds backward from the loss toward the earlier layers.

## 5.3 Comparison

| Feature | Forward propagation | Backward propagation |
|---|---|---|
| Direction | Input to output | Output to input |
| Main purpose | Calculate predictions | Calculate gradients |
| Uses weights | Yes | Yes |
| Uses activation functions | Yes | Uses their derivatives |
| Uses loss | Produces prediction for loss | Starts from loss derivative |
| Produces | Predictions and intermediate activations | Parameter gradients |
| Used during inference | Yes | No, normally not |

## 5.4 Visual comparison

```mermaid
flowchart LR
    A["Input"] --> B["Hidden layer"]
    B --> C["Output"]
    C --> D["Loss"]
    D -. "Backward gradients" .-> C
    C -. "Backward gradients" .-> B
    B -. "Backward gradients" .-> A
```

Remember:

Forward propagation answers:

**What does the network predict?**

Backpropagation answers:

**How should the parameters change to reduce the loss?**

---

# 6. ANATOMY OF A NEURAL NETWORK

Before deriving backpropagation, we need to understand the mathematical structure of a neural network.

## 6.1 Basic network architecture

A simple feedforward neural network contains:

1. Input layer.
2. One or more hidden layers.
3. Output layer.

```mermaid
flowchart LR
    subgraph INPUT["Input Layer"]
      X1["x1"]
      X2["x2"]
    end
    subgraph HIDDEN["Hidden Layer"]
      H1["h1"]
      H2["h2"]
      H3["h3"]
    end
    subgraph OUTPUT["Output Layer"]
      Y1["Prediction"]
    end
    X1 --> H1
    X1 --> H2
    X1 --> H3
    X2 --> H1
    X2 --> H2
    X2 --> H3
    H1 --> Y1
    H2 --> Y1
    H3 --> Y1
```

## 6.2 Parameters

Every trainable connection has a weight.

Every neuron generally has a bias.

For a network with two inputs and three hidden neurons, the first layer has:

\[
2\times3=6
\]

Weights and three biases.

If the output layer contains one neuron, it has:

\[
3\times1=3
\]

Additional weights and one bias.

Total parameters:

\[
6+3+3+1=13
\]

This example has 13 trainable parameters.

## 6.3 Why parameters matter

Parameters control how information is transformed throughout the network.

During training, the network learns useful parameter values from examples.

The goal is not simply to memorize individual answers.

The goal is to learn parameter configurations that allow the network to generalize to new data.

---

# 7. MATHEMATICAL FOUNDATIONS

Backpropagation relies heavily on calculus.

The most important mathematical concepts for this lesson are:

1. Functions.
2. Derivatives.
3. Partial derivatives.
4. Gradients.
5. Chain rule.
6. Matrix operations.

## 7.1 Functions

A function maps an input to an output.

For example:

\[
f(x)=x^2
\]

If:

\[
x=3
\]

Then:

\[
f(3)=9
\]

Neural networks are compositions of mathematical functions.

Each layer transforms its inputs into new numerical representations.

## 7.2 Derivatives

A derivative measures how quickly a function changes with respect to its input.

For:

\[
f(x)=x^2
\]

The derivative is:

\[
f'(x)=2x
\]

At \(x=3\):

\[
f'(3)=6
\]

This means the instantaneous rate of change of the function at that point is 6.

## 7.3 Common derivative rules

| Function | Derivative |
|---|---|
| \(f(x)=c\) | \(0\) |
| \(f(x)=x\) | \(1\) |
| \(f(x)=x^2\) | \(2x\) |
| \(f(x)=x^3\) | \(3x^2\) |
| \(f(x)=ax\) | \(a\) |
| \(f(x)=e^x\) | \(e^x\) |
| \(f(x)=\ln x\) | \(1/x\) |

The power rule is:

\[
\frac{d}{dx}x^n=nx^{n-1}
\]

This rule is useful when differentiating common loss functions.

## 7.4 Partial derivatives

Neural networks have many parameters.

Suppose:

\[
L(w,b)=(wx+b-y)^2
\]

The loss depends on both \(w\) and \(b\).

We calculate:

\[
\frac{\partial L}{\partial w}
\]

while treating \(b\) as constant.

We also calculate:

\[
\frac{\partial L}{\partial b}
\]

while treating \(w\) as constant.

These are partial derivatives.

They allow us to calculate how the loss changes with respect to one parameter at a time.

## 7.5 Gradients

A gradient is a collection of partial derivatives.

For a loss function with two parameters:

\[
\nabla L=
\begin{bmatrix}
\frac{\partial L}{\partial w}\\
\frac{\partial L}{\partial b}
\end{bmatrix}
\]

For a larger neural network, the gradient contains derivatives for every trainable parameter.

The gradient points in the direction of steepest local increase of a differentiable scalar loss function.

Gradient descent moves in the opposite direction.

---

# 8. UNDERSTANDING THE CHAIN RULE

The chain rule is the mathematical foundation of backpropagation.

It allows us to differentiate a function that depends on another function.

Suppose:

\[
y=f(u)
\]

And:

\[
u=g(x)
\]

Then:

\[
\frac{dy}{dx}
=
\frac{dy}{du}
\times
\frac{du}{dx}
\]

This is the chain rule.

## 8.1 Simple example

Let:

\[
u=3x+2
\]

And:

\[
y=u^2
\]

We want:

\[
\frac{dy}{dx}
\]

First differentiate the outer function:

\[
\frac{dy}{du}=2u
\]

Then differentiate the inner function:

\[
\frac{du}{dx}=3
\]

Apply the chain rule:

\[
\frac{dy}{dx}=2u\times3
\]

Substitute:

\[
\frac{dy}{dx}=6(3x+2)
\]

Therefore:

\[
\boxed{\frac{dy}{dx}=18x+12}
\]

## 8.2 Why the chain rule is important

A neural network contains many layers of nested functions.

For example:

\[
x\rightarrow z_1\rightarrow a_1\rightarrow z_2
\rightarrow a_2\rightarrow L
\]

The final loss depends indirectly on the original weights.

The chain rule allows us to calculate this dependency by multiplying derivatives along the computational path.

## 8.3 Chain rule through a network

```mermaid
flowchart LR
    A["Input x"] --> B["z1 = w1x + b1"]
    B --> C["a1 = sigmoid(z1)"]
    C --> D["z2 = w2a1 + b2"]
    D --> E["Prediction"]
    E --> F["Loss"]
    F -. "∂L/∂prediction" .-> E
    E -. "∂prediction/∂z2" .-> D
    D -. "∂z2/∂a1" .-> C
    C -. "∂a1/∂z1" .-> B
```

The chain rule connects all these local derivatives into the derivative of the final loss.

---

# 9. COMPUTATIONAL GRAPHS

A computational graph represents a mathematical expression as a collection of operations connected by directed edges.

It is useful because neural networks are made from sequences of mathematical operations.

## 9.1 Example

Consider:

\[
z=wx+b
\]

And:

\[
a=\sigma(z)
\]

The computational graph is:

```mermaid
flowchart TD
    X["Input x"] --> M["Multiply"]
    W["Weight w"] --> M
    M --> A["Add bias"]
    B["Bias b"] --> A
    A --> S["Sigmoid"]
    S --> O["Output a"]
```

Each node performs an operation.

Each edge carries a numerical value.

During the backward pass, gradients are propagated through these operations.

## 9.2 Why computational graphs matter

They help us:

- Understand complex mathematical expressions.
- Calculate derivatives systematically.
- Debug gradient calculations.
- Understand automatic differentiation.
- Understand deep learning frameworks.
- Visualize neural network computation.

Frameworks such as PyTorch and TensorFlow use computational graph concepts in their automatic differentiation systems.

---

# 10. THE FORWARD PASS

The forward pass is the first stage of the training process.

Consider a single neuron:

\[
z=wx+b
\]

Then:

\[
a=\sigma(z)
\]

Where sigmoid is:

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

## 10.1 Numerical example

Suppose:

\[
x=2
\]

\[
w=0.5
\]

\[
b=0.1
\]

Calculate the weighted sum:

\[
z=(0.5)(2)+0.1
\]

\[
z=1.1
\]

Apply sigmoid:

\[
a=\frac{1}{1+e^{-1.1}}
\]

Approximately:

\[
a=0.7503
\]

The neuron produces an output of approximately 0.7503.

## 10.2 Python verification

```python
import math

x = 2
weight = 0.5
bias = 0.1

z = weight * x + bias

output = 1 / (1 + math.exp(-z))

print("Weighted sum:", z)
print("Neuron output:", output)
```

Expected output:

```text
Weighted sum: 1.1
Neuron output: approximately 0.7503
```

---

# 11. THE LOSS FUNCTION

After calculating a prediction, we need to measure its difference from the target.

This is the responsibility of the loss function.

For this lesson, we will use Mean Squared Error (MSE).

## 11.1 Mean Squared Error

The formula is:

\[
L=\frac{1}{n}\sum_{i=1}^{n}
(\hat y_i-y_i)^2
\]

Where:

- \(n\) is the number of observations.
- \(\hat y_i\) is the prediction.
- \(y_i\) is the actual target.

## 11.2 Numerical example

Suppose:

\[
y=1
\]

And:

\[
\hat y=0.75
\]

The squared error is:

\[
L=(0.75-1)^2
\]

\[
L=(-0.25)^2
\]

\[
\boxed{L=0.0625}
\]

A smaller MSE indicates predictions closer to the targets, although the appropriate loss depends on the learning problem.

## 11.3 Loss visualization

```text
Loss
 ^
 |
 |\
 | \
 |  \
 |   \
 |    \
 |     \____
 |
 +--------------------> Training progress

Illustration: loss decreasing during successful training.
```

This is an illustrative shape, not a guarantee that every training step decreases the loss.

## 11.4 Why square the error?

Squaring has several useful properties:

1. Negative and positive errors do not cancel each other.
2. Larger errors receive greater penalties.
3. MSE is differentiable.
4. It is mathematically convenient for regression problems.

---

# 12. THE BACKWARD PASS

Now we reach the central part of this lesson.

The backward pass calculates how the loss changes with respect to the parameters.

For a simple neuron:

\[
z=wx+b
\]

\[
a=\sigma(z)
\]

\[
L=(a-y)^2
\]

We want to calculate:

\[
\frac{\partial L}{\partial w}
\]

And:

\[
\frac{\partial L}{\partial b}
\]

Using the chain rule:

\[
\frac{\partial L}{\partial w}
=
\frac{\partial L}{\partial a}
\times
\frac{\partial a}{\partial z}
\times
\frac{\partial z}{\partial w}
\]

This is one of the most important equations in introductory backpropagation.

Each derivative describes one stage of the computational process.

## 12.1 First derivative: loss with respect to output

Given:

\[
L=(a-y)^2
\]

Differentiate with respect to \(a\):

\[
\boxed{
\frac{\partial L}{\partial a}=2(a-y)
}
\]

This tells us how the loss changes when the prediction changes.

## 12.2 Second derivative: sigmoid with respect to weighted sum

Sigmoid is:

\[
a=\sigma(z)
\]

Its derivative is:

\[
\boxed{
\frac{\partial a}{\partial z}
=a(1-a)
}
\]

This derivative measures the sensitivity of the sigmoid output to changes in its input.

## 12.3 Third derivative: weighted sum with respect to weight

We know:

\[
z=wx+b
\]

Differentiating with respect to \(w\):

\[
\boxed{
\frac{\partial z}{\partial w}=x
}
\]

## 12.4 Combine the derivatives

Substitute all three derivatives:

\[
\frac{\partial L}{\partial w}
=
2(a-y)\times a(1-a)\times x
\]

Therefore:

\[
\boxed{
\frac{\partial L}{\partial w}
=2(a-y)a(1-a)x
}
\]

For the bias:

\[
\frac{\partial z}{\partial b}=1
\]

Therefore:

\[
\boxed{
\frac{\partial L}{\partial b}
=2(a-y)a(1-a)
}
\]

These equations provide the gradients for a single sigmoid neuron using squared error.

---

# 13. COMPLETE NUMERICAL BACKPROPAGATION EXAMPLE

We will now combine forward propagation, loss calculation and backpropagation.

Given:

| Parameter | Value |
|---|---:|
| Input \(x\) | 2 |
| Weight \(w\) | 0.5 |
| Bias \(b\) | 0.1 |
| Target \(y\) | 1 |
| Learning rate \(\eta\) | 0.1 |

## Step 1: Forward propagation

\[
z=wx+b
\]

\[
z=(0.5)(2)+0.1=1.1
\]

## Step 2: Calculate the prediction

\[
a=\sigma(1.1)
\]

\[
a\approx0.75026
\]

## Step 3: Calculate the loss

\[
L=(a-y)^2
\]

\[
L=(0.75026-1)^2
\]

\[
L\approx0.06237
\]

## Step 4: Calculate the loss derivative

\[
\frac{\partial L}{\partial a}
=2(a-y)
\]

\[
=2(0.75026-1)
\]

\[
\approx-0.49948
\]

## Step 5: Calculate the sigmoid derivative

\[
\frac{\partial a}{\partial z}=a(1-a)
\]

\[
=0.75026(1-0.75026)
\]

\[
\approx0.18737
\]

## Step 6: Calculate the weight gradient

\[
\frac{\partial L}{\partial w}
=
-0.49948\times0.18737\times2
\]

\[
\boxed{
\frac{\partial L}{\partial w}\approx-0.18719
}
\]

## Step 7: Calculate the bias gradient

\[
\frac{\partial L}{\partial b}
=
-0.49948\times0.18737
\]

\[
\boxed{
\frac{\partial L}{\partial b}\approx-0.09360
}
\]

## Step 8: Update the weight

Gradient descent:

\[
w_{\text{new}}=
w-\eta\frac{\partial L}{\partial w}
\]

\[
w_{\text{new}}=
0.5-(0.1)(-0.18719)
\]

\[
\boxed{w_{\text{new}}\approx0.51872}
\]

## Step 9: Update the bias

\[
b_{\text{new}}=
b-\eta\frac{\partial L}{\partial b}
\]

\[
b_{\text{new}}=
0.1-(0.1)(-0.09360)
\]

\[
\boxed{b_{\text{new}}\approx0.10936}
\]

The parameters have been adjusted using the gradients.

This completes one training update.

**Important:** The example uses a single observation and squared error for clarity. Real training usually processes batches of examples and may use different loss functions.

---

# 14. UNDERSTANDING THE COMPLETE LEARNING PROCESS

```mermaid
flowchart TD
    A["Initialize weights and biases"] --> B["Receive training input"]
    B --> C["Forward propagation"]
    C --> D["Calculate prediction"]
    D --> E["Calculate loss"]
    E --> F["Calculate output gradients"]
    F --> G["Propagate gradients backward"]
    G --> H["Calculate weight and bias gradients"]
    H --> I["Optimizer updates parameters"]
    I --> J{"More training required?"}
    J -->|"Yes"| B
    J -->|"No"| K["Evaluate trained model"]
```

The entire process is repeated across training examples and epochs.

---

# 15. IMPORTANT MATHEMATICAL DISTINCTIONS

## 15.1 Gradient versus loss

Loss measures prediction error.

A gradient measures how the loss changes with a parameter.

They are related but are not the same quantity.

## 15.2 Gradient versus weight

A weight is a trainable parameter.

A gradient is the derivative of the loss with respect to that parameter.

## 15.3 Backpropagation versus gradient descent

Backpropagation calculates derivatives.

Gradient descent uses those derivatives to update parameters.

## 15.4 Training versus inference

Training involves forward propagation, loss calculation, gradient calculation and parameter updates.

Inference generally uses forward propagation only.

---

# 16. COMMON MATHEMATICAL MISTAKES

| Mistake | Correct understanding |
|---|---|
| Treating loss as a gradient | Loss and gradient are different |
| Updating weights with the wrong sign | Standard gradient descent subtracts the gradient |
| Ignoring the activation derivative | The chain rule requires it |
| Forgetting the bias gradient | Bias is also trainable |
| Confusing forward and backward passes | They perform different calculations |
| Assuming every update reduces loss | Training can fluctuate or diverge |
| Confusing epochs and batches | They represent different training units |

---

# END OF PART 1

You have now covered:

- The purpose of backpropagation.
- Forward propagation.
- Loss calculation.
- Derivatives and gradients.
- The chain rule.
- Computational graphs.
- Sigmoid differentiation.
- Weight and bias gradients.
- A complete numerical example.
- The relationship between backpropagation and gradient descent.

**Next part:** Multilayer neural network backpropagation, hidden-layer gradient derivations, matrix calculus, vectorization, batch training, gradient checking and Python implementation concepts.
# LESSON 07 — BACKPROPAGATION
# PART 2: MULTILAYER NETWORKS, HIDDEN-LAYER GRADIENTS AND MATRIX CALCULUS

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 07 — Neural Networks  
**Lesson:** 07  
**Part:** 02  
**Level:** Intermediate to Advanced  
**Primary language:** Python

---

# TABLE OF CONTENTS — PART 2

17. Understanding multilayer backpropagation
18. Why hidden layers need gradients
19. Mathematical architecture of a multilayer network
20. Forward propagation through multiple layers
21. Deriving the output-layer gradients
22. Deriving hidden-layer gradients
23. The delta rule
24. Backpropagation through a two-layer network
25. Complete numerical multilayer example
26. Matrix representation of neural networks
27. Vectorization and matrix multiplication
28. Matrix-based forward propagation
29. Matrix-based backward propagation
30. Batch gradient calculations
31. Understanding the dimensions of matrices
32. Backpropagation pseudocode
33. Automatic differentiation
34. Backpropagation in PyTorch
35. Backpropagation in TensorFlow
36. Gradient checking
37. Numerical stability
38. Vanishing gradients
39. Exploding gradients
40. Gradient clipping
41. Backpropagation in deep learning architectures
42. Connection to transformers and LLMs
43. Mathematical revision
44. Part 2 knowledge assessment

---

# 17. UNDERSTANDING MULTILAYER BACKPROPAGATION

In Part 1, we calculated gradients for a single artificial neuron.

However, real neural networks contain multiple layers and potentially millions or billions of trainable parameters.

A multilayer neural network contains:

- An input layer.
- One or more hidden layers.
- An output layer.
- Weights connecting neurons.
- Biases associated with neurons.
- Activation functions.

The challenge is understanding how the final prediction error affects parameters in earlier layers.

Backpropagation solves this through repeated applications of the chain rule.

## 17.1 Example architecture

Consider a neural network with:

- Two input neurons.
- Three neurons in the first hidden layer.
- Two neurons in the second hidden layer.
- One output neuron.

```mermaid
flowchart LR
    subgraph I["INPUT"]
      X1["x1"]
      X2["x2"]
    end
    subgraph H1["HIDDEN LAYER 1"]
      A1["h1"]
      A2["h2"]
      A3["h3"]
    end
    subgraph H2["HIDDEN LAYER 2"]
      B1["h4"]
      B2["h5"]
    end
    subgraph O["OUTPUT"]
      Y["Prediction"]
    end
    X1 --> A1
    X1 --> A2
    X1 --> A3
    X2 --> A1
    X2 --> A2
    X2 --> A3
    A1 --> B1
    A1 --> B2
    A2 --> B1
    A2 --> B2
    A3 --> B1
    A3 --> B2
    B1 --> Y
    B2 --> Y
```

Every layer transforms the information received from the previous layer.

The final output depends on all the weights and biases throughout the network.

## 17.2 The central challenge

Suppose the output is incorrect.

How do we determine which weight in the first hidden layer contributed to the error?

We cannot simply look at the output error and directly assign it to every weight.

We must calculate the mathematical dependency between each parameter and the final loss.

This is exactly what the chain rule provides.

---

# 18. WHY HIDDEN LAYERS NEED GRADIENTS

A hidden layer does not directly produce the final prediction.

Its purpose is to learn useful intermediate representations.

For example, in image recognition:

- Early layers may learn simple visual patterns.
- Intermediate layers may learn shapes and textures.
- Deeper layers may learn more complex object representations.

These are conceptual descriptions; actual learned features depend on the training data and architecture.

The hidden layers must receive learning signals so their parameters can improve.

## 18.1 The dependency chain

Consider:

\[
x\rightarrow z_1\rightarrow a_1\rightarrow z_2
\rightarrow a_2\rightarrow L
\]

The loss depends on the second hidden representation.

The second hidden representation depends on the first.

The first hidden representation depends on the original inputs and weights.

Therefore, the loss indirectly depends on every earlier parameter.

Using the chain rule:

\[
\frac{\partial L}{\partial w_1}
=
\frac{\partial L}{\partial a_2}
\frac{\partial a_2}{\partial z_2}
\frac{\partial z_2}{\partial a_1}
\frac{\partial a_1}{\partial z_1}
\frac{\partial z_1}{\partial w_1}
\]

This is the mathematical foundation of propagating gradients through multiple layers.

## 18.2 Visual representation

```mermaid
flowchart LR
    A["Input"] --> B["Layer 1"]
    B --> C["Layer 2"]
    C --> D["Output"]
    D --> E["Loss"]
    E -.-> D
    D -.-> C
    C -.-> B
    B -.-> A
```

During the backward pass, the network calculates derivatives in reverse order.

---

# 19. MATHEMATICAL ARCHITECTURE OF A MULTILAYER NETWORK

We will use the following notation:

| Symbol | Meaning |
|---|---|
| \(x\) | Input vector |
| \(W^{[l]}\) | Weight matrix of layer \(l\) |
| \(b^{[l]}\) | Bias vector of layer \(l\) |
| \(z^{[l]}\) | Pre-activation values |
| \(a^{[l]}\) | Activation values |
| \(f\) | Activation function |
| \(L\) | Loss function |
| \(\delta^{[l]}\) | Layer error signal |

The notation \([l]\) indicates the layer number.

## 19.1 Forward propagation equations

For the first layer:

\[
z^{[1]}=W^{[1]}x+b^{[1]}
\]

\[
a^{[1]}=f(z^{[1]})
\]

For the second layer:

\[
z^{[2]}=W^{[2]}a^{[1]}+b^{[2]}
\]

\[
a^{[2]}=f(z^{[2]})
\]

For the output layer:

\[
z^{[3]}=W^{[3]}a^{[2]}+b^{[3]}
\]

\[
\hat y=f(z^{[3]})
\]

The final prediction is:

\[
\boxed{\hat y=a^{[3]}}
\]

## 19.2 General layer equation

For any layer \(l\):

\[
\boxed{
z^{[l]}=W^{[l]}a^{[l-1]}+b^{[l]}
}
\]

Then:

\[
\boxed{
a^{[l]}=f^{[l]}(z^{[l]})
}
\]

For the input layer:

\[
a^{[0]}=x
\]

These equations form the basis of forward propagation in a feedforward network.

---

# 20. FORWARD PROPAGATION THROUGH MULTIPLE LAYERS

Let's calculate a simple network.

Architecture:

- One input.
- One hidden neuron.
- One output neuron.
- Sigmoid activation in both neurons.

Given:

\[
x=2
\]

First layer:

\[
w_1=0.5
\]

\[
b_1=0.1
\]

Second layer:

\[
w_2=0.8
\]

\[
b_2=-0.2
\]

## Step 1: Hidden-layer weighted sum

\[
z_1=w_1x+b_1
\]

\[
z_1=(0.5)(2)+0.1
\]

\[
z_1=1.1
\]

## Step 2: Hidden-layer activation

\[
a_1=\sigma(1.1)
\]

\[
a_1\approx0.75026
\]

## Step 3: Output-layer weighted sum

\[
z_2=w_2a_1+b_2
\]

\[
z_2=(0.8)(0.75026)-0.2
\]

\[
z_2\approx0.40021
\]

## Step 4: Output activation

\[
\hat y=\sigma(0.40021)
\]

\[
\boxed{\hat y\approx0.5987}
\]

The network's final prediction is approximately 0.5987.

Notice that the output neuron depends on the activation produced by the hidden neuron.

This dependency becomes important during backpropagation.

---

# 21. DERIVING THE OUTPUT-LAYER GRADIENTS

Now suppose the correct target is:

\[
y=1
\]

We use squared error:

\[
L=(\hat y-y)^2
\]

We want to calculate the gradients for the output-layer parameters.

## 21.1 Loss derivative

\[
\frac{\partial L}{\partial\hat y}
=2(\hat y-y)
\]

## 21.2 Output activation derivative

For sigmoid:

\[
\sigma'(z)=\sigma(z)(1-\sigma(z))
\]

Therefore:

\[
\frac{\partial\hat y}{\partial z_2}
=\hat y(1-\hat y)
\]

## 21.3 Output error signal

Using the chain rule:

\[
\delta_2=
\frac{\partial L}{\partial z_2}
\]

\[
\delta_2=
\frac{\partial L}{\partial\hat y}
\frac{\partial\hat y}{\partial z_2}
\]

Thus:

\[
\boxed{
\delta_2=
2(\hat y-y)\hat y(1-\hat y)
}
\]

## 21.4 Output weight gradient

The output weighted sum is:

\[
z_2=w_2a_1+b_2
\]

Therefore:

\[
\frac{\partial z_2}{\partial w_2}=a_1
\]

Applying the chain rule:

\[
\boxed{
\frac{\partial L}{\partial w_2}
=\delta_2a_1
}
\]

## 21.5 Output bias gradient

Since:

\[
\frac{\partial z_2}{\partial b_2}=1
\]

We obtain:

\[
\boxed{
\frac{\partial L}{\partial b_2}=\delta_2
}
\]

These equations provide the output-layer gradients.

---

# 22. DERIVING HIDDEN-LAYER GRADIENTS

This is one of the most important sections of the lesson.

The hidden neuron does not directly receive the target label.

Instead, it receives a learning signal through the next layer.

We know:

\[
z_2=w_2a_1+b_2
\]

And:

\[
a_1=\sigma(z_1)
\]

The output loss depends on \(a_1\) through \(z_2\).

Therefore:

\[
\frac{\partial L}{\partial a_1}
=
\frac{\partial L}{\partial z_2}
\frac{\partial z_2}{\partial a_1}
\]

Since:

\[
\frac{\partial z_2}{\partial a_1}=w_2
\]

We get:

\[
\frac{\partial L}{\partial a_1}
=\delta_2w_2
\]

Now differentiate the hidden activation:

\[
\frac{\partial a_1}{\partial z_1}
=a_1(1-a_1)
\]

Therefore:

\[
\frac{\partial L}{\partial z_1}
=
\delta_2w_2a_1(1-a_1)
\]

Define:

\[
\delta_1=
\frac{\partial L}{\partial z_1}
\]

Then:

\[
\boxed{
\delta_1=\delta_2w_2a_1(1-a_1)
}
\]

## 22.1 Hidden weight gradient

Since:

\[
z_1=w_1x+b_1
\]

We have:

\[
\frac{\partial z_1}{\partial w_1}=x
\]

Therefore:

\[
\boxed{
\frac{\partial L}{\partial w_1}=\delta_1x
}
\]

## 22.2 Hidden bias gradient

Since:

\[
\frac{\partial z_1}{\partial b_1}=1
\]

We obtain:

\[
\boxed{
\frac{\partial L}{\partial b_1}=\delta_1
}
\]

The hidden layer now has its own learning signal.

## 22.3 General interpretation

The hidden-layer error depends on:

1. The error arriving from the next layer.
2. The weights connecting the current layer to the next.
3. The derivative of the current activation function.

This pattern repeats across deeper layers.

---

# 23. THE DELTA RULE

The delta rule provides a convenient way to represent error signals during backpropagation.

For an output layer:

\[
\delta^{[L]}=
\frac{\partial L}{\partial a^{[L]}}
\odot f'(z^{[L]})
\]

Here, \(\odot\) means element-wise multiplication.

For a hidden layer:

\[
\boxed{
\delta^{[l]}=
\left((W^{[l+1]})^T\delta^{[l+1]}\right)
\odot f'(z^{[l]})
}
\]

This is a general hidden-layer backpropagation equation for a fully connected network.

The transpose of the next layer's weight matrix distributes the gradient back to the neurons in the previous layer.

## 23.1 Why transpose?

During forward propagation:

\[
z^{[l+1]}=W^{[l+1]}a^{[l]}+b^{[l+1]}
\]

The weights connect the current layer to the next layer.

During backward propagation, the transpose maps gradients from the next layer back to the current layer.

## 23.2 General backpropagation structure

```mermaid
flowchart TD
    A["Output loss"] --> B["Output delta"]
    B --> C["Output weight gradients"]
    B --> D["Hidden-layer delta"]
    D --> E["Hidden-layer weight gradients"]
    D --> F["Earlier hidden-layer delta"]
    F --> G["Earlier weight gradients"]
```

---

# 24. BACKPROPAGATION THROUGH A TWO-LAYER NETWORK

Consider:

\[
x\rightarrow h\rightarrow\hat y
\]

The network equations are:

\[
z_1=w_1x+b_1
\]

\[
a_1=\sigma(z_1)
\]

\[
z_2=w_2a_1+b_2
\]

\[
\hat y=\sigma(z_2)
\]

Loss:

\[
L=(\hat y-y)^2
\]

The complete gradients are:

### Output layer

\[
\delta_2=
2(\hat y-y)\hat y(1-\hat y)
\]

\[
\frac{\partial L}{\partial w_2}
=\delta_2a_1
\]

\[
\frac{\partial L}{\partial b_2}
=\delta_2
\]

### Hidden layer

\[
\delta_1=
\delta_2w_2a_1(1-a_1)
\]

\[
\frac{\partial L}{\partial w_1}
=\delta_1x
\]

\[
\frac{\partial L}{\partial b_1}
=\delta_1
\]

### Parameter updates

For each parameter:

\[
\theta_{\text{new}}
=
\theta_{\text{old}}-\eta\nabla_\theta L
\]

Where \(\theta\) represents a weight or bias.

---

# 25. COMPLETE NUMERICAL MULTILAYER EXAMPLE

We will use the network from Section 20.

## Initial values

| Parameter | Value |
|---|---:|
| Input \(x\) | 2 |
| Hidden weight \(w_1\) | 0.5 |
| Hidden bias \(b_1\) | 0.1 |
| Output weight \(w_2\) | 0.8 |
| Output bias \(b_2\) | -0.2 |
| Target \(y\) | 1 |
| Learning rate | 0.1 |

## Step 1: Forward pass

\[
z_1=1.1
\]

\[
a_1\approx0.75026
\]

\[
z_2\approx0.40021
\]

\[
\hat y\approx0.59875
\]

## Step 2: Calculate the loss

\[
L=(0.59875-1)^2
\]

\[
\boxed{L\approx0.1610}
\]

## Step 3: Calculate output delta

\[
\delta_2=2(\hat y-y)\hat y(1-\hat y)
\]

\[
\boxed{\delta_2\approx-0.1932}
\]

## Step 4: Calculate output gradients

\[
\frac{\partial L}{\partial w_2}
=\delta_2a_1
\]

\[
\boxed{\frac{\partial L}{\partial w_2}\approx-0.1450}
\]

\[
\boxed{\frac{\partial L}{\partial b_2}\approx-0.1932}
\]

## Step 5: Calculate hidden delta

\[
\delta_1=\delta_2w_2a_1(1-a_1)
\]

\[
\boxed{\delta_1\approx-0.0290}
\]

## Step 6: Calculate hidden gradients

\[
\frac{\partial L}{\partial w_1}
=\delta_1x
\]

\[
\boxed{\frac{\partial L}{\partial w_1}\approx-0.0580}
\]

\[
\boxed{\frac{\partial L}{\partial b_1}\approx-0.0290}
\]

## Step 7: Update parameters

Using:

\[
\theta_{\text{new}}=\theta_{\text{old}}-0.1\nabla_\theta L
\]

We obtain approximately:

| Parameter | Original | Updated |
|---|---:|---:|
| \(w_1\) | 0.50000 | 0.50580 |
| \(b_1\) | 0.10000 | 0.10290 |
| \(w_2\) | 0.80000 | 0.81450 |
| \(b_2\) | -0.20000 | -0.18068 |

The network has completed one parameter update.

The updated parameters should be evaluated using a new forward pass to determine the resulting loss.

---

# 26. MATRIX REPRESENTATION OF NEURAL NETWORKS

Calculating every neuron individually becomes inefficient when networks contain thousands of neurons.

Matrix operations allow us to perform many calculations simultaneously.

This is called vectorization.

## 26.1 Vectors

A vector is an ordered collection of numbers.

For example:

\[
x=
\begin{bmatrix}
0.2\\
0.5\\
0.8
\end{bmatrix}
\]

This vector contains three input features.

## 26.2 Matrices

A matrix is a rectangular arrangement of numerical values.

For example:

\[
W=
\begin{bmatrix}
0.1&0.2&0.3\\
0.4&0.5&0.6
\end{bmatrix}
\]

This matrix has two rows and three columns.

## 26.3 Matrix multiplication

For compatible matrices:

\[
A_{m\times n}B_{n\times p}
=C_{m\times p}
\]

The inner dimensions must match.

The output dimensions are determined by the outer dimensions.

## 26.4 Why neural networks use matrices

Suppose a layer contains 100 neurons and receives 1,000 input features.

Instead of calculating each weighted sum separately, we can use one matrix multiplication.

This makes computations more efficient and allows hardware accelerators to process large operations.

---

# 27. VECTORIZATION AND MATRIX MULTIPLICATION

Consider:

\[
x=
\begin{bmatrix}
1\\
2
\end{bmatrix}
\]

And:

\[
W=
\begin{bmatrix}
0.1&0.2\\
0.3&0.4
\end{bmatrix}
\]

The weighted sum is:

\[
z=Wx
\]

\[
z=
\begin{bmatrix}
0.1&0.2\\
0.3&0.4
\end{bmatrix}
\begin{bmatrix}
1\\
2
\end{bmatrix}
\]

Therefore:

\[
z=
\begin{bmatrix}
0.1+0.4\\
0.3+0.8
\end{bmatrix}
\]

\[
\boxed{
z=
\begin{bmatrix}
0.5\\
1.1
\end{bmatrix}
}
\]

Now add bias:

\[
b=
\begin{bmatrix}
0.1\\
0.2
\end{bmatrix}
\]

\[
z=Wx+b
\]

\[
\boxed{
z=
\begin{bmatrix}
0.6\\
1.3
\end{bmatrix}
}
\]

The activation function can then be applied element by element.

---

# 28. MATRIX-BASED FORWARD PROPAGATION

For a neural network layer:

\[
Z^{[l]}=W^{[l]}A^{[l-1]}+b^{[l]}
\]

\[
A^{[l]}=f(Z^{[l]})
\]

For a batch of training examples, we place the examples into columns.

Then:

\[
A^{[0]}=X
\]

\[
Z^{[1]}=W^{[1]}X+b^{[1]}
\]

\[
A^{[1]}=f(Z^{[1]})
\]

This operation processes several training examples simultaneously.

## 28.1 NumPy implementation

```python
import numpy as np

X = np.array([
    [1.0, 2.0, 3.0],
    [0.5, 1.0, 1.5]
])

W = np.array([
    [0.2, 0.4],
    [0.3, 0.5]
])

b = np.array([
    [0.1],
    [0.2]
])

Z = W @ X + b

A = 1 / (1 + np.exp(-Z))

print("Weighted sums:")
print(Z)

print("Activations:")
print(A)
```

The `@` operator performs matrix multiplication.

NumPy broadcasting adds the bias vector to each column.

---

# 29. MATRIX-BASED BACKPROPAGATION

We now express gradient calculations using matrices.

For a fully connected network:

\[
Z^{[l]}=W^{[l]}A^{[l-1]}+b^{[l]}
\]

The activation is:

\[
A^{[l]}=f(Z^{[l]})
\]

The output-layer delta is:

\[
\boxed{
\Delta^{[L]}=
\frac{\partial L}{\partial A^{[L]}}
\odot f'(Z^{[L]})
}
\]

The weight gradient is:

\[
\boxed{
\frac{\partial L}{\partial W^{[l]}}
=
\frac{1}{m}
\Delta^{[l]}(A^{[l-1]})^T
}
\]

The bias gradient is:

\[
\boxed{
\frac{\partial L}{\partial b^{[l]}}
=
\frac{1}{m}
\sum_{i=1}^{m}\Delta^{[l]}_{:,i}
}
\]

Where \(m\) is the number of examples in the batch.

The hidden-layer delta is:

\[
\boxed{
\Delta^{[l]}=
((W^{[l+1]})^T\Delta^{[l+1]})
\odot f'(Z^{[l]})
}
\]

These equations are commonly used to describe backpropagation in fully connected neural networks.

The exact output-layer delta depends on the chosen loss function and output activation.

---

# 30. BATCH GRADIENT CALCULATIONS

Neural networks commonly train using batches of examples.

Three important approaches are:

## 30.1 Batch gradient descent

Uses the entire training dataset to calculate each parameter update.

Advantages:

- Stable gradient estimates for the training dataset.
- Simple mathematical interpretation.

Limitations:

- Can require substantial memory.
- Updates happen only after processing the entire dataset.

## 30.2 Stochastic gradient descent

Uses one training example per parameter update.

Advantages:

- Frequent updates.
- Low memory requirement per update.

Limitations:

- Gradient estimates can be noisy.
- Training can fluctuate.

## 30.3 Mini-batch gradient descent

Uses a subset of training examples for each update.

Advantages:

- Efficient matrix operations.
- More frequent updates than full-batch training.
- Commonly used in deep learning.

| Method | Examples per update |
|---|---:|
| Batch | Entire dataset |
| Stochastic | 1 |
| Mini-batch | A subset |

## 30.4 Mini-batch training illustration

```mermaid
flowchart TD
    A["Complete training dataset"] --> B["Shuffle examples"]
    B --> C["Divide into mini-batches"]
    C --> D["Forward propagation"]
    D --> E["Calculate batch loss"]
    E --> F["Backpropagation"]
    F --> G["Update parameters"]
    G --> H{"More batches?"}
    H -->|"Yes"| D
    H -->|"No"| I["Next epoch"]
```

---

# 31. UNDERSTANDING MATRIX DIMENSIONS

Correct matrix dimensions are essential.

Suppose:

- Input features: 4.
- First hidden layer: 5 neurons.
- Second hidden layer: 3 neurons.
- Output layer: 2 neurons.
- Batch size: 10.

Using the convention that examples are stored in columns:

| Matrix | Dimensions |
|---|---|
| \(X\) | 4 × 10 |
| \(W^{[1]}\) | 5 × 4 |
| \(b^{[1]}\) | 5 × 1 |
| \(Z^{[1]}\) | 5 × 10 |
| \(A^{[1]}\) | 5 × 10 |
| \(W^{[2]}\) | 3 × 5 |
| \(b^{[2]}\) | 3 × 1 |
| \(A^{[2]}\) | 3 × 10 |
| \(W^{[3]}\) | 2 × 3 |
| \(b^{[3]}\) | 2 × 1 |
| \(A^{[3]}\) | 2 × 10 |

Notice how the dimensions match.

For the first layer:

\[
(5\times4)(4\times10)=5\times10
\]

The resulting matrix contains the pre-activation values for five neurons across ten examples.

---

# 32. BACKPROPAGATION PSEUDOCODE

The complete training algorithm can be expressed as:

```text
INITIALIZE weights and biases

FOR each epoch:

    FOR each mini-batch:

        1. Receive input batch

        2. Perform forward propagation

        3. Calculate predictions

        4. Calculate loss

        5. Calculate output gradients

        6. Propagate gradients backward

        7. Calculate weight gradients

        8. Calculate bias gradients

        9. Update weights and biases

    END mini-batch

    Evaluate training progress

END epoch

Evaluate the final model
```

## 32.1 General algorithm

```mermaid
flowchart TD
    A["Initialize parameters"] --> B["Load mini-batch"]
    B --> C["Forward pass"]
    C --> D["Loss calculation"]
    D --> E["Backward pass"]
    E --> F["Calculate gradients"]
    F --> G["Optimizer step"]
    G --> H["Update parameters"]
    H --> I{"Epoch complete?"}
    I -->|"No"| B
    I -->|"Yes"| J["Evaluate model"]
```

---

# 33. AUTOMATIC DIFFERENTIATION

Manually calculating gradients is important for understanding the mathematics.

However, modern neural networks may contain millions of parameters.

Calculating every derivative manually would be impractical.

Deep learning frameworks provide automatic differentiation.

Automatic differentiation calculates derivatives by systematically applying differentiation rules to the operations performed during computation.

It is not simply numerical approximation using small changes in inputs.

## 33.1 Main approaches to differentiation

| Method | Description |
|---|---|
| Symbolic differentiation | Manipulates mathematical expressions |
| Numerical differentiation | Estimates derivatives using numerical changes |
| Automatic differentiation | Applies derivative rules through computational operations |

## 33.2 Why automatic differentiation matters

It enables developers to build complex neural network architectures without manually deriving every gradient.

It is a central capability of:

- PyTorch.
- TensorFlow.
- JAX.

Understanding backpropagation helps us understand what these frameworks calculate internally.

---

# 34. BACKPROPAGATION IN PYTORCH

PyTorch provides automatic differentiation through its autograd system.

Consider:

```python
import torch

x = torch.tensor(2.0)

w = torch.tensor(
    0.5,
    requires_grad=True
)

b = torch.tensor(
    0.1,
    requires_grad=True
)

target = torch.tensor(1.0)

z = w * x + b

prediction = torch.sigmoid(z)

loss = (prediction - target) ** 2

loss.backward()

print("Prediction:", prediction.item())
print("Loss:", loss.item())

print("Weight gradient:", w.grad.item())
print("Bias gradient:", b.grad.item())
```

The important instruction is:

```python
loss.backward()
```

It calculates gradients for the trainable tensors involved in the computation.

The gradients are accessible through:

```python
w.grad
b.grad
```

## 34.1 Important PyTorch concepts

| Concept | Purpose |
|---|---|
| `requires_grad=True` | Tracks operations for differentiation |
| `loss.backward()` | Computes gradients |
| `.grad` | Stores calculated gradients |
| `torch.no_grad()` | Disables gradient tracking in a context |
| `optimizer.step()` | Updates parameters |
| `optimizer.zero_grad()` | Clears accumulated gradients |

## 34.2 A common training pattern

```python
optimizer.zero_grad()

prediction = model(inputs)

loss = loss_function(
    prediction,
    targets
)

loss.backward()

optimizer.step()
```

The order is important:

1. Clear previous gradients.
2. Calculate predictions.
3. Calculate loss.
4. Calculate gradients.
5. Update parameters.

---

# 35. BACKPROPAGATION IN TENSORFLOW

TensorFlow provides gradient calculations through `tf.GradientTape`.

Example:

```python
import tensorflow as tf

x = tf.constant(2.0)

w = tf.Variable(0.5)
b = tf.Variable(0.1)

target = tf.constant(1.0)

with tf.GradientTape() as tape:

    z = w * x + b

    prediction = tf.sigmoid(z)

    loss = tf.square(
        prediction - target
    )

gradients = tape.gradient(
    loss,
    [w, b]
)

print("Prediction:", prediction.numpy())
print("Loss:", loss.numpy())

print("Weight gradient:", gradients[0].numpy())
print("Bias gradient:", gradients[1].numpy())
```

## 35.1 Understanding GradientTape

The `GradientTape` records relevant operations.

When we request gradients, TensorFlow applies automatic differentiation to calculate how the loss depends on the selected variables.

This allows us to implement custom training loops.

---

# 36. GRADIENT CHECKING

Backpropagation implementations can contain mathematical or programming errors.

Gradient checking helps verify whether calculated gradients are approximately correct.

One common technique compares analytical gradients with numerical estimates.

## 36.1 Numerical derivative

For a function \(f(w)\), a central finite-difference approximation is:

\[
\frac{df}{dw}
\approx
\frac{f(w+\epsilon)-f(w-\epsilon)}
{2\epsilon}
\]

Where \(\epsilon\) is a small numerical value.

## 36.2 Why use central differences?

It estimates the local derivative using function values on both sides of the current point.

For sufficiently small \(\epsilon\), it can provide a useful approximation.

However, choosing \(\epsilon\) too small can introduce floating-point rounding errors.

## 36.3 Python example

```python
def loss_function(w):
    return (w - 4) ** 2

w = 2.0
epsilon = 1e-5

analytical = 2 * (w - 4)

numerical = (
    loss_function(w + epsilon)
    - loss_function(w - epsilon)
) / (2 * epsilon)

print("Analytical:", analytical)
print("Numerical:", numerical)

print(
    "Difference:",
    abs(analytical - numerical)
)
```

Both results should be close to:

```text
-4
```

This demonstrates how numerical differentiation can help validate an analytical derivative.

---

# 37. NUMERICAL STABILITY

Numerical stability is important when training deep neural networks.

Neural networks perform many mathematical operations.

Small numerical errors can accumulate.

Certain operations can also produce extremely large or extremely small values.

Examples include:

- Exponentials.
- Logarithms.
- Repeated multiplications.
- Large matrix operations.
- Very small gradient values.

## 37.1 Floating-point limitations

Computers represent many real numbers using finite-precision floating-point formats.

Not every real number can be represented exactly.

This can produce rounding errors.

## 37.2 Stable sigmoid implementation

The mathematical sigmoid is:

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

For very negative values, directly calculating \(e^{-x}\) may cause numerical overflow.

A stable implementation can use separate expressions depending on the sign of the input.

```python
import math

def stable_sigmoid(x):

    if x >= 0:
        return 1 / (1 + math.exp(-x))

    exp_x = math.exp(x)

    return exp_x / (1 + exp_x)


print(stable_sigmoid(100))
print(stable_sigmoid(-100))
```

This avoids directly evaluating a potentially enormous exponential for large negative inputs.

---

# 38. VANISHING GRADIENTS

The vanishing gradient problem occurs when gradients become extremely small as they are propagated backward through many layers.

As a result, early layers may receive very weak learning signals.

This can make training difficult.

## 38.1 Why does it happen?

Consider sigmoid:

\[
\sigma'(z)=\sigma(z)(1-\sigma(z))
\]

Its maximum derivative is:

\[
0.25
\]

When sigmoid receives very large positive or negative inputs, its derivative approaches zero.

During backpropagation, derivatives from multiple layers are multiplied together.

Repeated multiplication by small values can make gradients extremely small.

## 38.2 Numerical illustration

Suppose a simplified gradient path contains five derivatives, each equal to 0.1.

\[
0.1^5=0.00001
\]

The resulting gradient is much smaller than the original signal.

This illustrates how repeated multiplication can reduce gradient magnitude.

## 38.3 Common approaches to mitigation

- Use suitable activation functions.
- Use appropriate weight initialization.
- Use residual connections where appropriate.
- Normalize network activations when appropriate.
- Choose architectures designed for stable gradient flow.

---

# 39. EXPLODING GRADIENTS

The exploding gradient problem occurs when gradients become extremely large during backward propagation.

This can cause:

- Unstable parameter updates.
- Large fluctuations in loss.
- Numerical overflow.
- Training divergence.

## 39.1 Why does it happen?

Suppose repeated derivative multiplication produces factors greater than one.

For example:

\[
2^5=32
\]

The gradient becomes much larger than its original value.

In deep networks, repeated amplification can create extremely large gradients.

## 39.2 Common solutions

- Gradient clipping.
- Appropriate weight initialization.
- Carefully selected learning rates.
- Normalization techniques.
- Suitable architecture design.

---

# 40. GRADIENT CLIPPING

Gradient clipping limits gradient magnitude to reduce the risk of excessively large updates.

One common approach is global norm clipping.

If the gradient norm exceeds a selected threshold, the gradients are rescaled.

Conceptually:

\[
g_{\text{clipped}}
=
g\times
\min\left(1,\frac{c}{\|g\|}\right)
\]

Where:

- \(g\) is the gradient.
- \(c\) is the clipping threshold.
- \(\|g\|\) is the gradient norm.

## 40.1 PyTorch example

```python
import torch
import torch.nn as nn

model = nn.Linear(10, 1)

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

inputs = torch.randn(8, 10)
targets = torch.randn(8, 1)

optimizer.zero_grad()

predictions = model(inputs)

loss = nn.MSELoss()(
    predictions,
    targets
)

loss.backward()

torch.nn.utils.clip_grad_norm_(
    model.parameters(),
    max_norm=1.0
)

optimizer.step()

print("Loss:", loss.item())
```

Gradient clipping does not solve every training problem, but it can help control excessively large gradients.

---

# 41. BACKPROPAGATION IN DEEP LEARNING ARCHITECTURES

Backpropagation is not restricted to simple feedforward networks.

It is used to train many different neural network architectures.

## 41.1 Convolutional neural networks

CNNs are commonly used for image processing.

They contain operations such as:

- Convolution.
- Activation.
- Pooling.
- Fully connected layers.

Backpropagation calculates gradients through these operations.

## 41.2 Recurrent neural networks

RNNs process sequential data.

Their training can involve backpropagation through time (BPTT).

BPTT applies the chain rule across computational steps in a sequence.

## 41.3 Transformers

Transformers use attention mechanisms and feedforward layers.

Backpropagation calculates gradients through these operations during training.

```mermaid
flowchart TD
    A["Input tokens"] --> B["Embeddings"]
    B --> C["Self-attention"]
    C --> D["Feedforward network"]
    D --> E["Output logits"]
    E --> F["Loss"]
    F -. "Gradients" .-> E
    E -.-> D
    D -.-> C
    C -.-> B
```

---

# 42. CONNECTION TO TRANSFORMERS AND LARGE LANGUAGE MODELS

Backpropagation is one of the foundational mechanisms behind training modern large language models.

A simplified language model training process involves:

1. Receiving a sequence of tokens.
2. Converting tokens into numerical representations.
3. Processing representations through transformer layers.
4. Producing output logits.
5. Calculating a language-modeling loss.
6. Calculating gradients through backpropagation.
7. Updating model parameters.

## 42.1 Next-token prediction

Suppose a model receives:

```text
Artificial intelligence is
```

The training objective may be to predict the next token.

The model produces a probability distribution over its vocabulary.

The loss function measures how well that distribution predicts the correct next token.

## 42.2 Cross-entropy loss

For a classification problem:

\[
L=-\sum_{i=1}^{C}y_i\log(\hat y_i)
\]

Where:

- \(C\) is the number of classes.
- \(y_i\) is the target distribution.
- \(\hat y_i\) is the predicted probability.

For one-hot targets, the expression reduces to the negative logarithm of the probability assigned to the correct class.

## 42.3 Backpropagation through attention

A transformer attention mechanism includes:

- Query matrices.
- Key matrices.
- Value matrices.
- Matrix multiplication.
- Softmax.
- Weighted aggregation.

Backpropagation calculates gradients through these operations.

This enables the transformer to adjust its parameters based on training loss.

## 42.4 Connection to the AI engineering programme

| Programme module | Relationship to backpropagation |
|---|---|
| Month 05 — Machine Learning | Optimization and model training |
| Month 06 — Advanced Machine Learning | More complex training systems |
| Month 07 — Neural Networks | Fundamental gradient calculations |
| Month 08 — PyTorch and Transformers | Automatic differentiation and transformer training |
| Month 09 — LLM Engineering | Understanding pretrained language models |
| Month 10 — RAG Engineering | Neural embeddings and retrieval systems |
| Month 11 — AI Agents | Using trained models in agent workflows |
| Month 13 — Production MLOps | Monitoring and maintaining trained models |

---

# 43. MATHEMATICAL REVISION

## Essential equations

### Forward propagation

\[
z^{[l]}=W^{[l]}a^{[l-1]}+b^{[l]}
\]

\[
a^{[l]}=f(z^{[l]})
\]

### Sigmoid

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

### Sigmoid derivative

\[
\sigma'(z)=\sigma(z)(1-\sigma(z))
\]

### Mean squared error

\[
L=\frac{1}{n}\sum_{i=1}^{n}
(\hat y_i-y_i)^2
\]

### Output delta for squared error

\[
\delta^{[L]}=
2(\hat y-y)\odot f'(z^{[L]})
\]

For a single example, the factor 2 follows the unaveraged squared-error convention used in this lesson.

### Hidden-layer delta

\[
\delta^{[l]}=
((W^{[l+1]})^T\delta^{[l+1]})
\odot f'(z^{[l]})
\]

### Weight gradient

\[
\frac{\partial L}{\partial W^{[l]}}
=
\frac{1}{m}\delta^{[l]}(A^{[l-1]})^T
\]

### Bias gradient

\[
\frac{\partial L}{\partial b^{[l]}}
=
\frac{1}{m}\sum_{i=1}^{m}
\delta^{[l]}_{:,i}
\]

### Gradient descent

\[
W_{\text{new}}=W_{\text{old}}-\eta dW
\]

\[
b_{\text{new}}=b_{\text{old}}-\eta db
\]

---

# 44. PART 2 KNOWLEDGE ASSESSMENT

Answer these questions without immediately checking the notes.

## Section A — Theory

1. Why do hidden layers need gradients?
2. What is the purpose of the delta rule?
3. Why is the chain rule important in multilayer networks?
4. What is the difference between a scalar and a vector?
5. Why are matrices used in neural networks?
6. What is vectorization?
7. What is automatic differentiation?
8. What is gradient checking?
9. Explain the vanishing gradient problem.
10. Explain the exploding gradient problem.

## Section B — Mathematics

11. Given \(z=wx+b\), derive the derivative with respect to \(w\).

12. Derive the sigmoid derivative.

13. Given:

\[
L=(a-y)^2
\]

Calculate:

\[
\frac{\partial L}{\partial a}
\]

14. Explain how the output-layer delta is calculated.

15. Derive the hidden-layer delta for a two-layer network.

16. Explain why the transpose of the next layer's weight matrix appears in the hidden-layer gradient formula.

17. Explain the dimensions of:

\[
W^{[l]}A^{[l-1]}
\]

18. What is the difference between batch and mini-batch gradient descent?

## Section C — Practical understanding

19. What does `loss.backward()` do in PyTorch?

20. What does `optimizer.step()` do?

21. Why should gradients be cleared before another training iteration?

22. What is the purpose of `GradientTape` in TensorFlow?

23. Why might gradient clipping be useful?

24. Why is backpropagation essential for training transformer models?

---

# PART 2 COMPLETION CHECKLIST

- [ ] Understand multilayer neural networks.
- [ ] Explain how gradients reach hidden layers.
- [ ] Derive the output-layer gradients.
- [ ] Derive the hidden-layer gradients.
- [ ] Understand the delta rule.
- [ ] Complete the two-layer numerical example.
- [ ] Understand matrix multiplication.
- [ ] Understand vectorization.
- [ ] Explain matrix-based backpropagation.
- [ ] Understand batch training.
- [ ] Understand automatic differentiation.
- [ ] Run the PyTorch example.
- [ ] Run the TensorFlow example.
- [ ] Understand gradient checking.
- [ ] Explain vanishing gradients.
- [ ] Explain exploding gradients.
- [ ] Understand gradient clipping.
- [ ] Explain how backpropagation trains transformers.

---

# PART 2 SUMMARY

Backpropagation allows a neural network to calculate how its loss depends on parameters throughout the network.

The most important mathematical idea is the chain rule.

The most important computational distinction is:

- Forward propagation calculates predictions.
- Backpropagation calculates gradients.
- Optimization updates parameters.

We have now moved beyond individual neurons and developed the mathematical foundations for training multilayer neural networks.

**NEXT: PART 3 — PYTHON IMPLEMENTATION OF BACKPROPAGATION**

We will build a neural network from scratch using NumPy, implement forward propagation, calculate gradients manually, train hidden layers, compare the results with PyTorch and visualize loss reduction.

**The objective is to understand the mathematics by actually implementing it.**

🚀 END OF LESSON 07 — PART 2.
# LESSON 07 — BACKPROPAGATION
# PART 4: VISUALIZATION, EXPERIMENTS AND PRACTICAL ASSESSMENT

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 07 — Neural Networks  
**Lesson:** 07  
**Part:** 04 of 04  
**Level:** Intermediate to Advanced  
**Primary language:** Python  
**Practical framework:** NumPy, Matplotlib and PyTorch

---

# TABLE OF CONTENTS

45. Introduction to visualization
46. Visualizing neural network architecture
47. Understanding the training process
48. Visualizing loss reduction
49. Understanding the loss curve
50. Visualizing gradient descent
51. Visualizing weight updates
52. Visualizing activation functions
53. Understanding gradient flow
54. Visualizing vanishing gradients
55. Visualizing exploding gradients
56. Comparing learning rates
57. Understanding epochs and convergence
58. Training and validation loss
59. Detecting overfitting
60. Comparing optimizers
61. Practical experiment 1 — Learning rate
62. Practical experiment 2 — Hidden neurons
63. Practical experiment 3 — Activation functions
64. Practical experiment 4 — Gradient clipping
65. Practical experiment 5 — Learning XOR
66. Practical experiment 6 — Gradient checking
67. Understanding backpropagation in PyTorch
68. Backpropagation in real AI systems
69. Engineering applications
70. Practical exercises
71. Advanced mathematical challenges
72. Knowledge assessment
73. Project requirements
74. Completion checklist
75. Lesson 07 final summary

---

# 45. INTRODUCTION TO VISUALIZATION

In the previous parts, we studied the mathematical foundations of backpropagation and implemented a neural network using NumPy.

However, understanding the equations is not enough.

An AI engineer must also understand how a neural network behaves during training.

Visualization allows us to observe:

- How the loss changes.
- How weights are updated.
- How gradients change.
- How activation functions behave.
- How learning rates affect training.
- How neural networks approach convergence.
- How training and validation performance differ.

Visualization transforms abstract mathematical concepts into observable engineering behaviour.

## 45.1 Why visualization matters

Consider two neural networks.

Network A:

- Loss decreases steadily.
- Predictions improve.
- Training is relatively stable.

Network B:

- Loss fluctuates heavily.
- Gradients become extremely large.
- Training fails to converge.

Without visualization, identifying these differences can be difficult.

Graphs help us understand what happens inside the training process.

---

# 46. VISUALIZING NEURAL NETWORK ARCHITECTURE

Our practical implementation uses:

- Two input neurons.
- Eight hidden neurons.
- One output neuron.

The network learns the XOR logical operation.

## 46.1 Network architecture

```mermaid
flowchart LR
    A1["Input x1"] --> H1["Hidden Layer"]
    A2["Input x2"] --> H1
    H1 --> O["Output Neuron"]
    O --> P["Prediction"]
    P --> L["Loss Calculation"]
    L -. "Backpropagation" .-> O
    L -. "Gradient updates" .-> H1
```

## 46.2 Forward propagation

The input passes through the network.

Mathematically:

\[
Z_1=XW_1+b_1
\]

\[
A_1=\sigma(Z_1)
\]

\[
Z_2=A_1W_2+b_2
\]

\[
A_2=\sigma(Z_2)
\]

## 46.3 Backward propagation

The loss is calculated and gradients are propagated backward.

\[
dW_2=A_1^T dZ_2
\]

\[
dW_1=X^T dZ_1
\]

The parameters are updated using gradient descent.

\[
W_{\text{new}}=W_{\text{old}}-\eta dW
\]

---

# 47. UNDERSTANDING THE TRAINING PROCESS

A neural network learns through repeated training iterations.

One complete pass through the training dataset is called an epoch.

During each epoch:

1. The network receives inputs.
2. It calculates predictions.
3. It calculates the loss.
4. It computes gradients.
5. It updates weights and biases.

```mermaid
flowchart TD
    A["Start training"] --> B["Load training data"]
    B --> C["Forward propagation"]
    C --> D["Calculate predictions"]
    D --> E["Calculate loss"]
    E --> F["Backpropagation"]
    F --> G["Calculate gradients"]
    G --> H["Update parameters"]
    H --> I{"More epochs?"}
    I -->|"Yes"| B
    I -->|"No"| J["Evaluate model"]
```

The objective is to improve the model's predictions by minimizing the selected loss function.

---

# 48. VISUALIZING LOSS REDUCTION

Loss is a numerical measurement of how poorly a model performs according to a specified objective.

For binary classification, we use binary cross-entropy:

\[
L=-\frac{1}{m}\sum_{i=1}^{m}
\left[
y_i\log(\hat y_i)
+(1-y_i)\log(1-\hat y_i)
\right]
\]

Where:

- \(m\) is the number of training examples.
- \(y_i\) is the correct target.
- \(\hat y_i\) is the predicted probability.

A lower loss generally indicates better performance on the dataset used to calculate it.

## 48.1 Example of loss reduction

Consider this illustrative training history:

| Epoch | Loss |
|---:|---:|
| 0 | 0.72 |
| 100 | 0.55 |
| 200 | 0.38 |
| 300 | 0.24 |
| 400 | 0.15 |
| 500 | 0.08 |

These are illustrative values, not guaranteed results from our XOR implementation.

## 48.2 Loss curve

```mermaid
xychart-beta
    title "Illustrative neural network loss reduction"
    x-axis ["0", "100", "200", "300", "400", "500"]
    y-axis "Loss" 0 --> 0.8
    line [0.72, 0.55, 0.38, 0.24, 0.15, 0.08]
```

## 48.3 Interpretation

The curve demonstrates how a model may gradually improve during training.

Initially, the model has relatively high loss.

As the parameters are updated, its predictions become more accurate for the training examples.

Eventually, the loss may decrease more slowly.

This can indicate that the model is approaching a stable region of the optimization landscape.

---

# 49. UNDERSTANDING THE LOSS CURVE

Different loss curves indicate different training behaviours.

## Pattern A: Healthy learning

The loss decreases progressively.

Possible explanation:

- Gradients are being calculated.
- Parameter updates are useful.
- The model is learning the training data.

## Pattern B: Loss remains constant

Possible causes:

- Incorrect gradient calculation.
- Parameters are not being updated.
- Learning rate is too small.
- Activation functions are saturated.
- Data or labels are incorrect.

## Pattern C: Loss increases

Possible causes:

- Learning rate is too high.
- Gradients are unstable.
- Incorrect implementation.
- Numerical instability.

## Pattern D: Loss fluctuates

Possible causes:

- Noisy gradient estimates.
- Large learning rate.
- Small mini-batches.
- Difficult optimization landscape.

Remember: a loss curve must be interpreted in the context of the dataset, model and optimization method.

---

# 50. VISUALIZING GRADIENT DESCENT

Gradient descent is an optimization algorithm used to adjust model parameters.

Its update equation is:

\[
\theta_{\text{new}}=
\theta_{\text{old}}-\eta\nabla_\theta L
\]

Where:

- \(\theta\) represents a model parameter.
- \(\eta\) is the learning rate.
- \(\nabla_\theta L\) is the gradient.

The gradient indicates the direction of greatest local increase in the loss.

Gradient descent moves in the opposite direction.

## 50.1 Simplified mathematical example

Consider:

\[
L(w)=(w-3)^2
\]

Differentiate:

\[
\frac{dL}{dw}=2(w-3)
\]

Let:

\[
w_0=0
\]

And:

\[
\eta=0.1
\]

First update:

\[
w_1=0-0.1(2(0-3))
\]

\[
w_1=0.6
\]

Second update:

\[
w_2=0.6-0.1(2(0.6-3))
\]

\[
w_2=1.08
\]

The parameter moves progressively towards the minimum at:

\[
w=3
\]

## 50.2 Gradient descent visualization

```mermaid
flowchart TD
    A["Initial weight: 0"] --> B["Calculate gradient"]
    B --> C["Update weight"]
    C --> D["Weight: 0.6"]
    D --> E["Calculate new gradient"]
    E --> F["Update weight"]
    F --> G["Weight: 1.08"]
    G --> H["Continue optimization"]
    H --> I["Approach minimum at 3"]
```

---

# 51. VISUALIZING WEIGHT UPDATES

Weights represent the strength of connections between neurons.

Backpropagation calculates how each weight contributes to the loss.

The optimizer then updates the weights.

For an individual weight:

\[
w_{\text{new}}=w_{\text{old}}-\eta\frac{\partial L}{\partial w}
\]

Consider:

\[
w=0.5
\]

\[
\frac{\partial L}{\partial w}=-0.2
\]

\[
\eta=0.1
\]

Then:

\[
w_{\text{new}}=0.5-0.1(-0.2)
\]

\[
\boxed{w_{\text{new}}=0.52}
\]

The weight increases because the gradient is negative.

The optimizer uses the gradient to determine the direction and magnitude of the update.

---

# 52. VISUALIZING ACTIVATION FUNCTIONS

Activation functions introduce nonlinearity into neural networks.

Without suitable nonlinear activations, stacking multiple ordinary linear layers would still represent a linear transformation.

## 52.1 Sigmoid

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

Characteristics:

- Output range: 0 to 1.
- Smooth and differentiable.
- Commonly used for binary output probabilities.
- Can suffer from saturation and vanishing gradients.

## 52.2 ReLU

\[
ReLU(x)=\max(0,x)
\]

Characteristics:

- Negative values become zero.
- Positive values remain unchanged.
- Computationally simple.
- Commonly used in hidden layers.

## 52.3 Tanh

\[
\tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}
\]

Characteristics:

- Output range: -1 to 1.
- Zero-centred.
- Can suffer from saturation.

## 52.4 Activation comparison

```mermaid
flowchart TD
    A["Input z"] --> B{"Activation function"}
    B --> C["Sigmoid: 0 to 1"]
    B --> D["ReLU: max(0,z)"]
    B --> E["Tanh: -1 to 1"]
    C --> F["Activation output"]
    D --> F
    E --> F
```

## 52.5 Activation comparison table

| Function | Output range | Typical application |
|---|---|---|
| Sigmoid | (0, 1) | Binary output |
| ReLU | [0, infinity) | Hidden layers |
| Tanh | (-1, 1) | Some hidden layers |
| Softmax | Probability distribution | Multiclass output |

---

# 53. UNDERSTANDING GRADIENT FLOW

Gradient flow describes how gradients move backward through a neural network.

Each layer receives gradients from the layer after it.

These gradients are used to calculate parameter updates.

For a hidden layer:

\[
\delta^{[l]}=
((W^{[l+1]})^T\delta^{[l+1]})
\odot f'(Z^{[l]})
\]

The gradient depends on:

- The weights connecting the layers.
- The incoming gradients.
- The activation derivative.

## 53.1 Gradient flow diagram

```mermaid
flowchart RL
    A["Output gradient"] --> B["Hidden layer 3"]
    B --> C["Hidden layer 2"]
    C --> D["Hidden layer 1"]
    D --> E["Input-side parameters"]
```

The gradients travel backward through the computational graph.

This is why the process is called backpropagation.

---

# 54. VISUALIZING VANISHING GRADIENTS

Vanishing gradients occur when gradient values become very small as they travel through many layers.

Consider a simplified example in which each layer contributes a derivative of 0.2.

After five layers:

\[
0.2^5=0.00032
\]

The gradient becomes very small.

This can make early layers difficult to train.

## 54.1 Example gradient values

| Number of layers | Gradient |
|---:|---:|
| 0 | 1 |
| 1 | 0.2 |
| 2 | 0.04 |
| 3 | 0.008 |
| 4 | 0.0016 |
| 5 | 0.00032 |

## 54.2 Common approaches

- Suitable weight initialization.
- ReLU-family activations.
- Residual connections.
- Appropriate normalization.
- Architectures designed for stable gradient propagation.

---

# 55. VISUALIZING EXPLODING GRADIENTS

Exploding gradients occur when gradient values grow excessively during backpropagation.

Consider a simplified example where each layer multiplies the gradient by 2.

After five layers:

\[
2^5=32
\]

The gradient has increased substantially.

This can cause unstable parameter updates.

## 55.1 Common approaches

- Gradient clipping.
- Appropriate initialization.
- Suitable learning rates.
- Normalization.
- Architecture improvements.

Gradient clipping limits the magnitude of gradients before parameter updates.

---

# 56. COMPARING LEARNING RATES

The learning rate controls the size of parameter updates.

\[
\theta_{\text{new}}=
\theta_{\text{old}}-\eta\nabla L
\]

Consider three learning rates:

| Learning rate | Possible behaviour |
|---|---|
| 0.0001 | Very slow learning |
| 0.01 | Smaller updates |
| 0.1 | Larger updates |
| 1.0 | Potentially unstable updates |

These are illustrative values. The suitable learning rate depends on the model and optimization problem.

## 56.1 Understanding the relationship

A very small learning rate may require many iterations.

A very large learning rate may overshoot useful regions of the loss landscape.

The goal is to select a learning rate that allows stable and effective optimization.

---

# 57. UNDERSTANDING EPOCHS AND CONVERGENCE

An epoch is one complete pass through the training dataset.

Suppose we have:

- 1,000 training examples.
- Batch size of 100.

The number of batches per epoch is:

\[
\frac{1000}{100}=10
\]

Therefore, one epoch contains ten mini-batch updates.

If we train for 50 epochs:

\[
50\times10=500
\]

There will be 500 mini-batch updates.

## Important terminology

| Term | Meaning |
|---|---|
| Epoch | Complete pass through training data |
| Batch | Group of training examples |
| Iteration | One training update |
| Learning rate | Controls update magnitude |
| Convergence | Approaching a stable optimization point |

---

# 58. TRAINING AND VALIDATION LOSS

Training loss measures performance on training data.

Validation loss measures performance on a separate dataset used to evaluate generalization during development.

A model that performs well on training data does not necessarily perform well on unseen examples.

## 58.1 Example

| Epoch | Training loss | Validation loss |
|---:|---:|---:|
| 1 | 0.80 | 0.85 |
| 2 | 0.65 | 0.70 |
| 3 | 0.50 | 0.56 |
| 4 | 0.35 | 0.43 |
| 5 | 0.20 | 0.50 |
| 6 | 0.10 | 0.65 |

In this illustrative example, training loss continues decreasing while validation loss starts increasing.

This can indicate overfitting.

---

# 59. DETECTING OVERFITTING

Overfitting happens when a model learns patterns specific to its training data and performs poorly on unseen examples.

Possible indicators include:

- Very low training loss.
- Increasing validation loss.
- A widening performance gap.
- Poor generalization.

## 59.1 Training versus validation

```mermaid
flowchart TD
    A["Training data"] --> B["Train neural network"]
    B --> C["Calculate training loss"]
    B --> D["Evaluate validation data"]
    D --> E["Calculate validation loss"]
    E --> F{"Generalization acceptable?"}
    F -->|"Yes"| G["Continue evaluation"]
    F -->|"No"| H["Investigate overfitting"]
```

## 59.2 Possible approaches

- More representative training data.
- Data augmentation where appropriate.
- Regularization.
- Dropout.
- Early stopping.
- Appropriate model complexity.

For our XOR demonstration, the dataset is intentionally tiny. It is a mathematical teaching example, not a realistic generalization benchmark.

---

# 60. COMPARING OPTIMIZERS

An optimizer determines how parameters are updated using calculated gradients.

Important optimization algorithms include:

## 60.1 Gradient descent

Uses gradients to update parameters.

\[
\theta=\theta-\eta\nabla L
\]

## 60.2 SGD

Stochastic Gradient Descent updates parameters using individual examples or mini-batches.

## 60.3 Momentum

Uses a moving accumulation of previous gradients to influence updates.

## 60.4 RMSprop

Adapts update magnitudes using a moving average of squared gradients.

## 60.5 Adam

Combines moving averages of gradients and squared gradients.

Adam is widely used in deep learning.

| Optimizer | Main characteristic |
|---|---|
| SGD | Basic gradient-based optimization |
| Momentum | Incorporates previous gradient information |
| RMSprop | Adapts using squared-gradient averages |
| Adam | Combines adaptive moment estimates |

The best optimizer depends on the problem, architecture and training configuration.

---

# 61. PRACTICAL EXPERIMENT 1 — LEARNING RATE

Open:

`04-PYTHON-CODE/lesson_07.py`

Change:

```python
LEARNING_RATE = 0.8
```

Experiment with:

```python
LEARNING_RATE = 0.01
```

Then:

```python
LEARNING_RATE = 0.1
```

Then:

```python
LEARNING_RATE = 1.0
```

Observe:

1. How quickly does loss decrease?
2. Does the model converge?
3. Does training become unstable?
4. Are the final predictions correct?

Record your findings.

| Learning rate | Final loss | Correct predictions |
|---|---|---|
| 0.01 | | |
| 0.1 | | |
| 0.8 | | |
| 1.0 | | |

---

# 62. PRACTICAL EXPERIMENT 2 — HIDDEN NEURONS

Change:

```python
HIDDEN_SIZE = 8
```

Test:

```python
HIDDEN_SIZE = 2
```

```python
HIDDEN_SIZE = 4
```

```python
HIDDEN_SIZE = 8
```

```python
HIDDEN_SIZE = 16
```

Observe:

- Training behaviour.
- Final loss.
- Prediction accuracy.
- Number of parameters.

The number of parameters in our network is:

\[
(2\times H)+(H)+(H\times1)+1
\]

Therefore:

\[
\boxed{4H+1}
\]

For eight hidden neurons:

\[
4(8)+1=33
\]

The network has 33 trainable parameters.

---

# 63. PRACTICAL EXPERIMENT 3 — ACTIVATION FUNCTIONS

Replace the sigmoid function in the hidden layer with ReLU.

ReLU:

```python
def relu(x):
    return np.maximum(0, x)
```

ReLU derivative:

```python
def relu_derivative(x):
    return (x > 0).astype(float)
```

You must also change the hidden-layer backward calculation.

For sigmoid:

```python
dZ1 = dA1 * A1 * (1 - A1)
```

For ReLU:

```python
dZ1 = dA1 * relu_derivative(Z1)
```

Keep the output layer sigmoid because this experiment uses binary cross-entropy.

Compare:

- Training stability.
- Loss reduction.
- Final predictions.
- Activation distributions.

---

# 64. PRACTICAL EXPERIMENT 4 — GRADIENT CLIPPING

Gradient clipping can prevent excessively large gradient updates.

Example:

```python
clip_value = 1.0

dW1 = np.clip(
    dW1,
    -clip_value,
    clip_value
)

dW2 = np.clip(
    dW2,
    -clip_value,
    clip_value
)

db1 = np.clip(
    db1,
    -clip_value,
    clip_value
)

db2 = np.clip(
    db2,
    -clip_value,
    clip_value
)
```

Apply clipping after calculating gradients and before updating parameters.

Compare training with and without clipping.

Note that element-wise clipping and global norm clipping are different techniques.

---

# 65. PRACTICAL EXPERIMENT 5 — LEARNING XOR

Our neural network learns XOR.

The XOR truth table is:

| Input 1 | Input 2 | Output |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

The challenge is that XOR is not linearly separable.

A single linear decision boundary cannot separate all positive and negative examples correctly.

A hidden layer introduces the nonlinear representation needed to learn this pattern.

## Expected architecture

```mermaid
flowchart LR
    A["Input 1"] --> C["Hidden layer"]
    B["Input 2"] --> C
    C --> D["Output"]
    D --> E["XOR prediction"]
```

Your task:

1. Train the network.
2. Observe loss reduction.
3. Inspect the four predictions.
4. Change the number of hidden neurons.
5. Explain why a single perceptron cannot learn XOR.

---

# 66. PRACTICAL EXPERIMENT 6 — GRADIENT CHECKING

Use numerical differentiation to check whether an analytical gradient is correct.

For a parameter \(w\):

\[
\frac{\partial L}{\partial w}
\approx
\frac{L(w+\epsilon)-L(w-\epsilon)}
{2\epsilon}
\]

Implement the numerical approximation.

Compare it with the gradient calculated by backpropagation.

A small difference indicates that the analytical and numerical calculations agree closely, subject to floating-point precision and the chosen epsilon.

---

# 67. UNDERSTANDING BACKPROPAGATION IN PYTORCH

Our NumPy implementation calculates gradients manually.

PyTorch provides automatic differentiation.

Example:

```python
import torch
import torch.nn as nn

model = nn.Sequential(
    nn.Linear(2, 8),
    nn.Sigmoid(),
    nn.Linear(8, 1),
    nn.Sigmoid()
)

criterion = nn.BCELoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.01
)

inputs = torch.tensor([
    [0., 0.],
    [0., 1.],
    [1., 0.],
    [1., 1.]
])

targets = torch.tensor([
    [0.],
    [1.],
    [1.],
    [0.]
])

for epoch in range(1000):

    optimizer.zero_grad()

    predictions = model(inputs)

    loss = criterion(
        predictions,
        targets
    )

    loss.backward()

    optimizer.step()

    if epoch % 100 == 0:
        print(
            epoch,
            loss.item()
        )
```

Important operations:

| Operation | Purpose |
|---|---|
| `model(inputs)` | Forward propagation |
| `criterion()` | Loss calculation |
| `loss.backward()` | Gradient calculation |
| `optimizer.step()` | Parameter update |
| `optimizer.zero_grad()` | Clear previous gradients |

---

# 68. BACKPROPAGATION IN REAL AI SYSTEMS

Backpropagation is an essential mechanism in training many modern neural networks.

## 68.1 Machine learning

Backpropagation trains neural network models for classification and regression.

## 68.2 Deep learning

Deep networks use gradients to adjust parameters across many layers.

## 68.3 Computer vision

CNNs use backpropagation to learn useful image representations.

## 68.4 Natural language processing

Neural language models use gradients to improve language representations and predictions.

## 68.5 Large language models

Transformer-based language models use backpropagation to optimize model parameters during training.

## 68.6 Retrieval-Augmented Generation

RAG systems often use pretrained embedding models and language models.

Backpropagation is relevant to training and fine-tuning those neural components, although a typical RAG retrieval pipeline does not necessarily train its embedding model during each query.

## 68.7 AI deployment

Backpropagation is generally part of model training rather than ordinary inference.

After training, models can be deployed to serve predictions through APIs and applications without updating their weights for every request.

---

# 69. ENGINEERING APPLICATIONS

An AI systems engineer should understand how backpropagation relates to the complete model lifecycle.

```mermaid
flowchart TD
    A["Collect data"] --> B["Prepare dataset"]
    B --> C["Design neural network"]
    C --> D["Forward propagation"]
    D --> E["Calculate loss"]
    E --> F["Backpropagation"]
    F --> G["Optimize parameters"]
    G --> H["Evaluate model"]
    H --> I{"Performance acceptable?"}
    I -->|"No"| C
    I -->|"Yes"| J["Save trained model"]
    J --> K["Deploy model"]
    K --> L["Monitor production"]
```

Important engineering responsibilities include:

- Data preparation.
- Model architecture design.
- Training implementation.
- Hyperparameter tuning.
- Performance evaluation.
- Model checkpointing.
- Deployment.
- Monitoring.

---

# 70. PRACTICAL EXERCISES

Complete these exercises independently.

## Beginner exercises

1. Explain backpropagation in your own words.
2. Define a gradient.
3. Explain the purpose of a loss function.
4. Explain the role of the learning rate.
5. Calculate one gradient descent update manually.

## Intermediate exercises

6. Implement a sigmoid function.
7. Implement a ReLU function.
8. Calculate the derivative of sigmoid.
9. Calculate the gradient of a weight.
10. Implement a two-layer neural network.

## Advanced exercises

11. Train a network on XOR.
12. Visualize loss reduction.
13. Compare three learning rates.
14. Compare two hidden-layer sizes.
15. Implement gradient clipping.
16. Compare numerical and analytical gradients.
17. Implement the same network using PyTorch.
18. Explain the difference between automatic differentiation and numerical differentiation.

---

# 71. ADVANCED MATHEMATICAL CHALLENGES

## Challenge 1: Derive the sigmoid derivative

Starting with:

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

Derive:

\[
\sigma'(x)=\sigma(x)(1-\sigma(x))
\]

## Challenge 2: Derive the binary cross-entropy gradient

Starting with:

\[
L=-[y\log(a)+(1-y)\log(1-a)]
\]

Show that:

\[
\frac{\partial L}{\partial a}
=
-\frac{y}{a}+\frac{1-y}{1-a}
\]

For sigmoid output \(a=\sigma(z)\), demonstrate that:

\[
\frac{\partial L}{\partial z}=a-y
\]

## Challenge 3: Derive a hidden-layer gradient

Given:

\[
z_1=w_1x+b_1
\]

\[
a_1=\sigma(z_1)
\]

\[
z_2=w_2a_1+b_2
\]

\[
a_2=\sigma(z_2)
\]

Derive:

\[
\frac{\partial L}{\partial w_1}
\]

using the chain rule.

## Challenge 4: Explain gradient clipping

Given a gradient vector:

\[
g=
\begin{bmatrix}
3\\
4
\end{bmatrix}
\]

Calculate its Euclidean norm.

\[
\|g\|=\sqrt{3^2+4^2}
\]

If the maximum norm is 2, calculate the rescaled gradient.

## Challenge 5: Matrix dimensions

Given:

- 4 input features.
- 8 hidden neurons.
- 3 output neurons.
- 10 examples.

Determine the dimensions of:

\[
X,\quad W_1,\quad W_2,\quad Z_1,\quad Z_2
\]

Assume examples are stored in columns.

---

# 72. KNOWLEDGE ASSESSMENT

Answer the following questions.

1. What is backpropagation?
2. What is the chain rule?
3. Why do neural networks need gradients?
4. What is forward propagation?
5. What is backward propagation?
6. What is the purpose of a loss function?
7. What does gradient descent do?
8. What is the learning rate?
9. What is an epoch?
10. What is an iteration?
11. What is vectorization?
12. Why are matrix operations useful?
13. What causes vanishing gradients?
14. What causes exploding gradients?
15. What is gradient clipping?
16. What is overfitting?
17. What is validation loss?
18. What does `loss.backward()` do?
19. How does Adam differ from basic gradient descent?
20. How is backpropagation used when training transformers?

---

# 73. PROJECT REQUIREMENTS

## Mini-project: Build and visualize a neural network

**Project name:** XOR Neural Network Engineering Project

### Objective

Build, train, evaluate and visualize a neural network that learns XOR.

### Requirements

1. Use NumPy to implement the neural network.
2. Implement forward propagation.
3. Implement binary cross-entropy.
4. Implement backpropagation.
5. Update weights and biases.
6. Record training loss.
7. Visualize the loss curve.
8. Display final predictions.
9. Experiment with learning rates.
10. Document the findings.

### Expected deliverables

- `lesson_07.py`
- `lesson_07.md`
- Training loss graph.
- Network architecture diagram.
- Experiment results.
- Mathematical derivations.
- Final prediction table.

### Evaluation criteria

| Component | Marks |
|---|---:|
| Correct forward propagation | 15 |
| Correct backpropagation | 25 |
| Gradient calculations | 15 |
| Successful XOR learning | 15 |
| Visualization | 10 |
| Experiments | 10 |
| Documentation | 10 |
| **Total** | **100** |

---

# 74. COMPLETION CHECKLIST

## Mathematical understanding

- [ ] Understand the chain rule.
- [ ] Derive sigmoid derivatives.
- [ ] Understand hidden-layer gradients.
- [ ] Understand output-layer gradients.
- [ ] Understand matrix-based backpropagation.
- [ ] Explain gradient descent.

## Python implementation

- [ ] Build a neural network with NumPy.
- [ ] Implement forward propagation.
- [ ] Implement binary cross-entropy.
- [ ] Implement backward propagation.
- [ ] Update weights and biases.
- [ ] Train XOR successfully.

## Visualization

- [ ] Visualize loss reduction.
- [ ] Understand gradient flow.
- [ ] Compare learning rates.
- [ ] Understand activation functions.
- [ ] Understand vanishing gradients.
- [ ] Understand exploding gradients.

## Engineering

- [ ] Understand PyTorch autograd.
- [ ] Understand TensorFlow GradientTape.
- [ ] Understand optimizer operations.
- [ ] Understand training and validation.
- [ ] Explain how transformers use backpropagation.

---

# 75. LESSON 07 FINAL SUMMARY

Congratulations on completing Lesson 07.

We have progressed from understanding individual artificial neurons to understanding how entire neural networks learn.

## What we learned

| Part | Main achievement |
|---|---|
| Part 1 | Mathematical foundations of backpropagation |
| Part 2 | Multilayer networks and matrix calculus |
| Part 3 | Python implementation using NumPy |
| Part 4 | Visualization, experiments and engineering applications |

## Most important mathematical concepts

**Forward propagation:**

\[
Z^{[l]}=W^{[l]}A^{[l-1]}+b^{[l]}
\]

**Activation:**

\[
A^{[l]}=f(Z^{[l]})
\]

**Backward propagation:**

\[
\Delta^{[l]}=
((W^{[l+1]})^T\Delta^{[l+1]})
\odot f'(Z^{[l]})
\]

**Gradient descent:**

\[
W_{\text{new}}=W_{\text{old}}-\eta dW
\]

## Why this lesson matters

Backpropagation is one of the fundamental mechanisms behind modern deep learning.

It enables neural networks to learn from data by calculating gradients and adjusting their parameters.

The concepts developed in this lesson prepare us for:

- Deep neural networks.
- Convolutional neural networks.
- Recurrent neural networks.
- Transformers.
- Large language models.
- Neural embedding models.
- Production AI systems.

---

# NEXT LESSON — LESSON 08

**OPTIMIZATION ALGORITHMS: SGD, MOMENTUM, RMSPROP AND ADAM**

We will investigate how different optimizers improve neural network training, how adaptive learning rates work, and why Adam is widely used in modern deep learning.

**Our journey continues: LEARN → BUILD → EXPERIMENT → TEST → DOCUMENT → IMPROVE.**

🚀 END OF LESSON 07 — ALL FOUR PARTS COMPLETE.
