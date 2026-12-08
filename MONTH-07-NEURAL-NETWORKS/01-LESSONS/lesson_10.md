# LESSON 10: HYPERPARAMETER OPTIMIZATION — FINDING THE BEST NEURAL NETWORK CONFIGURATION

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 07 — Neural Networks  
**Lesson:** 10  
**Level:** Intermediate to Advanced  
**Primary Language:** Python  
**Subject:** Hyperparameter Optimization, Model Selection and Automated Machine Learning

---

# 1. LEARNING OBJECTIVES

By the end of this lesson, you should be able to:

1. Explain what hyperparameters are.
2. Distinguish parameters from hyperparameters.
3. Understand why neural networks require hyperparameter tuning.
4. Explain grid search and random search.
5. Understand Bayesian optimization.
6. Explain learning-rate optimization.
7. Understand batch size and epoch configuration.
8. Compare neural network architectures.
9. Understand cross-validation.
10. Implement hyperparameter optimization using Scikit-learn.
11. Evaluate training and validation performance.
12. Identify overfitting and underfitting during optimization.
13. Select a suitable model configuration.
14. Generate performance graphs.
15. Document optimization experiments professionally.

---

# 2. INTRODUCTION TO HYPERPARAMETER OPTIMIZATION

Training a neural network requires more than selecting an architecture and providing training data.

Before training begins, an engineer must configure several settings that influence how the network learns.

Examples include:

- Learning rate.
- Number of hidden layers.
- Number of neurons per layer.
- Batch size.
- Number of training epochs.
- Regularization strength.
- Dropout rate.
- Optimizer selection.

These settings are called **hyperparameters**.

Hyperparameter optimization is the process of finding suitable hyperparameter values that improve a machine learning model's performance on unseen data.

Consider two neural networks trained on the same dataset.

Network A:
- Learning rate: 0.1
- Hidden layers: 1
- Neurons: 8
- Regularization: 0.0001

Network B:
- Learning rate: 0.001
- Hidden layers: 2
- Neurons: 64 and 32
- Regularization: 0.01

Both networks may learn the task, but their training behaviour and generalization performance can differ considerably.

The purpose of optimization is to investigate these configurations systematically.

---

# 3. PARAMETERS VS HYPERPARAMETERS

This distinction is fundamental.

## 3.1 Model parameters

Model parameters are values learned automatically during training.

Examples:

- Weights.
- Biases.

For a neural network:

z = Wx + b

Where:

- W represents the weight matrix.
- x represents the input vector.
- b represents the bias vector.
- z represents the pre-activation output.

The optimizer adjusts W and b during training.

## 3.2 Hyperparameters

Hyperparameters control how the training process operates.

Examples:

| Hyperparameter | Purpose |
|---|---|
| Learning rate | Controls update size |
| Batch size | Controls samples per update |
| Epochs | Controls training repetitions |
| Hidden layers | Controls network depth |
| Neurons | Controls layer width |
| Dropout | Controls regularization |
| Weight decay | Penalizes large weights |

## 3.3 Comparison

| Model parameters | Hyperparameters |
|---|---|
| Learned during training | Configured before training |
| Weights | Learning rate |
| Biases | Batch size |
| Updated through optimization | Selected through experimentation |
| Part of the trained model | Controls the learning process |

A common mistake is assuming that the learning rate is a model weight. It is not. It is a hyperparameter controlling the optimizer.

---

# 4. THE MATHEMATICS OF HYPERPARAMETER OPTIMIZATION

Hyperparameter optimization can be formulated as an optimization problem.

Let:

θ represent model parameters.

Let:

λ represent hyperparameters.

The model learns parameters by minimizing a training loss:

θ*(λ) = argminθ Ltrain(θ, λ)

The quality of the resulting model is then evaluated using validation loss:

Lvalidation(θ*(λ))

Our objective is:

λ* = argminλ Lvalidation(θ*(λ))

This is the mathematical foundation of hyperparameter optimization.

In simple terms:

1. Choose a hyperparameter configuration.
2. Train the model.
3. Evaluate validation performance.
4. Change the configuration.
5. Repeat the experiment.
6. Select the best-performing configuration.

The training process is nested inside the hyperparameter optimization process.

## 4.1 Understanding the optimization function

Suppose we have:

λ = (learning_rate, batch_size, hidden_units)

One possible configuration is:

λ1 = (0.001, 32, 64)

Another is:

λ2 = (0.01, 64, 128)

We train both configurations and compare their validation losses.

Suppose:

Lvalidation(λ1) = 0.24

Lvalidation(λ2) = 0.17

The second configuration performs better on this validation experiment.

However, validation performance alone does not guarantee better performance on every future dataset.

The final model must be evaluated on an independent test set.

---

# 5. THE LEARNING RATE

The learning rate is one of the most influential neural network hyperparameters.

It controls how much the optimizer changes model parameters during training.

The basic gradient descent update is:

θnew = θold - η∇L(θ)

Where:

- θ represents model parameters.
- η represents the learning rate.
- ∇L represents the loss gradient.

## 5.1 Small learning rate

A very small learning rate produces small updates.

Advantages:
- More gradual parameter adjustments.
- Can support stable training.

Disadvantages:
- Training may take longer.
- Progress can be slow.

## 5.2 Large learning rate

A very large learning rate produces larger updates.

Advantages:
- Can make rapid initial progress.

Disadvantages:
- May overshoot useful parameter values.
- Can cause unstable training.
- May prevent convergence.

## 5.3 Learning rate comparison

| Learning rate | Possible behaviour |
|---|---|
| 0.00001 | Very slow learning |
| 0.0001 | Small updates |
| 0.001 | Common starting value for Adam |
| 0.01 | Larger updates |
| 0.1 | May be unstable depending on the model |

These are illustrative starting points, not universal rules.

## 5.4 Mathematical example

Consider:

L(w) = (w - 4)²

Its derivative is:

dL/dw = 2(w - 4)

Suppose:

w₀ = 0

η = 0.1

The gradient is:

dL/dw = 2(0 - 4)

dL/dw = -8

The updated parameter is:

w₁ = 0 - 0.1(-8)

w₁ = 0.8

The new loss is:

L(0.8) = (0.8 - 4)²

L(0.8) = 10.24

The original loss was:

L(0) = 16

The loss has decreased.

This demonstrates how the learning rate controls the size of the update.

---

# 6. BATCH SIZE OPTIMIZATION

Batch size determines how many training examples are processed before an optimizer update.

Suppose a dataset contains 1,000 observations.

If batch size = 100:

Number of batches = 1000 / 100

Number of batches = 10

Therefore, one epoch contains ten batches.

If batch size = 50:

Number of batches = 1000 / 50

Number of batches = 20

The optimizer performs twenty updates per epoch.

## 6.1 Common batch sizes

| Batch size | Characteristics |
|---|---|
| 16 | Small batches |
| 32 | Common starting point |
| 64 | Medium batches |
| 128 | Larger batches |
| 256 | Larger memory requirement |

The appropriate batch size depends on:

- Dataset size.
- Model architecture.
- Available memory.
- Training hardware.
- Optimization behaviour.

## 6.2 Mathematical formulation

For N training observations and batch size B:

Number of batches per epoch:

K = ceil(N/B)

For N = 1,000 and B = 128:

K = ceil(1000/128)

K = 8

The last batch contains the remaining observations.

---

# 7. NUMBER OF EPOCHS

An epoch represents one complete pass through the training dataset.

If a neural network trains for 100 epochs, it processes the training dataset one hundred times.

However, more epochs do not automatically produce a better model.

A network can eventually memorize training observations rather than generalize to unseen examples.

This is overfitting.

## 7.1 Training and validation loss

Training loss measures model error on training observations.

Validation loss measures model error on validation observations.

Typical behaviours:

- Both losses decrease: the model is learning.
- Training loss decreases while validation loss increases: possible overfitting.
- Both losses remain high: possible underfitting.
- Both losses stabilize: training may have converged.

## 7.2 Early stopping

Early stopping terminates training when validation performance stops improving.

Example:

- Epoch 10: validation loss = 0.40
- Epoch 20: validation loss = 0.28
- Epoch 30: validation loss = 0.21
- Epoch 40: validation loss = 0.19
- Epoch 50: validation loss = 0.23

Epoch 40 produced the best validation loss.

Continuing training may not improve generalization.

---

# 8. NETWORK ARCHITECTURE OPTIMIZATION

Neural network architecture determines how computational units are organized.

Important architectural choices include:

- Number of hidden layers.
- Number of neurons per layer.
- Activation functions.
- Connectivity patterns.

Consider three architectures:

Architecture A:

Input → 16 neurons → Output

Architecture B:

Input → 64 neurons → 32 neurons → Output

Architecture C:

Input → 128 neurons → 64 neurons → 32 neurons → Output

A more complicated architecture is not necessarily better.

Increasing model capacity may:

- Improve the ability to learn complex patterns.
- Increase computational requirements.
- Increase overfitting risk.
- Require additional training data.

Architecture selection should therefore be based on measured performance.

---

# 9. GRID SEARCH

Grid search evaluates every combination in a predefined parameter grid.

Suppose we choose:

Learning rates:

[0.001, 0.01, 0.1]

Hidden layer sizes:

[(32,), (64,), (64, 32)]

The total number of configurations is:

3 × 3 = 9

Every combination is evaluated.

## 9.1 Grid search architecture

```mermaid
flowchart TD
    A[Define Hyperparameter Grid] --> B[Generate Combinations]
    B --> C[Train Configuration 1]
    B --> D[Train Configuration 2]
    B --> E[Train Configuration 3]
    C --> F[Evaluate Validation Score]
    D --> F
    E --> F
    F --> G[Compare Results]
    G --> H[Select Best Configuration]
```

## 9.2 Advantages

- Easy to understand.
- Systematic.
- Reproducible.
- Useful for small search spaces.

## 9.3 Disadvantages

- Can become computationally expensive.
- Tests combinations that may be unhelpful.
- Does not automatically prioritize promising regions.

---

# 10. RANDOM SEARCH

Random search selects configurations randomly from predefined parameter distributions.

Unlike grid search, it does not evaluate every possible combination.

For example:

- Learning rate: randomly selected from a distribution.
- Batch size: selected from [16, 32, 64, 128].
- Hidden units: selected from [32, 64, 128].
- Regularization: randomly sampled.

Random search can explore a wider variety of values with a fixed computational budget.

## 10.1 Grid search versus random search

| Feature | Grid Search | Random Search |
|---|---|---|
| Selection | Every combination | Random combinations |
| Search | Systematic | Probabilistic |
| Computational cost | Can be high | Budget-controlled |
| Continuous values | Requires discretization | Can sample distributions |
| Best use | Small search spaces | Larger search spaces |

---

# 11. BAYESIAN OPTIMIZATION

Bayesian optimization uses previous experiments to decide which configuration should be evaluated next.

Instead of selecting every combination independently, it builds a probabilistic model of the objective function.

The process is:

1. Evaluate initial configurations.
2. Build a surrogate model.
3. Estimate promising regions.
4. Use an acquisition function.
5. Select the next configuration.
6. Evaluate the model.
7. Update the surrogate model.
8. Repeat.

Two important concepts are:

**Surrogate model:** An approximation of the expensive objective function.

**Acquisition function:** A mathematical strategy for selecting the next experiment.

Popular approaches include Gaussian-process-based optimization and tree-structured Parzen estimators.

Bayesian optimization is useful when each model training experiment is expensive.

---

# 12. CROSS-VALIDATION

Cross-validation helps estimate how well a model performs across different subsets of data.

In k-fold cross-validation:

1. Divide the dataset into k folds.
2. Train using k-1 folds.
3. Evaluate using the remaining fold.
4. Repeat until every fold has served as validation data.
5. Calculate the average score.

The average validation score is:

CV Score = (1/k) Σ Scoreᵢ

For five-fold cross-validation:

CV Score = (Score₁ + Score₂ + Score₃ + Score₄ + Score₅) / 5

Example:

| Fold | Accuracy |
|---|---:|
| 1 | 0.88 |
| 2 | 0.91 |
| 3 | 0.89 |
| 4 | 0.90 |
| 5 | 0.92 |

Mean accuracy:

(0.88 + 0.91 + 0.89 + 0.90 + 0.92) / 5

Mean accuracy = 0.90

Cross-validation is especially useful when the dataset is limited.

Important: Preprocessing must be fitted separately within each training fold. Pipelines help prevent data leakage.

---

# 13. REGULARIZATION AS A HYPERPARAMETER

Lesson 09 introduced regularization.

We now connect regularization with hyperparameter optimization.

L2 regularization modifies the objective:

Ltotal = Ldata + λΣw²

Where:

- Ldata is the original loss.
- λ is the regularization strength.
- w represents model weights.

A small λ applies a weaker penalty.

A large λ applies a stronger penalty.

The engineer searches for a useful regularization value.

The objective is not to maximize regularization.

It is to balance model complexity and generalization.

---

# 14. OPTIMIZATION WORKFLOW

A complete hyperparameter optimization experiment follows this process:

```mermaid
flowchart TD
    A[Collect Dataset] --> B[Inspect Data]
    B --> C[Split Training and Test Data]
    C --> D[Prepare Preprocessing Pipeline]
    D --> E[Define Search Space]
    E --> F[Select Search Strategy]
    F --> G[Train Candidate Models]
    G --> H[Evaluate Validation Performance]
    H --> I{Search Budget Remaining?}
    I -->|Yes| G
    I -->|No| J[Select Best Configuration]
    J --> K[Evaluate on Test Set]
    K --> L[Document Results]
    L --> M[Save Final Model]
```

The test dataset must not be used repeatedly to select hyperparameters.

Doing so would cause information leakage from the test set into model selection.

---

# 15. PRACTICAL PYTHON IMPLEMENTATION

We will use:

- Python.
- NumPy.
- Pandas.
- Matplotlib.
- Scikit-learn.

The experiment will compare different neural network configurations.

The dataset will be generated programmatically, so no external dataset download is necessary.

Main experiment:

1. Generate a classification dataset.
2. Divide observations into training and test sets.
3. Build a preprocessing and classification pipeline.
4. Define a parameter grid.
5. Perform grid search.
6. Perform random search.
7. Compare the results.
8. Evaluate the selected model.
9. Generate graphs.
10. Save the experiment results.

## 15.1 Important implementation principle

All preprocessing must be performed within the training pipeline.

This prevents the scaler from learning information from validation or test observations.

We will use Scikit-learn's Pipeline to accomplish this.

## 15.2 Python implementation location

Save the implementation as:

04-PYTHON-CODE/lesson_10.py

The implementation will use GridSearchCV and RandomizedSearchCV.

---

# 16. UNDERSTANDING OPTIMIZATION RESULTS

A hyperparameter search may produce a results table like this:

| Configuration | Learning Rate | Hidden Layers | Alpha | Validation Accuracy |
|---|---:|---|---:|---:|
| A | 0.001 | 32 | 0.0001 | 0.87 |
| B | 0.001 | 64, 32 | 0.001 | 0.91 |
| C | 0.01 | 64 | 0.01 | 0.89 |
| D | 0.01 | 128, 64 | 0.1 | 0.86 |

Configuration B has the highest validation accuracy in this illustrative example.

However, the final choice should also consider:

- Computational cost.
- Training time.
- Model complexity.
- Stability.
- Generalization.
- Test-set performance.

The most accurate configuration is not always the most practical engineering solution.

---

# 17. IMPORTANT OPTIMIZATION METRICS

## Accuracy

Accuracy measures the fraction of correct predictions.

Accuracy = Correct Predictions / Total Predictions

## Precision

Precision measures the fraction of positive predictions that are correct.

Precision = TP / (TP + FP)

## Recall

Recall measures the fraction of actual positive examples correctly identified.

Recall = TP / (TP + FN)

## F1 Score

F1 combines precision and recall.

F1 = 2 × (Precision × Recall) / (Precision + Recall)

## Log Loss

Log loss evaluates predicted probabilities and penalizes confident incorrect predictions.

The appropriate evaluation metric depends on the problem.

For imbalanced classification, accuracy alone may be misleading.

---

# 18. COMMON HYPERPARAMETER OPTIMIZATION MISTAKES

1. Selecting configurations using test-set performance.
2. Using an excessively large search space.
3. Ignoring computational cost.
4. Forgetting feature scaling.
5. Comparing models using different validation procedures.
6. Changing multiple variables without recording experiments.
7. Ignoring random seeds and reproducibility.
8. Assuming the largest architecture is the best.
9. Training for too many epochs.
10. Ignoring class imbalance.
11. Fitting preprocessing on the complete dataset before splitting.
12. Treating one validation result as universal evidence.

Professional machine learning engineering requires reproducible experiments.

---

# 19. REAL-WORLD APPLICATIONS

Hyperparameter optimization is used in:

**Computer vision**
- Convolutional network architecture selection.
- Learning rate tuning.
- Image classification optimization.

**Natural language processing**
- Transformer configuration.
- Learning rate scheduling.
- Batch size selection.

**Recommendation systems**
- Embedding dimensions.
- Regularization strength.
- Training configurations.

**Forecasting**
- Network architecture.
- Window sizes.
- Training parameters.

**Industrial AI**
- Defect detection.
- Predictive maintenance.
- Sensor classification.

**Large language models**
- Training configurations.
- Optimizer parameters.
- Learning rate schedules.
- Fine-tuning configurations.

---

# 20. PRACTICAL EXERCISES

Complete these experiments using Python.

### Exercise 1 — Learning Rate

Test:

- 0.0001
- 0.001
- 0.01
- 0.1

Record validation performance.

Explain why the configurations behave differently.

### Exercise 2 — Batch Size

Compare:

- 16
- 32
- 64
- 128

Record training time and model performance.

### Exercise 3 — Architecture

Compare:

- (16,)
- (32,)
- (64,)
- (64, 32)
- (128, 64)

Determine whether deeper architectures improve validation performance.

### Exercise 4 — Grid Search

Create a parameter grid and evaluate all combinations.

Calculate the total number of experiments before execution.

### Exercise 5 — Random Search

Run randomized hyperparameter search.

Compare its results with grid search.

### Exercise 6 — Cross-Validation

Perform five-fold cross-validation.

Calculate the mean and standard deviation of the validation score.

### Exercise 7 — Regularization

Compare different L2 regularization strengths.

Explain the relationship between regularization and model generalization.

### Exercise 8 — Engineering Report

Create a table containing:

- Experiment number.
- Hyperparameter configuration.
- Validation accuracy.
- Training duration.
- Selected model.
- Observations.

Explain which configuration you recommend and why.

---

# 21. KNOWLEDGE ASSESSMENT

Answer the following questions.

1. What is hyperparameter optimization?
2. What is the difference between model parameters and hyperparameters?
3. What is the purpose of a learning rate?
4. What happens when the learning rate is too large?
5. What is batch size?
6. How does batch size affect optimizer updates?
7. What is an epoch?
8. Explain early stopping.
9. What is grid search?
10. What is random search?
11. How does Bayesian optimization work?
12. What is cross-validation?
13. Why should the test dataset remain separate?
14. What is data leakage?
15. Why is regularization part of hyperparameter optimization?
16. How do we select the best neural network configuration?

---

# 22. COMPLETION CHECKLIST

- [ ] Understand parameters and hyperparameters.
- [ ] Explain learning rate.
- [ ] Explain batch size.
- [ ] Understand epochs and early stopping.
- [ ] Understand architecture optimization.
- [ ] Implement grid search.
- [ ] Implement random search.
- [ ] Understand Bayesian optimization.
- [ ] Perform cross-validation.
- [ ] Compare model configurations.
- [ ] Generate performance graphs.
- [ ] Document experiment results.
- [ ] Evaluate the selected model on independent test data.

---

# 23. LESSON SUMMARY

Hyperparameter optimization is an essential part of machine learning engineering.

A neural network's performance depends not only on its learned weights and biases but also on the configuration used during training.

Grid search, random search and Bayesian optimization provide different strategies for finding useful configurations.

Cross-validation helps evaluate model stability, while a separate test dataset provides an independent final evaluation.

The central engineering principle is:

**Do not assume that a model configuration is optimal. Design experiments, measure performance, compare results and justify your decisions using evidence.**

---

# 24. NEXT LESSON

**LESSON 11 — MODEL EVALUATION, PERFORMANCE METRICS AND CONFUSION MATRICES**

We will explore how to evaluate machine learning systems using accuracy, precision, recall, F1 score, ROC curves, AUC and confusion matrices.

**MONTH 07 — NEURAL NETWORKS**

LEARN → DERIVE → IMPLEMENT → EXPERIMENT → EVALUATE → DOCUMENT → PUBLISH

End of Lesson 10.
