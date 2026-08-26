# Reproducibility Notes

Last updated: 2026-08-26

This document records everything needed to rerun the project and explain how results were produced.

## Environment

| Item | Value |
|---|---|
| Operating system | Windows |
| Python version | 3.12.13 in project `.venv` |
| PyTorch version | 2.11.0+cu128 |
| Torchvision version | 0.26.0+cu128 |
| CUDA available | True |
| GPU model | NVIDIA T600 Laptop GPU |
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
| Local path | `C:\Users\nexa\Desktop\school\DL\project\___GroupWork\data` |
| Download date | TBD |
| Original split used? | Original train/test present; original validation split not used for model selection |
| Custom validation split used? | Yes, stratified 15% split from `data/train`, seed 42 |
| Test set untouched until final evaluation? | Yes; training and evaluation so far used only training-derived validation data |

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
| Global seed | 42 |
| Train/validation split seed | 42 |

## Installation

Record the final setup commands here once the code environment is created.

```powershell
py -3.12 -m venv .\.venv
.\.venv\Scripts\python.exe -m ensurepip --upgrade
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128
```

Dependency install status as of 2026-08-26:

- `.venv` exists and imports required dependencies successfully.
- Training environment has CUDA available.
- ResNet-50 ImageNet weights have been downloaded to the local torch cache.

## Main Commands

Dataset audit:

```powershell
.\.venv\Scripts\python.exe .\scripts\audit_dataset.py --data-dir .\data --output .\results\dataset_audit.json --skip-hashes
```

Hash/verify dataset audit:

```powershell
.\.venv\Scripts\python.exe .\scripts\audit_dataset.py --data-dir .\data --output .\results\dataset_audit_with_hashes.json --verify-images
```

Hash/verify audit status:

- Completed on 2026-08-26.
- Unreadable files: 0.
- Exact duplicate groups: 30.
- Images inside duplicate groups: 62.
- Cross-split exact duplicate groups: 0.

Train CNN baseline:

```powershell
.\.venv\Scripts\python.exe -m src.train --model cnn --run-id cnn_baseline_cuda
```

Train frozen ResNet-50:

```powershell
.\.venv\Scripts\python.exe -m src.train --model resnet50_frozen --run-id resnet50_frozen_cuda
```

Train fine-tuned ResNet-50 layer4:

```powershell
.\.venv\Scripts\python.exe -m src.train --model resnet50_layer4 --batch-size 16 --run-id resnet50_layer4_cuda
```

Smoke-check commands:

```powershell
.\.venv\Scripts\python.exe -m src.train --model cnn --epochs 1 --max-train-batches 2 --max-val-batches 2 --run-id smoke_cnn_cuda
.\.venv\Scripts\python.exe -m src.train --model resnet50_frozen --epochs 1 --max-train-batches 1 --max-val-batches 1 --run-id smoke_resnet50_frozen_cuda
```

Evaluate final checkpoints:

```powershell
# Validation-only evaluation for model selection; does not touch data/test.
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split val --batch-size 16 --run-id resnet50_layer4_cuda_val --export-probabilities --sweep-thresholds

# Fine validation threshold sweep around the default operating region.
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split val --batch-size 16 --run-id resnet50_layer4_cuda_val_fine_sweep --sweep-thresholds --threshold-start 0.35 --threshold-stop 0.55 --threshold-step 0.01

# Final ResNet-50 layer4 test evaluation.
# This command was run once after the model and threshold were frozen.
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split test --batch-size 16 --threshold 0.45 --run-id resnet50_layer4_cuda_test_t045 --export-probabilities

# Final CNN baseline test evaluation.
# This command was run once after the CNN checkpoint and threshold were frozen.
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\cnn_baseline_cuda_best.pt --split test --batch-size 32 --threshold 0.50 --run-id cnn_baseline_cuda_test_t050 --export-probabilities
```

Generate figures:

```powershell
.\.venv\Scripts\python.exe .\scripts\generate_academic_artifacts.py
```

## Reproduction Checklist

- [x] Dataset location documented.
- [x] Fast dataset audit completed.
- [x] Validation strategy documented.
- [x] Dependencies pinned or recorded.
- [x] Seeds recorded for split generation.
- [x] Training commands recorded.
- [x] Checkpoint paths recorded.
- [x] Metric computation code documented.
- [x] Exact duplicate hash audit completed.
- [x] Final ResNet-50 layer4 test evaluation performed once after freezing model and threshold.
- [x] CNN final test evaluation performed once after freezing model and threshold.
- [x] Final figures and tables traceable to saved result files.
