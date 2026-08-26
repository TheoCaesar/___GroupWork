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
