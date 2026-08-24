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

No completed experiments yet.

