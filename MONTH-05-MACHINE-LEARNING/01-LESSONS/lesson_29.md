# Lesson 29 — Model Interpretation and Explainability

> Month 05 · Machine Learning Engineering · Understand → Implement → Evaluate → Explain

## Why this matters
Engineers must communicate behaviour and investigate errors.

## Learning outcomes
By the end, you should be able to:
1. Explain understanding model behaviour and individual predictions in your own words.
2. Identify the data, assumptions and outputs involved.
3. Implement a small reproducible Python experiment.
4. Choose and interpret a suitable evaluation method.
5. Describe limitations and likely failure modes.

## Core concepts
- Global explanations summarize; local explanations inspect individual cases.
- Permutation importance measures score change after shuffling.
- Correlated features complicate importance.

## Mental model
A machine-learning system learns patterns from examples. Features describe each observation; a target is the value to predict in supervised learning. Training estimates model parameters. Hyperparameters configure the learning procedure. Evaluation estimates how well the fitted system generalizes to unseen data.

Keep these terms separate:
- **Features:** inputs available at prediction time.
- **Target:** outcome the model is trained to predict.
- **Parameters:** values learned during fitting.
- **Hyperparameters:** settings selected by the engineer.
- **Generalization:** performance on new, unseen observations.
- **Leakage:** information enters training that would not legitimately be available at prediction time.

## Engineering workflow
1. State the user problem and decision being supported.
2. Identify the unit of observation, features and target.
3. Inspect types, missing values, duplicates, outliers and class balance.
4. Create a suitable train/validation/test strategy.
5. Establish a simple baseline.
6. Fit preprocessing only on training data, preferably in a pipeline.
7. Compare candidate methods with task-appropriate metrics.
8. Inspect errors and document limitations.
9. Record seeds, package versions and experiment settings.

## Practical exercise
Create a small experiment about **understanding model behaviour and individual predictions**:
- Use a fixed random seed.
- Inspect the data shape and feature definitions.
- Build a baseline before a complex model.
- Train one candidate method.
- Evaluate on held-out data.
- Change one setting and compare the result.
- Write what changed, why it may have changed, and what remains uncertain.

## Check your understanding
- Why is correlation not causation?
- Global versus local explanation?
- What can importance fail to show?

## Deliverable
Submit a Python script or notebook, metric output, a short interpretation and one paragraph about limitations.

## Reflection
- The most important idea is ...
- An assumption I must remember is ...
- A mistake I will avoid is ...
- A real-world use could be ...

**Completion rule:** mark this lesson complete only when you can explain it without copying and reproduce the exercise.