# Presentation Story

Last updated: 2026-08-26

This document explains the project in a presentation-friendly way: what was done, why it was done, how it was done, and what the current evidence says. Use it for slides, report writing, and viva preparation.

## One-Sentence Project Story

We built a reproducible deep learning pipeline for binary pneumonia detection from chest X-rays, compared a simple CNN baseline against ImageNet-pretrained ResNet-50 transfer learning, and found that fine-tuning ResNet-50's deeper layer gave the strongest validation performance while keeping the final test set untouched until model selection is finalized.

## Problem

Chest X-ray interpretation is a common medical-imaging task, and pneumonia detection is clinically important because missed pneumonia cases can delay treatment. In this project, the task is binary image classification:

- `NORMAL`
- `PNEUMONIA`

The project is not a clinically validated diagnostic tool. It is a classroom deep learning classifier designed to compare model behavior under controlled experimental conditions.

## Research Question

To what extent does transfer learning with an ImageNet-pretrained ResNet-50 improve pneumonia classification from chest X-rays compared with a simple CNN trained from scratch?

## Why These Models

### Simple CNN Baseline

The CNN gives a from-scratch baseline. It answers: how well can a compact model learn from this dataset without external pretrained visual features?

Why it matters:

- It is easier to explain.
- It has far fewer trainable parameters than fine-tuned ResNet-50.
- It provides a fair baseline before claiming transfer learning helps.

### Frozen ResNet-50

The frozen ResNet-50 tests transfer learning as feature extraction. The pretrained convolutional backbone stays fixed, and only the final classifier is trained.

Why it matters:

- It tests whether ImageNet features transfer to chest X-rays with minimal training.
- It is computationally cheaper than fine-tuning.
- It helps separate the value of pretrained features from the value of adapting the backbone.

### Fine-Tuned ResNet-50 Layer4

The fine-tuned model keeps most of ResNet-50 frozen but allows the deepest block, `layer4`, plus the classifier to adapt to chest X-rays.

Why it matters:

- Early layers often learn general edges/textures.
- Deeper layers encode more task-specific visual patterns.
- Fine-tuning only `layer4` is a middle ground between frozen feature extraction and full-model fine-tuning.

## Dataset Handling

The local dataset was audited before training. The original dataset layout contains:

- `data/train`
- `data/val`
- `data/test`

Key audit findings:

| Split | NORMAL | PNEUMONIA | Total |
|---|---:|---:|---:|
| Train | 1,341 | 3,875 | 5,216 |
| Original val | 8 | 8 | 16 |
| Test | 234 | 390 | 624 |

The original validation split has only 16 images, which is too small for reliable model selection. To avoid using the final test set during model selection, we created a new stratified validation split from `data/train` only:

| Derived split | NORMAL | PNEUMONIA | Total |
|---|---:|---:|---:|
| Train | 1,140 | 3,294 | 4,434 |
| Validation | 201 | 581 | 782 |

Why this matters:

- The held-out `data/test` split was kept untouched until the final frozen evaluation.
- The derived validation set is large enough to compare models more reliably.
- Stratification preserves the class imbalance pattern.

The stricter hash/verify audit found 30 exact duplicate groups containing 62 images. All exact duplicate groups stayed within a single original split: 24 groups inside `train` and 6 groups inside `test`. No exact duplicate group crossed train/validation/test boundaries.

Why this matters:

- It reduces concern that validation results are inflated by exact duplicate leakage across splits.
- It confirms all images could be opened by Pillow during verification.
- It does not rule out near-duplicates or patient-level overlap, so that remains a limitation.

## Preprocessing

Images are loaded with Pillow, converted to RGB, resized to `224 x 224`, converted to tensors, and normalized with ImageNet mean/std.

Why RGB:

- Some images are grayscale and some are RGB.
- ResNet-50 expects three-channel input.
- Converting all images to RGB keeps preprocessing consistent across models.

Why ImageNet normalization:

- It matches the expected input scale for pretrained ResNet-50.
- The same normalization was used for the CNN so the comparison stays consistent.

Training augmentation:

- Mild rotation.
- Small translation.
- Small scale changes.

Why mild augmentation:

- Chest X-rays should not be distorted aggressively.
- Small geometric variation can reduce overfitting while preserving medical structure.

## Training Setup

All reportable experiments used:

- PyTorch.
- CUDA-enabled GPU training on NVIDIA T600 Laptop GPU.
- AdamW optimizer.
- Cross entropy loss.
- Seed `42`.
- Validation F1 for checkpoint selection.
- Early stopping patience of 5.
- Test set untouched.

The fine-tuned ResNet-50 used batch size `16` because the GPU has 4 GB VRAM.

## Validation Results

These validation results were used for model and threshold selection. They are not the final test results.

| Run | Model | Best epoch | Accuracy | Recall | Specificity | F1 |
|---|---|---:|---:|---:|---:|---:|
| `cnn_baseline_cuda` | Simple CNN | 10 | 0.9604 | 0.9897 | 0.8756 | 0.9738 |
| `resnet50_frozen_cuda` | Frozen ResNet-50 | 10 | 0.9514 | 0.9587 | 0.9303 | 0.9670 |
| `resnet50_layer4_cuda` | Fine-tuned ResNet-50 layer4 | 11 | 0.9910 | 0.9983 | 0.9701 | 0.9940 |

Current interpretation:

- The simple CNN performed strongly, especially on pneumonia recall, but had weaker specificity.
- Frozen ResNet-50 improved specificity over the CNN but reduced recall and F1.
- Fine-tuning ResNet-50 layer4 produced the best overall validation performance.
- The strongest model had only 1 false negative on validation at threshold `0.50`.

## Threshold Analysis

The default decision threshold is `0.50`: images with pneumonia probability >= 0.50 are predicted as `PNEUMONIA`.

Because false negatives are especially important, we also checked thresholds on validation only.

Default threshold `0.50`:

| Metric | Value |
|---|---:|
| Accuracy | 0.9910 |
| Precision | 0.9898 |
| Recall | 0.9983 |
| Specificity | 0.9701 |
| F1 | 0.9940 |
| TP | 580 |
| TN | 195 |
| FP | 6 |
| FN | 1 |

Fine sweep from `0.35` to `0.55`:

- Thresholds `0.43`, `0.44`, and `0.45` tied for best validation F1.
- These thresholds had zero validation false negatives.

Recommended validation-selected threshold:

- `0.45`

Frozen final selection:

- Checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`
- Threshold: `0.45`
- This decision was made before held-out test evaluation.

Threshold `0.45` validation behavior:

| Metric | Value |
|---|---:|
| Accuracy | 0.9923 |
| Precision | 0.9898 |
| Recall | 1.0000 |
| Specificity | 0.9701 |
| F1 | 0.9949 |
| TP | 581 |
| TN | 195 |
| FP | 6 |
| FN | 0 |

Presentation framing:

- If we prioritize avoiding missed pneumonia cases, threshold `0.45` is defensible because it removed validation false negatives without increasing false positives compared with threshold `0.50`.
- If we prioritize simplicity and standard convention, threshold `0.50` is also defensible and already performs very well.
- The final report should clearly state which threshold was chosen before test evaluation.

## Why We Did Not Touch The Test Set Yet

The test set should estimate final generalization after all model-selection decisions are frozen. If we repeatedly check test results while choosing models or thresholds, the test set becomes part of the tuning process and the final result is less trustworthy.

What we did:

- Model selection is based on derived validation data.
- Threshold analysis is based on derived validation data.
- Final selected checkpoint and threshold were frozen before testing.
- Final test evaluation was then run once for the frozen ResNet-50 layer4 selection.

## Final Held-Out Test Result

Final selected settings:

- CNN checkpoint: `checkpoints/cnn_baseline_cuda_best.pt`, threshold `0.50`
- ResNet-50 checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`, threshold `0.45`
- CNN test artifact: `results/evaluations/cnn_baseline_cuda_test_t050/metrics.json`
- ResNet-50 test artifact: `results/evaluations/resnet50_layer4_cuda_test_t045/metrics.json`

| Model | Accuracy | Precision | Recall/sensitivity | Specificity | F1 | ROC-AUC | TP | TN | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CNN baseline | 0.7532 | 0.7177 | 0.9974 | 0.3462 | 0.8348 | 0.9398 | 389 | 81 | 153 | 1 |
| ResNet-50 layer4 | 0.8381 | 0.7955 | 0.9974 | 0.5726 | 0.8851 | 0.9788 | 389 | 134 | 100 | 1 |

Interpretation:

- Both models missed only 1 pneumonia case on the held-out test set.
- ResNet-50 did not improve recall over the CNN baseline on final test, because both reached 0.9974 recall.
- ResNet-50 did improve the tradeoff: it reduced false positives from 153 to 100 and improved specificity, precision, F1, accuracy, and ROC-AUC.
- Final test performance is lower than validation performance, so the report should distinguish validation model selection from final generalization.

## Reproducibility Story

The project was structured to make results traceable:

- Dataset audit saved to `results/dataset_audit.json`.
- Train/validation split saved to `results/splits/train_val_split_seed42.json`.
- Training history saved per run under `results/runs/<run_id>/`.
- Best checkpoints saved under `checkpoints/`.
- Evaluation metrics saved under `results/evaluations/<run_id>/`.
- Documentation updated after each major step.

This lets another person rerun the pipeline and verify where each reported number came from.

## What To Say In A Presentation

Suggested flow:

1. Introduce the problem: pneumonia detection from chest X-rays.
2. Explain the risk: false negatives matter because they mean pneumonia predicted as normal.
3. State the research question: simple CNN versus pretrained ResNet-50 transfer learning.
4. Explain dataset audit: original validation was only 16 images, so we made a stratified validation split from training data only.
5. Emphasize test-set discipline: the final test split was not used during model selection.
6. Explain preprocessing: RGB conversion, resize to 224, ImageNet normalization, mild augmentation.
7. Present the three model variants:
   - simple CNN;
   - frozen ResNet-50;
   - layer4 fine-tuned ResNet-50.
8. Present validation results and confusion counts.
9. Explain threshold analysis and why threshold `0.45` may be chosen.
10. Present the final held-out test comparison: tied sensitivity, but ResNet-50 has fewer false positives and better overall metrics.
11. Close with limitations and next steps.

## Limitations To Mention

- Validation results were stronger than final test results, so final claims should use the held-out test table.
- The dataset is imbalanced toward pneumonia.
- The model is not clinically validated.
- Chest X-ray labels may contain noise.
- Exact duplicate auditing found no cross-split leakage, but near-duplicate and patient-level overlap auditing has not been completed.
- External generalization to other hospitals or imaging devices is unknown.

## Next Steps

1. Build report tables and presentation slides from saved artifacts.
2. Treat near-duplicate and patient-level overlap checks as optional extra rigor if time allows.
