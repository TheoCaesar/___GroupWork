# Dataset Audit

Last updated: 2026-08-24

This file will contain facts established by inspecting the actual dataset programmatically. Do not fill it with expected Kaggle values unless they are verified locally.

## Dataset Location

| Item | Value |
|---|---|
| Dataset path | TBD |
| Audit script/path | TBD |
| Audit date | TBD |

## Split and Class Counts

| Split | NORMAL | PNEUMONIA | Total |
|---|---:|---:|---:|
| Train | TBD | TBD | TBD |
| Validation | TBD | TBD | TBD |
| Test | TBD | TBD | TBD |
| Total | TBD | TBD | TBD |

## Class Distribution

| Class | Count | Percentage |
|---|---:|---:|
| NORMAL | TBD | TBD |
| PNEUMONIA | TBD | TBD |

## Image Properties

| Property | Finding |
|---|---|
| File extensions | TBD |
| Image modes/channels | TBD |
| Minimum dimensions | TBD |
| Maximum dimensions | TBD |
| Common dimensions | TBD |
| Corrupted/unreadable files | TBD |
| Duplicate or near-duplicate files | TBD |

## Validation Split Assessment

TBD.

Questions to answer:

- Is the supplied validation split large enough for model selection?
- If not, what custom validation strategy is used?
- How is the test set protected from leakage?

## Methodological Notes

- The dataset description must be treated as unverified until this audit is complete.
- Any custom split must be created only from training data.
- Test data must not influence preprocessing choices, threshold tuning, or model selection.

