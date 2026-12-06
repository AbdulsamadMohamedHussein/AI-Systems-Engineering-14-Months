# 🧠 LESSON 02 — PERCEPTRONS AND THE FOUNDATIONS OF LEARNING

<div align="center">

# PERCEPTRONS

### How Artificial Neural Networks Learn From Experience

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python)
![Deep Learning](https://img.shields.io/badge/DEEP%20LEARNING-NEURAL%20NETWORKS-8B5CF6?style=for-the-badge)
![Month](https://img.shields.io/badge/MONTH-07-blue?style=for-the-badge)
![Lesson](https://img.shields.io/badge/LESSON-02-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-IN%20PROGRESS-16A34A?style=for-the-badge)

**LEARN · CALCULATE · TRAIN · CLASSIFY · EXPERIMENT**

*Understanding how machines learn to make decisions.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Introduction
2. Learning Objectives
3. Connection to Lesson 01
4. What Is a Perceptron?
5. Historical Background
6. Perceptron Architecture
7. Understanding Binary Classification
8. Mathematical Foundation
9. Understanding Weights
10. Understanding Bias
11. The Step Activation Function
12. The Decision Boundary
13. Geometric Interpretation
14. The Perceptron Learning Rule
15. Deriving the Weight Update Equation
16. Deriving the Bias Update Equation
17. Understanding the Learning Rate
18. Complete Numerical Training Example
19. Training Epochs
20. AND Logic Gate
21. OR Logic Gate
22. NAND Logic Gate
23. NOT Logic Gate
24. Understanding XOR
25. Why a Single Perceptron Cannot Learn XOR
26. Linear Separability
27. The Perceptron Convergence Theorem
28. Python Implementation
29. Understanding the Python Class
30. Training a Perceptron
31. Evaluating Predictions
32. Visualizing the Decision Boundary
33. Visualizing Training Errors
34. Learning Rate Experiments
35. Weight and Bias Experiments
36. Feature Scaling
37. Limitations of the Perceptron
38. Connection to Modern Neural Networks
39. Connection to Deep Learning and LLMs
40. Practical Exercises
41. Engineering Challenges
42. Mini Engineering Project
43. Knowledge Assessment
44. Completion Checklist
45. Next Lesson

---

# 1. 🌍 INTRODUCTION

Welcome to Lesson 02 of Month 07 in our 14-Month AI Systems Engineering Programme.

In Lesson 01, we investigated artificial neurons and learned how they process numerical information.

We studied:

- Inputs.
- Weights.
- Bias.
- Weighted sums.
- Activation functions.
- Sigmoid.
- ReLU.
- Tanh.
- Artificial neuron architecture.

Now we are going one step further.

We will investigate how an artificial neuron can learn from labelled examples.

This introduces one of the most important ideas in machine learning:

**LEARNING THROUGH PARAMETER UPDATES.**

A perceptron receives numerical information, makes a prediction, compares that prediction with the correct answer and adjusts its parameters when it makes a mistake.

Instead of manually specifying every possible decision, we give the model examples and allow its learning algorithm to adjust the weights and bias.

This is the foundation of supervised learning.

## Our learning journey

```mermaid
flowchart TD
    A["Lesson 01: Artificial Neurons"] --> B["Perceptron Architecture"]
    B --> C["Weighted Sum"]
    C --> D["Binary Classification"]
    D --> E["Decision Boundaries"]
    E --> F["Prediction Errors"]
    F --> G["Weight and Bias Updates"]
    G --> H["Training Process"]
    H --> I["Learned Classifier"]
    I --> J["Foundations of Neural Network Learning"]
```

Our objective is to understand both the mathematical theory and the practical Python implementation.

---

# 2. 🎯 LEARNING OBJECTIVES

By the end of this lesson, you should be able to:

1. Explain what a perceptron is.
2. Understand the historical importance of the perceptron.
3. Describe perceptron architecture.
4. Explain binary classification.
5. Calculate a weighted sum.
6. Understand the role of weights and bias.
7. Explain the step activation function.
8. Derive the decision boundary equation.
9. Understand the geometric interpretation of a decision boundary.
10. Explain the perceptron learning rule.
11. Derive the weight update equation.
12. Derive the bias update equation.
13. Understand the learning rate.
14. Calculate parameter updates manually.
15. Understand training epochs.
16. Train a perceptron using Python.
17. Implement a perceptron using a Python class.
18. Train an AND gate classifier.
19. Train an OR gate classifier.
20. Understand the XOR limitation.
21. Explain linear separability.
22. Visualize decision boundaries.
23. Evaluate classification predictions.
24. Understand the limitations of a single-layer perceptron.
25. Connect perceptron learning to modern deep learning.

---

# 3. 🔗 CONNECTION TO LESSON 01

Before introducing the perceptron, let's review the artificial neuron.

In Lesson 01, we learned that a neuron calculates:

\[
z=x_1w_1+x_2w_2+\cdots+x_nw_n+b
\]

Or:

\[
z=X^TW+b
\]

The neuron then applies an activation function:

\[
a=f(z)
\]

A perceptron uses a similar structure.

However, a trainable perceptron also includes a learning algorithm that updates its weights and bias using labelled training examples.

## The important difference

| Artificial neuron | Trainable perceptron |
|---|---|
| Receives numerical inputs | Receives numerical inputs |
| Uses weights | Uses weights |
| Uses bias | Uses bias |
| Calculates weighted sum | Calculates weighted sum |
| Applies activation | Applies step activation |
| Can perform forward calculation | Can update parameters using training examples |

The important addition is the learning process.

The perceptron does not simply calculate an output. It can adjust its parameters based on prediction errors.

---

# 4. ⚙️ WHAT IS A PERCEPTRON?

A perceptron is one of the earliest and simplest artificial neural network models.

It is a supervised learning algorithm commonly used to understand binary classification.

It receives input features, calculates a weighted sum, applies a threshold-based activation function and produces a prediction.

A trainable perceptron adjusts its weights and bias using labelled examples.

## Basic example

Imagine building a simple system that predicts whether a student passes an examination.

Possible inputs:

- Hours studied.
- Number of practice exercises completed.

The model receives these inputs and produces a binary prediction.

\[
0=\text{Fail}
\]

\[
1=\text{Pass}
\]

The perceptron learns its parameters from labelled examples.

This is a simplified educational example, not a complete real-world student assessment model.

## Perceptron architecture

```mermaid
flowchart LR
    A["Input x1"] --> C["Weighted Sum"]
    B["Input x2"] --> C
    W["Weights"] --> C
    D["Bias"] --> C
    C --> E["Step Activation"]
    E --> F["Prediction 0 or 1"]
```

The perceptron is one of the foundational models for understanding classification and neural network learning.

---

# 5. 📜 HISTORICAL BACKGROUND

The perceptron is historically important in the development of artificial intelligence.

Frank Rosenblatt introduced the perceptron in the late 1950s.

His work helped establish early mathematical models of learning systems.

The perceptron demonstrated that a computational model could adjust parameters from examples to learn certain classification tasks.

However, early perceptrons had important limitations.

In particular, a single-layer perceptron cannot represent certain nonlinear classification problems, including XOR.

This limitation became an important part of the historical development of multilayer neural networks.

## Historical development

```mermaid
timeline
    title Development of Neural Network Ideas
    1943 : Early mathematical neuron models
    1958 : Rosenblatt's perceptron
    1960s : Research into perceptron capabilities
    1980s : Backpropagation gains renewed attention
    2000s : Growth of practical deep learning
    2010s : Major deep learning advances
    2020s : Large-scale Transformer and generative AI systems
```

The perceptron remains an important educational model because its learning rule is simple enough to understand mathematically.

---

# 6. 🏗️ PERCEPTRON ARCHITECTURE

A basic perceptron consists of:

1. Input features.
2. Trainable weights.
3. Bias.
4. Weighted-sum calculation.
5. Step activation function.
6. Binary prediction.

## Architecture diagram

```mermaid
flowchart TD
    A["Input x1"] --> C["Multiply by w1"]
    B["Input x2"] --> D["Multiply by w2"]

    C --> E["Add Contributions"]
    D --> E

    F["Bias b"] --> G["Weighted Sum z"]
    E --> G

    G --> H["Step Activation"]
    H --> I["Prediction 0 or 1"]
```

The mathematical model is:

\[
z=\sum_{i=1}^{n}x_iw_i+b
\]

The prediction is:

\[
\hat y=
\begin{cases}
1 & z>0\\
0 & z\leq0
\end{cases}
\]

Here:

- \(x_i\) represents an input.
- \(w_i\) represents a weight.
- \(b\) represents the bias.
- \(z\) represents the weighted sum.
- \(\hat y\) represents the predicted class.

We use the convention that a zero weighted sum produces class zero.

Other implementations can choose a different threshold convention.

---

# 7. 📊 UNDERSTANDING BINARY CLASSIFICATION

Classification is a machine learning task in which a model assigns an input to one of several categories.

Binary classification has exactly two possible classes.

Examples:

| Problem | Class 0 | Class 1 |
|---|---|---|
| Email classification | Not spam | Spam |
| Transaction classification | Normal | Suspicious |
| Image classification | No object | Object present |
| AND logic gate | False | True |
| OR logic gate | False | True |

A perceptron produces a prediction:

\[
\hat y\in\{0,1\}
\]

The correct answer is called the target:

\[
y\in\{0,1\}
\]

The learning algorithm compares these values.

---

# 8. 🧮 MATHEMATICAL FOUNDATION

Let's establish the complete perceptron equation.

For two input features:

\[
z=w_1x_1+w_2x_2+b
\]

The prediction function is:

\[
\hat y=
\begin{cases}
1 & z>0\\
0 & z\leq0
\end{cases}
\]

For multiple features:

\[
z=\sum_{i=1}^{n}w_ix_i+b
\]

Using vector notation:

\[
\boxed{z=W^TX+b}
\]

The predicted output is:

\[
\boxed{\hat y=H(W^TX+b)}
\]

Where \(H\) is the step activation function.

This equation is the mathematical foundation of a basic perceptron.

---

# 9. ⚖️ UNDERSTANDING WEIGHTS

Weights determine the contribution of individual input features to the weighted sum.

Consider:

\[
z=2x_1+3x_2+b
\]

The weights are:

\[
w_1=2
\]

\[
w_2=3
\]

If the inputs are:

\[
x_1=1,\quad x_2=2
\]

And:

\[
b=0
\]

Then:

\[
z=2(1)+3(2)
\]

\[
z=2+6
\]

\[
\boxed{z=8}
\]

The second input contributes six units to the weighted sum, while the first contributes two.

## Understanding positive and negative weights

A positive weight contributes positively when the input is positive.

A negative weight contributes negatively when the input is positive.

A weight determines how the model responds to changes in a feature, in combination with the other parameters and inputs.

---

# 10. ➕ UNDERSTANDING BIAS

Bias is an additional trainable parameter added to the weighted sum.

\[
z=W^TX+b
\]

It allows the decision boundary to shift independently of the input-weight contributions.

Consider:

\[
z=2x_1+3x_2+b
\]

If:

\[
b=-4
\]

Then:

\[
z=2x_1+3x_2-4
\]

If:

\[
x_1=1,\quad x_2=1
\]

Then:

\[
z=2+3-4
\]

\[
\boxed{z=1}
\]

The bias influences the resulting prediction.

## Geometric meaning

The bias shifts the decision boundary.

Without a bias, the boundary for a two-feature perceptron passes through the origin.

With a bias, the boundary can move away from the origin.

This is an important property for classification.

---

# 11. 🚦 THE STEP ACTIVATION FUNCTION

The perceptron uses a threshold-based step activation function.

Its mathematical definition is:

\[
H(z)=
\begin{cases}
1 & z>0\\
0 & z\leq0
\end{cases}
\]

This function converts the weighted sum into a binary prediction.

## Examples

| Weighted sum | Prediction |
|---:|---:|
| -5 | 0 |
| -2 | 0 |
| -0.5 | 0 |
| 0 | 0 |
| 0.5 | 1 |
| 2 | 1 |
| 5 | 1 |

## Step activation graph

```mermaid
xychart-beta
    title "Perceptron Step Activation"
    x-axis ["-5", "-4", "-3", "-2", "-1", "0", "1", "2", "3", "4", "5"]
    y-axis "Prediction" 0 --> 1
    line [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
```

The output changes abruptly at the threshold.

Unlike sigmoid, the step function does not produce intermediate probabilities.

It produces a class decision.

---

# 12. 📐 THE DECISION BOUNDARY

A decision boundary is the mathematical boundary that separates regions assigned to different predicted classes.

For a two-input perceptron:

\[
z=w_1x_1+w_2x_2+b
\]

The decision boundary occurs where:

\[
z=0
\]

Therefore:

\[
w_1x_1+w_2x_2+b=0
\]

This is the equation of a straight line in two dimensions.

## Rearranging the equation

Start with:

\[
w_1x_1+w_2x_2+b=0
\]

Move the other terms:

\[
w_2x_2=-w_1x_1-b
\]

Divide by \(w_2\), assuming \(w_2\neq0\):

\[
\boxed{x_2=-\frac{w_1}{w_2}x_1-\frac{b}{w_2}}
\]

This is the familiar straight-line equation:

\[
y=mx+c
\]

Where:

\[
m=-\frac{w_1}{w_2}
\]

And:

\[
c=-\frac{b}{w_2}
\]

Therefore:

- The weights influence the slope.
- The bias influences the intercept.

This is the geometric interpretation of a two-dimensional perceptron.

---

# 13. 📊 GEOMETRIC INTERPRETATION

Consider:

\[
z=x_1+x_2-1.5
\]

The decision boundary is:

\[
x_1+x_2-1.5=0
\]

Rearrange:

\[
x_2=1.5-x_1
\]

The line separates the two classification regions.

```mermaid
flowchart TD
    A["Input Point"] --> B["Calculate z = w1*x1 + w2*x2 + b"]
    B --> C{"Is z greater than zero?"}
    C -->|Yes| D["Class 1"]
    C -->|No| E["Class 0"]
```

## Example points

For:

\[
(x_1,x_2)=(1,1)
\]

\[
z=1+1-1.5=0.5
\]

Prediction:

\[
\hat y=1
\]

For:

\[
(x_1,x_2)=(0,0)
\]

\[
z=0+0-1.5=-1.5
\]

Prediction:

\[
\hat y=0
\]

The boundary determines which class receives each input.

---

# 14. 🔄 THE PERCEPTRON LEARNING RULE

Now we reach the most important part of this lesson.

A perceptron learns by comparing its prediction with the correct target.

The prediction is:

\[
\hat y
\]

The correct target is:

\[
y
\]

The error is:

\[
\boxed{error=y-\hat y}
\]

There are three possibilities.

| Target | Prediction | Error |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | -1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

When the prediction is correct, the error is zero.

When the prediction is incorrect, the perceptron adjusts its parameters.

## Learning workflow

```mermaid
flowchart TD
    A["Training Example"] --> B["Calculate Weighted Sum"]
    B --> C["Apply Step Function"]
    C --> D["Make Prediction"]
    D --> E["Compare with Target"]
    E --> F["Calculate Error"]
    F --> G{"Is Error Zero?"}
    G -->|Yes| H["Keep Parameters"]
    G -->|No| I["Update Weights and Bias"]
    I --> J["Next Training Example"]
    H --> J
```

This is the fundamental perceptron learning process.

---

# 15. 📐 DERIVING THE WEIGHT UPDATE EQUATION

The perceptron learning rule updates each weight using:

\[
\boxed{w_i^{new}=w_i^{old}+\eta(y-\hat y)x_i}
\]

Where:

- \(w_i^{new}\) is the updated weight.
- \(w_i^{old}\) is the previous weight.
- \(\eta\) is the learning rate.
- \(y\) is the correct target.
- \(\hat y\) is the prediction.
- \(x_i\) is the corresponding input.

Let's understand why.

## Step 1: Calculate the error

\[
e=y-\hat y
\]

## Step 2: Determine the input contribution

Each weight is associated with an input feature.

The contribution of the input is represented by:

\[
ex_i
\]

## Step 3: Scale the adjustment

The learning rate controls the size of the update:

\[
\eta ex_i
\]

## Step 4: Add the adjustment

The updated weight becomes:

\[
w_i^{new}=w_i^{old}+\eta ex_i
\]

Therefore:

\[
\boxed{w_i\leftarrow w_i+\eta(y-\hat y)x_i}
\]

The update is performed for every weight.

This is the perceptron learning rule.

---

# 16. ➕ DERIVING THE BIAS UPDATE EQUATION

The bias is also updated during learning.

Its update equation is:

\[
\boxed{b^{new}=b^{old}+\eta(y-\hat y)}
\]

Why does the bias update not contain an input feature?

Because bias is an independent additive parameter.

It is equivalent to including a constant input feature:

\[
x_0=1
\]

With:

\[
w_0=b
\]

The general update equation becomes:

\[
w_0^{new}=w_0^{old}+\eta e(1)
\]

Therefore:

\[
\boxed{b^{new}=b^{old}+\eta e}
\]

This is mathematically consistent with the ordinary weight update.

---

# 17. 🎚️ UNDERSTANDING THE LEARNING RATE

The learning rate determines the size of each parameter adjustment.

It is commonly represented by:

\[
\eta
\]

Examples:

\[
\eta=0.01
\]

\[
\eta=0.1
\]

\[
\eta=0.5
\]

## Small learning rate

A small learning rate produces smaller parameter updates.

This may require more updates to reach a suitable solution.

## Large learning rate

A larger learning rate produces larger parameter updates.

This can change the model parameters more quickly, but does not necessarily mean better learning.

## Comparison

| Learning rate | Update size |
|---:|---|
| 0.01 | Small |
| 0.1 | Moderate |
| 0.5 | Larger |
| 1.0 | Larger still |

The perceptron learning rule has a finite convergence guarantee for linearly separable training data under its standard assumptions and a positive fixed learning rate.

However, a larger learning rate does not automatically improve performance.

---

# 18. 🧮 COMPLETE NUMERICAL TRAINING EXAMPLE

Let's train a perceptron manually.

Suppose:

\[
X=[1,1]
\]

Target:

\[
y=1
\]

Initial weights:

\[
w_1=0.2
\]

\[
w_2=0.1
\]

Initial bias:

\[
b=-0.2
\]

Learning rate:

\[
\eta=0.5
\]

## Step 1: Calculate weighted sum

\[
z=(1)(0.2)+(1)(0.1)-0.2
\]

\[
z=0.2+0.1-0.2
\]

\[
\boxed{z=0.1}
\]

## Step 2: Apply the step function

Since:

\[
z>0
\]

Prediction:

\[
\hat y=1
\]

## Step 3: Calculate error

\[
e=y-\hat y
\]

\[
e=1-1
\]

\[
\boxed{e=0}
\]

The prediction is correct.

No parameter update is needed.

## Second example

Now suppose:

\[
X=[0,1]
\]

Target:

\[
y=0
\]

Using the same parameters:

\[
z=(0)(0.2)+(1)(0.1)-0.2
\]

\[
z=-0.1
\]

Prediction:

\[
\hat y=0
\]

Error:

\[
e=0-0=0
\]

Again, the prediction is correct.

## Third example: A mistake

Suppose:

\[
X=[1,0]
\]

Target:

\[
y=0
\]

Calculate:

\[
z=(1)(0.2)+(0)(0.1)-0.2
\]

\[
z=0
\]

Using our threshold convention:

\[
\hat y=0
\]

The prediction is correct, so no update occurs.

## Fourth example: An incorrect prediction

Suppose:

\[
X=[1,1]
\]

Target:

\[
y=0
\]

Initial parameters for this separate demonstration:

\[
w_1=0.2,\quad w_2=0.3,\quad b=0.1
\]

Calculate:

\[
z=0.2+0.3+0.1=0.6
\]

Prediction:

\[
\hat y=1
\]

Error:

\[
e=0-1=-1
\]

Update the first weight:

\[
w_1^{new}=0.2+0.5(-1)(1)
\]

\[
\boxed{w_1^{new}=-0.3}
\]

Update the second weight:

\[
w_2^{new}=0.3+0.5(-1)(1)
\]

\[
\boxed{w_2^{new}=-0.2}
\]

Update bias:

\[
b^{new}=0.1+0.5(-1)
\]

\[
\boxed{b^{new}=-0.4}
\]

The parameters have changed to reduce the weighted sum for this input.

This is learning through prediction errors.

---

# 19. 🔁 TRAINING EPOCHS

An epoch is one complete pass through the training dataset.

Suppose we have four training examples.

An epoch means processing all four examples once.

The perceptron may require multiple epochs to learn a classification task.

## Training structure

```mermaid
flowchart TD
    A["Start Epoch"] --> B["Read First Example"]
    B --> C["Calculate Prediction"]
    C --> D["Update Parameters if Incorrect"]
    D --> E["Read Next Example"]
    E --> F{"All Examples Processed?"}
    F -->|No| C
    F -->|Yes| G["Calculate Epoch Errors"]
    G --> H{"Stop Condition Met?"}
    H -->|No| A
    H -->|Yes| I["Training Finished"]
```

The training process may stop when:

- An epoch contains zero classification errors.
- A maximum number of epochs is reached.
- Another stopping criterion is satisfied.

A zero-error training epoch does not guarantee perfect performance on unseen data.

That requires separate evaluation.

---

# 20. 🔗 THE AND LOGIC GATE

The AND gate is a binary logical operation.

It produces one only when both inputs are one.

## Truth table

| Input 1 | Input 2 | Expected output |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

## Mathematical representation

\[
y=x_1\land x_2
\]

A possible perceptron is:

\[
z=x_1+x_2-1.5
\]

The prediction is:

\[
\hat y=H(z)
\]

Check each example.

For [0, 0]:

\[
z=0+0-1.5=-1.5
\]

Prediction:

\[
0
\]

For [0, 1]:

\[
z=0+1-1.5=-0.5
\]

Prediction:

\[
0
\]

For [1, 0]:

\[
z=1+0-1.5=-0.5
\]

Prediction:

\[
0
\]

For [1, 1]:

\[
z=1+1-1.5=0.5
\]

Prediction:

\[
1
\]

The perceptron correctly represents the AND gate.

---

# 21. 🔗 THE OR LOGIC GATE

The OR gate produces one when at least one input is one.

## Truth table

| Input 1 | Input 2 | Expected output |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

## Mathematical representation

\[
y=x_1\lor x_2
\]

A possible perceptron is:

\[
z=x_1+x_2-0.5
\]

Check the examples.

| Input | Weighted sum | Prediction |
|---|---:|---:|
| [0, 0] | -0.5 | 0 |
| [0, 1] | 0.5 | 1 |
| [1, 0] | 0.5 | 1 |
| [1, 1] | 1.5 | 1 |

The OR gate can be represented by a single perceptron.

---

# 22. 🔗 THE NAND LOGIC GATE

NAND means NOT AND.

It produces zero only when both inputs are one.

## Truth table

| Input 1 | Input 2 | Expected output |
|---:|---:|---:|
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

A possible perceptron is:

\[
z=-x_1-x_2+1.5
\]

Applying the step function produces the NAND truth table.

This demonstrates that negative weights can also produce useful classification boundaries.

---

# 23. 🔗 THE NOT LOGIC GATE

The NOT gate reverses a binary input.

| Input | Output |
|---:|---:|
| 0 | 1 |
| 1 | 0 |

A simple perceptron can represent NOT using:

\[
z=-x+0.5
\]

If:

\[
x=0
\]

Then:

\[
z=0.5
\]

Output:

\[
1
\]

If:

\[
x=1
\]

Then:

\[
z=-0.5
\]

Output:

\[
0
\]

This is a simple example of classification using a negative weight.

---

# 24. ❌ UNDERSTANDING XOR

XOR means exclusive OR.

It produces one when the two inputs are different.

## XOR truth table

| Input 1 | Input 2 | Expected output |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

The mathematical representation is:

\[
y=x_1\oplus x_2
\]

The XOR pattern is different from AND and OR.

Its positive examples are:

\[
(0,1)
\]

And:

\[
(1,0)
\]

Its negative examples are:

\[
(0,0)
\]

And:

\[
(1,1)
\]

A single straight decision boundary cannot separate these two classes.

This introduces the concept of linear separability.

---

# 25. 📐 WHY A SINGLE PERCEPTRON CANNOT LEARN XOR

Let's investigate this mathematically.

A single perceptron would require:

For [0, 0] to produce zero:

\[
b\leq0
\]

For [1, 0] to produce one:

\[
w_1+b>0
\]

For [0, 1] to produce one:

\[
w_2+b>0
\]

For [1, 1] to produce zero:

\[
w_1+w_2+b\leq0
\]

From the second and third conditions:

\[
w_1>-b
\]

\[
w_2>-b
\]

Adding:

\[
w_1+w_2>-2b
\]

Since:

\[
b\leq0
\]

It follows that:

\[
w_1+w_2+b>-b\geq0
\]

Therefore:

\[
w_1+w_2+b>0
\]

But the fourth condition requires:

\[
w_1+w_2+b\leq0
\]

This is a contradiction.

Therefore, no single linear perceptron can correctly classify all four XOR examples.

This is a mathematical limitation, not a Python programming error.

## XOR visualization

```mermaid
flowchart TD
    A["XOR Classification"] --> B["Class 0: [0,0] and [1,1]"]
    A --> C["Class 1: [0,1] and [1,0]"]
    B --> D["Two diagonally opposite points"]
    C --> E["Other two diagonal points"]
    D --> F["No single straight line separates both classes"]
    E --> F
    F --> G["Requires a nonlinear decision strategy"]
```

This limitation motivates the study of multilayer neural networks.

---

# 26. 📊 LINEAR SEPARABILITY

A dataset is linearly separable if a single linear decision boundary can separate its classes correctly.

In two dimensions, this boundary is a straight line.

In three dimensions, it is a plane.

In higher dimensions, it is called a hyperplane.

## Examples

| Problem | Linearly separable? |
|---|---|
| AND | Yes |
| OR | Yes |
| NAND | Yes |
| NOT | Yes |
| XOR | No |

## Linear boundary

For two input features:

\[
w_1x_1+w_2x_2+b=0
\]

This equation represents a line.

The perceptron learns parameters that define the boundary.

## Visual illustration

```mermaid
flowchart TD
    A["Classification Dataset"] --> B{"Can one linear boundary separate the classes?"}
    B -->|Yes| C["Single Perceptron Can Represent It"]
    B -->|No| D["A Single Perceptron Is Insufficient"]
    D --> E["Consider Multilayer Networks"]
```

---

# 27. 📚 THE PERCEPTRON CONVERGENCE THEOREM

The perceptron convergence theorem is an important result in machine learning.

It states that if a training dataset is linearly separable, the standard perceptron learning algorithm will converge to a separating solution after a finite number of updates, under the standard algorithmic assumptions.

Important conditions include:

- The training dataset is finite.
- The examples are linearly separable.
- The perceptron learning rule is applied correctly.
- A positive learning rate is used.
- Training examples are processed using the standard update procedure.

However, the theorem does not guarantee convergence for datasets that are not linearly separable.

This explains why a single perceptron cannot successfully learn XOR.

It also does not guarantee the best possible generalization to new data.

---

# 28. 🐍 PYTHON IMPLEMENTATION

Now we move to practical engineering.

We will implement a perceptron using Python.

File:

`04-PYTHON-CODE/lesson_02.py`

Our implementation will include:

- Initial weights.
- Initial bias.
- Learning rate.
- Weighted-sum calculation.
- Step activation.
- Error calculation.
- Parameter updates.
- Training epochs.
- Prediction.

## Step 1: Import NumPy

```python
import numpy as np
```

NumPy allows efficient numerical calculations.

## Step 2: Define the perceptron class

```python
class Perceptron:

    def __init__(self, learning_rate=0.1, epochs=100):

        self.learning_rate = learning_rate
        self.epochs = epochs

        self.weights = None
        self.bias = 0.0
        self.errors_per_epoch = []
```

## Step 3: Define the step function

```python
    def activation(self, z):

        return 1 if z > 0 else 0
```

## Step 4: Define prediction

```python
    def predict(self, inputs):

        z = np.dot(inputs, self.weights) + self.bias

        return self.activation(z)
```

## Step 5: Define training

```python
    def fit(self, X, y):

        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=int)

        if X.ndim != 2 or y.ndim != 1:
            raise ValueError("Invalid input dimensions")

        if len(X) != len(y):
            raise ValueError("X and y must have equal lengths")

        if not np.isin(y, [0, 1]).all():
            raise ValueError("Targets must be binary")

        self.weights = np.zeros(X.shape[1])
        self.bias = 0.0

        for epoch in range(self.epochs):

            errors = 0

            for inputs, target in zip(X, y):

                prediction = self.predict(inputs)

                error = target - prediction

                if error != 0:

                    self.weights += (
                        self.learning_rate * error * inputs
                    )

                    self.bias += self.learning_rate * error

                    errors += 1

            self.errors_per_epoch.append(errors)

            print(
                f"Epoch {epoch + 1}: "
                f"errors={errors}, "
                f"weights={self.weights}, "
                f"bias={self.bias:.2f}"
            )

            if errors == 0:

                print("Training converged!")

                break

        return self
```

## Step 6: Train the AND gate

```python
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

y = np.array([0, 0, 0, 1])

model = Perceptron(
    learning_rate=0.1,
    epochs=100
)

model.fit(X, y)
```

## Step 7: Display predictions

```python
print("\nFINAL PREDICTIONS")

for inputs in X:

    prediction = model.predict(inputs)

    print(
        f"Input: {inputs} | "
        f"Prediction: {prediction}"
    )
```

The final predictions should match:

```text
Input: [0 0] | Prediction: 0
Input: [0 1] | Prediction: 0
Input: [1 0] | Prediction: 0
Input: [1 1] | Prediction: 1
```

The exact number of epochs and final parameter values depend on the initialization, example order and learning rate.

---

# 29. 🔍 UNDERSTANDING THE PYTHON CLASS

Let's understand the important components.

## Constructor

```python
def __init__(self, learning_rate=0.1, epochs=100):
```

The constructor initializes the perceptron.

It stores the learning rate and maximum number of epochs.

## Activation

```python
def activation(self, z):
    return 1 if z > 0 else 0
```

This transforms the weighted sum into a binary prediction.

## Prediction

```python
z = np.dot(inputs, self.weights) + self.bias
```

This calculates:

\[
z=W^TX+b
\]

The activation function then generates the prediction.

## Error calculation

```python
error = target - prediction
```

This calculates:

\[
e=y-\hat y
\]

## Weight update

```python
self.weights += self.learning_rate * error * inputs
```

Mathematically:

\[
W\leftarrow W+\eta eX
\]

## Bias update

```python
self.bias += self.learning_rate * error
```

Mathematically:

\[
b\leftarrow b+\eta e
\]

Understanding these connections between code and mathematics is essential for becoming a machine learning engineer.

---

# 30. 📊 TRAINING A PERCEPTRON

Training means repeatedly presenting labelled examples to the model.

Consider the AND dataset.

```python
X = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]

y = [0, 0, 0, 1]
```

Each input has an associated target.

The perceptron processes the examples and adjusts its parameters whenever a prediction is incorrect.

The weights gradually move toward a solution that separates the training classes.

## Training process

```mermaid
flowchart TD
    A["Initialize Weights and Bias"] --> B["Select Training Example"]
    B --> C["Calculate Weighted Sum"]
    C --> D["Generate Prediction"]
    D --> E["Calculate Error"]
    E --> F{"Error = 0?"}
    F -->|No| G["Update Parameters"]
    F -->|Yes| H["Keep Parameters"]
    G --> I["Next Example"]
    H --> I
    I --> J{"End of Dataset?"}
    J -->|No| B
    J -->|Yes| K["Check Epoch Errors"]
    K --> L{"Zero Errors or Maximum Epochs?"}
    L -->|No| B
    L -->|Yes| M["End Training"]
```

---

# 31. 📈 EVALUATING PREDICTIONS

After training, we must evaluate the model.

We compare predicted values against the correct labels.

## Accuracy

Accuracy measures the proportion of correct predictions.

\[
Accuracy=
\frac{\text{Correct Predictions}}
{\text{Total Predictions}}
\]

For example, suppose the model correctly predicts 18 out of 20 examples.

\[
Accuracy=\frac{18}{20}
\]

\[
\boxed{Accuracy=0.9=90\%}
\]

## Important evaluation metrics

| Metric | Meaning |
|---|---|
| Accuracy | Overall proportion correct |
| Precision | Proportion of positive predictions that are correct |
| Recall | Proportion of actual positives detected |
| F1-score | Harmonic mean of precision and recall |

These metrics become particularly important in real-world classification systems where false positives and false negatives have different consequences.

---

# 32. 📊 VISUALIZING THE DECISION BOUNDARY

Visualization helps us understand how the perceptron separates classes.

For a two-dimensional problem, we can plot:

- Class 0 examples.
- Class 1 examples.
- The learned decision boundary.

The boundary equation is:

\[
x_2=-\frac{w_1x_1+b}{w_2}
\]

This expression assumes:

\[
w_2\neq0
\]

## Python visualization

```python
import numpy as np
import matplotlib.pyplot as plt

def plot_decision_boundary(model, X, y):

    X = np.asarray(X)
    y = np.asarray(y)

    plt.scatter(
        X[:, 0],
        X[:, 1],
        c=y,
        cmap="coolwarm",
        edgecolors="black"
    )

    x_values = np.linspace(-0.5, 1.5, 100)

    if abs(model.weights[1]) > 1e-12:

        y_values = (
            -model.weights[0] * x_values
            - model.bias
        ) / model.weights[1]

        plt.plot(
            x_values,
            y_values,
            label="Decision Boundary"
        )

    plt.xlabel("Input x1")
    plt.ylabel("Input x2")

    plt.title("Perceptron Decision Boundary")

    plt.legend()
    plt.grid(True)
    plt.show()
```

Call:

```python
plot_decision_boundary(model, X, y)
```

The graph illustrates how the learned weights and bias define the classification boundary.

---

# 33. 📉 VISUALIZING TRAINING ERRORS

We can also visualize the number of errors in each epoch.

This helps us understand the training process.

```python
import matplotlib.pyplot as plt

plt.plot(
    range(1, len(model.errors_per_epoch) + 1),
    model.errors_per_epoch,
    marker="o"
)

plt.xlabel("Epoch")

plt.ylabel("Classification Errors")

plt.title("Perceptron Training Errors")

plt.grid(True)

plt.show()
```

A successful training run on linearly separable data should eventually reach an epoch with zero classification errors.

The graph helps demonstrate how parameter updates affect the training process.

---

# 34. 🧪 LEARNING RATE EXPERIMENTS

Now investigate how the learning rate affects parameter updates.

Run separate experiments using:

```python
learning_rates = [0.01, 0.1, 0.5, 1.0]
```

For each learning rate:

1. Create a new perceptron.
2. Train it on the AND dataset.
3. Record the number of epochs.
4. Record final weights.
5. Record final bias.
6. Compare the results.

Questions:

- Which learning rate converges fastest in your experiment?
- Which produces the largest parameter changes?
- Do different learning rates produce different final parameters?
- Does a larger learning rate guarantee better performance?

Remember that convergence behavior also depends on data, initialization, example order and implementation details.

---

# 35. ⚖️ WEIGHT AND BIAS EXPERIMENTS

Investigate how initial parameters influence training.

## Experiment A: Different initial weights

```python
weights = [0.1, 0.2]
```

Compare with:

```python
weights = [-0.5, 0.8]
```

## Experiment B: Different bias

```python
bias = 0
```

Compare with:

```python
bias = -1
```

## Experiment C: Different data order

Shuffle the training examples and observe how the sequence of parameter updates changes.

A perceptron can converge to different valid separating solutions depending on its training path.

---

# 36. 📏 FEATURE SCALING

Feature scaling transforms numerical features to comparable ranges.

Consider:

\[
X_1=5000
\]

\[
X_2=0.5
\]

These features have very different numerical scales.

Large feature values can produce large contributions to the weighted sum and parameter updates.

A common scaling method is min-max normalization:

\[
x'=\frac{x-x_{min}}{x_{max}-x_{min}}
\]

This transforms values into the interval:

\[
[0,1]
\]

Another common method is standardization:

\[
z=\frac{x-\mu}{\sigma}
\]

Where:

- \(\mu\) is the feature mean.
- \(\sigma\) is the standard deviation.

Feature scaling is an important preprocessing technique in machine learning.

For proper evaluation, scaling parameters should be estimated from training data rather than using the entire dataset.

---

# 37. ⚠️ LIMITATIONS OF THE PERCEPTRON

A single-layer perceptron is an important learning model, but it has limitations.

## 1. Linear decision boundary

It can only represent a linear decision boundary.

## 2. XOR limitation

It cannot correctly represent XOR using a single perceptron.

## 3. Binary output

The basic step activation produces only two possible outputs.

## 4. No probability output

The ordinary perceptron does not directly produce calibrated probabilities.

## 5. Sensitivity to data characteristics

Feature scales, example order and parameter initialization can affect the training process.

## 6. Limited representational power

Complex nonlinear relationships require more sophisticated models.

These limitations motivate the development of multilayer neural networks.

---

# 38. 🧠 CONNECTION TO MODERN NEURAL NETWORKS

The perceptron provides important foundations for understanding larger neural network architectures.

The core ideas remain recognizable:

| Perceptron | Modern neural networks |
|---|---|
| Inputs | Input tensors |
| Weights | Trainable parameters |
| Bias | Trainable bias parameters |
| Weighted sum | Matrix multiplication |
| Activation | Nonlinear transformation |
| Prediction | Model output |
| Parameter updates | Optimization |

Modern neural networks usually use differentiable activation functions and gradient-based optimization rather than the original perceptron update rule.

The perceptron is therefore an educational foundation, not the complete training method used by modern deep learning models.

---

# 39. 🚀 CONNECTION TO DEEP LEARNING AND LLMS

Understanding the perceptron prepares us for more advanced AI engineering.

## Deep learning

Deep neural networks combine multiple layers of trainable transformations.

They use large collections of weights and biases.

## Transformers

Transformer architectures use matrix operations, attention mechanisms and feed-forward neural networks.

The mathematical ideas of inputs, weights and bias remain fundamental.

## Large Language Models

LLMs are trained neural network systems that learn statistical patterns from large collections of data.

Their training involves:

- Parameter initialization.
- Forward computation.
- Loss calculation.
- Backpropagation.
- Gradient-based optimization.
- Parameter updates.

These methods are considerably more sophisticated than the original perceptron learning rule.

## Connection diagram

```mermaid
flowchart TD
    A["Perceptron"] --> B["Linear Classification"]
    B --> C["Multilayer Neural Networks"]
    C --> D["Backpropagation"]
    D --> E["Deep Learning"]
    E --> F["Transformer Architectures"]
    F --> G["Large Language Models"]
    G --> H["Modern AI Engineering"]
```

The perceptron teaches us the basic idea that trainable parameters can be adjusted using examples.

That principle is central to modern machine learning.

---

# 40. 🧪 PRACTICAL EXERCISES

Complete the following exercises using Python.

## Exercise 1: Train the AND gate

Train a perceptron using:

```python
X = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]

y = [0, 0, 0, 1]
```

Verify every prediction.

## Exercise 2: Train the OR gate

Change the targets to:

```python
y = [0, 1, 1, 1]
```

Train the model again.

## Exercise 3: Train the NAND gate

Use:

```python
y = [1, 1, 1, 0]
```

Compare the learned weights with the AND model.

## Exercise 4: Train the NOT gate

Use a single input feature:

```python
X = [
    [0],
    [1]
]

y = [1, 0]
```

Modify your implementation to accept one input feature.

## Exercise 5: Experiment with XOR

Use:

```python
y = [0, 1, 1, 0]
```

Train the single-layer perceptron.

Observe whether it can reach zero training errors.

Explain the mathematical reason for the result.

## Exercise 6: Change the learning rate

Test:

```python
0.01
0.1
0.5
1.0
```

Record the training results.

## Exercise 7: Draw the decision boundary

Visualize the AND and OR classifiers.

Explain how their boundaries differ.

## Exercise 8: Modify initial parameters

Start with different weights and bias values.

Compare convergence behavior.

## Exercise 9: Implement accuracy

Write a function that calculates the percentage of correct predictions.

## Exercise 10: Document your experiments

Create a Markdown report explaining:

- The dataset.
- Initial parameters.
- Learning rate.
- Training epochs.
- Final parameters.
- Predictions.
- Decision-boundary graph.
- Your conclusions.

---

# 41. 🏆 ENGINEERING CHALLENGES

These exercises require deeper understanding.

## Challenge 1: Manual parameter update

Given:

\[
X=[1,0]
\]

\[
W=[0.2,0.3]
\]

\[
b=0.1
\]

\[
y=0
\]

\[
\eta=0.5
\]

Calculate:

1. Weighted sum.
2. Prediction.
3. Error.
4. Updated first weight.
5. Updated second weight.
6. Updated bias.

## Challenge 2: Derive the decision boundary

Given:

\[
z=2x_1+4x_2-8
\]

Derive the straight-line equation.

Calculate:

- Slope.
- Vertical intercept.
- Two points on the boundary.

## Challenge 3: Build a reusable classifier

Develop a perceptron class that supports:

- Any number of input features.
- Configurable learning rate.
- Configurable epochs.
- Training.
- Prediction.
- Accuracy calculation.
- Error tracking.

## Challenge 4: Investigate XOR

Explain why the XOR problem cannot be represented by one linear decision boundary.

Use both mathematics and a graph.

## Challenge 5: Compare classifiers

Train AND, OR and NAND classifiers.

Compare:

- Weights.
- Bias.
- Number of epochs.
- Predictions.
- Decision boundaries.

## Challenge 6: Research the convergence theorem

Explain under what conditions the perceptron learning algorithm converges.

Discuss why non-linearly separable datasets present a problem.

---

# 42. 🛠️ PROFESSIONAL MINI ENGINEERING PROJECT

# PROJECT: BUILD A GENERAL-PURPOSE PERCEPTRON CLASSIFIER

### Project objective

Build a reusable binary classification model from scratch using Python and NumPy.

Your classifier must be capable of learning simple linearly separable datasets.

## Required functionality

- Configurable learning rate.
- Configurable maximum epochs.
- Arbitrary number of input features.
- Weight initialization.
- Bias initialization.
- Weighted-sum calculation.
- Step activation.
- Prediction.
- Error tracking.
- Training.
- Accuracy calculation.

## Suggested directory structure

```text
MONTH-07-NEURAL-NETWORKS/
│
├── 01-LESSONS/
│   ├── lesson_01.md
│   └── lesson_02.md
│
├── 04-PYTHON-CODE/
│   ├── lesson_01.py
│   └── lesson_02.py
│
├── 05-EXERCISES/
│   ├── exercise_01_and.py
│   ├── exercise_02_or.py
│   ├── exercise_03_nand.py
│   └── exercise_04_xor.py
│
├── 06-PRACTICAL-PROJECTS/
│   └── perceptron-classifier/
│       ├── perceptron.py
│       ├── train.py
│       ├── evaluate.py
│       └── README.md
│
└── 09-RESOURCES/
    ├── decision-boundary.png
    ├── training-errors.png
    └── perceptron-architecture.png
```

## Expected deliverables

1. Working perceptron implementation.
2. Successful AND classification.
3. Successful OR classification.
4. Successful NAND classification.
5. XOR limitation demonstration.
6. Training error graph.
7. Decision-boundary graph.
8. Written mathematical explanation.
9. Project documentation.

## Professional extension

After completing the project, investigate how a multilayer network could represent XOR.

This will prepare you for the next stage of neural network engineering.

---

# 43. 📝 KNOWLEDGE ASSESSMENT

## Beginner level

1. What is a perceptron?
2. Who introduced the perceptron?
3. What is binary classification?
4. What is a weighted sum?
5. What is the purpose of bias?
6. What is the step activation function?
7. What is a prediction?
8. What is a target?
9. What is an epoch?
10. What is a learning rate?

## Intermediate level

11. Derive the perceptron equation.
12. Explain the perceptron learning rule.
13. Derive the weight update equation.
14. Derive the bias update equation.
15. Explain how weights influence a decision boundary.
16. Explain how bias changes the boundary.
17. Calculate a parameter update manually.
18. Explain linear separability.
19. Why can AND be represented by a single perceptron?
20. Why can XOR not be represented by a single perceptron?

## Advanced level

21. State the conditions of the perceptron convergence theorem.
22. Explain the effect of feature scaling.
23. Explain why training order can influence the learned parameters.
24. Explain the difference between the perceptron learning rule and gradient-based optimization.
25. Explain how multilayer networks overcome the XOR limitation.
26. Connect perceptron concepts to modern deep learning.
27. Describe how trainable parameters are updated in an LLM.
28. Explain why a perceptron is not a complete modern neural network training system.

---

# 44. ✅ LESSON 02 COMPLETION CHECKLIST

### Theoretical knowledge

- [ ] Understand perceptron architecture.
- [ ] Explain binary classification.
- [ ] Understand weights.
- [ ] Understand bias.
- [ ] Explain step activation.
- [ ] Understand decision boundaries.
- [ ] Understand linear separability.
- [ ] Explain the XOR limitation.

### Mathematical knowledge

- [ ] Derive the perceptron equation.
- [ ] Calculate weighted sums.
- [ ] Derive the weight update rule.
- [ ] Derive the bias update rule.
- [ ] Calculate parameter updates manually.
- [ ] Understand the convergence theorem.

### Python programming

- [ ] Implement a perceptron class.
- [ ] Train an AND classifier.
- [ ] Train an OR classifier.
- [ ] Train a NAND classifier.
- [ ] Implement the NOT classifier.
- [ ] Test XOR.
- [ ] Calculate classification accuracy.
- [ ] Visualize the decision boundary.
- [ ] Visualize training errors.

### Engineering development

- [ ] Complete the mini project.
- [ ] Document the mathematical calculations.
- [ ] Save the generated graphs.
- [ ] Complete the practical exercises.
- [ ] Complete the knowledge assessment.
- [ ] Verify all expected outputs.

---

# 45. 🚀 NEXT LESSON — ACTIVATION FUNCTIONS AND THEIR MATHEMATICAL PROPERTIES

In Lesson 03, we will explore activation functions in much greater depth.

We will investigate:

1. Why neural networks require nonlinear activation functions.
2. Step activation.
3. Sigmoid.
4. Tanh.
5. ReLU.
6. Leaky ReLU.
7. ELU.
8. GELU.
9. SiLU and Swish.
10. Softplus.
11. Mish.
12. Softmax.
13. Mathematical derivatives.
14. Activation saturation.
15. Vanishing gradients.
16. Activation function graphs.
17. Python implementations.
18. Numerical comparisons.
19. Activation selection in deep neural networks.
20. Applications in Transformers and LLMs.

```mermaid
flowchart TD
    A["Lesson 01: Artificial Neurons"] --> B["Lesson 02: Perceptrons"]
    B --> C["Lesson 03: Activation Functions"]
    C --> D["Lesson 04: Forward Propagation"]
    D --> E["Lesson 05: Loss Functions"]
    E --> F["Lesson 06: Backpropagation"]
    F --> G["Lesson 07: Gradient Descent"]
    G --> H["Advanced Neural Network Engineering"]
```

---

<div align="center">

# 🧠 LESSON 02 COMPLETED

## PERCEPTRONS AND THE FOUNDATIONS OF LEARNING

**UNDERSTAND THE MODEL. MASTER THE MATHEMATICS. BUILD THE CLASSIFIER.**

![Python](https://img.shields.io/badge/POWERED%20BY-PYTHON-3776AB?style=for-the-badge&logo=python)
![AI](https://img.shields.io/badge/FOCUS-NEURAL%20NETWORKS-8B5CF6?style=for-the-badge)
![Learning](https://img.shields.io/badge/PROGRAMME-14%20MONTHS-16A34A?style=for-the-badge)

*Every powerful learning system starts with understanding how learning works.*

</div>