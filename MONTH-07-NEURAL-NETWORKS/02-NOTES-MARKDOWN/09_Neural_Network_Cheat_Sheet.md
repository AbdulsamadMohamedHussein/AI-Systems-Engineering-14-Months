# 09 - NEURAL NETWORK ENGINEERING CHEAT SHEET

## 1. Basic training cycle

```text
1. Load data
2. Prepare features
3. Initialize model
4. Forward propagation
5. Calculate loss
6. Backpropagation
7. Update parameters
8. Repeat
9. Evaluate
10. Save model
```

## 2. Essential Python imports

```python
import numpy as np
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
import torch.optim as optim
```

## 3. Basic neural network

```python
import torch
import torch.nn as nn

class NeuralNetwork(nn.Module):
    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(4, 16),
            nn.ReLU(),
            nn.Linear(16, 8),
            nn.ReLU(),
            nn.Linear(8, 2)
        )

    def forward(self, x):
        return self.network(x)

model = NeuralNetwork()

print(model)
```

## 4. Common activation functions

| Task | Common choice |
|---|---|
| Hidden layer | ReLU or GELU |
| Binary output | Sigmoid or logits |
| Multiclass output | Softmax for probabilities |
| Regression | Linear output |

## 5. Common optimizers

| Situation | Candidate |
|---|---|
| Basic training | SGD |
| Faster directional updates | Momentum |
| Adaptive scaling | RMSprop |
| General deep learning baseline | Adam |
| Decoupled weight decay | AdamW |

These are starting points, not universal prescriptions.

## 6. Common problems

| Problem | Possible investigation |
|---|---|
| Loss does not decrease | Learning rate, data, loss, gradients |
| Overfitting | Regularization, data quantity, augmentation |
| Underfitting | Model capacity, training duration |
| Exploding gradients | Gradient clipping, initialization |
| Vanishing gradients | Architecture, activations, normalization |
| Poor accuracy | Labels, features, class imbalance |

## 7. Evaluation metrics

Classification:
- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- ROC-AUC where appropriate.

Regression:
- MAE.
- MSE.
- RMSE.
- R-squared.

## 8. Dataset splitting

```text
Dataset
  |
  +-- Training set
  |
  +-- Validation set
  |
  +-- Test set
```

Do not use the test set repeatedly for tuning.

## 9. Essential tensor checks

```python
print(x.shape)
print(x.dtype)
print(x.device)
print(model)
```

## 10. Model saving

```python
torch.save(
    model.state_dict(),
    "neural_network.pth"
)
```

Loading requires recreating the same architecture:

```python
model.load_state_dict(
    torch.load(
        "neural_network.pth",
        map_location="cpu",
        weights_only=True
    )
)

model.eval()
```

## 11. Engineering checklist

- [ ] Data quality checked.
- [ ] Labels validated.
- [ ] Train/validation/test split prepared.
- [ ] Model architecture documented.
- [ ] Loss function justified.
- [ ] Optimizer recorded.
- [ ] Random seed recorded.
- [ ] Training metrics saved.
- [ ] Test performance evaluated.
- [ ] Model checkpoint saved.
- [ ] Limitations documented.

## 12. Golden rule

A model that runs successfully is not automatically
a model that performs well.

Always evaluate its behaviour on unseen data.