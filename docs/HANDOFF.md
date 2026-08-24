# Handoff Log

This file is the dated high-level project handoff. Each entry should summarize what changed, what evidence was produced, and what should happen next.

## 2026-08-24

### Work Completed

- Established the project as a controlled comparison between:
  - a simple CNN trained from scratch;
  - an ImageNet-pretrained ResNet-50 adapted for binary pneumonia classification.
- Defined the central research question:
  - To what extent does transfer learning with an ImageNet-pretrained ResNet-50 improve pneumonia classification from chest X-rays compared with a simple CNN trained from scratch?
- Identified the key evaluation emphasis:
  - pneumonia-class recall/sensitivity is especially important because false negatives mean pneumonia cases classified as normal.
- Created initial documentation structure:
  - `PROJECT_CONTEXT.md`
  - `docs/README.md`
  - `docs/HANDOFF.md`
  - `docs/REPRODUCIBILITY.md`
  - `docs/DATA_AUDIT.md`
  - `docs/EXPERIMENT_LOG.md`
  - `docs/RESULTS_TRACKER.md`
  - `docs/LITERATURE_REVIEW.md`

### Current Project State

- No dataset audit has been performed yet.
- No training code has been implemented yet.
- No experimental results exist yet.
- No citations have been verified yet.

### Important Methodological Decisions

- The test set must remain untouched until final model evaluation.
- The supplied validation split must be inspected before being trusted.
- If validation is too small, a new validation split should be created from the training set only.
- Accuracy alone will not be used to claim model superiority.
- The final system must be described as a classroom research classifier, not as a clinically validated diagnostic tool.

### Next Recommended Work

1. Start Phase 2 dataset audit.
2. Identify the local dataset path or download/extract the Kaggle dataset.
3. Programmatically compute image counts by split and class.
4. Inspect image dimensions, channels, file formats, unreadable images, and duplicates where feasible.
5. Write the audit results into `docs/DATA_AUDIT.md`.
6. Decide on the validation strategy before implementing training code.

### Open Questions

- Where is the dataset stored locally?
- Is the lecturer-provided LaTeX conference template already available in the workspace?
- Are there constraints on GPU availability, runtime, or required libraries?
- Does the instructor require use of the original Kaggle validation split, or may we create a more reliable validation split from training data?

