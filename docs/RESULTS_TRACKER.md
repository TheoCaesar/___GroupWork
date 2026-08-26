# Results Tracker

Last updated: 2026-08-26

This file is for final or near-final quantitative results. Only record actual computed results here.

## Final Test Results

Final test evaluation was run once after freezing the selected model and threshold.

Selected model:

- Checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`
- Run ID: `resnet50_layer4_cuda_test_t045`
- Threshold: `0.45`
- Metrics artifact: `results/evaluations/resnet50_layer4_cuda_test_t045/metrics.json`
- Probability export: `results/evaluations/resnet50_layer4_cuda_test_t045/probabilities.csv`

| Model | Accuracy | Precision | Recall/Sensitivity | Specificity | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| CNN from scratch | TBD | TBD | TBD | TBD | TBD | TBD |
| ResNet-50 layer4 fine-tuned | 0.8381 | 0.7955 | 0.9974 | 0.5726 | 0.8851 | 0.9788 |

## Confusion Matrices

### CNN From Scratch

|  | Predicted NORMAL | Predicted PNEUMONIA |
|---|---:|---:|
| Actual NORMAL | TN: TBD | FP: TBD |
| Actual PNEUMONIA | FN: TBD | TP: TBD |

### ResNet-50

|  | Predicted NORMAL | Predicted PNEUMONIA |
|---|---:|---:|
| Actual NORMAL | TN: 134 | FP: 100 |
| Actual PNEUMONIA | FN: 1 | TP: 389 |

## Interpretation Notes

- The frozen ResNet-50 layer4 model achieved very high held-out test pneumonia recall/sensitivity: `0.9974`.
- The model missed 1 pneumonia image out of 390 pneumonia test images.
- The main tradeoff is specificity: `0.5726`, with 100 normal images incorrectly predicted as pneumonia.
- This behavior is consistent with choosing threshold `0.45` to prioritize avoiding false negatives.
- Test F1 and accuracy are lower than validation, so the final story should emphasize generalization tradeoffs instead of only the high validation metrics.
- ROC-AUC remains high at `0.9788`, suggesting the probability ranking is strong even though the chosen threshold favors sensitivity over specificity.

Required interpretation:

- Which model had better pneumonia recall? TBD until CNN is evaluated on test.
- Which model had fewer false negatives? TBD until CNN is evaluated on test.
- Did higher accuracy correspond to better medically relevant behavior? For the ResNet-50 result, high recall came with lower specificity.
- Were there tradeoffs between sensitivity and specificity? Yes: only 1 FN, but 100 FP.
- Are results stable enough to support the conclusion? Validation-to-test drop means conclusions should be cautious and framed around the saved final test result.

## Figures to Produce

- [ ] Dataset distribution chart.
- [ ] CNN training/validation loss curve.
- [ ] CNN training/validation accuracy curve.
- [ ] ResNet-50 training/validation loss curve.
- [ ] ResNet-50 training/validation accuracy curve.
- [ ] CNN confusion matrix.
- [ ] ResNet-50 confusion matrix.
- [ ] Optional Grad-CAM examples.
