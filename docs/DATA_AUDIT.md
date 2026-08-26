# Dataset Audit

Last updated: 2026-08-26

This file will contain facts established by inspecting the actual dataset programmatically. Do not fill it with expected Kaggle values unless they are verified locally.

## Dataset Location

| Item | Value |
|---|---|
| Dataset path | `C:\Users\nexa\Desktop\school\DL\project\___GroupWork\data` |
| Audit script/path | `scripts/audit_dataset.py` |
| Fast audit output | `results/dataset_audit.json` |
| Hash/verify audit output | `results/dataset_audit_with_hashes.json` |
| Latest audit date | 2026-08-26 |

## Split and Class Counts

| Split | NORMAL | PNEUMONIA | Total |
|---|---:|---:|---:|
| Train | 1,341 | 3,875 | 5,216 |
| Validation | 8 | 8 | 16 |
| Test | 234 | 390 | 624 |
| Total | 1,583 | 4,273 | 5,856 |

## Class Distribution

| Class | Count | Percentage |
|---|---:|---:|
| NORMAL | 1,583 | 27.03% |
| PNEUMONIA | 4,273 | 72.97% |

## Image Properties

| Property | Finding |
|---|---|
| File extensions | 5,856 `.jpeg` files |
| Image modes/channels | 5,573 grayscale (`L`), 283 RGB |
| Minimum dimensions | Width 384 px, height 127 px |
| Maximum dimensions | Width 2,916 px, height 2,713 px |
| Median dimensions | Width 1,281 px, height 888 px |
| Corrupted/unreadable files | 0 detected by Pillow verification |
| Exact duplicate files | 30 duplicate groups, 62 images by SHA-256 |
| Cross-split exact duplicate groups | 0 |
| Near-duplicate files | Not yet assessed |

## Exact Duplicate Audit

The full hash/verify audit was run on 2026-08-26 and saved to:

`results/dataset_audit_with_hashes.json`

Summary:

| Finding | Value |
|---|---:|
| Total exact duplicate groups | 30 |
| Total images inside duplicate groups | 62 |
| Duplicate groups entirely within `train` | 24 |
| Duplicate groups entirely within `test` | 6 |
| Duplicate groups crossing train/validation/test splits | 0 |
| Unreadable files | 0 |

Interpretation:

- No exact duplicate leakage was detected across train, validation, and test splits.
- Exact duplicates exist within the original training split and within the original test split.
- The audit does not rule out near-duplicates or patient-level overlap; it only checks byte-identical files.

## Validation Split Assessment

The supplied validation split contains only 16 images total: 8 `NORMAL` and 8 `PNEUMONIA`. This is too small for reliable model selection because validation metrics will have very high variance. A single changed prediction would move validation accuracy by 6.25 percentage points.

Decision:

- Do not use the supplied `val/` split alone for model selection.
- Create a new stratified validation split from the existing `train/` directory only.
- Keep the supplied `test/` split untouched until final evaluation.
- Exclude the tiny supplied `val/` split from model-selection decisions.

Created split:

| Derived Split | NORMAL | PNEUMONIA | Total |
|---|---:|---:|---:|
| Train | 1,140 | 3,294 | 4,434 |
| Validation | 201 | 581 | 782 |

Split file:

`results/splits/train_val_split_seed42.json`

Split method:

- Source: `data/train` only.
- Validation ratio: 15%.
- Seed: 42.
- Stratified by class.
- Original `data/test` not used.
- Original `data/val` not used.

Questions to answer:

- Is the instructor comfortable with replacing the supplied validation split for model selection?
- Should near-duplicate or patient-level overlap checks be attempted, if time permits?

## Methodological Notes

- The dataset description must be treated as unverified until this audit is complete.
- Any custom split must be created only from training data.
- Test data must not influence preprocessing choices, threshold tuning, or model selection.
- The dataset is class imbalanced overall: about 73% pneumonia and 27% normal.
- Accuracy alone will be misleading because a pneumonia-biased classifier can score deceptively well.
- Resizing is required because image dimensions vary widely.
- Grayscale-to-RGB conversion is required for ImageNet-pretrained ResNet-50.

## Audit Command

```powershell
.\.venv\Scripts\python.exe .\scripts\audit_dataset.py --data-dir .\data --output .\results\dataset_audit.json --skip-hashes
```

## Hash/Verify Audit Command

```powershell
.\.venv\Scripts\python.exe .\scripts\audit_dataset.py --data-dir .\data --output .\results\dataset_audit_with_hashes.json --verify-images
```

## Split Command

```powershell
.\.venv\Scripts\python.exe .\scripts\create_splits.py --data-dir .\data --val-ratio 0.15 --seed 42 --output .\results\splits\train_val_split_seed42.json
```
