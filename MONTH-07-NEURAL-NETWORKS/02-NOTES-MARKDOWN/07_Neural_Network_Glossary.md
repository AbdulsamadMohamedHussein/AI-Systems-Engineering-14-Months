# 07 - NEURAL NETWORK ENGINEERING GLOSSARY

| Term | Explanation |
|---|---|
| Artificial neuron | Computational unit that transforms inputs |
| ANN | Artificial neural network |
| Activation | Transformation applied to a neuron output |
| Bias | Trainable additive parameter |
| Batch | Group of training examples |
| Batch size | Number of examples in one batch |
| Backpropagation | Algorithm for calculating gradients |
| CNN | Convolutional neural network |
| Computational graph | Representation of operations and dependencies |
| Convergence | Approach toward a stable optimization solution |
| Data augmentation | Transformations that create varied training examples |
| Deep learning | Learning with multilayer neural networks |
| Dropout | Regularization technique that disables selected units during training |
| Epoch | One complete pass through the training dataset |
| Embedding | Dense vector representation |
| Feature | Input variable |
| Fine-tuning | Further training of a pretrained model |
| Forward propagation | Calculation from input to output |
| Generalization | Performance on unseen data |
| GELU | Gaussian Error Linear Unit |
| Gradient | Vector of parameter derivatives |
| Gradient descent | Optimization using gradients |
| Hidden layer | Internal neural network layer |
| Hyperparameter | Configuration value chosen outside ordinary parameter learning |
| Inference | Using a trained model to generate predictions |
| Initialization | Setting initial parameter values |
| Learning rate | Step-size control in optimization |
| LSTM | Long Short-Term Memory |
| Loss | Numerical measure of prediction error |
| Mini-batch | Small subset of training examples |
| Model | Learned computational mapping |
| Momentum | Optimizer technique using gradient history |
| Neuron | Computational unit |
| Optimizer | Algorithm for updating parameters |
| Overfitting | Poor generalization after learning training-specific patterns |
| Parameter | Trainable model value |
| Perceptron | Basic linear binary classifier |
| Pooling | Operation that reduces spatial dimensions |
| Regularization | Methods that discourage unwanted complexity |
| ReLU | Rectified Linear Unit |
| RNN | Recurrent neural network |
| Softmax | Function producing normalized class scores |
| Tensor | Multidimensional numerical array |
| Token | Unit of text processing |
| Transformer | Attention-based neural architecture |
| Underfitting | Model fails to learn important patterns |
| Validation set | Data used for model selection and tuning |
| Weight | Trainable connection parameter |

## Important distinctions

### Parameter versus hyperparameter

Parameters are learned from training data.

Examples:
- Weights.
- Biases.

Hyperparameters are configured for training.

Examples:
- Learning rate.
- Batch size.
- Number of layers.

### Training versus inference

Training adjusts parameters.

Inference uses existing parameters to produce outputs.

### Epoch versus iteration

An epoch represents one pass through the training dataset.

An iteration represents one optimizer update.

The number of iterations per epoch depends
on dataset size and batch size.