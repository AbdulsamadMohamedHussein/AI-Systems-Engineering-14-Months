# 06 - DEEP LEARNING ARCHITECTURES

## 1. Introduction

A neural network architecture describes how
computational layers are organized and connected.

Different architectures are suitable for different
types of information and tasks.

## 2. Artificial neural networks

An ANN commonly contains:

- Input layer.
- Hidden layers.
- Output layer.

```mermaid
flowchart LR
 A[Input layer] --> B[Hidden layer 1]
 B --> C[Hidden layer 2]
 C --> D[Output layer]
```

## 3. Fully connected networks

Every neuron in one layer connects to every
neuron in the next layer.

Common applications:
- Tabular classification.
- Regression.
- General function approximation.

## 4. Convolutional neural networks

CNNs use convolutional filters to identify
spatial patterns.

Important components:

- Convolution.
- Activation.
- Pooling.
- Fully connected layers.

```mermaid
flowchart LR
 A[Image] --> B[Convolution]
 B --> C[ReLU]
 C --> D[Pooling]
 D --> E[Feature maps]
 E --> F[Classifier]
```

Applications:
- Image classification.
- Object detection.
- Medical imaging.
- Computer vision.

## 5. Recurrent neural networks

RNNs process sequential information.

A recurrent state can be represented as:

\[
h_t=f(W_xx_t+W_hh_{t-1}+b)
\]

Where:
- x = current input.
- h = hidden state.
- t = time step.

Applications:
- Sequential modelling.
- Time-series analysis.
- Language processing.

## 6. LSTM

Long Short-Term Memory networks use gates
to manage information across time steps.

Main components:

- Forget gate.
- Input gate.
- Candidate cell state.
- Output gate.

LSTMs were developed to improve the handling
of long-range dependencies compared with
traditional recurrent networks.

## 7. GRU

Gated Recurrent Units use update and reset gates.

They have a different and generally simpler
gating structure than LSTMs.

## 8. Transformers

Transformers rely on attention mechanisms
rather than recurrence as their central
sequence-processing mechanism.

Core components:

- Token embeddings.
- Positional information.
- Self-attention.
- Feed-forward networks.
- Residual connections.
- Normalization.

```mermaid
flowchart TD
 A[Input tokens] --> B[Embeddings]
 B --> C[Positional information]
 C --> D[Self-attention]
 D --> E[Feed-forward network]
 E --> F[Output representations]
```

## 9. Attention

Scaled dot-product attention:

\[
Attention(Q,K,V)=
Softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

Where:
- Q = queries.
- K = keys.
- V = values.
- dk = key dimension.

## 10. Transfer learning

Transfer learning uses representations learned
by an existing model for another task.

Common workflow:

1. Select a pretrained model.
2. Replace or adapt the output head.
3. Freeze selected layers if appropriate.
4. Train on the target dataset.
5. Fine-tune where appropriate.
6. Evaluate on held-out data.

## 11. Architecture comparison

| Architecture | Typical strength |
|---|---|
| ANN | Structured numerical data |
| CNN | Spatial patterns |
| RNN | Sequential data |
| LSTM | Gated sequence modelling |
| GRU | Gated sequence modelling |
| Transformer | Attention-based sequence modelling |

No architecture is automatically best for every problem.

## 12. Practical exercises

1. Draw a three-layer ANN.
2. Explain a convolutional filter.
3. Describe an RNN hidden state.
4. Compare LSTM and GRU.
5. Explain self-attention.
6. Calculate a small attention example.
7. Explain transfer learning.

## 13. Key takeaway

Architecture determines how information
is represented and processed.