
"""
===============================================================================
AI SYSTEMS ENGINEERING — 14 MONTHS
MONTH 07: NEURAL NETWORKS AND MACHINE LEARNING ENGINEERING

LESSON 11: MODEL EVALUATION AND PERFORMANCE METRICS

Author: AI Systems Engineering Student
Language: Python
Level: Intermediate to Advanced

TOPICS:
    1. Dataset generation
    2. Training and testing data
    3. Classification algorithms
    4. Accuracy, precision, recall and F1-score
    5. Confusion matrices
    6. ROC-AUC evaluation
    7. Precision-Recall curves
    8. K-Fold cross-validation
    9. Regression evaluation
   10. MAE, MSE, RMSE and R-squared
   11. Learning curves
   12. Model comparison
   13. CSV reporting
   14. Automatic graph generation

===============================================================================
"""

# =============================================================================
# 01. IMPORT LIBRARIES
# =============================================================================

import os
import time
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.datasets import (
    make_classification,
    make_regression
)

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score,
    learning_curve
)

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier,
    RandomForestRegressor
)

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score,
    roc_curve,
    precision_recall_curve,
    average_precision_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

warnings.filterwarnings("ignore")

# =============================================================================
# 02. PROJECT CONFIGURATION
# =============================================================================

RANDOM_STATE = 42

BASE_DIR = Path(__file__).resolve().parent
GRAPHICS_DIR = BASE_DIR / "graphics"

GRAPHICS_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 75)
print("LESSON 11: MODEL EVALUATION AND PERFORMANCE METRICS")
print("=" * 75)

print(f"\nProject directory: {BASE_DIR}")
print(f"Graphics directory: {GRAPHICS_DIR}")

# =============================================================================
# 03. VISUALISATION CONFIGURATION
# =============================================================================

plt.rcParams.update({
    "figure.figsize": (10, 7),
    "figure.dpi": 110,
    "font.size": 11,
    "axes.titlesize": 15,
    "axes.labelsize": 12,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "savefig.dpi": 300,
    "savefig.bbox": "tight"
})


def save_graph(filename):
    """Save the current Matplotlib figure."""
    path = GRAPHICS_DIR / filename

    plt.tight_layout()
    plt.savefig(path)
    plt.close()

    print(f"[GRAPH CREATED] {filename}")


# =============================================================================
# 04. GENERATE CLASSIFICATION DATASET
# =============================================================================

print("\n[01] GENERATING CLASSIFICATION DATASET")

X, y = make_classification(
    n_samples=2000,
    n_features=12,
    n_informative=8,
    n_redundant=2,
    n_repeated=0,
    n_classes=2,
    weights=[0.70, 0.30],
    class_sep=1.2,
    random_state=RANDOM_STATE
)

print("Feature matrix:", X.shape)
print("Target vector:", y.shape)

class_distribution = pd.Series(y).value_counts().sort_index()

print("\nClass distribution:")
print(class_distribution)

# =============================================================================
# 05. SPLIT DATASET
# =============================================================================

print("\n[02] SPLITTING DATASET")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=RANDOM_STATE,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# =============================================================================
# 06. DEFINE CLASSIFICATION MODELS
# =============================================================================

print("\n[03] INITIALISING CLASSIFICATION MODELS")

models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=2000)
    ),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=8,
        min_samples_split=10,
        random_state=RANDOM_STATE
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=150,
        max_depth=12,
        min_samples_split=5,
        random_state=RANDOM_STATE,
        n_jobs=-1
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=3,
        random_state=RANDOM_STATE
    )
}

# =============================================================================
# 07. TRAIN AND EVALUATE MODELS
# =============================================================================

classification_results = []
trained_models = {}

predictions = {}
probabilities = {}

print("\n[04] TRAINING AND EVALUATING MODELS")

for name, model in models.items():

    print("\n" + "-" * 65)
    print("MODEL:", name)
    print("-" * 65)

    start_time = time.perf_counter()

    model.fit(X_train, y_train)

    training_time = time.perf_counter() - start_time

    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(
        y_test, y_pred, zero_division=0
    )

    recall = recall_score(
        y_test, y_pred, zero_division=0
    )

    f1 = f1_score(
        y_test, y_pred, zero_division=0
    )

    auc = roc_auc_score(y_test, y_prob)

    trained_models[name] = model
    predictions[name] = y_pred
    probabilities[name] = y_prob

    classification_results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1,
        "ROC AUC": auc,
        "Training Time": training_time
    })

    print(f"Accuracy:       {accuracy:.4f}")
    print(f"Precision:      {precision:.4f}")
    print(f"Recall:         {recall:.4f}")
    print(f"F1 Score:       {f1:.4f}")
    print(f"ROC-AUC:        {auc:.4f}")
    print(f"Training Time:  {training_time:.4f}s")


# =============================================================================
# 08. CREATE CLASSIFICATION RESULTS TABLE
# =============================================================================

print("\n[05] CLASSIFICATION PERFORMANCE SUMMARY")

classification_df = pd.DataFrame(classification_results)

classification_df = classification_df.sort_values(
    by="F1 Score",
    ascending=False
)

print(
    classification_df.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}"
    )
)

classification_df.to_csv(
    GRAPHICS_DIR / "day11_classification_results.csv",
    index=False
)

# =============================================================================
# 09. SELECT BEST MODEL
# =============================================================================

best_model_name = classification_df.iloc[0]["Model"]

best_model = trained_models[best_model_name]

best_predictions = predictions[best_model_name]

best_probabilities = probabilities[best_model_name]

print("\nBEST CLASSIFICATION MODEL:", best_model_name)

# =============================================================================
# 10. CONFUSION MATRIX
# =============================================================================

print("\n[06] GENERATING CONFUSION MATRIX")

cm = confusion_matrix(
    y_test,
    best_predictions
)

tn, fp, fn, tp = cm.ravel()

print("\nConfusion Matrix:")
print(cm)

print("\nTrue Negatives:", tn)
print("False Positives:", fp)
print("False Negatives:", fn)
print("True Positives:", tp)

fig, ax = plt.subplots(figsize=(9, 7))

image = ax.imshow(
    cm,
    interpolation="nearest",
    cmap="Blues"
)

ax.figure.colorbar(image, ax=ax)

ax.set(
    xticks=[0, 1],
    yticks=[0, 1],
    xticklabels=["Predicted Negative", "Predicted Positive"],
    yticklabels=["Actual Negative", "Actual Positive"],
    title=f"Confusion Matrix - {best_model_name}",
    ylabel="Actual Class",
    xlabel="Predicted Class"
)

for i in range(2):
    for j in range(2):
        ax.text(
            j,
            i,
            str(cm[i, j]),
            ha="center",
            va="center",
            fontsize=16
        )

save_graph("day11_confusion_matrix.png")

# =============================================================================
# 11. CLASSIFICATION REPORT
# =============================================================================

print("\n[07] CLASSIFICATION REPORT")

report = classification_report(
    y_test,
    best_predictions,
    output_dict=True,
    zero_division=0
)

report_df = pd.DataFrame(report).transpose()

print(report_df)

report_df.to_csv(
    GRAPHICS_DIR / "day11_classification_report.csv"
)

# =============================================================================
# 12. ROC CURVE
# =============================================================================

print("\n[08] GENERATING ROC CURVES")

plt.figure(figsize=(10, 7))

for name, y_prob in probabilities.items():

    fpr, tpr, thresholds = roc_curve(
        y_test,
        y_prob
    )

    auc_value = roc_auc_score(
        y_test,
        y_prob
    )

    plt.plot(
        fpr,
        tpr,
        linewidth=2,
        label=f"{name} (AUC={auc_value:.3f})"
    )

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    linewidth=2,
    label="Random Classifier"
)

plt.title("ROC Curve Comparison")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")

plt.legend()
save_graph("day11_roc_curve.png")

# =============================================================================
# 13. PRECISION-RECALL CURVE
# =============================================================================

print("\n[09] GENERATING PRECISION-RECALL CURVES")

plt.figure(figsize=(10, 7))

for name, y_prob in probabilities.items():

    precision_values, recall_values, thresholds = (
        precision_recall_curve(y_test, y_prob)
    )

    ap = average_precision_score(
        y_test,
        y_prob
    )

    plt.plot(
        recall_values,
        precision_values,
        linewidth=2,
        label=f"{name} (AP={ap:.3f})"
    )

plt.title("Precision-Recall Curve Comparison")
plt.xlabel("Recall")
plt.ylabel("Precision")

plt.legend()

save_graph("day11_precision_recall_curve.png")

# =============================================================================
# 14. CROSS-VALIDATION
# =============================================================================

print("\n[10] PERFORMING 5-FOLD CROSS-VALIDATION")

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=RANDOM_STATE
)

cv_results = []

for name, model in models.items():

    scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring="f1",
        n_jobs=-1
    )

    cv_results.append({
        "Model": name,
        "Mean CV F1": scores.mean(),
        "Standard Deviation": scores.std()
    })

    print(f"\n{name}")
    print("Fold scores:", scores)
    print("Mean:", round(scores.mean(), 4))
    print("Standard deviation:", round(scores.std(), 4))

cv_df = pd.DataFrame(cv_results)

cv_df.to_csv(
    GRAPHICS_DIR / "day11_cross_validation_results.csv",
    index=False
)

# =============================================================================
# 15. CROSS-VALIDATION GRAPH
# =============================================================================

plt.figure(figsize=(10, 7))

plt.bar(
    cv_df["Model"],
    cv_df["Mean CV F1"],
    yerr=cv_df["Standard Deviation"],
    capsize=5
)

plt.title("Five-Fold Cross-Validation Performance")
plt.ylabel("Mean F1 Score")
plt.xlabel("Machine Learning Model")

plt.xticks(rotation=20)

save_graph("day11_cross_validation.png")

# =============================================================================
# 16. MODEL PERFORMANCE COMPARISON
# =============================================================================

print("\n[11] GENERATING MODEL COMPARISON GRAPH")

metric_columns = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1 Score",
    "ROC AUC"
]

plot_df = classification_df.set_index("Model")

plot_df[metric_columns].plot(
    kind="bar",
    figsize=(13, 7),
    width=0.8
)

plt.title("Classification Model Performance Comparison")
plt.ylabel("Performance Score")
plt.xlabel("Model")

plt.ylim(0, 1.05)
plt.xticks(rotation=20)
plt.legend(loc="lower right")

save_graph("day11_model_comparison.png")

# =============================================================================
# 17. LEARNING CURVE
# =============================================================================

print("\n[12] GENERATING LEARNING CURVE")

train_sizes, train_scores, validation_scores = learning_curve(
    best_model,
    X_train,
    y_train,
    cv=cv,
    scoring="f1",
    train_sizes=np.linspace(0.2, 1.0, 5),
    n_jobs=-1
)

train_mean = train_scores.mean(axis=1)
validation_mean = validation_scores.mean(axis=1)

plt.figure(figsize=(10, 7))

plt.plot(
    train_sizes,
    train_mean,
    marker="o",
    linewidth=2,
    label="Training F1"
)

plt.plot(
    train_sizes,
    validation_mean,
    marker="s",
    linewidth=2,
    label="Validation F1"
)

plt.title(f"Learning Curve - {best_model_name}")
plt.xlabel("Number of Training Samples")
plt.ylabel("F1 Score")

plt.ylim(0, 1.05)
plt.legend()

save_graph("day11_learning_curve.png")

# =============================================================================
# 18. GENERATE REGRESSION DATASET
# =============================================================================

print("\n[13] GENERATING REGRESSION DATASET")

X_reg, y_reg = make_regression(
    n_samples=1500,
    n_features=8,
    n_informative=6,
    noise=25,
    random_state=RANDOM_STATE
)

X_reg_train, X_reg_test, y_reg_train, y_reg_test = (
    train_test_split(
        X_reg,
        y_reg,
        test_size=0.20,
        random_state=RANDOM_STATE
    )
)

print("Regression training:", X_reg_train.shape)
print("Regression testing:", X_reg_test.shape)

# =============================================================================
# 19. DEFINE REGRESSION MODELS
# =============================================================================

regression_models = {
    "Linear Regression": LinearRegression(),

    "Random Forest Regressor": RandomForestRegressor(
        n_estimators=120,
        max_depth=12,
        random_state=RANDOM_STATE,
        n_jobs=-1
    )
}

regression_results = []
regression_predictions = {}

# =============================================================================
# 20. TRAIN REGRESSION MODELS
# =============================================================================

print("\n[14] TRAINING REGRESSION MODELS")

for name, model in regression_models.items():

    start_time = time.perf_counter()

    model.fit(
        X_reg_train,
        y_reg_train
    )

    elapsed = time.perf_counter() - start_time

    y_reg_pred = model.predict(X_reg_test)

    mae = mean_absolute_error(
        y_reg_test,
        y_reg_pred
    )

    mse = mean_squared_error(
        y_reg_test,
        y_reg_pred
    )

    rmse = np.sqrt(mse)

    r2 = r2_score(
        y_reg_test,
        y_reg_pred
    )

    regression_predictions[name] = y_reg_pred

    regression_results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2": r2,
        "Training Time": elapsed
    })

    print("\nMODEL:", name)
    print(f"MAE:  {mae:.4f}")
    print(f"MSE:  {mse:.4f}")
    print(f"RMSE: {rmse:.4f}")
    print(f"R2:   {r2:.4f}")

regression_df = pd.DataFrame(regression_results)

regression_df.to_csv(
    GRAPHICS_DIR / "day11_regression_results.csv",
    index=False
)

# =============================================================================
# 21. REGRESSION ACTUAL VS PREDICTED GRAPH
# =============================================================================

print("\n[15] GENERATING REGRESSION PREDICTION GRAPHS")

best_regression_name = regression_df.sort_values(
    by="RMSE"
).iloc[0]["Model"]

best_regression_predictions = regression_predictions[
    best_regression_name
]

plt.figure(figsize=(10, 7))

plt.scatter(
    y_reg_test,
    best_regression_predictions,
    alpha=0.6
)

minimum = min(
    y_reg_test.min(),
    best_regression_predictions.min()
)

maximum = max(
    y_reg_test.max(),
    best_regression_predictions.max()
)

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--",
    linewidth=2
)

plt.title(
    f"Actual vs Predicted - {best_regression_name}"
)

plt.xlabel("Actual Values")
plt.ylabel("Predicted Values")

save_graph("day11_regression_predictions.png")

# =============================================================================
# 22. REGRESSION RESIDUAL ANALYSIS
# =============================================================================

residuals = (
    y_reg_test - best_regression_predictions
)

plt.figure(figsize=(10, 7))

plt.scatter(
    best_regression_predictions,
    residuals,
    alpha=0.6
)

plt.axhline(
    y=0,
    linestyle="--",
    linewidth=2
)

plt.title("Regression Residual Analysis")
plt.xlabel("Predicted Values")
plt.ylabel("Residuals")

save_graph("day11_regression_residuals.png")

# =============================================================================
# 23. REGRESSION METRIC COMPARISON
# =============================================================================

regression_plot = regression_df.set_index("Model")

regression_plot[
    ["MAE", "RMSE"]
].plot(
    kind="bar",
    figsize=(10, 7)
)

plt.title("Regression Error Comparison")
plt.ylabel("Error")
plt.xlabel("Regression Model")

plt.xticks(rotation=15)

save_graph("day11_regression_comparison.png")

# =============================================================================
# 24. CLASSIFICATION PERFORMANCE SUMMARY
# =============================================================================

print("\n[16] FINAL CLASSIFICATION SUMMARY")

print(classification_df.to_string(index=False))

# =============================================================================
# 25. EXPORT FINAL SUMMARY
# =============================================================================

final_summary = {
    "Experiment": [
        "Classification",
        "Classification",
        "Classification",
        "Classification",
        "Classification",
        "Regression",
        "Regression",
        "Regression",
        "Regression"
    ],

    "Metric": [
        "Best Model",
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "Best Model",
        "MAE",
        "RMSE",
        "R2"
    ],

    "Result": [
        best_model_name,
        classification_df.iloc[0]["Accuracy"],
        classification_df.iloc[0]["Precision"],
        classification_df.iloc[0]["Recall"],
        classification_df.iloc[0]["F1 Score"],
        best_regression_name,
        regression_df.sort_values("RMSE").iloc[0]["MAE"],
        regression_df["RMSE"].min(),
        regression_df.sort_values("RMSE").iloc[0]["R2"]
    ]
}

summary_df = pd.DataFrame(final_summary)

summary_df.to_csv(
    GRAPHICS_DIR / "day11_final_summary.csv",
    index=False
)

print("\nFINAL SUMMARY:")
print(summary_df.to_string(index=False))

# =============================================================================
# 26. FINAL EXPERIMENT REPORT
# =============================================================================

print("\n" + "=" * 75)
print("LESSON 11 COMPLETED SUCCESSFULLY")
print("=" * 75)

print("\nCLASSIFICATION")
print("-----------------------------")
print("Best Model:", best_model_name)

for metric in metric_columns:
    value = classification_df.iloc[0][metric]
    print(f"{metric}: {value:.4f}")

print("\nREGRESSION")
print("-----------------------------")
print("Best Model:", best_regression_name)

best_regression = regression_df.sort_values(
    by="RMSE"
).iloc[0]

print(f"MAE:  {best_regression['MAE']:.4f}")
print(f"MSE:  {best_regression['MSE']:.4f}")
print(f"RMSE: {best_regression['RMSE']:.4f}")
print(f"R2:   {best_regression['R2']:.4f}")

# =============================================================================
# 27. GENERATED FILES
# =============================================================================

print("\nGENERATED FILES:")
print("-----------------------------")

for file in sorted(GRAPHICS_DIR.iterdir()):

    if file.is_file():
        print(f"[CREATED] {file.name}")

print("\nGRAPHICS DIRECTORY:")
print(GRAPHICS_DIR)

print("\nNEXT LESSON:")
print("LESSON 12 - MODEL OPTIMISATION AND HYPERPARAMETER TUNING")

print("\n" + "=" * 75)
print("END OF LESSON 11")
print("=" * 75)
