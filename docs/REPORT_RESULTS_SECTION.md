# Draft Report Results Section

Last updated: 2026-08-26

This is a report-ready draft section for the final academic write-up. It should be edited for the required course format, but the numbers and artifact references are tied to saved project outputs.

## Results

### Dataset Summary

The dataset audit confirmed 5,856 JPEG chest X-ray images across the supplied train, validation, and test folders. The original validation split contained only 16 images, with 8 `NORMAL` and 8 `PNEUMONIA` examples, making it too small for reliable model selection. Therefore, a stratified train/validation split was created from the original training folder only, preserving the held-out test split for final evaluation.

The derived training split contained 4,434 images, with 1,140 `NORMAL` and 3,294 `PNEUMONIA` examples. The derived validation split contained 782 images, with 201 `NORMAL` and 581 `PNEUMONIA` examples. The final held-out test split contained 624 images, with 234 `NORMAL` and 390 `PNEUMONIA` examples.

Exact duplicate auditing using SHA-256 hashes found 30 duplicate groups containing 62 images. These duplicate groups occurred only within individual original splits: 24 groups within `train` and 6 groups within `test`. No exact duplicate group crossed train, validation, or test boundaries. This reduces concern about exact duplicate leakage across splits, although it does not rule out near-duplicate or patient-level overlap.

Recommended figure references:

- Figure 1: `results/figures/dataset_distribution_original.pdf`
- Figure 2: `results/figures/dataset_distribution_derived_split.pdf`

Suggested captions:

- **Figure 1. Original dataset class distribution.** Number of `NORMAL` and `PNEUMONIA` images in the supplied train, validation, and test folders.
- **Figure 2. Derived train/validation split distribution.** Stratified split created from the original training folder for model selection while preserving the held-out test set.

### Validation Performance And Model Selection

Three model configurations were compared on the derived validation split: a CNN baseline trained from scratch, a frozen ImageNet-pretrained ResNet-50, and a ResNet-50 model with `layer4` and the classifier fine-tuned. Validation F1-score was used for checkpoint selection because the task is class-imbalanced and pneumonia recall is clinically important.

The CNN baseline achieved strong validation performance, with F1-score 0.9738 and recall/sensitivity 0.9897. The frozen ResNet-50 achieved higher specificity than the CNN baseline, but lower recall and F1-score. The fine-tuned ResNet-50 `layer4` model produced the strongest validation result, with accuracy 0.9910, recall/sensitivity 0.9983, specificity 0.9701, and F1-score 0.9940 at the default 0.50 threshold.

Because false negatives are important in pneumonia detection, threshold analysis was performed on the validation split before held-out test evaluation. For the fine-tuned ResNet-50 model, thresholds 0.43, 0.44, and 0.45 tied for best validation F1-score and produced zero validation false negatives. Threshold 0.45 was selected for the final ResNet-50 test evaluation before the held-out test set was used. For the CNN baseline, validation threshold sweeping selected threshold 0.50 because it gave the best validation F1-score.

Recommended figure references:

- Figure 3: `results/figures/training_validation_loss.pdf`
- Figure 4: `results/figures/validation_f1_by_epoch.pdf`

Suggested captions:

- **Figure 3. Training and validation loss across epochs.** Loss curves for the CNN baseline and fine-tuned ResNet-50 `layer4` model.
- **Figure 4. Validation F1-score across epochs.** Validation F1-score trends used to compare model behavior during training.

### Final Held-Out Test Performance

Final test evaluation was performed once per selected model after freezing model checkpoints and thresholds. The CNN baseline used checkpoint `checkpoints/cnn_baseline_cuda_best.pt` with threshold 0.50. The ResNet-50 model used checkpoint `checkpoints/resnet50_layer4_cuda_best.pt` with threshold 0.45.

| Model | Threshold | Accuracy | Precision | Recall/Sensitivity | Specificity | F1-score | ROC-AUC | TP | TN | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CNN baseline | 0.50 | 0.7532 | 0.7177 | 0.9974 | 0.3462 | 0.8348 | 0.9398 | 389 | 81 | 153 | 1 |
| ResNet-50 layer4 | 0.45 | 0.8381 | 0.7955 | 0.9974 | 0.5726 | 0.8851 | 0.9788 | 389 | 134 | 100 | 1 |

Both models achieved the same held-out test recall/sensitivity of 0.9974, missing only 1 pneumonia case out of 390 pneumonia images. However, the ResNet-50 model showed better overall test performance. It reduced false positives from 153 to 100, improved specificity from 0.3462 to 0.5726, improved precision from 0.7177 to 0.7955, improved F1-score from 0.8348 to 0.8851, and improved ROC-AUC from 0.9398 to 0.9788.

These results suggest that transfer learning with fine-tuned ResNet-50 did not improve pneumonia sensitivity over the CNN baseline on the held-out test set, since both models tied on recall and false negatives. Its main benefit was a better sensitivity-specificity tradeoff: it preserved high pneumonia recall while substantially reducing false-positive predictions among normal images.

Recommended figure references:

- Figure 5: `results/figures/final_test_metrics_comparison.pdf`
- Figure 6: `results/figures/confusion_matrix_cnn.pdf`
- Figure 7: `results/figures/confusion_matrix_resnet50_layer4.pdf`
- Figure 8: `results/figures/final_test_roc_curves.pdf`

Suggested captions:

- **Figure 5. Final held-out test metric comparison.** Comparison of CNN baseline and fine-tuned ResNet-50 `layer4` model on accuracy, precision, recall/sensitivity, specificity, F1-score, and ROC-AUC.
- **Figure 6. CNN baseline confusion matrix on the held-out test set.** The CNN baseline missed 1 pneumonia image and produced 153 false positives.
- **Figure 7. ResNet-50 confusion matrix on the held-out test set.** The fine-tuned ResNet-50 model missed 1 pneumonia image and reduced false positives to 100.
- **Figure 8. Final held-out test ROC curves.** ROC curves computed from saved pneumonia probabilities for the CNN baseline and fine-tuned ResNet-50 model.

### Interpretation

The final results support the value of transfer learning for improving the balance of pneumonia detection performance. The CNN baseline was able to achieve very high sensitivity, but at the cost of poor specificity. The fine-tuned ResNet-50 model maintained the same sensitivity while reducing false positives and improving all other final test metrics. This is important because a model that flags too many normal images as pneumonia may create unnecessary follow-up burden, even if high sensitivity is desirable for avoiding missed pneumonia cases.

At the same time, the validation-to-test performance drop indicates that validation results should not be overstated. The final report should emphasize the held-out test results as the primary evidence. The model is not clinically validated, and the results apply only to this dataset and experimental setup.

### Limitations

The dataset is imbalanced toward pneumonia, and the final test set itself contains more pneumonia than normal images. The original validation split was too small for reliable model selection, requiring a derived validation split from the original training folder. Exact duplicate auditing found no cross-split duplicate leakage, but near-duplicate and patient-level overlap were not assessed. The model was evaluated only on this dataset and should not be interpreted as a clinically deployable diagnostic system.

### Short Conclusion

Fine-tuned ResNet-50 `layer4` was the strongest final model. Compared with the CNN baseline, it preserved the same held-out pneumonia recall of 0.9974 and the same false-negative count of 1, while improving specificity, precision, F1-score, accuracy, ROC-AUC, and reducing false positives by 53. This supports the conclusion that transfer learning improved the overall tradeoff, even though both models achieved equally high pneumonia sensitivity.
