# Project Context: Pneumonia Detection from Chest X-Rays

Last updated: 2026-08-26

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
- Project `.venv` dependencies installed and verified with CUDA-enabled PyTorch.
- CNN and frozen ResNet-50 loader/model dry runs passed on GPU.
- ImageNet ResNet-50 weights downloaded to the local torch cache.
- Full training loop implemented.
- CUDA smoke training checks passed for CNN and frozen ResNet-50.
- Full CNN baseline training completed on CUDA.
- Full frozen ResNet-50 transfer-learning experiment completed on CUDA.
- Full fine-tuned ResNet-50 layer4 experiment completed on CUDA.
- Reusable checkpoint evaluator implemented in `src/evaluate.py`.
- Validation-only evaluation and threshold sweep completed for `resnet50_layer4_cuda`.
- Presentation narrative started in `docs/PRESENTATION_STORY.md`.
- Full hash/verify dataset audit completed; no cross-split exact duplicate leakage detected.
- Final model and threshold frozen before held-out test evaluation.
- One-time final held-out test evaluation completed for frozen ResNet-50 layer4 model at threshold 0.45.
- One-time final held-out test evaluation completed for frozen CNN baseline at threshold 0.50.
- Academic-style figures and final metric tables generated from saved artifacts.
- Draft academic results section created with final tables, figure references, captions, interpretation, and limitations.
- Literature review source set started using PubMed/IEEE/Springer/Nature-family priority sources; BibTeX entries added to `docs/assignment/latex/references.bib`.
- First full LaTeX final-report draft created in `docs/assignment/latex/final_report.tex`.
- Final report requirements checklist created to cross-reference assignment rubric against the LaTeX draft.

Not yet completed:

- Near-duplicate or patient-level overlap audit
- Literature review
- Final report
- Presentation/viva slide assembly

## Immediate Next Step

Use the draft results section, literature review notes, generated figures/tables, and presentation story to assemble the final report and slides.

Expected work:

1. Replace author placeholders in `docs/assignment/latex/final_report.tex`.
2. Use `docs/FINAL_REPORT_REQUIREMENTS_CHECKLIST.md` for the next editing pass.
3. Strengthen missing/weak sections: preprocessing, ablation-style comparison, hyperparameters, and failure modes.
4. Build the LaTeX PDF on a machine with `pdflatex` and `bibtex` installed.
5. Check page count and figure placement against the 5-7 page requirement.
6. Keep near-duplicate or patient-level overlap as a limitation unless additional checks are added.

Latest reportable validation result:

| Run | Model | Best epoch | Accuracy | Recall/sensitivity | Specificity | F1-score | Checkpoint |
|---|---|---:|---:|---:|---:|---:|---|
| `cnn_baseline_cuda` | Simple CNN | 10 | 0.9604 | 0.9897 | 0.8756 | 0.9738 | `checkpoints/cnn_baseline_cuda_best.pt` |
| `resnet50_frozen_cuda` | Frozen ResNet-50 | 10 | 0.9514 | 0.9587 | 0.9303 | 0.9670 | `checkpoints/resnet50_frozen_cuda_best.pt` |
| `resnet50_layer4_cuda` | ResNet-50 layer4 fine-tuned | 11 | 0.9910 | 0.9983 | 0.9701 | 0.9940 | `checkpoints/resnet50_layer4_cuda_best.pt` |

Current validation interpretation:

- Fine-tuned ResNet-50 currently leads on validation F1, accuracy, pneumonia recall, and overall balance.
- CNN remains a useful simpler baseline with strong pneumonia recall but weaker specificity.
- Frozen ResNet-50 was more specific than the CNN baseline, but did not improve F1 or recall.
- Validation ROC-AUC for `resnet50_layer4_cuda` at the saved checkpoint is 0.9998.
- A coarse validation threshold sweep found threshold 0.45 gives 100% recall with 6 false positives and 0 false negatives; threshold 0.90 maximizes coarse-sweep F1 but has 5 false negatives.
- A finer validation sweep from 0.35 to 0.55 found thresholds 0.43, 0.44, and 0.45 tie for best validation F1 at 0.9949, with TP 581, TN 195, FP 6, FN 0.
- Recommended validation-selected threshold: 0.45.
- Frozen final selection: `checkpoints/resnet50_layer4_cuda_best.pt` with threshold 0.45.
- Exact duplicate hash audit found 30 duplicate groups and 62 images, but 0 duplicate groups crossing train/validation/test splits.

Final held-out test result for frozen ResNet-50 layer4 at threshold 0.45:

| Accuracy | Precision | Recall/sensitivity | Specificity | F1-score | ROC-AUC | TP | TN | FP | FN |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.8381 | 0.7955 | 0.9974 | 0.5726 | 0.8851 | 0.9788 | 389 | 134 | 100 | 1 |

Interpretation: the frozen model missed only 1 pneumonia case on the held-out test set, but this sensitivity came with a specificity tradeoff: 100 normal images were predicted as pneumonia.

Final held-out test comparison:

| Model | Threshold | Accuracy | Precision | Recall/sensitivity | Specificity | F1-score | ROC-AUC | TP | TN | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CNN baseline | 0.50 | 0.7532 | 0.7177 | 0.9974 | 0.3462 | 0.8348 | 0.9398 | 389 | 81 | 153 | 1 |
| ResNet-50 layer4 | 0.45 | 0.8381 | 0.7955 | 0.9974 | 0.5726 | 0.8851 | 0.9788 | 389 | 134 | 100 | 1 |

Interpretation: both models tied on pneumonia recall and false negatives, but ResNet-50 reduced false positives by 53 and improved specificity, precision, F1, accuracy, and ROC-AUC.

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
| `docs/FIGURES_AND_TABLES.md` | Academic figure/table inventory and regeneration command |
| `docs/REPORT_RESULTS_SECTION.md` | Draft academic results section with figure/table references |
| `docs/FINAL_REPORT_REQUIREMENTS_CHECKLIST.md` | Cross-reference between assignment requirements and current LaTeX draft |
| `docs/LITERATURE_REVIEW.md` | Verified academic sources and notes |
| `docs/PRESENTATION_STORY.md` | Presentation/viva narrative: what was done, why, how, results, and limitations |
