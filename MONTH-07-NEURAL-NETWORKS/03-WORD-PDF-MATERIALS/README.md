# 🧠 MONTH 07 — NEURAL NETWORKS
# WORD & PDF ENGINEERING MATERIALS LIBRARY

<p align="center">

![Neural Networks](https://img.shields.io/badge/AI-NEURAL_NETWORKS-0078D4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Study Materials](https://img.shields.io/badge/STUDY-MATERIALS-00A86B?style=for-the-badge)
![Formats](https://img.shields.io/badge/WORD%20%7C%20PDF-DOCUMENTATION-red?style=for-the-badge)

**AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME**

*From mathematical foundations to deep learning architectures, practical implementation and modern artificial intelligence.*

</p>

---

# 📖 1. ABOUT THIS DIRECTORY

Welcome to the **Month 07 Neural Networks — Word and PDF Engineering Materials Library**.

This directory is a structured educational documentation centre designed to support the theoretical, mathematical and practical study of artificial neural networks.

Neural networks are among the most important technologies in modern artificial intelligence. They provide the foundations for deep learning, computer vision, natural language processing, speech recognition, recommendation systems, generative AI and large language models.

Understanding neural networks requires more than knowing how to execute Python code. An AI engineer must understand the mathematical operations behind a model, how information moves through its architecture, how parameters are optimized and how performance is evaluated.

That is the purpose of this library.

We have organized the learning materials into six major study packages, each available in Microsoft Word and PDF formats.

The Word documents support further editing, annotation and personal study.

The PDF documents provide convenient reading, printing, revision and long-term reference.

Our goal is to build a complete learning environment that connects mathematical theory with practical AI engineering.

---

# 🎯 2. LEARNING OBJECTIVES

After studying the materials in this directory, you should be able to:

1. Explain artificial neurons and neural network architectures.
2. Understand inputs, weights, biases and activation functions.
3. Perform mathematical calculations used in neural networks.
4. Understand vectors, matrices, tensors and matrix multiplication.
5. Explain derivatives, partial derivatives and gradients.
6. Describe forward propagation and backpropagation.
7. Understand gradient descent and optimization algorithms.
8. Compare different activation functions.
9. Explain CNNs, RNNs, LSTMs, GRUs and Transformers.
10. Implement basic neural network operations using Python.
11. Understand how neural networks contribute to LLMs and generative AI.
12. Develop the mathematical and programming foundations required for advanced deep learning.

---

# 🗂️ 3. COMPLETE DOCUMENT LIBRARY

The library contains six major educational packages.

| No. | Study package | Main subject |
|---|---|---|
| 01 | Complete Study Guide | Neural network fundamentals |
| 02 | Mathematical Derivations | Linear algebra and calculus |
| 03 | Activation Functions | Nonlinear transformations |
| 04 | Backpropagation | Learning and optimization |
| 05 | Deep Learning Architectures | CNN, RNN, LSTM, GRU, Transformers |
| 06 | Practical Workbook | Python laboratories and experiments |

Each package is available in two formats:

- `.docx` — Editable Microsoft Word document.
- `.pdf` — Portable document for reading and printing.

The directory also contains a `graphics/` folder with educational visualizations.

---

# 📘 4. DOCUMENT 01 — NEURAL NETWORKS COMPLETE STUDY GUIDE

**File:** `01_Neural_Networks_Complete_Study_Guide`

This is the main introductory reference for understanding artificial neural networks.

It introduces the fundamental concepts that explain how artificial neurons receive information, process numerical inputs and produce outputs.

### Topics covered

- Introduction to artificial neural networks.
- Biological versus artificial neurons.
- Inputs and features.
- Weights and biases.
- Weighted sums.
- Activation functions.
- Neural network layers.
- Forward propagation.
- Neural network applications.

### Understanding an artificial neuron

An artificial neuron combines numerical inputs with trainable weights and a bias.

The weighted sum is:

\[
z=\sum_{i=1}^{n}x_iw_i+b
\]

The activation function transforms this value:

\[
a=f(z)
\]

Where:

- \(x_i\) represents an input feature.
- \(w_i\) represents its corresponding weight.
- \(b\) represents the bias.
- \(z\) represents the weighted sum.
- \(f\) represents the activation function.
- \(a\) represents the output.

### Neural neuron architecture

```mermaid
flowchart LR
    A[Input Features] --> B[Multiply by Weights]
    B --> C[Add Bias]
    C --> D[Weighted Sum]
    D --> E[Activation Function]
    E --> F[Neuron Output]
```

### Why this document matters

Before learning deep learning frameworks, you must understand what happens inside a neural network.

This document establishes the foundation for all subsequent mathematical and practical work.

---

# 📐 5. DOCUMENT 02 — MATHEMATICAL DERIVATIONS AND LINEAR ALGEBRA

**File:** `02_Mathematical_Derivations_and_Linear_Algebra`

Mathematics is the language of neural network engineering.

A deep learning model performs numerical operations repeatedly across multiple layers. Understanding these operations allows engineers to understand how models calculate predictions and update their parameters.

### Topics covered

- Scalars and vectors.
- Matrices and tensors.
- Dot products.
- Matrix multiplication.
- Linear transformations.
- Derivatives.
- Partial derivatives.
- Gradients.
- The chain rule.
- Gradient descent.

### Example: Dot product

Consider:

\[
x=[2,3]
\]

\[
w=[4,5]
\]

The dot product is:

\[
x\cdot w=(2\times4)+(3\times5)
\]

\[
=8+15
\]

\[
\boxed{23}
\]

This operation is fundamental to neural network calculations.

### Matrix representation

A neural network layer can be represented as:

\[
Z=XW+b
\]

Then:

\[
A=f(Z)
\]

Here, matrix multiplication allows a network to process many features and examples efficiently.

### Derivatives and learning

Consider:

\[
f(x)=x^2
\]

Its derivative is:

\[
f'(x)=2x
\]

At \(x=3\):

\[
f'(3)=6
\]

Derivatives help determine how sensitive a model's loss is to changes in its parameters.

### Chain rule

The chain rule allows gradients to move through successive mathematical operations.

\[
\frac{dy}{dx}
=
\frac{dy}{du}
\times
\frac{du}{dx}
\]

This is one of the central mathematical foundations of backpropagation.

### Why this document matters

Without linear algebra and calculus, neural network training can appear like a mysterious process.

This document explains the mathematical operations behind the learning process.

---

# ⚡ 6. DOCUMENT 03 — ACTIVATION FUNCTIONS ENGINEERING REFERENCE

**File:** `03_Activation_Functions_Engineering_Reference`

Activation functions introduce nonlinear transformations into neural networks.

Without nonlinear activation functions, stacking multiple linear layers would still produce an overall linear transformation.

Nonlinearity enables neural networks to learn more complex relationships.

### Activation functions covered

| Function | Mathematical expression | Main characteristic |
|---|---|---|
| Sigmoid | \(1/(1+e^{-x})\) | Output between 0 and 1 |
| Tanh | \(\tanh(x)\) | Output between -1 and 1 |
| ReLU | \(\max(0,x)\) | Simple positive activation |
| Leaky ReLU | \(\max(\alpha x,x)\) | Small negative slope |
| GELU | \(x\Phi(x)\) | Smooth nonlinear activation |
| SiLU | \(x\sigma(x)\) | Smooth sigmoid gating |
| Softmax | Normalized exponentials | Probability distribution |

### Visual comparison

The following graph is generated automatically by our Python document generator.

![Activation Functions Graph](graphics/activation_functions.png)

### Understanding sigmoid

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

Its derivative is:

\[
\sigma'(x)=\sigma(x)(1-\sigma(x))
\]

Sigmoid is useful for binary classification outputs, although its saturation can cause vanishing gradients in deep networks.

### Understanding ReLU

\[
ReLU(x)=\max(0,x)
\]

ReLU is computationally simple and widely used in hidden layers.

### Understanding Softmax

For a vector of scores:

\[
softmax(z_i)=
\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

Softmax converts scores into normalized values that sum to one.

### Why this document matters

Choosing and understanding activation functions is important when designing neural network architectures.

Different architectures may use different activation functions depending on their objectives.

---

# 🔄 7. DOCUMENT 04 — BACKPROPAGATION AND GRADIENT DESCENT

**File:** `04_Backpropagation_and_Gradient_Descent`

This document explains how neural networks learn from training data.

A network produces predictions, compares them with expected targets, calculates a loss and adjusts its parameters.

The learning process repeats until the model achieves an acceptable training objective.

### Training workflow

```mermaid
flowchart TD
    A[Training Dataset] --> B[Forward Propagation]
    B --> C[Model Prediction]
    C --> D[Calculate Loss]
    D --> E[Backpropagation]
    E --> F[Calculate Gradients]
    F --> G[Update Parameters]
    G --> H{Training Complete?}
    H -->|No| B
    H -->|Yes| I[Trained Model]
```

### Understanding loss

A simple squared-error loss for one example is:

\[
L=\frac{1}{2}(\hat y-y)^2
\]

Where:

- \(\hat y\) is the prediction.
- \(y\) is the target.
- \(L\) is the loss.

The loss measures the difference between predictions and expected results.

### Gradient descent

The parameter update is:

\[
w_{new}=w_{old}-\eta\frac{\partial L}{\partial w}
\]

Where \(\eta\) is the learning rate.

The learning rate controls the size of each parameter update.

### Training visualization

![Training Loss Graph](graphics/training_loss.png)

This graph is an illustrative exponential loss curve, not a measurement from a trained model.

It demonstrates how loss can decrease as training progresses.

### Important concepts

- Forward propagation.
- Backpropagation.
- Loss functions.
- Gradients.
- Learning rates.
- Gradient descent.
- Vanishing gradients.
- Exploding gradients.
- Overfitting and generalization.

### Why this document matters

Backpropagation and optimization are central to understanding how modern neural networks learn.

This knowledge is essential before studying advanced deep learning frameworks.

---

# 🏗️ 8. DOCUMENT 05 — DEEP LEARNING ARCHITECTURES

**File:** `05_Deep_Learning_Architectures`

This document introduces major neural network architectures and explains how they are used in different AI applications.

### Architectures covered

**1. Artificial Neural Networks (ANNs)**

Fully connected networks that process numerical features through interconnected layers.

**2. Convolutional Neural Networks (CNNs)**

CNNs use convolutional filters to identify spatial patterns in images.

Applications include:

- Image classification.
- Object detection.
- Medical image analysis.
- Computer vision.

**3. Recurrent Neural Networks (RNNs)**

RNNs process sequential information while maintaining a hidden state.

They are useful for understanding sequential modelling.

**4. Long Short-Term Memory Networks (LSTMs)**

LSTMs use gates to regulate information flow and help model longer-term dependencies.

**5. Gated Recurrent Units (GRUs)**

GRUs provide a gated recurrent architecture with fewer gates than standard LSTMs.

**6. Transformers**

Transformers use attention mechanisms to model relationships between tokens.

The scaled dot-product attention equation is:

\[
Attention(Q,K,V)=
softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

Where:

- \(Q\) represents queries.
- \(K\) represents keys.
- \(V\) represents values.
- \(d_k\) represents the key dimension.

### Neural network architecture visualization

![Neural Network Architecture](graphics/network_architecture.png)

### Architecture learning roadmap

```mermaid
flowchart TD
    A[Artificial Neural Networks] --> B[Deep Neural Networks]
    B --> C[CNN Architectures]
    B --> D[Recurrent Networks]
    D --> E[LSTM and GRU]
    B --> F[Transformers]
    F --> G[Large Language Models]
    F --> H[Multimodal AI]
```

### Why this document matters

Understanding architecture choices helps AI engineers identify appropriate models for different tasks.

It also prepares learners for advanced subjects such as Transformer engineering, LLM development and generative AI.

---

# 💻 9. DOCUMENT 06 — NEURAL NETWORKS PRACTICAL WORKBOOK

**File:** `06_Neural_Networks_Practical_Workbook`

The practical workbook connects mathematical theory with executable Python experiments.

The objective is to develop practical programming skills and understand how neural network operations work in real implementations.

### Practical laboratory areas

1. Artificial neuron implementation.
2. Activation function experiments.
3. Matrix calculations.
4. PyTorch neural network implementation.
5. Gradient descent experiments.
6. Model experimentation and reporting.
7. Final practical assessment.

### Example: Artificial neuron using Python

```python
import math

inputs = [0.8, 0.4, 0.9]
weights = [0.5, 0.3, 0.7]
bias = 0.2

z = sum(
    x * w
    for x, w in zip(inputs, weights)
) + bias

output = 1 / (1 + math.exp(-z))

print("Weighted sum:", z)
print("Neuron output:", output)
```

Expected weighted sum:

```text
1.35
```

This experiment demonstrates the mathematical operations performed by a basic artificial neuron.

### PyTorch example

```python
import torch
import torch.nn as nn

class Network(nn.Module):

    def __init__(self):
        super().__init__()

        self.layers = nn.Sequential(
            nn.Linear(4, 8),
            nn.ReLU(),
            nn.Linear(8, 2)
        )

    def forward(self, x):
        return self.layers(x)

model = Network()

sample = torch.randn(3, 4)

print(model(sample))
```

This example defines a small fully connected neural network using PyTorch.

### Why this document matters

An AI engineer must be able to translate mathematical ideas into working software.

The practical workbook develops this ability through experiments, implementation and analysis.

---

# 🤖 10. CONNECTION TO MODERN ARTIFICIAL INTELLIGENCE

Neural networks are not isolated academic concepts. They form the foundations of many modern AI technologies.

Understanding these connections helps learners see why Month 07 is an important stage in the 14-month engineering programme.

## 10.1 Machine Learning

Neural networks are machine learning models that learn patterns from training data.

They can perform:

- Classification.
- Regression.
- Pattern recognition.
- Prediction.
- Representation learning.

## 10.2 Deep Learning

Deep learning uses neural networks with multiple processing layers.

These architectures can learn increasingly complex representations from data.

## 10.3 Large Language Models

Modern LLMs commonly use Transformer architectures.

Neural networks process token representations and attention operations to learn statistical patterns in language.

Examples of important LLM engineering topics include:

- Tokenization.
- Embeddings.
- Self-attention.
- Transformer blocks.
- Pretraining.
- Fine-tuning.
- Inference.

## 10.4 Retrieval-Augmented Generation

RAG combines information retrieval with generative models.

Neural networks contribute to semantic embeddings, which represent text as numerical vectors.

These vectors can be compared to identify semantically relevant information.

```mermaid
flowchart TD
    A[User Question] --> B[Embedding Model]
    B --> C[Vector Search]
    D[Knowledge Documents] --> E[Document Embeddings]
    E --> C
    C --> F[Retrieved Context]
    F --> G[LLM]
    G --> H[Generated Answer]
```

## 10.5 AI Deployment

Trained neural networks can be deployed through software applications and APIs.

A typical production workflow includes:

1. Data preparation.
2. Model training.
3. Model evaluation.
4. Model serialization.
5. API development.
6. Deployment.
7. Monitoring and maintenance.

These topics connect Month 07 to the later LLM Engineering, RAG Engineering, AI Agents and Production MLOps months.

---

# 📊 11. WHY WE HAVE BOTH WORD AND PDF FORMATS

Both formats serve different educational and engineering purposes.

| Feature | Word (.docx) | PDF (.pdf) |
|---|---|---|
| Editing | Yes | Limited |
| Personal annotations | Yes | Supported by PDF readers |
| Printing | Yes | Yes |
| Sharing | Yes | Yes |
| Layout preservation | May vary | Generally consistent |
| Further customization | High | Limited |

### Word documents

Use Word when you want to:

- Add personal explanations.
- Insert additional diagrams.
- Modify examples.
- Write research notes.
- Expand exercises.
- Customize the study materials.

### PDF documents

Use PDF when you want to:

- Read the materials consistently.
- Print the study guides.
- Share learning resources.
- Maintain a fixed reference copy.
- Review material without accidentally changing the source.

---

# 🛠️ 12. HOW THE DOCUMENT LIBRARY WAS GENERATED

The library was generated using Python automation.

Instead of manually creating every document, we developed a Python-based document generation workflow.

### Technologies used

| Technology | Purpose |
|---|---|
| Python 3.14 | Automation |
| python-docx | Word document creation |
| ReportLab | PDF creation |
| Matplotlib | Graph generation |
| NumPy | Numerical calculations |
| Pillow | Image processing |

### Generation architecture

```mermaid
flowchart TD
    A[Python Generator] --> B[Educational Content]
    A --> C[Mathematical Examples]
    A --> D[Graph Generation]
    B --> E[Word Document Generator]
    C --> E
    D --> E
    B --> F[PDF Generator]
    C --> F
    D --> F
    E --> G[DOCX Files]
    F --> H[PDF Files]
    G --> I[Verification]
    H --> I
    I --> J[Completed Materials Library]
```

### Graphics directory

The `graphics/` folder contains:

| Image | Description |
|---|---|
| `activation_functions.png` | Activation function comparison |
| `training_loss.png` | Illustrative training loss |
| `network_architecture.png` | Fully connected network structure |

The graphs are generated using Matplotlib and embedded in the Word and PDF materials.

---

# 📚 13. RECOMMENDED STUDY WORKFLOW

Do not attempt to memorize every mathematical equation immediately.

Use a structured learning process.

| Stage | Activity |
|---|---|
| 1 | Read the Complete Study Guide |
| 2 | Study Mathematical Derivations |
| 3 | Understand Activation Functions |
| 4 | Learn Backpropagation |
| 5 | Compare Deep Learning Architectures |
| 6 | Execute Practical Python Experiments |
| 7 | Complete exercises |
| 8 | Record findings and observations |

### Suggested weekly approach

**Day 1:** Neural network fundamentals.

**Day 2:** Linear algebra and mathematical operations.

**Day 3:** Activation functions and their derivatives.

**Day 4:** Backpropagation and optimization.

**Day 5:** CNN, RNN, LSTM, GRU and Transformers.

**Day 6:** Python implementation and experiments.

**Day 7:** Revision, assessment and documentation.

The schedule is flexible. Spend more time on concepts that require additional practice.

---

# 🧪 14. ENGINEERING PRACTICAL COMPETENCIES

By completing this library, you should have developed familiarity with the following engineering activities.

- [ ] Implement an artificial neuron.
- [ ] Calculate weighted sums.
- [ ] Perform matrix multiplication.
- [ ] Explain activation functions.
- [ ] Calculate simple derivatives.
- [ ] Understand partial derivatives.
- [ ] Explain the chain rule.
- [ ] Describe forward propagation.
- [ ] Explain backpropagation.
- [ ] Implement gradient descent.
- [ ] Understand neural network architecture.
- [ ] Build a small PyTorch model.
- [ ] Interpret a training loss graph.
- [ ] Explain the connection between Transformers and LLMs.
- [ ] Understand neural embeddings and their role in RAG.

---

# 🔍 15. DOCUMENT QUALITY AND VERIFICATION

The automated generation process completed successfully.

The verified execution report recorded:

| Verification item | Result |
|---|---:|
| Word documents generated | 6 |
| PDF documents generated | 6 |
| README documentation | 1 |
| Generation errors | 0 |
| Main educational graphics | 3 |

**Generation status: SUCCESSFUL.**

The verification confirms that the generator created all twelve document files and the README.

The existence of a generated file does not automatically guarantee that every mathematical explanation or practical example has been independently validated. Learners should verify calculations and execute the examples as part of their study.

---

# 🚀 16. CONNECTION TO THE 14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Month 07 represents an important transition from foundational machine learning concepts into neural network engineering.

The knowledge developed here prepares learners for more advanced areas.

| Programme month | Subject | Connection |
|---|---|---|
| Month 05 | Machine Learning | Learning foundations |
| Month 06 | Advanced Machine Learning | Advanced models |
| Month 07 | Neural Networks | Deep learning foundations |
| Month 08 | PyTorch and Transformers | Modern neural architectures |
| Month 09 | LLM Engineering | Large language models |
| Month 10 | RAG Engineering | Retrieval and generation |
| Month 11 | AI Agents | Intelligent workflows |
| Month 12 | AI Systems Engineering | Integrated systems |
| Month 13 | Production MLOps | Deployment and monitoring |
| Month 14 | Final Capstone | Complete engineering project |

The exact learning sequence should follow the main programme curriculum.

Our objective is not simply to learn individual technologies, but to understand how they connect to form complete AI systems.

---

# 🏆 17. FINAL LEARNING MISSION

The purpose of this library is to develop the knowledge and practical confidence required to understand neural networks as an AI engineer.

A strong engineer should be able to explain:

- What a model is doing.
- Why a particular architecture is being used.
- How mathematical operations influence its predictions.
- How its parameters are trained.
- How its performance is evaluated.
- How it can become part of a larger AI application.

Learning neural networks is a continuous process of mathematical reasoning, experimentation, implementation and evaluation.

Do not focus only on completing the documents. Focus on understanding the concepts and applying them through Python.

**Read. Calculate. Implement. Experiment. Evaluate. Improve.**

---

<p align="center">

## 🧠 MONTH 07 — NEURAL NETWORKS

**Building the mathematical and engineering foundations of modern AI.**

![AI Engineering](https://img.shields.io/badge/AI%20SYSTEMS-ENGINEERING-blue?style=for-the-badge)

*From artificial neurons to modern deep learning architectures.*

**NEXT MILESTONE: Advanced Neural Network Engineering and Transformer Systems.**

</p>

---

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 07 — Neural Networks  
**Directory:** `03-WORD-PDF-MATERIALS`  
**Documentation type:** Technical Study Library  
**Primary language:** Python  
**Document formats:** DOCX and PDF

