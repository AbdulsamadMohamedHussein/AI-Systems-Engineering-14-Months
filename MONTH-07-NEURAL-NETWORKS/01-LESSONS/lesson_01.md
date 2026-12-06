# 🧠 LESSON 01 — INTRODUCTION TO ARTIFICIAL NEURAL NETWORKS

<div align="center">

# ARTIFICIAL NEURAL NETWORKS

### From Biological Inspiration to Mathematical Intelligence

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python)
![Deep Learning](https://img.shields.io/badge/DEEP%20LEARNING-NEURAL%20NETWORKS-8B5CF6?style=for-the-badge)
![Month](https://img.shields.io/badge/MONTH-07-blue?style=for-the-badge)
![Lesson](https://img.shields.io/badge/LESSON-01-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-IN%20PROGRESS-16A34A?style=for-the-badge)

**LEARN · UNDERSTAND · CALCULATE · IMPLEMENT · EXPERIMENT**

*The mathematical foundation of modern artificial intelligence.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Introduction
2. Learning Objectives
3. What Is Artificial Intelligence?
4. What Is Machine Learning?
5. What Is Deep Learning?
6. What Is an Artificial Neural Network?
7. Biological Neural Networks
8. Biological vs Artificial Neurons
9. Anatomy of an Artificial Neuron
10. Understanding Inputs
11. Understanding Weights
12. Understanding Bias
13. Weighted Sum
14. Mathematical Derivation of a Neuron
15. Understanding Activation Functions
16. Sigmoid Activation
17. Tanh Activation
18. ReLU Activation
19. Leaky ReLU
20. Linear Activation
21. Activation Function Comparison
22. Complete Neuron Architecture
23. Numerical Worked Examples
24. Python Implementation
25. NumPy Implementation
26. Visualizing Neuron Behavior
27. Multiple Neurons and Layers
28. Neural Network Architecture
29. Forward Propagation Introduction
30. Loss Function Introduction
31. How Neural Networks Learn
32. Applications in Artificial Intelligence
33. Neural Networks in Machine Learning
34. Neural Networks in Deep Learning
35. Neural Networks in Computer Vision
36. Neural Networks in NLP
37. Neural Networks in Transformers and LLMs
38. Neural Embeddings and RAG
39. Model Deployment
40. Practical Experiments
41. Engineering Challenges
42. Knowledge Assessment
43. Professional Mini Project
44. Completion Checklist
45. Next Lesson

---

# 1. 🌍 INTRODUCTION

Welcome to Lesson 01 of Month 07 in our 14-Month AI Systems Engineering Programme.

We are entering one of the most important areas of modern artificial intelligence:

**ARTIFICIAL NEURAL NETWORKS.**

Neural networks are computational models inspired by certain information-processing principles of biological nervous systems.

They provide the mathematical and computational foundations for many modern AI applications.

Examples include:

- Image recognition.
- Speech recognition.
- Natural language processing.
- Predictive analytics.
- Recommendation systems.
- Computer vision.
- Generative AI.
- Large Language Models.
- Autonomous systems.
- Intelligent automation.

Modern artificial intelligence has advanced significantly because researchers developed increasingly sophisticated neural network architectures and training methods.

However, every complex neural network is built from relatively simple computational operations.

One of the most fundamental components is the artificial neuron.

In this lesson, we will investigate how an artificial neuron receives information, processes numerical inputs, calculates a weighted sum and produces an output using an activation function.

We will derive the mathematics, implement the calculations in Python and investigate how individual neurons combine to form larger networks.

## The learning journey

```mermaid
flowchart TD
    A["Biological Neurons"] --> B["Artificial Neurons"]
    B --> C["Inputs, Weights and Bias"]
    C --> D["Weighted Sum"]
    D --> E["Activation Functions"]
    E --> F["Python Implementation"]
    F --> G["Multiple Neurons"]
    G --> H["Neural Network Architecture"]
    H --> I["Deep Learning"]
    I --> J["Modern AI Systems"]
```

Our goal is not simply to memorize definitions.

Our goal is to understand the mathematics and engineering behind neural networks.

---

# 2. 🎯 LEARNING OBJECTIVES

By completing this lesson, you should be able to:

1. Explain artificial intelligence.
2. Distinguish artificial intelligence, machine learning and deep learning.
3. Explain what an artificial neural network is.
4. Describe biological neurons.
5. Explain the relationship between biological and artificial neurons.
6. Identify the components of an artificial neuron.
7. Explain input features.
8. Understand weights and their mathematical importance.
9. Explain the purpose of bias.
10. Calculate a weighted sum.
11. Represent a neuron using vector and matrix notation.
12. Understand activation functions.
13. Derive the sigmoid activation function.
14. Calculate sigmoid outputs manually.
15. Explain ReLU, Tanh and Leaky ReLU.
16. Implement an artificial neuron using Python.
17. Implement activation functions using NumPy.
18. Visualize activation functions.
19. Understand multiple neurons and layers.
20. Explain the basic neural network training process.
21. Identify applications in AI, ML, DL, NLP and LLMs.
22. Understand how neural networks support modern AI engineering systems.

---

# 3. 🤖 WHAT IS ARTIFICIAL INTELLIGENCE?

Artificial Intelligence, commonly called AI, is a field of computer science concerned with building systems capable of performing tasks that normally require aspects of human intelligence.

Examples include:

- Recognizing objects.
- Understanding language.
- Detecting patterns.
- Making predictions.
- Processing speech.
- Generating content.
- Supporting decisions.

AI systems use different techniques, including:

- Rule-based systems.
- Search algorithms.
- Machine learning.
- Deep learning.
- Knowledge representation.
- Optimization algorithms.

Artificial neural networks are one of the most important computational approaches used in modern AI.

## AI system architecture

```mermaid
flowchart TD
    A["Input Information"] --> B["Data Processing"]
    B --> C["AI Model"]
    C --> D["Prediction or Decision"]
    D --> E["Output"]
```

For example, an image classification system may receive an image and predict whether it contains a cat, dog, vehicle or another object.

The neural network learns useful patterns from training examples.

---

# 4. 📊 WHAT IS MACHINE LEARNING?

Machine Learning is a field within AI that develops algorithms capable of learning patterns from data.

Traditional programming commonly uses explicitly written instructions.

Machine learning instead uses data and algorithms to estimate patterns and relationships.

For example:

A traditional program might contain manually written rules for identifying suspicious transactions.

A machine learning model can learn patterns associated with suspicious transactions from historical examples.

## Simplified comparison

| Traditional programming | Machine learning |
|---|---|
| Rules and input produce output | Data and training produce a model |
| Rules are explicitly specified | Patterns are learned |
| Programmer defines behavior | Model parameters are estimated |

## Machine learning workflow

```mermaid
flowchart TD
    A["Training Data"] --> B["Learning Algorithm"]
    B --> C["Trained Model"]
    D["New Data"] --> E["Trained Model"]
    C --> E
    E --> F["Prediction"]
```

Neural networks are one family of machine learning models.

---

# 5. 🧠 WHAT IS DEEP LEARNING?

Deep Learning is a subfield of machine learning that uses neural networks containing multiple layers of computational operations.

The term deep refers to the use of multiple layers.

A deep neural network can learn increasingly complex representations of information.

For example, in image processing:

- Early layers may respond to edges and simple patterns.
- Intermediate layers may respond to shapes and textures.
- Later layers may represent more complex visual structures.

These are useful conceptual descriptions; actual learned features depend on the architecture and training process.

## AI hierarchy

```mermaid
flowchart TD
    A["ARTIFICIAL INTELLIGENCE"] --> B["MACHINE LEARNING"]
    B --> C["DEEP LEARNING"]
    C --> D["DEEP NEURAL NETWORKS"]
    D --> E["TRANSFORMERS AND OTHER ARCHITECTURES"]
    E --> F["MODERN GENERATIVE AI"]
```

Not all AI uses machine learning, and not all machine learning uses deep learning.

---

# 6. ⚙️ WHAT IS AN ARTIFICIAL NEURAL NETWORK?

An Artificial Neural Network (ANN) is a computational model consisting of interconnected mathematical processing units called artificial neurons.

Each neuron performs numerical calculations.

It receives input values, combines them using trainable weights and a bias, applies an activation function and generates an output.

Neurons are usually organized into layers.

The major layer categories are:

1. Input layer.
2. Hidden layers.
3. Output layer.

## Example architecture

```mermaid
flowchart LR
    subgraph INPUT["INPUT LAYER"]
        A1["x1"]
        A2["x2"]
        A3["x3"]
    end

    subgraph HIDDEN["HIDDEN LAYER"]
        B1["Neuron 1"]
        B2["Neuron 2"]
        B3["Neuron 3"]
    end

    subgraph OUTPUT["OUTPUT LAYER"]
        C1["Prediction"]
    end

    A1 --> B1
    A1 --> B2
    A1 --> B3
    A2 --> B1
    A2 --> B2
    A2 --> B3
    A3 --> B1
    A3 --> B2
    A3 --> B3

    B1 --> C1
    B2 --> C1
    B3 --> C1
```

The network learns by adjusting its trainable parameters during training.

These parameters include weights and biases.

---

# 7. 🧬 BIOLOGICAL NEURAL NETWORKS

Biological neural networks are collections of interconnected biological neurons.

They are found in nervous systems.

A biological neuron receives signals from other neurons, integrates information and may transmit electrical and chemical signals to other cells.

Biological neurons have several important structures.

## Main biological neuron components

| Component | Function |
|---|---|
| Dendrites | Receive incoming signals |
| Cell body (soma) | Integrates cellular information |
| Axon | Carries electrical signals |
| Axon terminals | Communicate with other cells |
| Synapses | Junctions where cells communicate |

## Biological neuron illustration

```mermaid
flowchart LR
    A["Dendrites"] --> B["Cell Body"]
    B --> C["Axon"]
    C --> D["Axon Terminals"]
    D --> E["Next Cell"]
```

A biological neuron is much more complicated than the artificial neuron used in introductory neural network mathematics.

The biological analogy provides inspiration, not a complete physical description.

## How this inspires AI

Researchers developed mathematical abstractions that capture some simplified ideas about information processing.

An artificial neuron is one such abstraction.

---

# 8. ⚖️ BIOLOGICAL VS ARTIFICIAL NEURONS

| Biological neuron | Artificial neuron |
|---|---|
| Dendrites | Input values |
| Synaptic strength | Weights |
| Cellular integration | Weighted sum |
| Neural response | Activation function |
| Signal transmission | Output |
| Biological adaptation | Parameter learning |

These relationships are analogies rather than exact physical equivalences.

Artificial neurons perform numerical operations rather than reproducing the full complexity of biological cells.

## Conceptual comparison

```mermaid
flowchart TD
    subgraph BIO["BIOLOGICAL NEURON"]
        A["Dendrites"] --> B["Cell Body"]
        B --> C["Axon"]
        C --> D["Signal Transmission"]
    end

    subgraph ART["ARTIFICIAL NEURON"]
        E["Numerical Inputs"] --> F["Weighted Sum"]
        F --> G["Activation"]
        G --> H["Numerical Output"]
    end
```

The purpose of this simplified model is to process numerical information.

---

# 9. 🏗️ ANATOMY OF AN ARTIFICIAL NEURON

An artificial neuron has several important mathematical components.

| Component | Meaning |
|---|---|
| Input | Numerical information received |
| Weight | Trainable importance assigned to an input |
| Bias | Trainable additive parameter |
| Weighted sum | Combined input calculation |
| Activation | Nonlinear or linear transformation |
| Output | Result passed to another layer |

## Complete architecture

```mermaid
flowchart LR
    A["Input x1"] --> B["Multiply by w1"]
    C["Input x2"] --> D["Multiply by w2"]
    E["Input x3"] --> F["Multiply by w3"]

    B --> G["Add Contributions"]
    D --> G
    F --> G

    H["Bias b"] --> I["Weighted Sum z"]
    G --> I

    I --> J["Activation Function"]
    J --> K["Output a"]
```

The mathematical representation is:

\[
z=\sum_{i=1}^{n}x_iw_i+b
\]

The output is:

\[
a=f(z)
\]

Combining both:

\[
\boxed{a=f\left(\sum_{i=1}^{n}x_iw_i+b\right)}
\]

This is one of the foundational equations of neural networks.

---

# 10. 📥 UNDERSTANDING INPUTS

Inputs are the numerical features provided to a neuron.

For example, suppose we want to estimate a property's price.

We might use:

- Number of bedrooms.
- Property size.
- Property age.

Represent the features as:

\[
x_1=3
\]

\[
x_2=120
\]

\[
x_3=10
\]

These values represent three input features.

The input vector is:

\[
X=
\begin{bmatrix}
3\\
120\\
10
\end{bmatrix}
\]

In real machine learning systems, features often need preprocessing and scaling before being passed to a model.

## Input data examples

| Application | Possible input features |
|---|---|
| Image recognition | Pixel values |
| Speech recognition | Audio features |
| Forecasting | Historical measurements |
| Recommendation | User and item features |
| NLP | Token representations |
| Fraud detection | Transaction features |

An important distinction:

Inputs are the information supplied to the model. Weights are parameters learned by the model.

---

# 11. ⚖️ UNDERSTANDING WEIGHTS

Weights determine how strongly individual input values influence a neuron's weighted sum.

Each input has an associated weight.

For example:

\[
x_1=2,\quad x_2=3
\]

\[
w_1=0.5,\quad w_2=0.8
\]

The contributions are:

\[
x_1w_1=2(0.5)=1
\]

\[
x_2w_2=3(0.8)=2.4
\]

The second input contributes more to this particular weighted sum.

## Understanding weight signs

A positive weight contributes positively when the corresponding input is positive.

A negative weight contributes negatively when the corresponding input is positive.

A weight close to zero contributes relatively little for a given input magnitude.

However, the interpretation of weights in a complex trained neural network is not always straightforward.

## Weight visualization

```mermaid
flowchart LR
    A["Input x1 = 2"] --> B["Weight = 0.5"]
    C["Input x2 = 3"] --> D["Weight = 0.8"]
    B --> E["Contribution = 1.0"]
    D --> F["Contribution = 2.4"]
```

Weights are trainable parameters.

During learning, the optimization algorithm adjusts them.

---

# 12. ➕ UNDERSTANDING BIAS

Bias is an additional trainable parameter added to the weighted sum.

The equation is:

\[
z=\sum_{i=1}^{n}x_iw_i+b
\]

Bias allows a neuron to shift its activation behavior independently of the weighted input contribution.

Without bias:

\[
z=\sum_{i=1}^{n}x_iw_i
\]

With bias:

\[
z=\sum_{i=1}^{n}x_iw_i+b
\]

## Example

Suppose:

\[
x_1=2,\quad w_1=3
\]

Without bias:

\[
z=2(3)=6
\]

With bias:

\[
b=4
\]

\[
z=2(3)+4=10
\]

The bias changes the weighted sum.

## Geometric interpretation

For a simple linear model:

\[
z=wx+b
\]

The weight controls the slope.

The bias controls the intercept.

This means the decision boundary or output relationship does not necessarily need to pass through the origin.

---

# 13. 🧮 WEIGHTED SUM

The weighted sum is the combination of all input-weight products plus the bias.

The general equation is:

\[
z=x_1w_1+x_2w_2+\cdots+x_nw_n+b
\]

Let's calculate one manually.

Suppose:

\[
x_1=2,\quad x_2=3,\quad x_3=1
\]

\[
w_1=0.5,\quad w_2=0.8,\quad w_3=-0.4
\]

\[
b=0.2
\]

Substitute:

\[
z=(2)(0.5)+(3)(0.8)+(1)(-0.4)+0.2
\]

Calculate each contribution:

\[
z=1+2.4-0.4+0.2
\]

Therefore:

\[
\boxed{z=3.2}
\]

This is the weighted sum before applying the activation function.

---

# 14. 📐 MATHEMATICAL DERIVATION OF A NEURON

Let's derive the artificial neuron from its individual operations.

## Step 1: Define the inputs

For a neuron with three inputs:

\[
X=
\begin{bmatrix}
x_1\\
x_2\\
x_3
\end{bmatrix}
\]

## Step 2: Define the weights

\[
W=
\begin{bmatrix}
w_1\\
w_2\\
w_3
\end{bmatrix}
\]

## Step 3: Calculate the dot product

The dot product is:

\[
W^TX
=
w_1x_1+w_2x_2+w_3x_3
\]

## Step 4: Add bias

\[
z=W^TX+b
\]

## Step 5: Apply activation

\[
a=f(z)
\]

The complete vectorized neuron equation is:

\[
\boxed{a=f(W^TX+b)}
\]

This is mathematically equivalent to the expanded weighted-sum equation.

## Why vector notation matters

Vector notation makes it easier to work with many inputs.

It also allows efficient implementations using NumPy, GPUs and deep learning frameworks.

---

# 15. 🔥 UNDERSTANDING ACTIVATION FUNCTIONS

An activation function transforms the weighted sum produced by a neuron.

Without nonlinear activation functions, a network composed entirely of ordinary linear transformations remains equivalent to a single linear transformation.

Nonlinear activations allow neural networks to represent more complex relationships.

## Why activation functions matter

They allow neural networks to model nonlinear patterns.

Examples include:

- Complex image patterns.
- Nonlinear relationships in data.
- Language representations.
- Classification boundaries.
- Complex predictive relationships.

## Activation workflow

```mermaid
flowchart LR
    A["Inputs"] --> B["Weighted Sum"]
    B --> C["z"]
    C --> D["Activation Function"]
    D --> E["Output a"]
```

There are several activation functions.

We will study the most important introductory examples.

---

# 16. 📈 SIGMOID ACTIVATION FUNCTION

The sigmoid function transforms a real-valued number into a value strictly between zero and one.

Its mathematical definition is:

\[
\boxed{\sigma(z)=\frac{1}{1+e^{-z}}}
\]

Where:

- \(z\) is the weighted sum.
- \(e\) is Euler's mathematical constant.
- \(\sigma(z)\) is the activation output.

The approximate value of Euler's constant is:

\[
e\approx2.71828
\]

## Step-by-step mathematical example

Suppose:

\[
z=3.2
\]

Then:

\[
\sigma(3.2)=\frac{1}{1+e^{-3.2}}
\]

Calculate:

\[
e^{-3.2}\approx0.04076
\]

Therefore:

\[
\sigma(3.2)=\frac{1}{1+0.04076}
\]

\[
\sigma(3.2)\approx\frac{1}{1.04076}
\]

\[
\boxed{\sigma(3.2)\approx0.9608}
\]

The neuron produces an output of approximately 0.9608.

## Important sigmoid properties

1. Its output is between zero and one.
2. It is continuous.
3. It is differentiable everywhere.
4. It is nonlinear.
5. Its output is approximately 0.5 when its input is zero.

## Sigmoid derivative

Start with:

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

Rewrite:

\[
\sigma(z)=(1+e^{-z})^{-1}
\]

Differentiate using the chain rule:

\[
\frac{d\sigma}{dz}
=
-(1+e^{-z})^{-2}(-e^{-z})
\]

Therefore:

\[
\frac{d\sigma}{dz}
=
\frac{e^{-z}}{(1+e^{-z})^2}
\]

Now observe:

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

And:

\[
1-\sigma(z)=\frac{e^{-z}}{1+e^{-z}}
\]

Multiplying:

\[
\sigma(z)(1-\sigma(z))
=
\frac{e^{-z}}{(1+e^{-z})^2}
\]

Thus:

\[
\boxed{\sigma'(z)=\sigma(z)(1-\sigma(z))}
\]

This derivative is particularly useful when studying backpropagation.

## When is sigmoid useful?

Sigmoid is often used in:

- Binary classification output layers.
- Probability-like output representations.
- Binary prediction tasks.
- Some gating mechanisms.

It is not generally the default activation for every hidden layer because its gradients can become very small for strongly positive or negative inputs.

---

# 17. 📊 TANH ACTIVATION FUNCTION

Tanh is the hyperbolic tangent function.

Its definition is:

\[
\tanh(z)=\frac{e^z-e^{-z}}{e^z+e^{-z}}
\]

Its output range is:

\[
-1<\tanh(z)<1
\]

## Important properties

- Output is zero-centered.
- It is nonlinear.
- It is differentiable.
- It saturates at large positive and negative inputs.

## Derivative

\[
\boxed{\frac{d}{dz}\tanh(z)=1-\tanh^2(z)}
\]

Tanh is historically important in neural networks and remains useful in selected architectures.

---

# 18. ⚡ RELU ACTIVATION FUNCTION

ReLU means Rectified Linear Unit.

It is defined as:

\[
\boxed{ReLU(z)=\max(0,z)}
\]

This means:

\[
ReLU(z)=
\begin{cases}
0 & z\leq0\\
z & z>0
\end{cases}
\]

## Examples

| Input | ReLU output |
|---:|---:|
| -5 | 0 |
| -2 | 0 |
| 0 | 0 |
| 2 | 2 |
| 5 | 5 |

## Derivative

For nonzero inputs:

\[
ReLU'(z)=
\begin{cases}
0 & z<0\\
1 & z>0
\end{cases}
\]

At zero, the ordinary derivative is undefined. Implementations use a chosen subgradient convention.

## Advantages

- Computationally simple.
- Efficient to calculate.
- Helps reduce saturation on the positive side.
- Widely used in hidden layers.

## Limitation

A neuron that consistently receives negative pre-activation values can produce zero outputs and zero gradients through the ReLU activation. This is commonly called the dying ReLU problem.

---

# 19. 🔵 LEAKY RELU

Leaky ReLU introduces a small negative slope.

Its definition is:

\[
f(z)=
\begin{cases}
\alpha z & z<0\\
z & z\geq0
\end{cases}
\]

Where \(\alpha\) is a small positive constant.

For example:

\[
\alpha=0.01
\]

If:

\[
z=-5
\]

Then:

\[
f(-5)=0.01(-5)
\]

\[
\boxed{f(-5)=-0.05}
\]

Unlike standard ReLU, the negative side is not completely flat.

---

# 20. 📉 LINEAR ACTIVATION

A linear activation returns its input unchanged.

\[
f(z)=z
\]

Its derivative is:

\[
f'(z)=1
\]

Linear activations are useful in output layers for certain regression tasks.

However, stacking only linear transformations does not create a nonlinear deep model.

---

# 21. 📊 ACTIVATION FUNCTION COMPARISON

| Activation | Output Range | Common Application |
|---|---|---|
| Sigmoid | (0, 1) | Binary output |
| Tanh | (-1, 1) | Selected hidden layers |
| ReLU | [0, infinity) | Hidden layers |
| Leaky ReLU | Negative and positive | Hidden layers |
| Linear | All real values | Regression output |

## Mathematical comparison

```mermaid
flowchart TD
    A["Weighted Sum z"] --> B{"Choose Activation"}
    B --> C["Sigmoid"]
    B --> D["Tanh"]
    B --> E["ReLU"]
    B --> F["Leaky ReLU"]
    B --> G["Linear"]
```

## Illustrative activation graph

```mermaid
xychart-beta
    title "Sigmoid Activation"
    x-axis ["-5", "-4", "-3", "-2", "-1", "0", "1", "2", "3", "4", "5"]
    y-axis "Output" 0 --> 1
    line [0.007, 0.018, 0.047, 0.119, 0.269, 0.5, 0.731, 0.881, 0.953, 0.982, 0.993]
```

```mermaid
xychart-beta
    title "ReLU Activation"
    x-axis ["-5", "-4", "-3", "-2", "-1", "0", "1", "2", "3", "4", "5"]
    y-axis "Output" 0 --> 5
    line [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5]
```

These graphs show how different activation functions transform the same numerical input.

---

# 22. 🏗️ COMPLETE ARTIFICIAL NEURON ARCHITECTURE

We can now combine everything.

An artificial neuron:

1. Receives input features.
2. Multiplies each input by its weight.
3. Adds the weighted contributions.
4. Adds the bias.
5. Applies the activation function.
6. Produces the output.

```mermaid
flowchart TD
    A["Input Features"] --> B["Multiply Inputs by Weights"]
    B --> C["Calculate Weighted Sum"]
    D["Bias"] --> C
    C --> E["Calculate z"]
    E --> F["Activation Function"]
    F --> G["Neuron Output"]
```

Mathematically:

\[
z=X^TW+b
\]

\[
a=f(z)
\]

Or:

\[
\boxed{a=f(X^TW+b)}
\]

---

# 23. 🧮 NUMERICAL WORKED EXAMPLES

## Example 1: Three-input artificial neuron

Given:

\[
X=[2,3,1]
\]

\[
W=[0.5,0.8,-0.4]
\]

\[
b=0.2
\]

Calculate the weighted sum:

\[
z=(2)(0.5)+(3)(0.8)+(1)(-0.4)+0.2
\]

\[
z=1+2.4-0.4+0.2
\]

\[
\boxed{z=3.2}
\]

Apply sigmoid:

\[
a=\frac{1}{1+e^{-3.2}}
\]

\[
\boxed{a\approx0.9608}
\]

## Example 2: A neuron with a negative weighted sum

Suppose:

\[
z=-2
\]

Apply sigmoid:

\[
a=\frac{1}{1+e^2}
\]

\[
\boxed{a\approx0.1192}
\]

The output is still positive because sigmoid produces values between zero and one.

## Example 3: Zero weighted sum

Suppose:

\[
z=0
\]

Then:

\[
\sigma(0)=\frac{1}{1+e^0}
\]

Since:

\[
e^0=1
\]

Therefore:

\[
\boxed{\sigma(0)=0.5}
\]

## Example 4: Apply ReLU

Suppose:

\[
z=-3
\]

Then:

\[
ReLU(-3)=\max(0,-3)
\]

\[
\boxed{ReLU(-3)=0}
\]

---

# 24. 🐍 PYTHON IMPLEMENTATION

Now we move from mathematics to programming.

Our first implementation will use ordinary Python functions.

File:

`04-PYTHON-CODE/lesson_01.py`

## Step 1: Import math

```python
import math
```

The math library provides mathematical functions including the exponential function.

## Step 2: Create the sigmoid function

```python
def sigmoid(z):
    return 1 / (1 + math.exp(-z))
```

## Step 3: Create the artificial neuron

```python
def artificial_neuron(inputs, weights, bias):

    weighted_sum = 0

    for x, w in zip(inputs, weights):
        weighted_sum += x * w

    z = weighted_sum + bias

    output = sigmoid(z)

    return z, output
```

## Step 4: Provide input data

```python
inputs = [2, 3, 1]

weights = [0.5, 0.8, -0.4]

bias = 0.2
```

## Step 5: Run the neuron

```python
z, output = artificial_neuron(
    inputs,
    weights,
    bias
)

print("Weighted Sum:", z)

print("Sigmoid Output:", output)
```

Expected approximate result:

```text
Weighted Sum: 3.2
Sigmoid Output: 0.9608342772
```

## Step 6: Simple threshold demonstration

```python
threshold = 0.5

prediction = 1 if output >= threshold else 0

print("Prediction:", prediction)
```

The threshold is only a simple demonstration.

In real binary classification systems, thresholds should be selected according to the application, validation data and costs of different errors.

---

# 25. 🔢 NUMPY IMPLEMENTATION

NumPy provides efficient numerical operations.

It is widely used for scientific computing and machine learning experiments.

## Vectorized neuron

```python
import numpy as np

inputs = np.array([2, 3, 1])

weights = np.array([0.5, 0.8, -0.4])

bias = 0.2

z = np.dot(inputs, weights) + bias

output = 1 / (1 + np.exp(-z))

print("Weighted Sum:", z)

print("Neuron Output:", output)
```

## Understanding np.dot()

The dot product is:

\[
X\cdot W=\sum_{i=1}^{n}x_iw_i
\]

For our example:

\[
X\cdot W=3
\]

After adding bias:

\[
z=3+0.2=3.2
\]

NumPy performs this calculation efficiently.

---

# 26. 📊 VISUALIZING NEURON BEHAVIOR

Visualization helps us understand how mathematical functions behave.

Create a new Python experiment:

```python
import numpy as np
import matplotlib.pyplot as plt

z = np.linspace(-10, 10, 200)

sigmoid = 1 / (1 + np.exp(-z))

plt.plot(z, sigmoid)

plt.title("Sigmoid Activation Function")

plt.xlabel("Input z")

plt.ylabel("Activation Output")

plt.grid(True)

plt.show()
```

## What should you observe?

- At strongly negative inputs, sigmoid approaches zero.
- At zero, sigmoid equals 0.5.
- At strongly positive inputs, sigmoid approaches one.

The graph helps connect the mathematical formula with its numerical behavior.

## Generate multiple activation graphs

```python
import numpy as np
import matplotlib.pyplot as plt

z = np.linspace(-5, 5, 200)

sigmoid = 1 / (1 + np.exp(-z))

tanh = np.tanh(z)

relu = np.maximum(0, z)

leaky_relu = np.where(z >= 0, z, 0.01 * z)

plt.plot(z, sigmoid, label="Sigmoid")

plt.plot(z, tanh, label="Tanh")

plt.plot(z, relu, label="ReLU")

plt.plot(z, leaky_relu, label="Leaky ReLU")

plt.title("Activation Function Comparison")

plt.xlabel("Input")

plt.ylabel("Output")

plt.legend()

plt.grid(True)

plt.show()
```

This is your first activation-function visualization laboratory.

---

# 27. 🔗 MULTIPLE NEURONS AND LAYERS

One artificial neuron can process numerical information.

However, larger neural networks contain many interconnected neurons.

Neurons are grouped into layers.

For example:

- An input layer receives data.
- Hidden layers transform representations.
- An output layer produces model predictions.

## Example: Three-layer network

```mermaid
flowchart LR
    subgraph INPUT["INPUT"]
        I1["x1"]
        I2["x2"]
        I3["x3"]
    end

    subgraph HIDDEN["HIDDEN"]
        H1["h1"]
        H2["h2"]
        H3["h3"]
        H4["h4"]
    end

    subgraph OUTPUT["OUTPUT"]
        O1["y1"]
        O2["y2"]
    end

    I1 --> H1
    I1 --> H2
    I1 --> H3
    I1 --> H4

    I2 --> H1
    I2 --> H2
    I2 --> H3
    I2 --> H4

    I3 --> H1
    I3 --> H2
    I3 --> H3
    I3 --> H4

    H1 --> O1
    H1 --> O2
    H2 --> O1
    H2 --> O2
    H3 --> O1
    H3 --> O2
    H4 --> O1
    H4 --> O2
```

Each connection has an associated weight in a fully connected layer.

The network learns by adjusting these weights and biases.

---

# 28. 🧮 MATRIX REPRESENTATION OF A NEURAL NETWORK

Matrix notation becomes increasingly important as neural networks become larger.

For one fully connected layer:

\[
Z=XW+b
\]

The activation is:

\[
A=f(Z)
\]

Where:

- \(X\) = input matrix.
- \(W\) = weight matrix.
- \(b\) = bias vector.
- \(Z\) = pre-activation values.
- \(A\) = output activation matrix.

For multiple layers:

\[
A^{[1]}=f(XW^{[1]}+b^{[1]})
\]

\[
A^{[2]}=f(A^{[1]}W^{[2]}+b^{[2]})
\]

This process continues through the network.

The superscript identifies the layer.

This is the foundation of forward propagation.

---

# 29. ➡️ FORWARD PROPAGATION INTRODUCTION

Forward propagation is the process of passing input data through a neural network to calculate its output.

Each layer performs mathematical transformations.

## Forward propagation workflow

```mermaid
flowchart TD
    A["Input Dataset"] --> B["Input Layer"]
    B --> C["Hidden Layer 1"]
    C --> D["Hidden Layer 2"]
    D --> E["Output Layer"]
    E --> F["Prediction"]
```

For a single neuron:

\[
z=X^TW+b
\]

\[
a=f(z)
\]

For a network, these operations are repeated across layers.

Forward propagation is required during both training and inference.

---

# 30. 📉 LOSS FUNCTION INTRODUCTION

A loss function measures how different a model's prediction is from its target under a specified mathematical objective.

Suppose:

\[
y=1
\]

And the model predicts:

\[
\hat y=0.8
\]

A simple squared error is:

\[
L=(y-\hat y)^2
\]

Substitute:

\[
L=(1-0.8)^2
\]

\[
\boxed{L=0.04}
\]

This is a simple illustrative loss calculation.

Different problems require different loss functions.

Examples include:

- Mean Squared Error.
- Binary Cross-Entropy.
- Categorical Cross-Entropy.

Loss functions help quantify model prediction errors during training.

---

# 31. 🔄 HOW NEURAL NETWORKS LEARN

Neural networks learn by adjusting their trainable parameters using information from training data.

A simplified training process includes:

1. Initialize parameters.
2. Pass inputs through the network.
3. Calculate predictions.
4. Calculate loss.
5. Calculate gradients through backpropagation.
6. Update weights and biases.
7. Repeat.

```mermaid
flowchart TD
    A["Training Data"] --> B["Initialize Parameters"]
    B --> C["Forward Propagation"]
    C --> D["Predictions"]
    D --> E["Loss Calculation"]
    E --> F["Backpropagation"]
    F --> G["Gradient Calculation"]
    G --> H["Parameter Update"]
    H --> I{"Training Complete?"}
    I -->|No| C
    I -->|Yes| J["Trained Network"]
```

Our next lessons will investigate these concepts in greater detail.

---

# 32. 🌍 APPLICATIONS IN ARTIFICIAL INTELLIGENCE

Artificial neural networks are used across many AI applications.

## Examples

| Application | Neural network task |
|---|---|
| Image recognition | Classify images |
| Speech recognition | Process speech signals |
| Fraud detection | Identify suspicious patterns |
| Forecasting | Estimate future values |
| NLP | Process text |
| Recommendation systems | Learn user-item relationships |
| Generative AI | Generate new content |

The same foundational operations can be combined into different architectures to solve different problems.

---

# 33. 📊 NEURAL NETWORKS IN MACHINE LEARNING

Neural networks are useful for learning complicated relationships from numerical datasets.

Consider a prediction task.

Inputs:

- Historical measurements.
- Environmental information.
- Previous observations.

Output:

- A numerical forecast.

A neural network can learn relationships between these features and the target variable.

The quality of the result depends on many factors, including data quality, model architecture, training procedure and evaluation.

---

# 34. 🧠 NEURAL NETWORKS IN DEEP LEARNING

Deep learning expands the basic neural network into architectures with many computational layers.

Examples include:

- Feed-forward neural networks.
- Convolutional neural networks.
- Recurrent neural networks.
- Autoencoders.
- Transformers.

Different architectures are designed to capture different patterns and structures.

## Architecture overview

```mermaid
flowchart TD
    A["Artificial Neural Networks"] --> B["Feed-Forward Networks"]
    A --> C["Convolutional Networks"]
    A --> D["Recurrent Networks"]
    A --> E["Transformers"]
    B --> F["Classification and Regression"]
    C --> G["Computer Vision"]
    D --> H["Sequence Processing"]
    E --> I["Modern Language and Multimodal AI"]
```

---

# 35. 👁️ NEURAL NETWORKS IN COMPUTER VISION

Computer vision uses computational systems to process and interpret images and video.

Neural networks are widely used in this field.

Applications include:

- Image classification.
- Object detection.
- Image segmentation.
- Facial feature analysis.
- Medical image analysis.
- Industrial quality inspection.

Convolutional Neural Networks are an important architecture in computer vision.

They use convolutional operations to process spatial patterns in image data.

---

# 36. 💬 NEURAL NETWORKS IN NLP

Natural Language Processing focuses on computational processing of human language.

Neural networks support tasks such as:

- Text classification.
- Sentiment analysis.
- Machine translation.
- Named entity recognition.
- Text generation.
- Question answering.

Modern NLP systems often use Transformer architectures.

These architectures learn contextual representations of language.

---

# 37. 🚀 NEURAL NETWORKS IN TRANSFORMERS AND LLMS

Large Language Models are neural network-based systems trained to process and generate language.

Modern LLMs commonly use Transformer architectures.

Important Transformer components include:

- Token embeddings.
- Positional information.
- Self-attention.
- Feed-forward networks.
- Normalization.
- Residual connections.
- Output projections.

## Simplified Transformer workflow

```mermaid
flowchart TD
    A["Text Input"] --> B["Tokenizer"]
    B --> C["Token IDs"]
    C --> D["Token Embeddings"]
    D --> E["Transformer Layers"]
    E --> F["Output Representations"]
    F --> G["Language Model Head"]
    G --> H["Next Token Prediction"]
```

An important connection:

The feed-forward components inside Transformer blocks use neural network operations.

These operations build upon the same foundational concepts introduced in this lesson:

- Inputs.
- Weights.
- Biases.
- Matrix multiplication.
- Activation functions.

Modern LLMs contain vastly more parameters and computational complexity than our introductory artificial neuron.

---

# 38. 🔎 NEURAL EMBEDDINGS AND RAG

Retrieval-Augmented Generation (RAG) combines information retrieval with generative language models.

Neural embedding models convert text into numerical vector representations.

These vectors can be compared to identify semantically related content.

## Simplified RAG workflow

```mermaid
flowchart TD
    A["Documents"] --> B["Text Splitting"]
    B --> C["Embedding Model"]
    C --> D["Vector Database"]
    E["User Question"] --> F["Query Embedding"]
    F --> G["Similarity Search"]
    D --> G
    G --> H["Retrieved Context"]
    H --> I["LLM"]
    I --> J["Generated Answer"]
```

Neural networks are used in embedding models and language models.

This demonstrates how the mathematical foundations of a simple artificial neuron connect to much larger AI systems.

---

# 39. 🌐 MODEL DEPLOYMENT

Training a neural network is only one stage of AI engineering.

A trained model can be integrated into an application or service.

A common production workflow is:

```mermaid
flowchart TD
    A["Collect Data"] --> B["Prepare Data"]
    B --> C["Train Neural Network"]
    C --> D["Evaluate Model"]
    D --> E["Save Model"]
    E --> F["Build API"]
    F --> G["Deploy Service"]
    G --> H["Monitor Performance"]
```

Common technologies include:

- Python.
- PyTorch.
- TensorFlow.
- FastAPI.
- Docker.
- Cloud infrastructure.
- Model monitoring systems.

A production AI engineer must consider performance, reliability, security, scalability and model quality.

---

# 40. 🧪 PRACTICAL EXPERIMENTS

Now it is time to experiment.

Complete these exercises using the Python implementation.

## Experiment 1: Change the input values

Original:

```python
inputs = [2, 3, 1]
```

Try:

```python
inputs = [5, 2, 4]
```

Observe how the weighted sum changes.

## Experiment 2: Change the weights

Original:

```python
weights = [0.5, 0.8, -0.4]
```

Try:

```python
weights = [1.0, 0.2, 0.7]
```

Observe how the output changes.

## Experiment 3: Change the bias

Original:

```python
bias = 0.2
```

Try:

```python
bias = 0
```

Then try:

```python
bias = -2
```

Compare the results.

## Experiment 4: Implement ReLU

Write:

```python
def relu(z):
    return max(0, z)
```

Test it using:

```python
print(relu(-5))
print(relu(0))
print(relu(5))
```

Expected output:

```text
0
0
5
```

## Experiment 5: Implement Tanh

Write:

```python
import math

def tanh_activation(z):
    return math.tanh(z)
```

Test positive, negative and zero inputs.

## Experiment 6: Create a second neuron

Create another artificial neuron using different weights and bias values.

Compare its output with the original neuron.

## Experiment 7: Compare activation functions

Use the same weighted sum and calculate:

- Sigmoid.
- Tanh.
- ReLU.
- Leaky ReLU.

Record all outputs.

---

# 41. 🛠️ ENGINEERING CHALLENGES

These challenges test whether you understand the underlying mathematics.

## Challenge 1: Manual weighted sum

Given:

\[
X=[4,2,3]
\]

\[
W=[0.2,0.7,0.5]
\]

\[
b=0.3
\]

Calculate:

\[
z=X^TW+b
\]

Show every calculation.

## Challenge 2: Sigmoid calculation

Given:

\[
z=2
\]

Calculate:

\[
\sigma(2)=\frac{1}{1+e^{-2}}
\]

Find the approximate answer.

## Challenge 3: Bias investigation

Calculate the outputs of the same neuron using:

\[
b=0
\]

\[
b=1
\]

\[
b=-1
\]

Explain what changes.

## Challenge 4: Activation comparison

Given:

\[
z=-4
\]

Calculate:

- Sigmoid.
- Tanh.
- ReLU.
- Leaky ReLU using alpha = 0.01.

Explain why the answers differ.

## Challenge 5: Build a neuron

Write a Python function that:

1. Accepts a list of inputs.
2. Accepts a list of weights.
3. Accepts a bias.
4. Calculates the weighted sum.
5. Applies an activation function.
6. Returns the output.

## Challenge 6: Build a two-neuron system

Create two neurons that receive the same input features but use different weights.

Compare their outputs.

Explain why they produce different results.

---

# 42. 📝 KNOWLEDGE ASSESSMENT

## Beginner questions

1. What is artificial intelligence?
2. What is machine learning?
3. What is deep learning?
4. What is an artificial neural network?
5. What is an artificial neuron?
6. What are biological dendrites?
7. What are artificial neuron inputs?
8. What is a weight?
9. What is a bias?
10. What is an activation function?

## Intermediate questions

11. Derive the weighted sum equation.
12. Calculate a weighted sum using three inputs.
13. Explain why bias is useful.
14. Explain the sigmoid function.
15. What is the output range of sigmoid?
16. Derive the sigmoid derivative.
17. Explain the difference between sigmoid and ReLU.
18. What is the purpose of Tanh?
19. What is Leaky ReLU?
20. Why are nonlinear activation functions important?

## Advanced questions

21. Express an artificial neuron using vector notation.
22. Explain how matrix multiplication supports neural network computation.
23. Explain why stacking only linear transformations does not create a nonlinear deep model.
24. Explain the relationship between artificial neurons and deep learning.
25. Describe how neural networks support Transformers.
26. Explain how embeddings are generated by neural models.
27. Describe the role of neural embeddings in RAG.
28. Explain the difference between training and inference.
29. Explain how weights and biases are learned.
30. Describe the complete process of deploying a trained neural network.

---

# 43. 🏆 PROFESSIONAL MINI PROJECT

# PROJECT: BUILD YOUR FIRST ARTIFICIAL NEURON

Your first engineering project is to build an artificial neuron from scratch using Python.

## Project objective

Develop a working mathematical model that receives numerical inputs and produces an activation output.

## Requirements

Your program must:

- Accept multiple inputs.
- Accept corresponding weights.
- Accept a bias.
- Calculate the weighted sum.
- Support multiple activation functions.
- Display the final output.
- Validate that input and weight dimensions match.

## Suggested project structure

```text
MONTH-07-NEURAL-NETWORKS/
│
├── 01-LESSONS/
│   └── lesson_01.md
│
├── 04-PYTHON-CODE/
│   └── lesson_01.py
│
├── 05-PROJECTS/
│   └── artificial-neuron/
│       ├── main.py
│       ├── activations.py
│       └── README.md
│
└── 06-ASSETS/
    ├── artificial-neuron.png
    ├── sigmoid-graph.png
    ├── relu-graph.png
    └── activation-comparison.png
```

## Expected project outputs

1. A functioning artificial neuron.
2. A weighted-sum calculation.
3. A sigmoid implementation.
4. A ReLU implementation.
5. A Leaky ReLU implementation.
6. A comparison of activation outputs.
7. A documented engineering experiment.

## Professional extension

After completing the basic neuron, implement it using NumPy.

Then investigate how several neurons can be combined into a fully connected layer.

---

# 44. 📌 DAY 01 KEY TAKEAWAYS

Today we established the foundations of artificial neural networks.

## Mathematical foundations

\[
z=\sum_{i=1}^{n}x_iw_i+b
\]

\[
a=f(z)
\]

## Important concepts

- Inputs represent numerical features.
- Weights control the contribution of inputs.
- Bias provides an additional trainable offset.
- Weighted sums combine numerical contributions.
- Activation functions transform the weighted sum.
- Neural networks combine multiple neurons into layers.
- Deep learning uses neural networks with multiple layers.

## Important activation functions

- Sigmoid.
- Tanh.
- ReLU.
- Leaky ReLU.
- Linear.

## Important engineering skills

- Python programming.
- NumPy.
- Mathematical calculations.
- Function implementation.
- Data visualization.
- Neural network architecture understanding.

The central lesson is:

**A complex neural network is built from mathematical operations that can be understood, implemented and tested individually.**

---

# 45. ✅ LESSON 01 COMPLETION CHECKLIST

### Theoretical knowledge

- [ ] Explain artificial intelligence.
- [ ] Distinguish ML from DL.
- [ ] Explain artificial neural networks.
- [ ] Describe biological neurons.
- [ ] Explain artificial neuron components.
- [ ] Explain inputs and weights.
- [ ] Explain bias.
- [ ] Understand weighted sums.
- [ ] Understand activation functions.

### Mathematical knowledge

- [ ] Calculate weighted sums manually.
- [ ] Use vector notation.
- [ ] Calculate sigmoid values.
- [ ] Derive sigmoid's derivative.
- [ ] Understand ReLU.
- [ ] Understand Tanh.
- [ ] Understand Leaky ReLU.

### Practical programming

- [ ] Implement an artificial neuron.
- [ ] Implement sigmoid.
- [ ] Implement ReLU.
- [ ] Implement Leaky ReLU.
- [ ] Implement a NumPy neuron.
- [ ] Visualize activation functions.
- [ ] Complete the practical experiments.

### Engineering development

- [ ] Complete the artificial neuron project.
- [ ] Document the results.
- [ ] Save generated graphs.
- [ ] Answer the knowledge assessment.
- [ ] Prepare for Lesson 02.

---

# 46. 🚀 NEXT LESSON — PERCEPTRONS AND THE FOUNDATIONS OF LEARNING

In Lesson 02, we will move beyond a single artificial neuron.

We will investigate the perceptron, one of the foundational models in neural network history.

### Upcoming topics

1. What is a perceptron?
2. The history of the perceptron.
3. Single-layer perceptron architecture.
4. Perceptron mathematical equations.
5. Decision boundaries.
6. Binary classification.
7. Step activation function.
8. Perceptron learning rule.
9. Weight updates.
10. Bias updates.
11. AND logic gate.
12. OR logic gate.
13. NOT logic gate.
14. XOR limitations.
15. Python perceptron implementation.
16. Visualizing classification boundaries.
17. Practical classification experiments.

```mermaid
flowchart TD
    A["LESSON 01: Artificial Neurons"] --> B["LESSON 02: Perceptrons"]
    B --> C["LESSON 03: Neural Network Architecture"]
    C --> D["LESSON 04: Forward Propagation"]
    D --> E["LESSON 05: Backpropagation"]
    E --> F["ADVANCED NEURAL NETWORK ENGINEERING"]
```

---

<div align="center">

# 🧠 LESSON 01 COMPLETED

## ARTIFICIAL NEURAL NETWORKS

**UNDERSTAND THE MATHEMATICS. BUILD THE NEURON. ENGINEER THE INTELLIGENCE.**

![Python](https://img.shields.io/badge/POWERED%20BY-PYTHON-3776AB?style=for-the-badge&logo=python)
![AI](https://img.shields.io/badge/FOCUS-ARTIFICIAL%20INTELLIGENCE-8B5CF6?style=for-the-badge)
![Learning](https://img.shields.io/badge/PROGRAMME-14%20MONTHS-16A34A?style=for-the-badge)

*Every intelligent system begins with understanding the fundamentals.*

</div>
