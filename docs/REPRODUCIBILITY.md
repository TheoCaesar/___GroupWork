# Reproducibility Notes

Last updated: 2026-08-24

This document records everything needed to rerun the project and explain how results were produced.

## Environment

| Item | Value |
|---|---|
| Operating system | TBD |
| Python version | TBD |
| PyTorch version | TBD |
| Torchvision version | TBD |
| CUDA available | TBD |
| GPU model | TBD |
| CPU model | TBD |
| RAM | TBD |

## Repository Structure

Planned structure:

```text
data/
src/
  dataset.py
  models.py
  train.py
  evaluate.py
  utils.py
notebooks/
results/
checkpoints/
docs/
requirements.txt
README.md
```

The exact structure may change slightly if implementation needs justify it.

## Dataset

| Item | Value |
|---|---|
| Dataset name | Chest X-Ray Images (Pneumonia) |
| Source | Kaggle |
| Local path | TBD |
| Download date | TBD |
| Original split used? | TBD |
| Custom validation split used? | TBD |
| Test set untouched until final evaluation? | TBD |

Dataset audit details belong in `DATA_AUDIT.md`.

## Randomness Control

Planned controls:

- Fixed Python random seed.
- Fixed NumPy random seed.
- Fixed PyTorch random seed.
- Deterministic CuDNN settings where practical.
- Record train/validation split seed if a custom validation split is created.

| Seed Purpose | Value |
|---|---|
| Global seed | TBD |
| Train/validation split seed | TBD |

## Installation

Record the final setup commands here once the code environment is created.

```powershell
# TBD
```

## Main Commands

Dataset audit:

```powershell
# TBD
```

Train CNN baseline:

```powershell
# TBD
```

Train ResNet-50:

```powershell
# TBD
```

Evaluate final checkpoints:

```powershell
# TBD
```

Generate figures:

```powershell
# TBD
```

## Reproduction Checklist

- [ ] Dataset location documented.
- [ ] Dataset audit completed.
- [ ] Validation strategy documented.
- [ ] Dependencies pinned or recorded.
- [ ] Seeds recorded.
- [ ] Training commands recorded.
- [ ] Checkpoint paths recorded.
- [ ] Metric computation code documented.
- [ ] Final test evaluation performed once per selected model.
- [ ] Final figures and tables traceable to saved result files.

