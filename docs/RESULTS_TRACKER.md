# Results Tracker

Last updated: 2026-08-26

This file is for final or near-final quantitative results. Only record actual computed results here.

## Final Test Results

Final test evaluations were run once after freezing each selected model and threshold.

Selected model settings:

- CNN checkpoint: `checkpoints/cnn_baseline_cuda_best.pt`
- CNN threshold: `0.50`
- CNN test artifacts: `results/evaluations/cnn_baseline_cuda_test_t050/`
- ResNet-50 checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`
- ResNet-50 threshold: `0.45`
- ResNet-50 test artifacts: `results/evaluations/resnet50_layer4_cuda_test_t045/`

| Model | Accuracy | Precision | Recall/Sensitivity | Specificity | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| CNN from scratch | 0.7532 | 0.7177 | 0.9974 | 0.3462 | 0.8348 | 0.9398 |
| ResNet-50 layer4 fine-tuned | 0.8381 | 0.7955 | 0.9974 | 0.5726 | 0.8851 | 0.9788 |

## Confusion Matrices

### CNN From Scratch

|  | Predicted NORMAL | Predicted PNEUMONIA |
|---|---:|---:|
| Actual NORMAL | TN: 81 | FP: 153 |
| Actual PNEUMONIA | FN: 1 | TP: 389 |

### ResNet-50

|  | Predicted NORMAL | Predicted PNEUMONIA |
|---|---:|---:|
| Actual NORMAL | TN: 134 | FP: 100 |
| Actual PNEUMONIA | FN: 1 | TP: 389 |

## Interpretation Notes

- Both final models achieved very high held-out test pneumonia recall/sensitivity: `0.9974`.
- Both models missed 1 pneumonia image out of 390 pneumonia test images.
- ResNet-50 layer4 performed better overall: higher accuracy, precision, specificity, F1, and ROC-AUC.
- The most important difference is false positives: CNN had 153 false positives, while ResNet-50 had 100.
- The main weakness for both models is specificity, especially for the CNN.
- Final test performance is lower than validation performance, so the final story should emphasize generalization tradeoffs instead of only the high validation metrics.

Required interpretation:

- Which model had better pneumonia recall? They tied at `0.9974`.
- Which model had fewer false negatives? They tied with `1` false negative each.
- Did higher accuracy correspond to better medically relevant behavior? ResNet-50 had higher accuracy while preserving the same pneumonia recall and reducing false positives.
- Were there tradeoffs between sensitivity and specificity? Yes: both models prioritized sensitivity, but ResNet-50 had a better sensitivity/specificity balance.
- Are results stable enough to support the conclusion? The validation-to-test drop means conclusions should be cautious, but the final test comparison supports ResNet-50 as the stronger model.

## Figures Produced

- [x] Dataset distribution chart: `results/figures/dataset_distribution_original.png`
- [x] Derived split distribution chart: `results/figures/dataset_distribution_derived_split.png`
- [x] CNN/ResNet training-validation loss curve: `results/figures/training_validation_loss.png`
- [x] CNN/ResNet validation accuracy curve: `results/figures/training_validation_accuracy.png`
- [x] CNN/ResNet validation F1 curve: `results/figures/validation_f1_by_epoch.png`
- [x] CNN confusion matrix: `results/figures/confusion_matrix_cnn.png`
- [x] ResNet-50 confusion matrix: `results/figures/confusion_matrix_resnet50_layer4.png`
- [x] Final metric comparison: `results/figures/final_test_metrics_comparison.png`
- [x] Final ROC curves: `results/figures/final_test_roc_curves.png`
- [ ] Optional Grad-CAM examples.
