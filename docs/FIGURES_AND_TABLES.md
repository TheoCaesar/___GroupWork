# Figures And Tables

Last updated: 2026-08-26

This document tracks academic report/presentation artifacts generated from saved project results.

## Regeneration Command

Run from the project root:

```powershell
.\.venv\Scripts\python.exe .\scripts\generate_academic_artifacts.py
```

The script reads saved audit, training, and evaluation artifacts. It does not train models or change model results.

## Output Directories

| Directory | Purpose |
|---|---|
| `results/figures/` | PNG and PDF figures for reports/slides |
| `results/tables/` | CSV and Markdown result tables |

## Generated Figures

| Figure | File Stem | Purpose |
|---|---|---|
| Original dataset class distribution | `dataset_distribution_original` | Shows class imbalance in supplied train/val/test folders |
| Derived train/validation split distribution | `dataset_distribution_derived_split` | Shows stratified split used for model selection |
| Training and validation loss | `training_validation_loss` | Compares CNN and ResNet-50 optimization behavior |
| Validation accuracy by epoch | `training_validation_accuracy` | Shows validation accuracy trends during training |
| Validation F1 by epoch | `validation_f1_by_epoch` | Shows checkpoint-selection metric over training |
| Final test metric comparison | `final_test_metrics_comparison` | Compares CNN and ResNet-50 on held-out test metrics |
| CNN confusion matrix | `confusion_matrix_cnn` | Shows CNN held-out test TN/FP/FN/TP counts |
| ResNet-50 confusion matrix | `confusion_matrix_resnet50_layer4` | Shows ResNet-50 held-out test TN/FP/FN/TP counts |
| Final test ROC curves | `final_test_roc_curves` | Compares ranking quality using held-out test probabilities |

Each figure is saved as both `.png` and `.pdf`.

Note: the confusion matrix figures are useful for slides or supplementary material. In the main LaTeX report, the final test table already includes TP, TN, FP, and FN counts, so the wide confusion-matrix figure may be omitted if it causes float placement problems.

## Generated Tables

| Table | Path | Purpose |
|---|---|---|
| Final held-out test metrics | `results/tables/final_test_metrics.csv` | Spreadsheet-ready metric table |
| Final held-out test metrics | `results/tables/final_test_metrics.md` | Markdown table for report drafts |

## Academic Use Notes

- Use final test tables for final claims.
- Use validation plots to explain model selection and training behavior, not final performance.
- Mention that both final models tied on pneumonia recall and false negatives.
- Emphasize that ResNet-50 improved the tradeoff by reducing false positives and improving specificity, precision, F1, accuracy, and ROC-AUC.
- Do not change selected thresholds after using held-out test results.
