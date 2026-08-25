# Project Context: Pneumonia Detection from Chest X-Rays

Last updated: 2026-08-25

## Purpose of This File

Read this file first whenever returning to the project. It is a compact handoff for quickly reloading the project goal, current methodological stance, and next actions.

## Project Summary

This is a university Deep Learning final project in the Application Track.

Project title:

**Pneumonia Detection from Chest X-Rays Using Deep Learning**

The project applies deep learning to binary chest X-ray classification:

- `NORMAL`
- `PNEUMONIA`

The planned dataset is the Kaggle **Chest X-Ray Images (Pneumonia)** dataset, commonly described as containing about 5,863 JPEG images arranged into train, validation, and test directories. This description must be verified from the actual local dataset before training or reporting.

## Central Research Question

To what extent does transfer learning with an ImageNet-pretrained ResNet-50 improve pneumonia classification from chest X-rays compared with a simple CNN trained from scratch?

## Core Experimental Comparison

The required comparison is:

| Model | Purpose |
|---|---|
| Simple CNN from scratch | Baseline trained only on the chest X-ray dataset |
| ImageNet-pretrained ResNet-50 | Transfer learning model adapted for binary classification |

If compute permits, compare:

| ResNet Variant | Purpose |
|---|---|
| Frozen backbone | Tests ResNet-50 as a feature extractor |
| Fine-tuned deeper layers | Tests whether adapting pretrained features improves performance |

## Key Methodological Rules

- Do not fabricate results, citations, dataset characteristics, or model performance.
- Audit the actual dataset programmatically before implementation claims are made.
- Keep the test set untouched until final evaluation.
- If the supplied validation split is too small, create a defensible validation split from training data only.
- Prevent train-validation-test leakage.
- Emphasize pneumonia recall/sensitivity, because false negatives are clinically important.
- Do not claim clinical readiness. This is a classroom deep learning classifier, not a validated diagnostic system.
- Use concise, modular PyTorch code that the team can explain during a viva.

## Minimum Metrics

Report for each final model:

- Accuracy
- Precision
- Recall/sensitivity for pneumonia
- F1-score
- Specificity
- Confusion matrix with TP, TN, FP, FN
- ROC-AUC if probability outputs are available

## Current Status

Completed:

- Phase 1 research question and experimental design drafted in chat.
- Documentation structure initialized.
- Fast Phase 2 dataset audit completed and documented.
- Stratified train/validation split created from `data/train`.
- Initial PyTorch project structure and data/model scaffolding created.
- Local `.venv` created, but PyTorch installation did not complete.

Not yet completed:

- Exact duplicate or near-duplicate audit
- Full training loop
- Training/evaluation execution
- Experiment execution
- Literature review
- Final report
- Presentation/viva preparation

## Immediate Next Step

Complete PyTorch/torchvision installation, then verify the data loaders and model dry runs.

Expected work:

1. Install dependencies from `requirements.txt`.
2. Run `python -m src.train --model cnn`.
3. Run `python -m src.train --model resnet50_frozen`.
4. Implement full training loop with validation metrics and checkpointing.
5. Keep `data/test` untouched until final evaluation.

## Documentation Map

| File | Purpose |
|---|---|
| `PROJECT_CONTEXT.md` | Fast project reload for future sessions |
| `docs/HANDOFF.md` | Dated high-level work log and next steps |
| `docs/README.md` | Documentation index and usage rules |
| `docs/REPRODUCIBILITY.md` | Environment, seeds, commands, and replication checklist |
| `docs/DATA_AUDIT.md` | Dataset inspection results and split decisions |
| `docs/EXPERIMENT_LOG.md` | Record of model runs and hyperparameters |
| `docs/RESULTS_TRACKER.md` | Final metrics, confusion matrices, and result tables |
| `docs/LITERATURE_REVIEW.md` | Verified academic sources and notes |
