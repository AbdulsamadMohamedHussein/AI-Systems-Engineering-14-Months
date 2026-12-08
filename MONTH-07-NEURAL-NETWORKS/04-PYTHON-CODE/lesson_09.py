
# ============================================================
# AI SYSTEMS ENGINEERING - MONTH 07
# LESSON 09: REGULARIZATION AND GENERALIZATION
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. CREATE GRAPHICS DIRECTORY
OUTPUT = Path(__file__).parent / "graphics"
OUTPUT.mkdir(exist_ok=True)

# 2. GENERATE CLASSIFICATION DATA
X, y = make_classification(
    n_samples=2000,
    n_features=20,
    n_informative=12,
    n_redundant=4,
    random_state=42
)

# 3. SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# 4. NORMALIZE FEATURES
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 5. EXPERIMENT WITH L2 REGULARIZATION
alphas = [0.0001, 0.001, 0.01, 0.1, 1.0]
results = []
models = []

for alpha in alphas:
    model = MLPClassifier(
        hidden_layer_sizes=(64, 32),
        activation="relu",
        solver="adam",
        alpha=alpha,
        max_iter=300,
        early_stopping=True,
        validation_fraction=0.15,
        n_iter_no_change=15,
        random_state=42
    )

    model.fit(X_train, y_train)
    models.append(model)

    train_acc = accuracy_score(y_train, model.predict(X_train))
    val_acc = max(model.validation_scores_)
    
    results.append({
        "Alpha": alpha,
        "Training Accuracy": train_acc,
        "Validation Accuracy": val_acc,
        "Epochs": model.n_iter_
    })

# 6. DISPLAY EXPERIMENTAL RESULTS
df = pd.DataFrame(results)
print("\nREGULARIZATION EXPERIMENT")
print(df.to_string(index=False))

# 7. SELECT BEST VALIDATION MODEL
best_index = int(np.argmax([
    max(model.validation_scores_) for model in models
]))

best_model = models[best_index]
print("\nBEST REGULARIZATION:", alphas[best_index])

# 8. FINAL TEST EVALUATION
predictions = best_model.predict(X_test)
test_accuracy = accuracy_score(y_test, predictions)

print("FINAL TEST ACCURACY:", round(test_accuracy, 4))

# 9. PLOT TRAINING AND VALIDATION ACCURACY
plt.figure(figsize=(10, 6))
plt.plot(alphas, df["Training Accuracy"], marker="o",
         label="Training Accuracy")
plt.plot(alphas, df["Validation Accuracy"], marker="s",
         label="Validation Accuracy")
plt.xscale("log")
plt.xlabel("Regularization Strength (Alpha)")
plt.ylabel("Accuracy")
plt.title("L2 Regularization Comparison")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT / "day09_regularization_comparison.png", dpi=250)
plt.show()

# 10. PLOT TRAINING LOSS
plt.figure(figsize=(10, 6))
plt.plot(best_model.loss_curve_, label="Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Neural Network Training Loss")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT / "day09_training_loss.png", dpi=250)
plt.show()

# 11. PLOT VALIDATION ACCURACY
plt.figure(figsize=(10, 6))
plt.plot(best_model.validation_scores_,
         label="Validation Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.title("Early Stopping and Validation Performance")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT / "day09_early_stopping.png", dpi=250)
plt.show()

# 12. CONFUSION MATRIX
cm = confusion_matrix(y_test, predictions)
plt.figure(figsize=(7, 6))
plt.imshow(cm, cmap="Blues")
plt.colorbar()
plt.title("Final Model Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
for i in range(2):
    for j in range(2):
        plt.text(j, i, str(cm[i, j]),
                 ha="center", va="center")
plt.tight_layout()
plt.savefig(OUTPUT / "day09_confusion_matrix.png", dpi=250)
plt.show()

# 13. SAVE RESULTS
df.to_csv(OUTPUT / "day09_results.csv", index=False)

print("\nLESSON 09 EXPERIMENT COMPLETED")
print("Best Alpha:", alphas[best_index])
print("Test Accuracy:", round(test_accuracy, 4))
print("Graphics saved to:", OUTPUT)
