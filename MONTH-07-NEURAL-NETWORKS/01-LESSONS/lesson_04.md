# 🧠 DAY 04 — BACKPROPAGATION & GRADIENT DESCENT

<div align="center">

# DEEP LEARNING ENGINEERING

### Understanding How Artificial Neural Networks Learn

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Deep Learning](https://img.shields.io/badge/Deep%20Learning-Neural%20Networks-purple?style=for-the-badge)
![Day](https://img.shields.io/badge/DAY-04-2563EB?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-IN%20PROGRESS-16A34A?style=for-the-badge)

**LEARN · UNDERSTAND · IMPLEMENT · EXPERIMENT · VISUALIZE · BUILD**

*From mathematical foundations to training intelligent neural networks.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Introduction
2. Learning Objectives
3. What Does Learning Mean?
4. Artificial Neural Network Architecture
5. Forward Propagation
6. Understanding Weights and Biases
7. Loss Functions
8. Mean Squared Error
9. Gradient Descent
10. Understanding Derivatives
11. Backpropagation
12. The Chain Rule
13. Weight Updates
14. Learning Rate
15. The XOR Problem
16. Building a Neural Network with NumPy
17. Understanding the Python Implementation
18. Training and Optimization
19. Visualizing Training Loss
20. Gradient Descent Visualization
21. Common Training Problems
22. Applications in Artificial Intelligence
23. Applications in Machine Learning
24. Applications in Deep Learning
25. Applications in Large Language Models
26. Applications in Computer Vision
27. Applications in RAG Systems
28. Practical Experiments
29. Exercises
30. Knowledge Assessment
31. Key Takeaways
32. Learning Resources
33. Completion Checklist
34. Next Learning Stage

---

# 1. INTRODUCTION

Welcome to Day 04 of the 14-Month AI Systems Engineering Programme.

Today we explore one of the most important concepts in artificial intelligence:

**HOW DO NEURAL NETWORKS LEARN?**

A neural network does not automatically know the correct answer when it receives information.

It starts with parameters called weights and biases.

During training, the network:

- Receives input data.
- Produces predictions.
- Compares predictions against correct answers.
- Calculates prediction errors.
- Computes gradients.
- Adjusts weights and biases.
- Repeats the process until performance improves.

Two fundamental mechanisms make this possible:

1. Forward propagation.
2. Backpropagation.

Gradient descent helps update the network parameters using the calculated gradients.

These techniques form the foundation of modern deep learning.

---

# 2. LEARNING OBJECTIVES

By the end of this lesson, we should understand:

- What neural network training means.
- How forward propagation works.
- How weights influence predictions.
- How biases affect neuron outputs.
- What loss functions measure.
- How Mean Squared Error works.
- What derivatives represent.
- What gradients are.
- How gradient descent works.
- How backpropagation calculates gradients.
- How the chain rule connects derivatives.
- How learning rates affect training.
- How a neural network learns the XOR problem.
- How to implement a neural network using NumPy.
- How to visualize training loss.
- How optimization supports modern AI systems.

---

# 3. WHAT DOES LEARNING MEAN?

Machine learning is the process of enabling computers to identify patterns in data and improve their predictions through experience.

In supervised learning, a model receives examples containing inputs and expected outputs.

Example:

| Input | Expected output |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |
| 3 | 9 |
| 4 | 16 |

The model attempts to learn the relationship:

\[
y=x^2
\]

Initially, its predictions may be inaccurate.

Training helps it adjust its internal parameters.

## The learning cycle

```mermaid
flowchart TD
    A["Input Training Data"] --> B["Forward Propagation"]
    B --> C["Generate Prediction"]
    C --> D["Calculate Loss"]
    D --> E["Backpropagation"]
    E --> F["Calculate Gradients"]
    F --> G["Gradient Descent"]
    G --> H["Update Weights"]
    H --> I{"Training Complete?"}
    I -->|No| B
    I -->|Yes| J["Trained Neural Network"]
```

This cycle is repeated across many training iterations.

---

# 4. ARTIFICIAL NEURAL NETWORK ARCHITECTURE

An artificial neural network consists of interconnected artificial neurons.

The main components include:

1. Input layer.
2. Hidden layer.
3. Output layer.

## Architecture diagram

```mermaid
flowchart LR
    subgraph INPUT["INPUT LAYER"]
        A1["Input 1"]
        A2["Input 2"]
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

    B1 --> C1
    B2 --> C1
    B3 --> C1
```

Each neuron receives information, calculates a weighted sum, applies an activation function and passes information forward.

## Components

| Component | Function |
|---|---|
| Input layer | Receives information |
| Weights | Control connection strengths |
| Biases | Shift neuron calculations |
| Hidden layers | Learn intermediate patterns |
| Activation functions | Introduce nonlinearity |
| Output layer | Produces predictions |

---

# 5. FORWARD PROPAGATION

Forward propagation is the process through which information travels from the input layer towards the output layer.

The network calculates predictions using its current weights and biases.

## Mathematical representation

For a neuron:

\[
z=wx+b
\]

Where:

- \(x\) = input.
- \(w\) = weight.
- \(b\) = bias.
- \(z\) = weighted sum.

An activation function transforms the weighted sum:

\[
a=f(z)
\]

For a sigmoid activation:

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

## Example

Suppose:

\[
x=2
\]

\[
w=0.5
\]

\[
b=0.2
\]

Then:

\[
z=(2\times0.5)+0.2
\]

\[
z=1.2
\]

Applying sigmoid:

\[
a=\sigma(1.2)
\]

\[
a\approx0.7685
\]

The neuron produces approximately 0.7685.

## Forward propagation diagram

```mermaid
flowchart TD
    A["Input x = 2"] --> B["Multiply by weight"]
    B --> C["Add bias"]
    C --> D["Calculate z = wx + b"]
    D --> E["Apply sigmoid"]
    E --> F["Output = 0.7685"]
```

---

# 6. UNDERSTANDING WEIGHTS AND BIASES

Weights and biases are trainable parameters.

They determine how the neural network responds to incoming information.

## Weights

A weight controls the influence of an input on a neuron.

For example:

\[
z=w_1x_1+w_2x_2
\]

If a weight is large and positive, its corresponding input can have a stronger positive influence.

If it is negative, the input contributes in the opposite direction.

## Biases

A bias provides an additional adjustable value.

\[
z=wx+b
\]

Without a bias, the neuron has less flexibility in positioning its activation function.

## Practical example

Suppose:

- Input 1 = 0.8
- Input 2 = 0.4
- Weight 1 = 0.5
- Weight 2 = 0.3
- Bias = 0.2

Then:

\[
z=(0.8\times0.5)+(0.4\times0.3)+0.2
\]

\[
z=0.72
\]

The network then applies its activation function.

---

# 7. LOSS FUNCTIONS

A loss function measures how different a model's predictions are from the expected outputs.

The objective of training is to minimize the selected loss function.

For example:

Expected answer:

\[
y=1
\]

Predicted answer:

\[
\hat y=0.7
\]

The prediction error is:

\[
e=y-\hat y
\]

\[
e=1-0.7=0.3
\]

The loss function converts prediction errors into a numerical measure.

## Common loss functions

| Loss function | Typical application |
|---|---|
| Mean Squared Error | Regression |
| Mean Absolute Error | Regression |
| Binary Cross-Entropy | Binary classification |
| Categorical Cross-Entropy | Multiclass classification |
| Sparse Categorical Cross-Entropy | Integer-labelled multiclass classification |

## Important distinction

A loss function measures performance on particular training examples.

An evaluation metric measures a selected aspect of model performance.

They are related but are not always the same.

---

# 8. MEAN SQUARED ERROR

Mean Squared Error is commonly used for regression tasks.

Formula:

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

Where:

- \(n\) = number of observations.
- \(y_i\) = actual value.
- \(\hat y_i\) = predicted value.

## Example

Actual values:

\[
y=[2,4,6]
\]

Predictions:

\[
\hat y=[1,5,5]
\]

Squared errors:

\[
(2-1)^2=1
\]

\[
(4-5)^2=1
\]

\[
(6-5)^2=1
\]

Therefore:

\[
MSE=\frac{1+1+1}{3}
\]

\[
MSE=1
\]

## Python demonstration

```python
import numpy as np

actual = np.array([2, 4, 6])
predicted = np.array([1, 5, 5])

mse = np.mean((actual - predicted) ** 2)

print("Mean Squared Error:", mse)
```

---

# 9. GRADIENT DESCENT

Gradient descent is an optimization algorithm used to minimize a function by updating parameters in the direction opposite to the gradient.

In neural networks, it helps find parameter values that reduce the loss.

## Mathematical formula

\[
w_{new}=w_{old}-\eta\frac{\partial L}{\partial w}
\]

Where:

- \(w\) = weight.
- \(\eta\) = learning rate.
- \(L\) = loss.
- \(\frac{\partial L}{\partial w}\) = gradient.

The same principle applies to biases.

\[
b_{new}=b_{old}-\eta\frac{\partial L}{\partial b}
\]

## Understanding the optimization process

```mermaid
flowchart TD
    A["Initialize Parameters"] --> B["Calculate Loss"]
    B --> C["Calculate Gradient"]
    C --> D["Choose Update Direction"]
    D --> E["Update Parameters"]
    E --> F["Calculate New Loss"]
    F --> G{"Loss Acceptable?"}
    G -->|No| B
    G -->|Yes| H["Finish Optimization"]
```

## Visual intuition

Imagine standing on a mountain and trying to reach the lowest point in a valley.

Gradient descent estimates the direction of steepest increase.

It moves in the opposite direction to reduce the function value.

This process is repeated until the model reaches a suitable solution.

---

# 10. UNDERSTANDING DERIVATIVES

A derivative measures how quickly a mathematical function changes relative to its input.

In machine learning, derivatives help determine how changing a parameter affects the loss.

Consider:

\[
f(x)=x^2
\]

Its derivative is:

\[
f'(x)=2x
\]

At:

\[
x=3
\]

The derivative becomes:

\[
f'(3)=6
\]

This tells us the local rate of change at that point.

## Why derivatives matter

Neural networks contain many adjustable parameters.

Derivatives allow us to calculate how each parameter influences the final loss.

This information makes efficient training possible.

---

# 11. BACKPROPAGATION

Backpropagation is an algorithm for calculating gradients of a neural network's loss with respect to its parameters.

It works backwards through the network using the chain rule.

The gradients are subsequently used by an optimizer to update the parameters.

## Forward versus backward propagation

| Forward propagation | Backpropagation |
|---|---|
| Moves information forward | Computes gradients backwards |
| Calculates predictions | Calculates parameter gradients |
| Uses weights and biases | Uses derivatives |
| Produces network outputs | Produces optimization information |

## Backpropagation diagram

```mermaid
flowchart LR
    A["Input"] --> B["Hidden Layer"]
    B --> C["Output Layer"]
    C --> D["Prediction"]
    D --> E["Loss"]
    E --> F["Output Gradients"]
    F --> G["Hidden Gradients"]
    G --> H["Weight Gradients"]
```

Backpropagation does not itself mean that weights are updated. It computes the gradients that an optimizer can use.

---

# 12. THE CHAIN RULE

The chain rule is one of the mathematical foundations of backpropagation.

It allows us to differentiate a function that depends on another function.

Suppose:

\[
y=f(g(x))
\]

Then:

\[
\frac{dy}{dx}
=
\frac{dy}{dg}
\times
\frac{dg}{dx}
\]

In a neural network, the output depends on intermediate calculations.

The chain rule allows gradients to travel backwards through those calculations.

## Simple example

Let:

\[
u=2x
\]

\[
y=u^2
\]

Then:

\[
\frac{dy}{du}=2u
\]

And:

\[
\frac{du}{dx}=2
\]

Therefore:

\[
\frac{dy}{dx}=2u\times2
\]

\[
\frac{dy}{dx}=4u
\]

Since \(u=2x\):

\[
\frac{dy}{dx}=8x
\]

This is the same principle used when computing gradients across multiple neural network layers.

---

# 13. WEIGHT UPDATES

Once gradients have been calculated, an optimizer can update the network parameters.

The basic gradient descent update is:

\[
w=w-\eta\frac{\partial L}{\partial w}
\]

Example:

Initial weight:

\[
w=0.5
\]

Learning rate:

\[
\eta=0.1
\]

Gradient:

\[
\frac{\partial L}{\partial w}=0.4
\]

New weight:

\[
w=0.5-(0.1\times0.4)
\]

\[
w=0.46
\]

The parameter has been adjusted in the direction that locally reduces the loss.

---

# 14. LEARNING RATE

The learning rate controls the size of parameter updates during optimization.

It is one of the important training hyperparameters.

## Learning rate comparison

| Learning rate | Possible behavior |
|---|---|
| Very small | Slow convergence |
| Moderate | Stable progress |
| Too large | Overshooting |
| Extremely large | Training may diverge |

## Learning rate visualization

```mermaid
flowchart TD
    A["Choose Learning Rate"] --> B{"Is it appropriate?"}
    B -->|Too Small| C["Slow Learning"]
    B -->|Appropriate| D["Stable Optimization"]
    B -->|Too Large| E["Overshooting or Divergence"]
```

A good learning rate depends on the model, dataset, optimizer and loss landscape.

---

# 15. THE XOR PROBLEM

The XOR problem is a classic neural network learning experiment.

XOR stands for Exclusive OR.

It produces 1 when its two binary inputs are different and 0 when they are the same.

## XOR truth table

| Input A | Input B | Output |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

## Why is XOR important?

A single linear decision boundary cannot correctly separate the XOR outputs.

A network with a suitable hidden layer and nonlinear activation functions can learn this relationship.

## XOR visualization

```mermaid
flowchart TD
    A["Input A"] --> C["Hidden Neurons"]
    B["Input B"] --> C
    C --> D["Nonlinear Transformations"]
    D --> E["Output Neuron"]
    E --> F["XOR Prediction"]
```

## Training objective

The network should learn:

```text
[0, 0] -> 0
[0, 1] -> 1
[1, 0] -> 1
[1, 1] -> 0
```

This experiment demonstrates why hidden layers and nonlinear activation functions are important.

---

# 16. BUILDING A NEURAL NETWORK WITH NUMPY

For this lesson, we implement a small neural network using NumPy.

The network contains:

- Two input neurons.
- Four hidden neurons.
- One output neuron.
- Sigmoid activation.
- Mean Squared Error.
- Backpropagation.
- Gradient descent.

## Architecture

```mermaid
flowchart TD
    A["Input 1"] --> B["Hidden Layer: 4 Neurons"]
    C["Input 2"] --> B
    B --> D["Output Layer: 1 Neuron"]
    D --> E["Prediction"]
    E --> F["Calculate Loss"]
    F --> G["Backpropagation"]
    G --> H["Update Weights"]
```

## Python implementation

The complete implementation is stored separately:

`04-PYTHON-CODE/lesson_04.py`

The code performs the following operations:

1. Creates XOR training data.
2. Initializes weights and biases.
3. Performs forward propagation.
4. Calculates Mean Squared Error.
5. Calculates output-layer gradients.
6. Calculates hidden-layer gradients.
7. Updates weights.
8. Updates biases.
9. Repeats training for multiple epochs.
10. Evaluates final predictions.

---

# 17. UNDERSTANDING THE PYTHON IMPLEMENTATION

## NumPy

NumPy provides numerical arrays and mathematical operations.

Example:

```python
import numpy as np

weights = np.array([0.5, 0.3, 0.7])
inputs = np.array([0.8, 0.4, 0.9])

result = np.dot(weights, inputs)

print(result)
```

## Matrix multiplication

For a neural network:

\[
Z=XW+b
\]

This operation calculates the weighted input to a layer.

NumPy makes matrix operations efficient.

## Activation function

```python
def sigmoid(x):
    return 1 / (1 + np.exp(-x))
```

## Loss calculation

```python
def mse_loss(actual, predicted):
    return np.mean((actual - predicted) ** 2)
```

## Weight optimization

```python
weights -= learning_rate * gradients
```

These operations form the foundation of our training implementation.

---

# 18. TRAINING AND OPTIMIZATION

Training is the repeated process of calculating predictions, measuring errors and updating model parameters.

An epoch is one complete pass through the training dataset.

## Training cycle

```mermaid
flowchart TD
    A["Start Epoch"] --> B["Read Training Data"]
    B --> C["Forward Propagation"]
    C --> D["Calculate Predictions"]
    D --> E["Calculate Loss"]
    E --> F["Backpropagation"]
    F --> G["Calculate Gradients"]
    G --> H["Update Parameters"]
    H --> I["Next Epoch"]
    I --> B
```

## Important terminology

| Term | Meaning |
|---|---|
| Epoch | One complete pass through training data |
| Batch | A group of training examples |
| Iteration | One optimizer update step |
| Gradient | Derivative of the loss |
| Parameter | Trainable weight or bias |
| Hyperparameter | Training configuration |
| Convergence | Approaching a stable solution |

---

# 19. VISUALIZING TRAINING LOSS

A loss curve helps us understand how a model's training objective changes over time.

When training works effectively, the loss often decreases.

However, a decreasing training loss alone does not prove that the model generalizes well to unseen data.

## Example loss curve

```mermaid
xychart-beta
    title "Illustrative Neural Network Training Loss"
    x-axis ["0", "1", "2", "3", "4", "5", "6"]
    y-axis "Loss" 0 --> 1
    line [0.95, 0.78, 0.59, 0.42, 0.27, 0.15, 0.07]
```

*Illustrative data only, not measured results from the Python implementation.*

## What should we observe?

- Initial loss.
- Changes in loss.
- Training stability.
- Whether loss decreases.
- Whether optimization stops improving.

## Generated Python graph

The Python implementation generates:

`day04_training_loss.png`

The graph illustrates the loss recorded during training.

---

# 20. GRADIENT DESCENT VISUALIZATION

Consider the simple function:

\[
L(w)=(w-2)^2
\]

Its derivative is:

\[
\frac{dL}{dw}=2(w-2)
\]

The minimum occurs at:

\[
w=2
\]

## Optimization graph

```mermaid
xychart-beta
    title "Gradient Descent: Example Loss Function"
    x-axis ["-2", "-1", "0", "1", "2", "3", "4", "5", "6"]
    y-axis "Loss" 0 --> 65
    line [16, 9, 4, 1, 0, 1, 4, 9, 16]
```

The graph demonstrates a simple mathematical loss landscape.

Gradient descent attempts to move parameters towards lower loss values.

---

# 21. COMMON TRAINING PROBLEMS

Training neural networks can involve several challenges.

## 21.1 Overfitting

Overfitting happens when a model learns the training data too specifically and performs poorly on unseen data.

Possible solutions:

- Regularization.
- Dropout.
- Data augmentation.
- Early stopping.
- More representative training data.

## 21.2 Underfitting

Underfitting occurs when a model fails to learn important patterns.

Possible solutions:

- Increase model capacity.
- Train longer when appropriate.
- Improve features.
- Adjust optimization settings.

## 21.3 Unstable optimization

Large updates may cause loss to fluctuate or diverge.

Possible solutions:

- Adjust learning rate.
- Use appropriate optimizers.
- Normalize input data.
- Monitor gradient magnitudes.

## 21.4 Vanishing gradients

Gradients can become extremely small as they propagate through deep networks.

This can make early layers difficult to train.

We will study this in greater detail in the next lessons.

## 21.5 Exploding gradients

Gradients can also become excessively large.

This may cause unstable parameter updates.

Gradient clipping is one technique used to control large gradients.

---

# 22. APPLICATIONS IN ARTIFICIAL INTELLIGENCE

Backpropagation and gradient-based optimization support many AI applications.

Examples include:

- Image recognition.
- Speech recognition.
- Natural language processing.
- Recommendation systems.
- Fraud detection.
- Predictive analytics.
- Autonomous systems.
- Intelligent assistants.

Neural network training allows systems to learn patterns from examples instead of relying exclusively on manually written rules.

---

# 23. APPLICATIONS IN MACHINE LEARNING

Machine learning models use optimization to learn relationships from data.

Examples:

**Classification**

Predicting whether an email is spam.

**Regression**

Predicting house prices.

**Recommendation**

Estimating which products a user might find relevant.

**Anomaly detection**

Identifying unusual patterns in transactions or system activity.

Not every machine learning algorithm uses neural-network backpropagation. Traditional algorithms such as decision trees use different training procedures.

---

# 24. APPLICATIONS IN DEEP LEARNING

Deep learning uses neural networks with multiple layers to learn complex representations.

Examples include:

- Convolutional Neural Networks.
- Recurrent Neural Networks.
- Transformers.
- Autoencoders.
- Generative models.

Backpropagation allows these networks to calculate gradients across their computational layers.

Gradient-based optimizers then use these gradients to improve trainable parameters.

---

# 25. APPLICATIONS IN LARGE LANGUAGE MODELS

Large Language Models use neural networks, particularly transformer architectures.

During pretraining, models learn statistical patterns in language by optimizing an objective based on training examples.

The general process involves:

1. Tokenizing text.
2. Creating token representations.
3. Processing information through transformer layers.
4. Producing predictions.
5. Calculating training loss.
6. Computing gradients through backpropagation.
7. Updating model parameters.

## Simplified LLM training architecture

```mermaid
flowchart TD
    A["Training Text"] --> B["Tokenizer"]
    B --> C["Token IDs"]
    C --> D["Embedding Layer"]
    D --> E["Transformer Layers"]
    E --> F["Language Model Output"]
    F --> G["Training Loss"]
    G --> H["Backpropagation"]
    H --> I["Optimizer"]
    I --> J["Updated Parameters"]
```

This is a simplified representation of model training.

Modern LLM training involves additional engineering, distributed computing, data preparation, optimization and evaluation.

---

# 26. APPLICATIONS IN COMPUTER VISION

Computer vision systems use neural networks to interpret images and videos.

Applications include:

- Object detection.
- Image classification.
- Facial recognition.
- Medical image analysis.
- Image segmentation.
- Industrial inspection.

Convolutional Neural Networks are one important neural-network architecture used in computer vision.

Backpropagation helps train their filters and other parameters.

---

# 27. APPLICATIONS IN RAG SYSTEMS

Retrieval-Augmented Generation combines information retrieval with language generation.

A typical RAG system includes:

1. Document ingestion.
2. Text extraction.
3. Chunking.
4. Embedding generation.
5. Vector storage.
6. Similarity search.
7. Context retrieval.
8. LLM generation.

## RAG architecture

```mermaid
flowchart TD
    A["Documents"] --> B["Text Extraction"]
    B --> C["Chunking"]
    C --> D["Embedding Model"]
    D --> E["Vector Database"]
    F["User Question"] --> G["Query Embedding"]
    G --> H["Similarity Search"]
    E --> H
    H --> I["Retrieved Context"]
    I --> J["LLM"]
    J --> K["Grounded Response"]
```

An important distinction:

Backpropagation is not normally performed during every RAG retrieval request.

However, neural networks used to create embeddings and generate language are generally trained using gradient-based optimization.

RAG combines trained models with retrieval infrastructure.

---

# 28. PRACTICAL EXPERIMENTS

Use the Day 04 Python implementation to perform the following experiments.

## Experiment 1: Learning rate

Change the learning rate.

Compare:

- 0.01
- 0.1
- 0.5
- 1.0

Observe how training loss changes.

## Experiment 2: Number of epochs

Compare:

- 100 epochs.
- 1,000 epochs.
- 5,000 epochs.
- 10,000 epochs.

Record the final training loss.

## Experiment 3: Hidden neurons

Try different hidden layer sizes:

- 2 neurons.
- 4 neurons.
- 8 neurons.
- 16 neurons.

Observe how model capacity affects the XOR experiment.

## Experiment 4: Initial weights

Change the random initialization.

Observe how different initial parameters influence training.

## Experiment 5: Activation functions

Experiment with alternative activation functions.

Compare their behavior and understand how they affect learning.

---

# 29. EXERCISES

Complete the following exercises.

### Beginner

1. Define forward propagation.
2. Define backpropagation.
3. Explain weights.
4. Explain biases.
5. What is a loss function?
6. What is gradient descent?
7. Define an epoch.
8. Explain learning rate.

### Intermediate

9. Calculate a weighted sum manually.
10. Calculate Mean Squared Error.
11. Explain the chain rule.
12. Explain why derivatives are important.
13. Explain how weights are updated.
14. Explain why XOR requires nonlinear decision boundaries.

### Advanced

15. Implement a two-layer neural network.
16. Train it on XOR.
17. Experiment with different learning rates.
18. Plot training loss.
19. Compare activation functions.
20. Investigate gradient magnitudes during training.

---

# 30. KNOWLEDGE ASSESSMENT

Test your understanding.

**Question 1:** What is the primary purpose of forward propagation?

A. Update weights  
B. Calculate predictions  
C. Delete training data  
D. Stop optimization

**Question 2:** What does backpropagation calculate?

A. Gradients  
B. Image dimensions  
C. File sizes  
D. Database records

**Question 3:** Which algorithm uses gradients to update parameters?

A. Sorting  
B. Searching  
C. Gradient descent  
D. File compression

**Question 4:** What does the learning rate control?

A. Number of input features  
B. Size of parameter updates  
C. Dataset file size  
D. Number of classes

**Question 5:** Why is the XOR problem important?

A. It demonstrates nonlinear learning requirements  
B. It demonstrates file handling  
C. It demonstrates database indexing  
D. It demonstrates image compression

**Question 6:** Which mathematical rule is central to backpropagation?

A. Pythagorean theorem  
B. Chain rule  
C. Product sorting  
D. Binary search

**Question 7:** What does MSE measure?

A. Average squared prediction error  
B. Training file size  
C. Number of network layers  
D. Learning rate

**Question 8:** What happens when the learning rate is excessively large?

A. Training is always faster and better  
B. Optimization may become unstable  
C. The dataset becomes larger  
D. All gradients become zero

---

# 31. KEY TAKEAWAYS

Today we learned that neural networks improve their predictions through mathematical optimization.

The most important concepts are:

| Concept | What we learned |
|---|---|
| Forward propagation | Calculates predictions |
| Loss function | Measures prediction error |
| Derivatives | Measure rates of change |
| Gradients | Describe parameter sensitivity |
| Backpropagation | Calculates gradients |
| Gradient descent | Updates trainable parameters |
| Learning rate | Controls update size |
| XOR | Demonstrates nonlinear learning |

The central lesson:

**Neural networks learn by calculating errors, computing gradients and adjusting their parameters.**

---

# 32. LEARNING RESOURCES

Explore the following resources to strengthen your understanding.

- [3Blue1Brown — Neural Networks](https://www.3blue1brown.com/topics/neural-networks)
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [NumPy Documentation](https://numpy.org/doc/)
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [Deep Learning Book](https://www.deeplearningbook.org/)
- [Stanford CS231n](https://cs231n.github.io/)

---

# 33. COMPLETION CHECKLIST

Track your progress.

- [ ] Understand forward propagation.
- [ ] Understand weights and biases.
- [ ] Understand loss functions.
- [ ] Calculate Mean Squared Error.
- [ ] Understand derivatives.
- [ ] Understand gradients.
- [ ] Understand gradient descent.
- [ ] Understand backpropagation.
- [ ] Understand the chain rule.
- [ ] Understand learning rates.
- [ ] Understand the XOR problem.
- [ ] Run `lesson_04.py`.
- [ ] Examine the training loss graph.
- [ ] Complete practical experiments.
- [ ] Answer the knowledge assessment.

---

# 34. NEXT LEARNING STAGE

## DAY 05 — VANISHING AND EXPLODING GRADIENTS

Our next lesson explores two major challenges in training deep neural networks.

Topics:

- Vanishing gradients.
- Exploding gradients.
- Gradient flow.
- Deep network optimization.
- Sigmoid saturation.
- Tanh saturation.
- Weight initialization.
- Xavier initialization.
- He initialization.
- Gradient clipping.
- ReLU and alternative activations.
- Practical Python experiments.
- Gradient visualization.

```mermaid
flowchart TD
    A["Day 04: Backpropagation"] --> B["Day 05: Gradient Problems"]
    B --> C["Day 06: Weight Initialization"]
    C --> D["Day 07: Optimization Techniques"]
    D --> E["Deeper Neural Networks"]
```

---

<div align="center">

# 🚀 DAY 04 COMPLETED

### AI SYSTEMS ENGINEERING — MONTH 07

**LEARN · UNDERSTAND · CODE · EXPERIMENT · BUILD**

*Every gradient is a step towards a better-trained model.*

![Python](https://img.shields.io/badge/POWERED%20BY-PYTHON-3776AB?style=for-the-badge&logo=python)
![Learning](https://img.shields.io/badge/LEARNING-NEVER%20STOPS-16A34A?style=for-the-badge)

</div>