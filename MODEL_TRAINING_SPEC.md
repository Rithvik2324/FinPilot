# FinPilot Model Training Spec

## Current State

Current backend scoring should be treated as rule-based guidance, not validated prediction.

## Future Model Objective

Predict a clearly defined business distress event over a fixed horizon.

Example:
- target = EMI missed within next 90 days

## Training Requirements

- real historical business data
- stable label definition
- enough positive cases
- train, validation, and test splits by business and time
- no leakage from future data

## Recommended Evaluation

- ROC-AUC
- PR-AUC
- calibration curve
- false positive rate
- false negative rate
- performance by sector and business size

## Deployment Requirements

- keep model versioned
- keep feature schema versioned
- monitor prediction drift
- log inference inputs and outputs
- retrain on schedule with approval

## Product Rule

Do not market a future model as accurate until it has:
- real-world validation
- calibration evidence
- segment-wise reporting
- monitoring in production
