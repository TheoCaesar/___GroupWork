# Experiment Log

Last updated: 2026-08-24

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

No reportable model-training experiments yet.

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
