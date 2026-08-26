# Experiment Log

Last updated: 2026-08-26

Record every meaningful training run here. Include failed runs if they reveal useful implementation or methodological information.

## Experiment Template

### Experiment ID: TBD

| Field | Value |
|---|---|
| Date | TBD |
| Model | TBD |
| Purpose | TBD |
| Dataset split | TBD |
| Input size | TBD |
| Preprocessing | TBD |
| Augmentation | TBD |
| Class imbalance strategy | TBD |
| Loss function | TBD |
| Optimizer | TBD |
| Learning rate | TBD |
| Batch size | TBD |
| Epochs | TBD |
| Early stopping | TBD |
| Seed | TBD |
| Checkpoint path | TBD |
| Log/result path | TBD |

Validation results:

| Metric | Value |
|---|---:|
| Accuracy | TBD |
| Precision | TBD |
| Recall/sensitivity | TBD |
| Specificity | TBD |
| F1-score | TBD |
| ROC-AUC | TBD |

Notes:

- TBD

## Planned Experiments

| Experiment | Required? | Question |
|---|---|---|
| Dataset audit | Yes | What data do we actually have, and is the supplied validation split reliable? |
| CNN baseline | Yes | How well does a simple CNN learn from scratch? |
| ResNet-50 transfer learning | Yes | Does pretrained ResNet-50 improve performance over the CNN baseline? |
| Frozen vs fine-tuned ResNet-50 | Optional | Does fine-tuning improve over feature extraction? |
| Weighted vs unweighted loss | Optional | Does imbalance handling improve pneumonia recall or overall balance? |
| Threshold analysis | Optional | Can recall improve by adjusting the decision threshold? |

## Completed Experiments

### Experiment ID: `resnet50_layer4_cuda`

| Field | Value |
|---|---|
| Date | 2026-08-26 |
| Model | ImageNet-pretrained ResNet-50 with layer4 and classifier fine-tuned |
| Purpose | Fine-tuning comparison against CNN baseline and frozen ResNet-50 on the derived train/validation split |
| Dataset split | `results/splits/train_val_split_seed42.json` |
| Input size | 224 x 224 |
| Preprocessing | Convert to RGB, resize, ImageNet normalization |
| Augmentation | Mild rotation, translation, and scale on training only |
| Class imbalance strategy | None |
| Loss function | Cross entropy |
| Optimizer | AdamW |
| Learning rate | 0.001 |
| Weight decay | 0.0001 |
| Batch size | 16 |
| Epochs | 15 maximum |
| Early stopping | Patience 5 on validation F1 |
| Seed | 42 |
| Device | CUDA: NVIDIA T600 Laptop GPU |
| Trainable parameters | 14,968,834 |
| Checkpoint path | `checkpoints/resnet50_layer4_cuda_best.pt` |
| Log/result path | `results/runs/resnet50_layer4_cuda/` |

Best validation result:

| Metric | Value |
|---|---:|
| Best epoch | 11 |
| Validation loss | 0.0183 |
| Accuracy | 0.9910 |
| Precision | 0.9898 |
| Recall/sensitivity | 0.9983 |
| Specificity | 0.9701 |
| F1-score | 0.9940 |
| TP | 580 |
| TN | 195 |
| FP | 6 |
| FN | 1 |
| ROC-AUC | 0.9998 |

Notes:

- These are validation metrics from the derived validation split, not final test metrics.
- The model was selected by validation F1.
- Training completed all 15 scheduled epochs; the best checkpoint was epoch 11.
- This is currently the strongest validation model among the reportable runs, improving validation F1 and pneumonia recall over both the CNN baseline and frozen ResNet-50.
- Validation-only threshold sweep artifacts were saved under `results/evaluations/resnet50_layer4_cuda_val/`.
- Coarse threshold sweep found threshold 0.45 gives 100% validation recall with 6 false positives and 0 false negatives; threshold 0.90 gives the highest coarse-sweep F1 but has 5 false negatives.
- Fine validation sweep artifacts were saved under `results/evaluations/resnet50_layer4_cuda_val_fine_sweep/`.
- Fine sweep from 0.35 to 0.55 in 0.01 steps found thresholds 0.43, 0.44, and 0.45 tie for best validation F1 at 0.9949, with TP 581, TN 195, FP 6, FN 0.
- Recommended validation-selected threshold: 0.45.
- Final selection frozen on 2026-08-26: use `checkpoints/resnet50_layer4_cuda_best.pt` with threshold 0.45 for the one-time held-out test evaluation.
- One-time held-out test evaluation completed after freezing the checkpoint and threshold.

Final held-out test result at threshold 0.45:

| Metric | Value |
|---|---:|
| Accuracy | 0.8381 |
| Precision | 0.7955 |
| Recall/sensitivity | 0.9974 |
| Specificity | 0.5726 |
| F1-score | 0.8851 |
| ROC-AUC | 0.9788 |
| TP | 389 |
| TN | 134 |
| FP | 100 |
| FN | 1 |

Final test artifacts:

- `results/evaluations/resnet50_layer4_cuda_test_t045/metrics.json`
- `results/evaluations/resnet50_layer4_cuda_test_t045/probabilities.csv`

Final test interpretation:

- The model missed only 1 pneumonia case on the held-out test set.
- The selected sensitivity-prioritizing threshold produced 100 false positives, so specificity is the main weakness.
- Final test performance is lower than validation performance; report this as a generalization tradeoff rather than presenting validation numbers as final performance.

### Experiment ID: `resnet50_frozen_cuda`

| Field | Value |
|---|---|
| Date | 2026-08-26 |
| Model | ImageNet-pretrained ResNet-50 with frozen backbone |
| Purpose | Transfer-learning comparison against the CNN baseline on the derived train/validation split |
| Dataset split | `results/splits/train_val_split_seed42.json` |
| Input size | 224 x 224 |
| Preprocessing | Convert to RGB, resize, ImageNet normalization |
| Augmentation | Mild rotation, translation, and scale on training only |
| Class imbalance strategy | None |
| Loss function | Cross entropy |
| Optimizer | AdamW |
| Learning rate | 0.001 |
| Weight decay | 0.0001 |
| Batch size | 32 |
| Epochs | 15 maximum |
| Early stopping | Patience 5 on validation F1 |
| Seed | 42 |
| Device | CUDA: NVIDIA T600 Laptop GPU |
| Trainable parameters | 4,098 |
| Checkpoint path | `checkpoints/resnet50_frozen_cuda_best.pt` |
| Log/result path | `results/runs/resnet50_frozen_cuda/` |

Best validation result:

| Metric | Value |
|---|---:|
| Best epoch | 10 |
| Validation loss | 0.1360 |
| Accuracy | 0.9514 |
| Precision | 0.9755 |
| Recall/sensitivity | 0.9587 |
| Specificity | 0.9303 |
| F1-score | 0.9670 |
| TP | 557 |
| TN | 187 |
| FP | 14 |
| FN | 24 |
| ROC-AUC | Not computed yet |

Notes:

- These are validation metrics from the derived validation split, not final test metrics.
- The model was selected by validation F1.
- Training reached epoch 15 and stopped after 5 epochs without improving beyond epoch 10.
- Compared with `cnn_baseline_cuda`, frozen ResNet-50 had lower validation F1 and lower pneumonia recall, but higher specificity and precision on the selected checkpoint.

### Experiment ID: `cnn_baseline_cuda`

| Field | Value |
|---|---|
| Date | 2026-08-26 |
| Model | Simple CNN baseline |
| Purpose | First full reportable baseline training run on the derived train/validation split |
| Dataset split | `results/splits/train_val_split_seed42.json` |
| Input size | 224 x 224 |
| Preprocessing | Convert to RGB, resize, ImageNet normalization |
| Augmentation | Mild rotation, translation, and scale on training only |
| Class imbalance strategy | None |
| Loss function | Cross entropy |
| Optimizer | AdamW |
| Learning rate | 0.001 |
| Weight decay | 0.0001 |
| Batch size | 32 |
| Epochs | 15 maximum |
| Early stopping | Patience 5 on validation F1 |
| Seed | 42 |
| Device | CUDA: NVIDIA T600 Laptop GPU |
| Trainable parameters | 389,890 |
| Checkpoint path | `checkpoints/cnn_baseline_cuda_best.pt` |
| Log/result path | `results/runs/cnn_baseline_cuda/` |

Best validation result:

| Metric | Value |
|---|---:|
| Best epoch | 10 |
| Validation loss | 0.1192 |
| Accuracy | 0.9604 |
| Precision | 0.9583 |
| Recall/sensitivity | 0.9897 |
| Specificity | 0.8756 |
| F1-score | 0.9738 |
| TP | 575 |
| TN | 176 |
| FP | 25 |
| FN | 6 |
| ROC-AUC | Not computed yet |

Notes:

- These are validation metrics from the derived validation split, not final test metrics.
- The model was selected by validation F1.
- Training reached epoch 15 and stopped after 5 epochs without improving beyond epoch 10.
- Validation behavior was somewhat unstable across epochs, with several swings between high recall/low specificity and high specificity/lower recall. Threshold analysis or calibration may be useful after comparing against ResNet-50.
- Validation-only threshold sweep artifacts were saved under `results/evaluations/cnn_baseline_cuda_val_threshold_sweep/`.
- Threshold 0.50 had the best validation F1 and was frozen for the CNN held-out test evaluation.
- A zero-false-negative validation threshold existed at 0.05, but it sharply reduced specificity and was not selected.

Final held-out test result at threshold 0.50:

| Metric | Value |
|---|---:|
| Accuracy | 0.7532 |
| Precision | 0.7177 |
| Recall/sensitivity | 0.9974 |
| Specificity | 0.3462 |
| F1-score | 0.8348 |
| ROC-AUC | 0.9398 |
| TP | 389 |
| TN | 81 |
| FP | 153 |
| FN | 1 |

Final test artifacts:

- `results/evaluations/cnn_baseline_cuda_test_t050/metrics.json`
- `results/evaluations/cnn_baseline_cuda_test_t050/probabilities.csv`

Final test interpretation:

- The CNN matched ResNet-50 on held-out pneumonia recall and false negatives.
- The CNN produced substantially more false positives than ResNet-50: 153 versus 100.
- This supports ResNet-50 as the stronger final model because it preserved sensitivity while improving specificity and overall ranking quality.

## Smoke Checks

These runs verify implementation mechanics only. Do not report their metrics as experimental findings.

### Smoke Check: `smoke_cnn_cuda`

| Field | Value |
|---|---|
| Date | 2026-08-26 |
| Model | CNN baseline |
| Purpose | Verify CUDA training loop, validation metrics, logging, and checkpoint saving |
| Command | `python -m src.train --model cnn --epochs 1 --max-train-batches 2 --max-val-batches 2 --run-id smoke_cnn_cuda` |
| Device | CUDA |
| Trainable parameters | 389,890 |
| Checkpoint path | `checkpoints/smoke_cnn_cuda_best.pt` |
| Log path | `results/runs/smoke_cnn_cuda/` |
| Reportable? | No |

### Smoke Check: `smoke_resnet50_frozen_cuda`

| Field | Value |
|---|---|
| Date | 2026-08-26 |
| Model | Frozen ResNet-50 |
| Purpose | Verify CUDA training loop, pretrained model, validation metrics, logging, and checkpoint saving |
| Command | `python -m src.train --model resnet50_frozen --epochs 1 --max-train-batches 1 --max-val-batches 1 --run-id smoke_resnet50_frozen_cuda` |
| Device | CUDA |
| Trainable parameters | 4,098 |
| Checkpoint path | `checkpoints/smoke_resnet50_frozen_cuda_best.pt` |
| Log path | `results/runs/smoke_resnet50_frozen_cuda/` |
| Reportable? | No |
