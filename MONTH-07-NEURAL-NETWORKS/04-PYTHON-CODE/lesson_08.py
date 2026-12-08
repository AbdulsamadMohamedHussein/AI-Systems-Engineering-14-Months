
"""
==============================================================
MONTH 07 - NEURAL NETWORK ENGINEERING
LESSON 08: TRAINING, VALIDATION, TESTING AND GENERALIZATION
==============================================================

Topics:
1. Dataset generation
2. Training / validation / testing
3. Feature scaling
4. Neural network training
5. Training and validation loss
6. Early stopping
7. Overfitting and generalization
8. Classification metrics
9. Confusion matrix
10. Automatic visualization and reporting

Author: AI Systems Engineering Programme
"""

import warnings
from pathlib import Path
from copy import deepcopy

import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.exceptions import ConvergenceWarning

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay,
    log_loss
)

# ============================================================
# 1. CONFIGURATION
# ============================================================

warnings.filterwarnings("ignore", category=ConvergenceWarning)

RANDOM_STATE = 42
TOTAL_SAMPLES = 2000
MAX_EPOCHS = 150
PATIENCE = 15

OUTPUT_DIR = Path(__file__).resolve().parent / "graphics"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

np.random.seed(RANDOM_STATE)

print("=" * 65)
print("LESSON 08: MODEL TRAINING AND GENERALIZATION")
print("=" * 65)


# ============================================================
# 2. GENERATE CLASSIFICATION DATASET
# ============================================================

print("\n[1] GENERATING DATASET")

X, y = make_classification(
    n_samples=TOTAL_SAMPLES,
    n_features=10,
    n_informative=7,
    n_redundant=2,
    n_classes=2,
    class_sep=1.0,
    random_state=RANDOM_STATE
)

print("Dataset generated successfully.")
print("Features:", X.shape)
print("Labels:", y.shape)
print("Classes:", np.unique(y))


# ============================================================
# 3. SPLIT INTO TRAINING, VALIDATION AND TESTING
# ============================================================

print("\n[2] SPLITTING DATASET")

X_train_val, X_test, y_train_val, y_test = train_test_split(
    X,
    y,
    test_size=0.15,
    random_state=RANDOM_STATE,
    stratify=y
)

X_train, X_val, y_train, y_val = train_test_split(
    X_train_val,
    y_train_val,
    test_size=0.1765,
    random_state=RANDOM_STATE,
    stratify=y_train_val
)

print("Training samples:", len(X_train))
print("Validation samples:", len(X_val))
print("Testing samples:", len(X_test))

print("\nDataset proportions:")
print(f"Training: {len(X_train) / len(X) * 100:.2f}%")
print(f"Validation: {len(X_val) / len(X) * 100:.2f}%")
print(f"Testing: {len(X_test) / len(X) * 100:.2f}%")


# ============================================================
# 4. FEATURE SCALING
# ============================================================

print("\n[3] FEATURE NORMALIZATION")

scaler = StandardScaler()

# Fit only on training data.
X_train = scaler.fit_transform(X_train)

# Apply the same transformation elsewhere.
X_val = scaler.transform(X_val)
X_test = scaler.transform(X_test)

print("Feature scaling completed.")
print("Training mean:", np.round(X_train.mean(axis=0)[:3], 3))
print("Training std:", np.round(X_train.std(axis=0)[:3], 3))


# ============================================================
# 5. BUILD NEURAL NETWORK
# ============================================================

print("\n[4] BUILDING NEURAL NETWORK")

model = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    activation="relu",
    solver="adam",
    learning_rate_init=0.001,
    batch_size=32,
    max_iter=1,
    warm_start=True,
    early_stopping=False,
    random_state=RANDOM_STATE
)

print("Architecture:")
print("Input neurons: 10")
print("Hidden layer 1: 64 neurons")
print("Hidden layer 2: 32 neurons")
print("Output classes: 2")
print("Activation: ReLU")
print("Optimizer: Adam")


# ============================================================
# 6. TRAINING AND VALIDATION
# ============================================================

print("\n[5] STARTING TRAINING")

training_losses = []
validation_losses = []

best_validation_loss = float("inf")
best_epoch = 0
best_model = None

patience_counter = 0

for epoch in range(1, MAX_EPOCHS + 1):

    # Train for one iteration.
    model.fit(X_train, y_train)

    # Training loss.
    training_loss = model.loss_

    # Validation probabilities.
    val_probabilities = model.predict_proba(X_val)

    # Validation cross-entropy.
    validation_loss = log_loss(
        y_val,
        val_probabilities,
        labels=[0, 1]
    )

    training_losses.append(training_loss)
    validation_losses.append(validation_loss)

    # Check improvement.
    if validation_loss < best_validation_loss:

        best_validation_loss = validation_loss
        best_epoch = epoch

        # Preserve the best-performing model.
        best_model = deepcopy(model)

        patience_counter = 0

    else:
        patience_counter += 1

    # Progress information.
    if epoch == 1 or epoch % 10 == 0:

        print(
            f"Epoch {epoch:03d} | "
            f"Training Loss: {training_loss:.5f} | "
            f"Validation Loss: {validation_loss:.5f}"
        )

    # Early stopping.
    if patience_counter >= PATIENCE:

        print("\nEarly stopping activated.")
        print("Validation loss stopped improving.")
        break


# ============================================================
# 7. RESTORE BEST MODEL
# ============================================================

print("\n[6] RESTORING BEST MODEL")

if best_model is None:
    raise RuntimeError("Training did not produce a valid model.")

model = best_model

print("Best epoch:", best_epoch)
print("Best validation loss:", round(best_validation_loss, 5))


# ============================================================
# 8. MODEL PREDICTIONS
# ============================================================

print("\n[7] GENERATING PREDICTIONS")

train_predictions = model.predict(X_train)
val_predictions = model.predict(X_val)
test_predictions = model.predict(X_test)

print("Predictions generated successfully.")


# ============================================================
# 9. EVALUATION METRICS
# ============================================================

print("\n[8] MODEL PERFORMANCE")

def evaluate_model(name, actual, predicted):

    accuracy = accuracy_score(actual, predicted)

    precision = precision_score(
        actual,
        predicted,
        zero_division=0
    )

    recall = recall_score(
        actual,
        predicted,
        zero_division=0
    )

    f1 = f1_score(
        actual,
        predicted,
        zero_division=0
    )

    print(f"\n{name} RESULTS")
    print("-" * 40)

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")

    return {
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1
    }


train_results = evaluate_model(
    "TRAINING",
    y_train,
    train_predictions
)

val_results = evaluate_model(
    "VALIDATION",
    y_val,
    val_predictions
)

test_results = evaluate_model(
    "TESTING",
    y_test,
    test_predictions
)


# ============================================================
# 10. GENERALIZATION GAP
# ============================================================

print("\n[9] GENERALIZATION ANALYSIS")

generalization_gap = (
    train_results["Accuracy"]
    - test_results["Accuracy"]
)

print(
    "Training Accuracy:",
    f"{train_results['Accuracy']:.4f}"
)

print(
    "Testing Accuracy:",
    f"{test_results['Accuracy']:.4f}"
)

print(
    "Generalization Gap:",
    f"{generalization_gap:.4f}"
)

if generalization_gap > 0.10:
    print("Possible overfitting detected.")

elif generalization_gap < -0.05:
    print("Testing accuracy exceeds training accuracy.")

else:
    print("Training and testing performance are relatively close.")


# ============================================================
# 11. GRAPH 1: TRAINING AND VALIDATION LOSS
# ============================================================

print("\n[10] GENERATING LOSS GRAPH")

plt.figure(figsize=(11, 6))

plt.plot(
    range(1, len(training_losses) + 1),
    training_losses,
    label="Training Loss",
    linewidth=2
)

plt.plot(
    range(1, len(validation_losses) + 1),
    validation_losses,
    label="Validation Loss",
    linewidth=2
)

plt.axvline(
    best_epoch,
    linestyle="--",
    label="Best Epoch"
)

plt.title(
    "Training vs Validation Loss",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Epoch", fontsize=12)
plt.ylabel("Cross-Entropy Loss", fontsize=12)

plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "day08_training_validation_loss.png",
    dpi=250
)

plt.close()


# ============================================================
# 12. GRAPH 2: ACCURACY COMPARISON
# ============================================================

print("[11] GENERATING ACCURACY GRAPH")

accuracy_values = [
    train_results["Accuracy"],
    val_results["Accuracy"],
    test_results["Accuracy"]
]

dataset_names = [
    "Training",
    "Validation",
    "Testing"
]

plt.figure(figsize=(9, 5))

bars = plt.bar(
    dataset_names,
    accuracy_values,
    width=0.55
)

plt.ylim(0, 1.05)

plt.title(
    "Model Accuracy Across Datasets",
    fontsize=15,
    fontweight="bold"
)

plt.ylabel("Accuracy")
plt.grid(axis="y", alpha=0.3)

for bar, value in zip(bars, accuracy_values):

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.015,
        f"{value:.2%}",
        ha="center",
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "day08_accuracy_comparison.png",
    dpi=250
)

plt.close()


# ============================================================
# 13. GRAPH 3: CONFUSION MATRIX
# ============================================================

print("[12] GENERATING CONFUSION MATRIX")

cm = confusion_matrix(
    y_test,
    test_predictions,
    labels=[0, 1]
)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Class 0", "Class 1"]
)

fig, ax = plt.subplots(figsize=(7, 6))

display.plot(
    ax=ax,
    cmap="Blues",
    colorbar=False
)

plt.title(
    "Test Set Confusion Matrix",
    fontsize=15,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "day08_confusion_matrix.png",
    dpi=250
)

plt.close()


# ============================================================
# 14. GRAPH 4: GENERALIZATION GAP
# ============================================================

print("[13] GENERATING GENERALIZATION GRAPH")

plt.figure(figsize=(8, 5))

plt.plot(
    training_losses,
    label="Training Loss",
    linewidth=2
)

plt.plot(
    validation_losses,
    label="Validation Loss",
    linewidth=2
)

plt.fill_between(
    range(len(training_losses)),
    training_losses,
    validation_losses,
    alpha=0.12
)

plt.title(
    "Learning Behaviour and Generalization",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Epoch")
plt.ylabel("Loss")

plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "day08_generalization_analysis.png",
    dpi=250
)

plt.close()


# ============================================================
# 15. CLASSIFICATION REPORT
# ============================================================

print("\n[14] DETAILED CLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        test_predictions,
        target_names=["Class 0", "Class 1"],
        zero_division=0
    )
)


# ============================================================
# 16. SAVE TRAINING HISTORY
# ============================================================

history_file = OUTPUT_DIR / "day08_training_history.csv"

history = np.column_stack(
    (
        np.arange(1, len(training_losses) + 1),
        training_losses,
        validation_losses
    )
)

np.savetxt(
    history_file,
    history,
    delimiter=",",
    header="Epoch,Training_Loss,Validation_Loss",
    comments="",
    fmt=["%d", "%.8f", "%.8f"]
)


# ============================================================
# 17. FINAL SUMMARY
# ============================================================

print("\n" + "=" * 65)
print("LESSON 08 COMPLETED SUCCESSFULLY")
print("=" * 65)

print("\nBEST MODEL")
print("Best Epoch:", best_epoch)
print("Best Validation Loss:", round(best_validation_loss, 5))

print("\nFINAL TEST PERFORMANCE")
print("Accuracy:", f"{test_results['Accuracy']:.2%}")
print("Precision:", f"{test_results['Precision']:.2%}")
print("Recall:", f"{test_results['Recall']:.2%}")
print("F1-score:", f"{test_results['F1-score']:.2%}")

print("\nGENERATED FILES")

for file in sorted(OUTPUT_DIR.iterdir()):
    print("[CREATED]", file.name)

print("\nGRAPHICS DIRECTORY:")
print(OUTPUT_DIR.resolve())

print("\nNEXT LESSON:")
print("LESSON 09 - REGULARIZATION TECHNIQUES")

print("\n" + "=" * 65)
