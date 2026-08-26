# Project Runbook

Last updated: 2026-08-26

This file explains how to run the pneumonia chest X-ray project without Codex. Use it when you need to reproduce the workflow from a terminal.

## What We Just Did

The latest work moved the project from model training into reproducible validation evaluation.

Completed step:

1. Trained the fine-tuned ResNet-50 layer4 model on CUDA.
2. Saved the best checkpoint at `checkpoints/resnet50_layer4_cuda_best.pt`.
3. Implemented `src/evaluate.py` for checkpoint evaluation.
4. Evaluated the best checkpoint on the derived validation split only.
5. Exported validation metrics, ROC-AUC, probability predictions, and threshold sweeps.
6. Ran the stricter hash/verify dataset audit and confirmed no exact duplicate leakage across train/validation/test splits.

Latest validation artifacts:

- `results/evaluations/resnet50_layer4_cuda_val/metrics.json`
- `results/evaluations/resnet50_layer4_cuda_val/probabilities.csv`
- `results/evaluations/resnet50_layer4_cuda_val_fine_sweep/metrics.json`

Important: `data/test` has now been used once for the frozen ResNet-50 layer4 final evaluation. Do not use that result to change the ResNet checkpoint or threshold.

## Frozen Final Selection

Frozen on: 2026-08-26

| Item | Selection |
|---|---|
| Checkpoint | `checkpoints/resnet50_layer4_cuda_best.pt` |
| Model | Fine-tuned ResNet-50 layer4 |
| Threshold | `0.45` |
| Basis | Best validation model; threshold `0.45` tied for best validation F1 and had zero validation false negatives |

This was frozen before held-out test evaluation. Do not change the model or threshold after seeing test results.

Final held-out test result for this frozen selection:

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

ResNet-50 artifacts:

- `results/evaluations/resnet50_layer4_cuda_test_t045/metrics.json`
- `results/evaluations/resnet50_layer4_cuda_test_t045/probabilities.csv`

CNN baseline final held-out test result:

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

CNN artifacts:

- `results/evaluations/cnn_baseline_cuda_test_t050/metrics.json`
- `results/evaluations/cnn_baseline_cuda_test_t050/probabilities.csv`

## Current Best Validation Model

Run ID: `resnet50_layer4_cuda`

Checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`

Best validation result at threshold `0.50`:

| Metric | Value |
|---|---:|
| Accuracy | 0.9910 |
| Precision | 0.9898 |
| Recall/sensitivity | 0.9983 |
| Specificity | 0.9701 |
| F1-score | 0.9940 |
| ROC-AUC | 0.9998 |
| TP | 580 |
| TN | 195 |
| FP | 6 |
| FN | 1 |

Threshold sweep note:

- Threshold `0.45`: validation recall 1.0000, TP 581, TN 195, FP 6, FN 0.
- Threshold `0.90`: highest coarse-sweep validation F1, TP 576, TN 201, FP 0, FN 5.
- Fine sweep from `0.35` to `0.55` found thresholds `0.43`, `0.44`, and `0.45` tie for best validation F1 at `0.9949`.
- Recommended validation-selected threshold: `0.45`.
- Because pneumonia false negatives matter, do not choose a threshold by F1 alone without discussing the false-negative tradeoff.

## Open a Terminal

Use PowerShell from the project root:

```powershell
cd C:\Users\nexa\Desktop\school\DL\project\___GroupWork
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run commands by calling Python directly:

```powershell
.\.venv\Scripts\python.exe --version
```

## Verify Environment

Run:

```powershell
.\.venv\Scripts\python.exe -c "import torch, torchvision; print('python ok'); print(torch.__version__); print(torchvision.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU only')"
```

Expected current project state:

- Python `3.12.13`
- `torch 2.11.0+cu128`
- `torchvision 0.26.0+cu128`
- CUDA available: `True`
- GPU: `NVIDIA T600 Laptop GPU`

If CUDA is false, training still runs but will be much slower.

## Install Dependencies From Scratch

Only do this if `.venv` is missing or broken.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128
```

Internet is only needed for installing packages or downloading pretrained weights. Once packages and weights are installed, the project can run locally.

## Audit Dataset

Fast audit without duplicate hashing:

```powershell
.\.venv\Scripts\python.exe .\scripts\audit_dataset.py --data-dir .\data --output .\results\dataset_audit.json --skip-hashes
```

Stricter exact duplicate audit:

```powershell
.\.venv\Scripts\python.exe .\scripts\audit_dataset.py --data-dir .\data --output .\results\dataset_audit_with_hashes.json --verify-images
```

Latest completed hash/verify audit:

- Output: `results/dataset_audit_with_hashes.json`
- Unreadable images: `0`
- Exact duplicate groups: `30`
- Images inside duplicate groups: `62`
- Cross-split exact duplicate groups: `0`

Interpretation: exact duplicates exist inside some original splits, but no exact duplicate group crosses train/validation/test boundaries. This reduces concern about exact duplicate leakage, but it does not rule out near-duplicates or patient-level overlap. Rerun the command above if the dataset changes.

## Create Train/Validation Split

This uses `data/train` only and leaves `data/test` untouched:

```powershell
.\.venv\Scripts\python.exe .\scripts\create_splits.py --data-dir .\data --val-ratio 0.15 --seed 42 --output .\results\splits\train_val_split_seed42.json
```

Do not create a new split after reporting results unless you clearly document why.

## Smoke Checks

Use smoke checks to confirm the code works before long training.

CNN smoke:

```powershell
.\.venv\Scripts\python.exe -m src.train --model cnn --epochs 1 --max-train-batches 2 --max-val-batches 2 --run-id smoke_cnn_cuda
```

Frozen ResNet-50 smoke:

```powershell
.\.venv\Scripts\python.exe -m src.train --model resnet50_frozen --epochs 1 --max-train-batches 1 --max-val-batches 1 --run-id smoke_resnet50_frozen_cuda
```

Smoke metrics are not reportable. They only prove the training loop runs.

## Train Reportable Models

CNN baseline:

```powershell
.\.venv\Scripts\python.exe -m src.train --model cnn --run-id cnn_baseline_cuda
```

Frozen ResNet-50:

```powershell
.\.venv\Scripts\python.exe -m src.train --model resnet50_frozen --run-id resnet50_frozen_cuda
```

Fine-tuned ResNet-50 layer4:

```powershell
.\.venv\Scripts\python.exe -m src.train --model resnet50_layer4 --batch-size 16 --run-id resnet50_layer4_cuda
```

If you hit a GPU out-of-memory error, reduce batch size:

```powershell
.\.venv\Scripts\python.exe -m src.train --model resnet50_layer4 --batch-size 8 --run-id resnet50_layer4_cuda_bs8
```

## Evaluate Validation Split

Evaluate the current leading checkpoint on validation:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split val --batch-size 16 --run-id resnet50_layer4_cuda_val --export-probabilities --sweep-thresholds
```

Outputs:

- `results/evaluations/resnet50_layer4_cuda_val/metrics.json`
- `results/evaluations/resnet50_layer4_cuda_val/probabilities.csv`

Run a fine validation threshold sweep:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split val --batch-size 16 --run-id resnet50_layer4_cuda_val_fine_sweep --sweep-thresholds --threshold-start 0.35 --threshold-stop 0.55 --threshold-step 0.01
```

The validation results have now been used to freeze the final model and threshold.

## Choose Final Threshold

Decision process used:

1. Start with threshold `0.50` because it is the standard default.
2. Compare with threshold `0.45` because it achieved zero validation false negatives in the coarse sweep.
3. Use the fine sweep result: thresholds `0.43`, `0.44`, and `0.45` tied for best validation F1 and zero false negatives.
4. Frozen threshold for final evaluation: `0.45`.
5. Documented the chosen threshold in `docs/HANDOFF.md`, `docs/EXPERIMENT_LOG.md`, and `PROJECT_CONTEXT.md`.

Do not use `data/test` to choose the threshold.

## Final Test Evaluation

The models and thresholds were frozen, and these commands have already been run once for the final comparison.

CNN baseline:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\cnn_baseline_cuda_best.pt --split test --batch-size 32 --threshold 0.50 --run-id cnn_baseline_cuda_test_t050 --export-probabilities
```

ResNet-50 layer4:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split test --batch-size 16 --threshold 0.45 --run-id resnet50_layer4_cuda_test_t045 --export-probabilities
```

Historical alternatives are shown below for transparency, but do not use them to tune after seeing test results.

Example with threshold `0.50`:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split test --batch-size 16 --threshold 0.50 --run-id resnet50_layer4_cuda_test_t050 --export-probabilities
```

Example with threshold `0.45`:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split test --batch-size 16 --threshold 0.45 --run-id resnet50_layer4_cuda_test_t045 --export-probabilities
```

After final test evaluation, update:

- `docs/RESULTS_TRACKER.md` - done for CNN and ResNet-50 layer4
- `docs/EXPERIMENT_LOG.md` - done for CNN and ResNet-50 layer4
- `docs/HANDOFF.md` - done for CNN and ResNet-50 layer4
- `PROJECT_CONTEXT.md` - done for CNN and ResNet-50 layer4

Frozen ResNet-50 final test command:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split test --batch-size 16 --threshold 0.45 --run-id resnet50_layer4_cuda_test_t045 --export-probabilities
```

## Generate Academic Figures And Tables

Run:

```powershell
.\.venv\Scripts\python.exe .\scripts\generate_academic_artifacts.py
```

Outputs:

- `results/figures/`
- `results/tables/`

Use `docs/FIGURES_AND_TABLES.md` for the artifact inventory and academic-use notes.

## Build Final LaTeX Report

The report source is:

```text
docs/assignment/latex/final_report.tex
```

Build from the LaTeX folder on a machine with a LaTeX distribution installed:

```powershell
cd C:\Users\nexa\Desktop\school\DL\project\___GroupWork\docs\assignment\latex
pdflatex -interaction=nonstopmode final_report.tex
bibtex final_report
pdflatex -interaction=nonstopmode final_report.tex
pdflatex -interaction=nonstopmode final_report.tex
```

Current note: `pdflatex` was not available in the Codex shell used on 2026-08-26, so the `.tex` file was statically checked but not rendered to a fresh PDF in that environment.

## What To Commit

Check status:

```powershell
git status --short
```

Suggested commit message for the current work:

```text
Add academic figures and final result tables
```

More detailed alternative:

```text
Document ResNet validation workflow and duplicate audit
```

## If Codex Is Unavailable

You can still run the project from PowerShell using the commands above.

If internet is unavailable:

- You can run training/evaluation if `.venv` and PyTorch are already installed.
- You can evaluate existing checkpoints.
- You can inspect saved results and update docs manually.
- You cannot reinstall packages or download missing pretrained weights until internet returns.

If tokens run out:

- Read `PROJECT_CONTEXT.md` first.
- Read the newest dated section in `docs/HANDOFF.md`.
- Use this runbook for commands.
- Use `docs/EXPERIMENT_LOG.md` for model results.
- Do not use final test results to change already-frozen model or threshold decisions.

## Common Problems

CUDA says false:

- Confirm you are using `.venv`.
- Confirm CUDA PyTorch is installed, not CPU PyTorch.
- Re-run the environment verification command.

Out of memory:

- Lower `--batch-size` from 16 to 8 or 4.

Training is slow:

- Confirm CUDA is available.
- The first batch can be slow because libraries and data workers warm up.

Git warns about `C:\Users\nexa/.config/git/ignore`:

- This warning has appeared before and is not fatal for project work.
