# Splitting and Leakage

## Core idea
Use training to fit, validation to select and test for final evaluation. Split by time or group when random splitting would leak related observations.

## Engineering checklist
- Define the task and unit of observation.
- Identify features, target and prediction-time availability.
- Establish a baseline.
- Select a split strategy that matches the data.
- Record assumptions, metrics, random seeds and versions.
- Inspect errors and document limitations.
- Explain the result to a non-technical stakeholder.

## Questions
1. What problem does this technique solve?
2. What assumptions does it make?
3. What can go wrong?
4. How should it be evaluated?
5. When would another method be preferable?

## Practice
Build a reproducible experiment, compare a baseline with one alternative and write a short interpretation.