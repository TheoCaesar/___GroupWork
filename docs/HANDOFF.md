# Handoff Log

This file is the dated high-level project handoff. Each entry should summarize what changed, what evidence was produced, and what should happen next.

## 2026-08-26

### Literature Review Source Set Started

- Reviewed assignment/report requirements:
  - final paper length: 5-7 pages, excluding references;
  - CVPR-style two-column LaTeX template;
  - abstract no more than 300 words;
  - Related Work worth 10%;
  - Method worth 30%;
  - Experiments & Results worth 40%.
- Updated `docs/LITERATURE_REVIEW.md` with:
  - source strategy prioritizing PubMed, IEEE/CVF, Springer, ACM, and Nature-family sources;
  - verified source notes;
  - draft related-work paragraphs.
- Added project BibTeX entries to `docs/assignment/latex/references.bib`.
- Source themes covered:
  - deep learning in medical imaging;
  - pediatric pneumonia chest X-ray classification;
  - transfer learning in medical imaging and chest X-ray pneumonia detection;
  - ResNet and ImageNet pretraining foundations;
  - chest radiograph generalization and medical imaging ML evaluation risks.

### First LaTeX Final Report Draft Created

- Replaced the placeholder CVPR template text in `docs/assignment/latex/final_report.tex`.
- Draft title:
  - `Transfer Learning for Pneumonia Detection in Chest X-Rays: A Reproducible CNN and ResNet-50 Comparison`
- Draft structure follows the assignment format:
  - Abstract
  - Introduction
  - Related Work
  - Method
  - Experiments and Results
  - Conclusion
  - References
- Included:
  - dataset audit and split rationale;
  - related work citations;
  - model/training method;
  - validation selection summary;
  - final held-out test table;
  - generated academic figures;
  - limitations and future work.
- Static checks completed:
  - all included figure paths resolve;
  - all cited BibTeX keys exist;
  - abstract is under 300 words;
  - document has 5 main sections.
- Build note:
  - `pdflatex` was not available in the Codex shell, so the paper was not rendered to a fresh PDF here.
  - Build command is documented in `RUNBOOK.md`.
- Remaining work:
  - fill author names, programs/cohorts, student IDs, and emails;
  - compile PDF locally;
  - check page count and figure placement.

### LaTeX Draft Refinement

- Revised the introduction contribution bullets to be project-specific:
  - dataset audit and derived validation split;
  - CNN/frozen ResNet-50/fine-tuned ResNet-50 comparison;
  - validation-only threshold freezing;
  - final false-positive reduction from CNN to ResNet-50.
- Removed the wide confusion-matrix figure from the main paper draft because it floated into the references.
- The final results table still reports TP, TN, FP, and FN counts, so the confusion information remains in the paper.
- Confusion-matrix figure files remain available for slides or supplementary material under `results/figures/`.

### Final Report Requirements Checklist Added

- Added `docs/FINAL_REPORT_REQUIREMENTS_CHECKLIST.md`.
- Purpose:
  - cross-reference the assignment requirements from `Final Report Format.pdf` against `docs/assignment/latex/final_report.tex`;
  - identify where each requirement appears in the current draft;
  - mark gaps before the next LaTeX editing pass.
- Main gaps identified:
  - preprocessing exists but is too thin for the Method/Experiments rubric;
  - ablation/component-impact framing is not explicit enough;
  - hyperparameters and training protocol need a compact table or paragraph;
  - failure modes should be discussed directly;
  - dataset source should be named more explicitly;
  - visualizations should be framed as training curves, ROC curves, and metric comparisons, while Grad-CAM remains future work unless implemented.

### LaTeX Draft Strengthened Against Rubric

- Updated `docs/assignment/latex/final_report.tex` to address checklist gaps:
  - named the Kermany pediatric chest X-ray dataset context in the Introduction;
  - expanded preprocessing to include RGB conversion, resizing, tensor conversion, ImageNet normalization, augmentation, and validation split replacement;
  - added a compact training protocol table;
  - added an explicit ablation-style experiment design paragraph;
  - added an explicit failure-mode discussion focused on false positives and specificity.
- Updated `docs/FINAL_REPORT_REQUIREMENTS_CHECKLIST.md` to mark the addressed items.
- Static checks:
  - figure paths resolve;
  - abstract remains under 300 words;
  - current draft has 5 sections, 8 subsections, 4 figures, and 3 tables;
  - only intentional placeholders are author names, programs/cohorts, student IDs, and emails.
- Next required check:
  - rebuild in WSL and inspect page count plus figure/table placement.

### LaTeX Positioning And Page Count Updated

- User rebuilt the PDF in WSL and reported:
  - producer: `pdfTeX-1.40.28`
  - pages: 5
  - page size: letter
  - PDF version: 1.7
- Updated the draft to use the available page-count headroom:
  - sharpened Related Work difference from prior studies;
  - clarified that the project is not a clinical/radiologist-comparison study;
  - described the work as a reproducibility-focused CNN vs ResNet transfer-learning comparison;
  - strengthened ablation-style framing by explicitly stating that ResNet-50 `layer4` fine-tuning extends the frozen ResNet-50 setting.
- Updated `docs/FINAL_REPORT_REQUIREMENTS_CHECKLIST.md` with the 5-page build status.

### Academic Figures And Tables Generated

- Added `scripts/generate_academic_artifacts.py` to regenerate academic-style outputs from saved project artifacts.
- Ran:
  - command: `.\.venv\Scripts\python.exe .\scripts\generate_academic_artifacts.py`
- Outputs:
  - figures: `results/figures/`
  - tables: `results/tables/`
  - inventory/documentation: `docs/FIGURES_AND_TABLES.md`
- Generated figure types:
  - original dataset distribution
  - derived train/validation split distribution
  - training/validation loss curves
  - validation accuracy and F1 curves
  - final test metric comparison
  - CNN and ResNet-50 confusion matrices
  - final test ROC curves
- Generated table:
  - `results/tables/final_test_metrics.md`
  - `results/tables/final_test_metrics.csv`
- Academic-use note:
  - Use final test figures/tables for final claims.
  - Use validation curves to explain training and model selection.
  - Do not use final test results to revise frozen thresholds.

### Next Recommended Work

1. Assemble report results section from `results/tables/final_test_metrics.md`.
2. Select a small set of figures for slides: final metric comparison, confusion matrices, ROC curves, and dataset distribution.
3. Continue literature review with verified sources only.

### Draft Report Results Section Created

- Added `docs/REPORT_RESULTS_SECTION.md`.
- Contents:
  - dataset summary and duplicate-audit interpretation;
  - validation/model-selection narrative;
  - final held-out CNN vs ResNet-50 results table;
  - academic figure references and suggested captions;
  - interpretation and limitations;
  - short conclusion.
- Use this file as the starting point for the final written report results section.

### Final Held-Out Test Evaluation Completed

- Ran the one-time final test evaluation for the frozen ResNet-50 layer4 selection:
  - command: `.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\resnet50_layer4_cuda_best.pt --split test --batch-size 16 --threshold 0.45 --run-id resnet50_layer4_cuda_test_t045 --export-probabilities`
  - checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`
  - threshold: 0.45
  - split: `data/test`
  - metrics: `results/evaluations/resnet50_layer4_cuda_test_t045/metrics.json`
  - probabilities: `results/evaluations/resnet50_layer4_cuda_test_t045/probabilities.csv`
- Final test metrics:
  - accuracy: 0.8381
  - precision: 0.7955
  - recall/sensitivity: 0.9974
  - specificity: 0.5726
  - F1-score: 0.8851
  - ROC-AUC: 0.9788
  - confusion counts: TP 389, TN 134, FP 100, FN 1
- Interpretation:
  - The model achieved extremely high held-out pneumonia recall, missing only 1 pneumonia image.
  - The main tradeoff is lower specificity, with 100 normal test images predicted as pneumonia.
  - This is consistent with the threshold decision to prioritize avoiding false negatives.
  - The validation-to-test drop should be discussed honestly in the final presentation/report.

### Next Recommended Work

1. Use the saved CNN and ResNet-50 final test metrics in `docs/RESULTS_TRACKER.md`.
2. Build final result tables and presentation figures from saved artifacts.
3. Discuss the final tradeoff clearly: both models tied on recall, while ResNet-50 reduced false positives.

### CNN Baseline Threshold Frozen

- Ran validation-only threshold sweep for the CNN baseline before held-out CNN test evaluation:
  - command: `.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\cnn_baseline_cuda_best.pt --split val --batch-size 32 --run-id cnn_baseline_cuda_val_threshold_sweep --export-probabilities --sweep-thresholds`
  - metrics: `results/evaluations/cnn_baseline_cuda_val_threshold_sweep/metrics.json`
- Validation result at threshold 0.50:
  - accuracy: 0.9604
  - precision: 0.9583
  - recall/sensitivity: 0.9897
  - specificity: 0.8756
  - F1-score: 0.9738
  - ROC-AUC: 0.9916
  - confusion counts: TP 575, TN 176, FP 25, FN 6
- Threshold decision:
  - Frozen CNN checkpoint: `checkpoints/cnn_baseline_cuda_best.pt`
  - Frozen CNN threshold: 0.50
  - Reason: threshold 0.50 had the best validation F1 in the sweep.
  - A zero-false-negative threshold existed at 0.05, but it sharply reduced validation specificity, so it was not selected.

### CNN Baseline Final Test Evaluation Completed

- Ran the one-time final test evaluation for the frozen CNN baseline:
  - command: `.\.venv\Scripts\python.exe -m src.evaluate --checkpoint .\checkpoints\cnn_baseline_cuda_best.pt --split test --batch-size 32 --threshold 0.50 --run-id cnn_baseline_cuda_test_t050 --export-probabilities`
  - checkpoint: `checkpoints/cnn_baseline_cuda_best.pt`
  - threshold: 0.50
  - split: `data/test`
  - metrics: `results/evaluations/cnn_baseline_cuda_test_t050/metrics.json`
  - probabilities: `results/evaluations/cnn_baseline_cuda_test_t050/probabilities.csv`
- Final test metrics:
  - accuracy: 0.7532
  - precision: 0.7177
  - recall/sensitivity: 0.9974
  - specificity: 0.3462
  - F1-score: 0.8348
  - ROC-AUC: 0.9398
  - confusion counts: TP 389, TN 81, FP 153, FN 1
- Comparison with ResNet-50:
  - Both models had 1 false negative and recall 0.9974.
  - ResNet-50 reduced false positives from 153 to 100.
  - ResNet-50 had better accuracy, precision, specificity, F1, and ROC-AUC.

### Final Model And Threshold Frozen

- Frozen selected checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`
- Frozen selected threshold: `0.45`
- Basis for selection:
  - This checkpoint was the strongest validation model among the reportable runs.
  - Threshold `0.45` tied for best validation F1 in the fine sweep and produced zero validation false negatives.
  - The decision was made before held-out test evaluation.
- Next action:
  - Completed final test evaluation with the frozen selection; see `results/evaluations/resnet50_layer4_cuda_test_t045/metrics.json`.

### Hash/Verify Dataset Audit Completed

- Ran the full dataset audit with SHA-256 exact duplicate detection and Pillow verification:
  - command: `.\.venv\Scripts\python.exe .\scripts\audit_dataset.py --data-dir .\data --output .\results\dataset_audit_with_hashes.json --verify-images`
  - output: `results/dataset_audit_with_hashes.json`
- Results:
  - total images: 5,856
  - unreadable files: 0
  - exact duplicate groups: 30
  - images inside duplicate groups: 62
  - duplicate groups entirely within `train`: 24
  - duplicate groups entirely within `test`: 6
  - cross-split exact duplicate groups: 0
- Interpretation:
  - No exact duplicate leakage was detected across train, validation, and test splits.
  - Exact duplicates remain inside some original splits.
  - This does not rule out near-duplicates or patient-level overlap.
- Important test-set note:
  - This was an integrity/leakage audit, not model evaluation.
  - The held-out test set remains unused for model performance evaluation.

### Next Recommended Work

1. Use the saved final test metrics in `docs/RESULTS_TRACKER.md`.
2. Update the final report/presentation tables from saved artifacts.
3. Treat near-duplicate or patient-level overlap checks as optional extra rigor if time allows.

### Evaluation Tooling and Validation Analysis Added

- Replaced the `src/evaluate.py` placeholder with a reusable checkpoint evaluator.
- Added support for:
  - loading a saved model checkpoint;
  - evaluating either `val` or `test` split, with `val` as the default;
  - saving metrics to JSON;
  - exporting per-image pneumonia probabilities;
  - computing validation ROC-AUC;
  - sweeping thresholds with configurable start, stop, and step values.
- Ran validation-only evaluation for the current leading checkpoint:
  - command: `python -m src.evaluate --checkpoint checkpoints/resnet50_layer4_cuda_best.pt --split val --batch-size 16 --run-id resnet50_layer4_cuda_val --export-probabilities --sweep-thresholds`
  - metrics: `results/evaluations/resnet50_layer4_cuda_val/metrics.json`
  - probabilities: `results/evaluations/resnet50_layer4_cuda_val/probabilities.csv`
- Default threshold 0.50 validation result:
  - accuracy: 0.9910
  - precision: 0.9898
  - recall/sensitivity: 0.9983
  - specificity: 0.9701
  - F1-score: 0.9940
  - ROC-AUC: 0.9998
  - confusion counts: TP 580, TN 195, FP 6, FN 1
- Coarse threshold sweep note:
  - threshold 0.45 produced 100% validation recall with 6 false positives and 0 false negatives.
  - threshold 0.90 produced the highest coarse-sweep validation F1, with 0 false positives and 5 false negatives.
  - Because pneumonia false negatives are especially important, threshold choice should be discussed carefully before final testing.
- Fine threshold sweep:
  - command: `python -m src.evaluate --checkpoint checkpoints/resnet50_layer4_cuda_best.pt --split val --batch-size 16 --run-id resnet50_layer4_cuda_val_fine_sweep --sweep-thresholds --threshold-start 0.35 --threshold-stop 0.55 --threshold-step 0.01`
  - metrics: `results/evaluations/resnet50_layer4_cuda_val_fine_sweep/metrics.json`
  - thresholds 0.43, 0.44, and 0.45 tied for best validation F1 at 0.9949.
  - each of those thresholds had TP 581, TN 195, FP 6, FN 0.
  - recommended validation-selected threshold: 0.45.
- Important interpretation:
  - This analysis used the derived validation split only.
  - The final test set remains untouched.

### Next Recommended Work

1. Run final evaluation on `data/test` exactly once with frozen threshold 0.45.
2. Record final test metrics in `docs/RESULTS_TRACKER.md`.
3. Treat near-duplicate or patient-level overlap checks as optional extra rigor if time allows.

### Full Fine-Tuned ResNet-50 Layer4 Completed

- Ran the full reportable fine-tuned ResNet-50 experiment:
  - command: `python -m src.train --model resnet50_layer4 --batch-size 16 --run-id resnet50_layer4_cuda`
  - run ID: `resnet50_layer4_cuda`
  - device: CUDA, `NVIDIA T600 Laptop GPU`
  - split: `results/splits/train_val_split_seed42.json`
  - trainable parameters: 14,968,834
  - checkpoint: `checkpoints/resnet50_layer4_cuda_best.pt`
  - logs: `results/runs/resnet50_layer4_cuda/`
- Best validation checkpoint:
  - best epoch: 11
  - selection metric: validation F1
  - validation loss: 0.0183
  - accuracy: 0.9910
  - precision: 0.9898
  - recall/sensitivity: 0.9983
  - specificity: 0.9701
  - F1-score: 0.9940
  - confusion counts: TP 580, TN 195, FP 6, FN 1
- Comparison against prior reportable runs on the same split:
  - `cnn_baseline_cuda` validation F1: 0.9738; recall/sensitivity: 0.9897; specificity: 0.8756
  - `resnet50_frozen_cuda` validation F1: 0.9670; recall/sensitivity: 0.9587; specificity: 0.9303
  - `resnet50_layer4_cuda` validation F1: 0.9940; recall/sensitivity: 0.9983; specificity: 0.9701
  - Fine-tuned ResNet-50 currently leads on validation F1, accuracy, pneumonia recall, and overall balance.
- Important interpretation:
  - These are validation results only.
  - The final test set remains untouched.
  - Before final test evaluation, implement a reusable evaluation script and consider validation-only threshold/probability analysis.

### Next Recommended Work

1. Implement `src/evaluate.py` to load a saved checkpoint and evaluate a chosen split reproducibly.
2. Add validation-only probability export or threshold analysis for the leading model.
3. Decide whether a class-weighted-loss follow-up is necessary; current validation recall is already very high.
4. Only after model selection is frozen, run final evaluation on `data/test`.

### Full Frozen ResNet-50 Completed

- Ran the full reportable frozen ResNet-50 transfer-learning experiment:
  - command: `python -m src.train --model resnet50_frozen --run-id resnet50_frozen_cuda`
  - run ID: `resnet50_frozen_cuda`
  - device: CUDA, `NVIDIA T600 Laptop GPU`
  - split: `results/splits/train_val_split_seed42.json`
  - trainable parameters: 4,098
  - checkpoint: `checkpoints/resnet50_frozen_cuda_best.pt`
  - logs: `results/runs/resnet50_frozen_cuda/`
- Best validation checkpoint:
  - best epoch: 10
  - selection metric: validation F1
  - validation loss: 0.1360
  - accuracy: 0.9514
  - precision: 0.9755
  - recall/sensitivity: 0.9587
  - specificity: 0.9303
  - F1-score: 0.9670
  - confusion counts: TP 557, TN 187, FP 14, FN 24
- Comparison against CNN baseline on the same split:
  - `cnn_baseline_cuda` validation F1: 0.9738; recall/sensitivity: 0.9897; specificity: 0.8756
  - `resnet50_frozen_cuda` validation F1: 0.9670; recall/sensitivity: 0.9587; specificity: 0.9303
  - CNN currently leads on validation F1 and pneumonia recall.
  - Frozen ResNet-50 currently leads on precision and specificity.
- Important interpretation:
  - These are validation results only.
  - The final test set remains untouched.
  - A fine-tuned ResNet-50 layer4 run is the most direct next comparison if compute allows.

### Next Recommended Work

1. Run a controlled `resnet50_layer4` fine-tuning experiment, likely with batch size 16 or 8 because the GPU has 4 GB VRAM.
2. Compare validation metrics across CNN, frozen ResNet-50, and fine-tuned ResNet-50.
3. Consider threshold analysis for the leading validation model to balance pneumonia recall and specificity.
4. Only after model selection, run final evaluation on `data/test`.

### Full CNN Baseline Completed

- Ran the first full reportable CNN baseline experiment:
  - command: `python -m src.train --model cnn --run-id cnn_baseline_cuda`
  - run ID: `cnn_baseline_cuda`
  - device: CUDA, `NVIDIA T600 Laptop GPU`
  - split: `results/splits/train_val_split_seed42.json`
  - trainable parameters: 389,890
  - checkpoint: `checkpoints/cnn_baseline_cuda_best.pt`
  - logs: `results/runs/cnn_baseline_cuda/`
- Best validation checkpoint:
  - best epoch: 10
  - selection metric: validation F1
  - validation loss: 0.1192
  - accuracy: 0.9604
  - precision: 0.9583
  - recall/sensitivity: 0.9897
  - specificity: 0.8756
  - F1-score: 0.9738
  - confusion counts: TP 575, TN 176, FP 25, FN 6
- Important interpretation:
  - These are validation results only.
  - The final test set remains untouched.
  - CNN validation behavior showed threshold-sensitive swings across epochs, so later threshold analysis may be useful.

### Work Completed

- Verified the project `.venv` after user completed `pip install -r requirements.txt`.
- Confirmed dependency versions:
  - Python 3.14.7
  - `torch 2.13.0+cpu`
  - `torchvision 0.28.0+cpu`
  - `PIL 12.3.0`
  - `numpy 2.5.2`
  - `scikit-learn 1.9.0`
  - `matplotlib 3.11.1`
  - `tqdm 4.70.0`
- Confirmed CUDA is not available, so training will run on CPU unless a different environment is used.
- Ran CNN loader/model dry check:
  - device: CPU
  - train batches: 139
  - validation batches: 25
  - trainable parameters: 389,890
  - input batch shape: `(32, 3, 224, 224)`
  - output logit shape: `(32, 2)`
- Downloaded ImageNet ResNet-50 pretrained weights from PyTorch.
- Ran frozen ResNet-50 loader/model dry check:
  - device: CPU
  - train batches: 139
  - validation batches: 25
  - trainable parameters: 4,098
  - input batch shape: `(32, 3, 224, 224)`
  - output logit shape: `(32, 2)`

### Current Project State

- Dependencies are installed and import correctly.
- Dataset loading, preprocessing, augmentation, CNN baseline, and frozen ResNet-50 definitions are verified at dry-run level.
- Full training loop is still not implemented.
- No experimental training results exist yet.
- The test set remains untouched.

### Next Recommended Work

1. Implement the full training loop in `src/train.py`.
2. Add validation metric calculation using `src/metrics.py`.
3. Save best checkpoints under `checkpoints/`.
4. Write per-epoch logs under `results/`.
5. Start with a short CPU smoke training run before launching full experiments.

## 2026-08-26 GPU Update

### Work Completed

- Recreated `.venv` with Python 3.12.13.
- Installed CUDA-enabled PyTorch:
  - `torch 2.11.0+cu128`
  - `torchvision 0.26.0+cu128`
  - `torch.version.cuda = 12.8`
- Verified CUDA availability:
  - `torch.cuda.is_available() = True`
  - device: `NVIDIA T600 Laptop GPU`
  - GPU memory: 4 GB according to `nvidia-smi`
- Re-ran CNN dry check on CUDA:
  - device: CUDA
  - train batches: 139
  - validation batches: 25
  - trainable parameters: 389,890
  - input batch shape: `(32, 3, 224, 224)`
  - output logit shape: `(32, 2)`
- Re-ran frozen ResNet-50 dry check on CUDA:
  - device: CUDA
  - train batches: 139
  - validation batches: 25
  - trainable parameters: 4,098
  - input batch shape: `(32, 3, 224, 224)`
  - output logit shape: `(32, 2)`
- Updated `requirements.txt` to exclude `torch` and `torchvision`, because PyTorch should be installed separately with the CUDA wheel index.

### Notes

- Batch size 32 passes for dry forward checks on the frozen ResNet-50.
- During actual training, if GPU memory errors occur, reduce batch size to 16 or 8.
- The next task remains implementing the full training loop with checkpointing and validation metrics.

## 2026-08-26 Training Loop Update

### Work Completed

- Replaced the dry-run-only trainer with a full training loop in `src/train.py`.
- Added support for:
  - epoch-based training;
  - validation after each epoch;
  - accuracy, precision, recall/sensitivity, specificity, F1-score, TP, TN, FP, FN;
  - best-checkpoint saving;
  - JSON and CSV history logs;
  - early stopping;
  - optional balanced class weights;
  - short smoke runs using `--max-train-batches` and `--max-val-batches`;
  - dry-run validation using `--dry-run`.
- Ran syntax checks successfully.
- Ran CUDA smoke training for CNN:
  - command: `python -m src.train --model cnn --epochs 1 --max-train-batches 2 --max-val-batches 2 --run-id smoke_cnn_cuda`
  - checkpoint: `checkpoints/smoke_cnn_cuda_best.pt`
  - logs: `results/runs/smoke_cnn_cuda/`
- Ran CUDA smoke training for frozen ResNet-50:
  - command: `python -m src.train --model resnet50_frozen --epochs 1 --max-train-batches 1 --max-val-batches 1 --run-id smoke_resnet50_frozen_cuda`
  - checkpoint: `checkpoints/smoke_resnet50_frozen_cuda_best.pt`
  - logs: `results/runs/smoke_resnet50_frozen_cuda/`

### Important Note

The smoke-run metrics are not experimental results and must not be included in the final report. They used only a tiny subset of training/validation batches to verify that the training code, metrics, logging, and checkpoint saving work.

### Next Recommended Work

1. Run a full CNN baseline training experiment.
2. Run a full frozen ResNet-50 training experiment.
3. Compare validation behavior before touching the test set.
4. Decide whether to add balanced loss or fine-tune ResNet layer4 as controlled follow-up experiments.

## 2026-08-25

### Work Completed

- Created reproducible stratified train/validation split from `data/train` only:
  - split file: `results/splits/train_val_split_seed42.json`
  - validation ratio: 15%
  - seed: 42
  - train counts: 1,140 `NORMAL`, 3,294 `PNEUMONIA`
  - validation counts: 201 `NORMAL`, 581 `PNEUMONIA`
- Added initial project implementation structure:
  - `requirements.txt`
  - `scripts/create_splits.py`
  - `src/config.py`
  - `src/dataset.py`
  - `src/models.py`
  - `src/metrics.py`
  - `src/train.py`
  - `src/evaluate.py`
  - `src/utils.py`
- Implemented preprocessing/data-loader design:
  - resize to 224 x 224;
  - convert all images to RGB;
  - ImageNet normalization for compatibility with pretrained ResNet-50;
  - training-only mild rotation/translation/scale augmentation;
  - deterministic validation/test transforms.
- Implemented model definitions:
  - simple CNN baseline;
  - ResNet-50 with frozen-backbone and layer4 fine-tuning options.
- Ran Python syntax checks successfully for all scripts and `src/` modules.
- Created local `.venv` and attempted dependency installation.

### Environment Status

- `.venv` exists but dependency installation was interrupted after a long stall.
- Confirmed installed in `.venv`:
  - `PIL 12.3.0`
  - `numpy 2.5.2`
- Confirmed not installed:
  - `torch`
- Because PyTorch is not available yet, loader/model dry runs have not been executed.

### Next Recommended Work

1. Complete dependency installation in `.venv`, especially `torch` and `torchvision`.
2. Run:
   - `.\.venv\Scripts\python.exe -m src.train --model cnn`
   - `.\.venv\Scripts\python.exe -m src.train --model resnet50_frozen`
3. If dry runs pass, implement the full training loop with validation metrics and checkpointing.
4. Record parameter counts for CNN and ResNet variants.

## 2026-08-24

### Work Completed

- Established the project as a controlled comparison between:
  - a simple CNN trained from scratch;
  - an ImageNet-pretrained ResNet-50 adapted for binary pneumonia classification.
- Defined the central research question:
  - To what extent does transfer learning with an ImageNet-pretrained ResNet-50 improve pneumonia classification from chest X-rays compared with a simple CNN trained from scratch?
- Identified the key evaluation emphasis:
  - pneumonia-class recall/sensitivity is especially important because false negatives mean pneumonia cases classified as normal.
- Created initial documentation structure:
  - `PROJECT_CONTEXT.md`
  - `docs/README.md`
  - `docs/HANDOFF.md`
  - `docs/REPRODUCIBILITY.md`
  - `docs/DATA_AUDIT.md`
  - `docs/EXPERIMENT_LOG.md`
  - `docs/RESULTS_TRACKER.md`
  - `docs/LITERATURE_REVIEW.md`
- Added reusable dataset audit script:
  - `scripts/audit_dataset.py`
- Ran fast dataset audit against `data/`.
- Saved audit output:
  - `results/dataset_audit.json`
- Updated `docs/DATA_AUDIT.md` with verified dataset facts.
- Created stratified train/validation split from `data/train` only:
  - `results/splits/train_val_split_seed42.json`
- Added initial PyTorch project structure:
  - `src/config.py`
  - `src/dataset.py`
  - `src/models.py`
  - `src/metrics.py`
  - `src/train.py`
  - `src/evaluate.py`
  - `src/utils.py`
- Added dependency record:
  - `requirements.txt`

### Current Project State

- Fast dataset audit has been performed.
- Validation strategy has been implemented as a reproducible split file.
- Data loading, preprocessing transforms, model definitions, and dry-run training entry point have been scaffolded.
- Full training loop has not been implemented yet.
- No experimental results exist yet.
- No citations have been verified yet.
- PyTorch is not installed in the current bundled Python runtime, so model code has not been executed.

### Important Methodological Decisions

- The test set must remain untouched until final model evaluation.
- The supplied validation split must be inspected before being trusted.
- If validation is too small, a new validation split should be created from the training set only.
- Accuracy alone will not be used to claim model superiority.
- The final system must be described as a classroom research classifier, not as a clinically validated diagnostic tool.
- The supplied validation split has only 16 images and should not be used alone for model selection.
- A stratified validation split should be created from the training set while keeping the test set untouched.
- Implemented validation split uses 15% of `data/train`, seed 42, stratified by class.
- The original `data/test` split remains reserved for final evaluation only.
- The original tiny `data/val` split is not used for model selection.

### Next Recommended Work

1. Install PyTorch/torchvision in the project environment.
2. Run loader/model dry checks:
   - `python -m src.train --model cnn`
   - `python -m src.train --model resnet50_frozen`
3. Implement the full reusable training loop.
4. Add validation metrics and checkpoint selection.
5. Optionally run exact duplicate hashing before training.

### Open Questions

- Is the lecturer-provided LaTeX conference template already available in the workspace?
- Are there constraints on GPU availability, runtime, or required libraries?
- Does the instructor require use of the original Kaggle validation split, or may we create a more reliable validation split from training data?
- Should exact duplicate detection be run now, or is the fast audit sufficient before implementation?
