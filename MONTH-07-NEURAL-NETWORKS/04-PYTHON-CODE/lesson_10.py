
"""
============================================================
AI SYSTEMS ENGINEERING - MONTH 07
LESSON 10: HYPERPARAMETER OPTIMIZATION
============================================================

Techniques:
1. Dataset generation
2. Data preprocessing
3. Grid Search
4. Random Search
5. Cross-validation
6. Neural network optimization
7. Model comparison
8. Confusion matrix
9. Automatic graphs and reports
============================================================
"""

import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from scipy.stats import loguniform

from sklearn.datasets import make_classification
from sklearn.model_selection import (
    train_test_split,
    GridSearchCV,
    RandomizedSearchCV,
    StratifiedKFold
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    classification_report
)

warnings.filterwarnings("ignore")

# 1. CONFIGURATION
OUTPUT = Path(__file__).parent / "graphics"
OUTPUT.mkdir(exist_ok=True)

RANDOM_STATE = 42

print("=" * 60)
print("LESSON 10: HYPERPARAMETER OPTIMIZATION")
print("=" * 60)

# 2. GENERATE DATASET
X, y = make_classification(
    n_samples=2000,
    n_features=20,
    n_informative=12,
    n_redundant=4,
    random_state=RANDOM_STATE
)

# 3. SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    stratify=y,
    random_state=RANDOM_STATE
)

# 4. CREATE PIPELINE
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("network", MLPClassifier(
        solver="adam",
        max_iter=250,
        early_stopping=True,
        random_state=RANDOM_STATE
    ))
])

# 5. CROSS-VALIDATION
cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=RANDOM_STATE
)

# 6. GRID SEARCH
print("\n[1] RUNNING GRID SEARCH")

grid_parameters = {
    "network__hidden_layer_sizes": [
        (32,), (64,), (64, 32)
    ],
    "network__learning_rate_init": [
        0.001, 0.01
    ],
    "network__alpha": [
        0.0001, 0.01
    ]
}

grid = GridSearchCV(
    pipeline,
    grid_parameters,
    cv=cv,
    scoring="accuracy",
    n_jobs=-1,
    return_train_score=True
)

grid.fit(X_train, y_train)

print("Best Grid Parameters:")
print(grid.best_params_)
print("Best CV Accuracy:", round(grid.best_score_, 4))

# 7. RANDOM SEARCH
print("\n[2] RUNNING RANDOM SEARCH")

random_parameters = {
    "network__hidden_layer_sizes": [
        (32,), (64,), (128,), (64, 32), (128, 64)
    ],
    "network__learning_rate_init": loguniform(0.0001, 0.05),
    "network__alpha": loguniform(0.00001, 0.1)
}

random_search = RandomizedSearchCV(
    pipeline,
    random_parameters,
    n_iter=10,
    cv=cv,
    scoring="accuracy",
    random_state=RANDOM_STATE,
    n_jobs=-1,
    return_train_score=True
)

random_search.fit(X_train, y_train)

print("Best Random Parameters:")
print(random_search.best_params_)
print("Best CV Accuracy:", round(random_search.best_score_, 4))

# 8. SELECT BEST SEARCH RESULT
searches = [grid, random_search]

best_search = max(
    searches,
    key=lambda search: search.best_score_
)

best_model = best_search.best_estimator_

print("\n[3] SELECTED MODEL")
print("Search method:", type(best_search).__name__)
print("Best CV score:", best_search.best_score_)

# 9. FINAL TEST EVALUATION
predictions = best_model.predict(X_test)

test_accuracy = accuracy_score(y_test, predictions)

print("\n[4] FINAL TEST PERFORMANCE")
print("Test Accuracy:", round(test_accuracy, 4))

print("\nCLASSIFICATION REPORT")
print(classification_report(y_test, predictions))

# 10. SAVE SEARCH RESULTS
grid_results = pd.DataFrame(grid.cv_results_)
random_results = pd.DataFrame(random_search.cv_results_)

grid_results["Search"] = "Grid Search"
random_results["Search"] = "Random Search"

all_results = pd.concat(
    [grid_results, random_results],
    ignore_index=True
)

all_results.to_csv(
    OUTPUT / "day10_optimization_results.csv",
    index=False
)

# 11. GRAPH: GRID VS RANDOM SEARCH
plt.figure(figsize=(9, 6))

plt.bar(
    ["Grid Search", "Random Search"],
    [grid.best_score_, random_search.best_score_]
)

plt.ylabel("Best Cross-Validation Accuracy")
plt.title("Grid Search vs Random Search")
plt.ylim(0, 1)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    OUTPUT / "day10_search_comparison.png",
    dpi=250
)
plt.close()

# 12. GRAPH: TOP CONFIGURATIONS
top = all_results.nlargest(10, "mean_test_score")

plt.figure(figsize=(11, 6))

plt.bar(
    range(len(top)),
    top["mean_test_score"]
)

plt.xlabel("Top Configurations")
plt.ylabel("Mean CV Accuracy")
plt.title("Top 10 Hyperparameter Configurations")
plt.xticks(range(len(top)), range(1, len(top) + 1))
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    OUTPUT / "day10_top_configurations.png",
    dpi=250
)
plt.close()

# 13. GRAPH: CONFUSION MATRIX
fig, ax = plt.subplots(figsize=(7, 6))

ConfusionMatrixDisplay(
    confusion_matrix=confusion_matrix(y_test, predictions),
    display_labels=["Class 0", "Class 1"]
).plot(ax=ax, cmap="Blues")

ax.set_title("Optimized Neural Network")
plt.tight_layout()

plt.savefig(
    OUTPUT / "day10_confusion_matrix.png",
    dpi=250
)
plt.close()

# 14. GRAPH: LEARNING CURVE
network = best_model.named_steps["network"]

plt.figure(figsize=(9, 5))

plt.plot(
    network.loss_curve_,
    label="Training Loss"
)

if hasattr(network, "validation_scores_"):
    plt.plot(
        network.validation_scores_,
        label="Internal Validation Accuracy"
    )
    plt.ylabel("Loss / Accuracy")
else:
    plt.ylabel("Training Loss")

plt.xlabel("Iteration")
plt.title("Optimized Neural Network Training")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    OUTPUT / "day10_training_curve.png",
    dpi=250
)
plt.close()

# 15. SAVE FINAL SUMMARY
summary = pd.DataFrame([{
    "Selected_Search": type(best_search).__name__,
    "Best_CV_Accuracy": best_search.best_score_,
    "Final_Test_Accuracy": test_accuracy,
    "Best_Parameters": str(best_search.best_params_)
}])

summary.to_csv(
    OUTPUT / "day10_final_summary.csv",
    index=False
)

# 16. COMPLETION
print("\n" + "=" * 60)
print("LESSON 10 COMPLETED SUCCESSFULLY")
print("=" * 60)

print("Best Search:", type(best_search).__name__)
print("Best CV Accuracy:", round(best_search.best_score_, 4))
print("Final Test Accuracy:", round(test_accuracy, 4))

print("\nGENERATED FILES:")

for file in sorted(OUTPUT.iterdir()):
    print("[CREATED]", file.name)

print("\nGRAPHICS DIRECTORY:")
print(OUTPUT.resolve())

print("\nNEXT LESSON:")
print("LESSON 11 - MODEL EVALUATION AND PERFORMANCE METRICS")
