# Results Tracker

Last updated: 2026-08-24

This file is for final or near-final quantitative results. Only record actual computed results here.

## Final Test Results

Do not populate this table until selected models have been evaluated on the untouched test set.

| Model | Accuracy | Precision | Recall/Sensitivity | Specificity | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| CNN from scratch | TBD | TBD | TBD | TBD | TBD | TBD |
| ResNet-50 | TBD | TBD | TBD | TBD | TBD | TBD |

## Confusion Matrices

### CNN From Scratch

|  | Predicted NORMAL | Predicted PNEUMONIA |
|---|---:|---:|
| Actual NORMAL | TN: TBD | FP: TBD |
| Actual PNEUMONIA | FN: TBD | TP: TBD |

### ResNet-50

|  | Predicted NORMAL | Predicted PNEUMONIA |
|---|---:|---:|
| Actual NORMAL | TN: TBD | FP: TBD |
| Actual PNEUMONIA | FN: TBD | TP: TBD |

## Interpretation Notes

TBD.

Required interpretation:

- Which model had better pneumonia recall?
- Which model had fewer false negatives?
- Did higher accuracy correspond to better medically relevant behavior?
- Were there tradeoffs between sensitivity and specificity?
- Are results stable enough to support the conclusion?

## Figures to Produce

- [ ] Dataset distribution chart.
- [ ] CNN training/validation loss curve.
- [ ] CNN training/validation accuracy curve.
- [ ] ResNet-50 training/validation loss curve.
- [ ] ResNet-50 training/validation accuracy curve.
- [ ] CNN confusion matrix.
- [ ] ResNet-50 confusion matrix.
- [ ] Optional Grad-CAM examples.

