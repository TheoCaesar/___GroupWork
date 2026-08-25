# Handoff Log

This file is the dated high-level project handoff. Each entry should summarize what changed, what evidence was produced, and what should happen next.

## 2026-08-25

### Work Completed

- Created reproducible stratified train/validation split from `data/train` only:
  - split file: `results/splits/train_val_split_seed42.json`
  - validation ratio: 15%
  - seed: 42
  - train counts: 1,140 `NORMAL`, 3,294 `PNEUMONIA`
  - validation counts: 201 `NORMAL`, 581 `PNEUMONIA`
- Added initial project implementation structure:
  - `requirements.txt`
  - `scripts/create_splits.py`
  - `src/config.py`
  - `src/dataset.py`
  - `src/models.py`
  - `src/metrics.py`
  - `src/train.py`
  - `src/evaluate.py`
  - `src/utils.py`
- Implemented preprocessing/data-loader design:
  - resize to 224 x 224;
  - convert all images to RGB;
  - ImageNet normalization for compatibility with pretrained ResNet-50;
  - training-only mild rotation/translation/scale augmentation;
  - deterministic validation/test transforms.
- Implemented model definitions:
  - simple CNN baseline;
  - ResNet-50 with frozen-backbone and layer4 fine-tuning options.
- Ran Python syntax checks successfully for all scripts and `src/` modules.
- Created local `.venv` and attempted dependency installation.

### Environment Status

- `.venv` exists but dependency installation was interrupted after a long stall.
- Confirmed installed in `.venv`:
  - `PIL 12.3.0`
  - `numpy 2.5.2`
- Confirmed not installed:
  - `torch`
- Because PyTorch is not available yet, loader/model dry runs have not been executed.

### Next Recommended Work

1. Complete dependency installation in `.venv`, especially `torch` and `torchvision`.
2. Run:
   - `.\.venv\Scripts\python.exe -m src.train --model cnn`
   - `.\.venv\Scripts\python.exe -m src.train --model resnet50_frozen`
3. If dry runs pass, implement the full training loop with validation metrics and checkpointing.
4. Record parameter counts for CNN and ResNet variants.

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
- Added reusable dataset audit script:
  - `scripts/audit_dataset.py`
- Ran fast dataset audit against `data/`.
- Saved audit output:
  - `results/dataset_audit.json`
- Updated `docs/DATA_AUDIT.md` with verified dataset facts.
- Created stratified train/validation split from `data/train` only:
  - `results/splits/train_val_split_seed42.json`
- Added initial PyTorch project structure:
  - `src/config.py`
  - `src/dataset.py`
  - `src/models.py`
  - `src/metrics.py`
  - `src/train.py`
  - `src/evaluate.py`
  - `src/utils.py`
- Added dependency record:
  - `requirements.txt`

### Current Project State

- Fast dataset audit has been performed.
- Validation strategy has been implemented as a reproducible split file.
- Data loading, preprocessing transforms, model definitions, and dry-run training entry point have been scaffolded.
- Full training loop has not been implemented yet.
- No experimental results exist yet.
- No citations have been verified yet.
- PyTorch is not installed in the current bundled Python runtime, so model code has not been executed.

### Important Methodological Decisions

- The test set must remain untouched until final model evaluation.
- The supplied validation split must be inspected before being trusted.
- If validation is too small, a new validation split should be created from the training set only.
- Accuracy alone will not be used to claim model superiority.
- The final system must be described as a classroom research classifier, not as a clinically validated diagnostic tool.
- The supplied validation split has only 16 images and should not be used alone for model selection.
- A stratified validation split should be created from the training set while keeping the test set untouched.
- Implemented validation split uses 15% of `data/train`, seed 42, stratified by class.
- The original `data/test` split remains reserved for final evaluation only.
- The original tiny `data/val` split is not used for model selection.

### Next Recommended Work

1. Install PyTorch/torchvision in the project environment.
2. Run loader/model dry checks:
   - `python -m src.train --model cnn`
   - `python -m src.train --model resnet50_frozen`
3. Implement the full reusable training loop.
4. Add validation metrics and checkpoint selection.
5. Optionally run exact duplicate hashing before training.

### Open Questions

- Is the lecturer-provided LaTeX conference template already available in the workspace?
- Are there constraints on GPU availability, runtime, or required libraries?
- Does the instructor require use of the original Kaggle validation split, or may we create a more reliable validation split from training data?
- Should exact duplicate detection be run now, or is the fast audit sufficient before implementation?
