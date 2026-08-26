# Final Report Requirements Checklist

Last updated: 2026-08-26

This checklist cross-references the assignment requirements against the current LaTeX draft:

`docs/assignment/latex/final_report.tex`

Use this before the next editing pass. The goal is to make the report satisfy the required format, not merely contain good project notes.

## Format And Submission Requirements

| Requirement | Assignment weight / note | Current location in LaTeX draft | Status | Needed action |
|---|---:|---|---|---|
| Use provided LaTeX template | Required; noncompliance can receive zero | Template files are used in `docs/assignment/latex/`; `final_report.tex` uses `cvpr`, two columns, 10pt | Mostly done | Rebuild PDF after every major edit and check visual layout |
| 5-7 pages excluding references | Required | `docs/assignment/latex/final_report.pdf`; WSL `pdfinfo` reported 5 pages on 2026-08-26 | Done | Recheck after future edits |
| Title, author(s), IDs, emails | Required | Lines 17-32 | Incomplete | Replace author placeholders with real names, programs/cohorts, IDs, emails |
| Abstract no more than 300 words | 5% | Lines 37-39; static count: 182 words | Done | Recheck after edits |
| References in provided BibTeX style | Required | Lines 178-181; `references.bib` populated | Mostly done | Compile with BibTeX and inspect reference formatting |

## Rubric Section Checklist

| Requirement | Weight | Current location | Status | Gap / needed edit |
|---|---:|---|---|---|
| Introduction describes problem | 10% | Introduction | Done | Dataset context now mentions the Kermany pediatric chest X-ray source while still relying on local audit |
| Introduction explains importance | 10% | Line 43 | Done | Keep false-negative motivation |
| Introduction gives overview of results | 10% | Lines 47-55 | Done | Contributions are now project-specific |
| Related Work discusses published work | 10% | Lines 57-63 | Done | Good compact coverage for 5-7 pages |
| Related Work explains similarity/difference | 10% | Related Work | Done | Sharpened to state that this project is not a clinical/radiologist-comparison study, but a reproducibility-focused CNN vs ResNet transfer-learning comparison |
| Method discusses approach | 30% | Lines 65-97 | Partially done | Needs expansion and stronger organization |
| Method explains why approach is appropriate | 30% | Lines 83-97 | Partial | Add clearer rationale for RGB conversion, ImageNet normalization, transfer learning, layer4 fine-tuning, and threshold choice |
| Method discusses alternatives considered | 30% | Lines 89-97 mention CNN, frozen ResNet, fine-tuned ResNet | Partial | Explicitly label CNN and frozen ResNet as alternative approaches/baselines |
| Method demonstrates course ideas/skills | 30% | Throughout Method and Results | Partial | Mention CNNs, transfer learning, regularization/augmentation, validation split discipline, metrics for imbalance |
| Experiments describe data | 40% | Dataset and audit subsection | Mostly done | Recheck after rebuild for space; current text includes audited counts and split rationale |
| Experiments describe preprocessing/filtering/special treatment | 40% | Preprocessing subsection | Done | Expanded to include RGB conversion, resize, tensor conversion, ImageNet normalization, augmentation, and validation split replacement |
| Experiments describe performed experiments | 40% | Experiment design and validation/final test subsections | Done | Added experiment-design paragraph before validation table |
| Compare with published methods | Suggested, not mandatory | Related Work only | Not done as experiment | Avoid unsupported numeric comparison; cite prior work qualitatively |
| Ablation study / component impact | Suggested | Experiment design subsection | Done | Added explicit ablation-style framing; layer4 fine-tuning is described as an extension of frozen ResNet-50 |
| Hyperparameter or architecture choices | Suggested | Models subsection and training protocol table | Done | Added compact protocol table with optimizer, loss, LR, weight decay, epochs, early stopping, seed, and batch sizes |
| Visualization techniques for insight | Suggested | ROC and metric figures only; no Grad-CAM | Partial | Mention ROC/metric/training curves as evaluation visualization; state Grad-CAM left for future work if not implemented |
| Common failure modes | Suggested | Discussion subsection | Done | Added explicit false-positive/specificity failure-mode paragraph |
| Include graphs/tables/figures | Required under Experiments & Results | Figures and tables included | Done, but layout-sensitive | Keep main figures limited to avoid float problems |
| Conclusion summarizes key results | 5% | Lines 172-176 | Done | Update if Method/Results change |
| Conclusion suggests future work | 5% | Line 176 | Done | Keep external validation, calibration, Grad-CAM, patient-level split controls |

## Current Missing Or Underdeveloped Items

High priority:

1. **Preprocessing needs expansion.** Addressed in the LaTeX draft.
   - Now covers RGB conversion, resizing to 224 x 224, ImageNet normalization, tensor conversion, mild augmentation, and validation split replacement.

2. **Ablation / component-impact framing is missing.** Addressed in the LaTeX draft.
   - The paper now explicitly frames CNN, frozen ResNet-50, and ResNet-50 layer4 fine-tuning as an ablation-style comparison of transfer-learning choices.

3. **Hyperparameters are too thin.** Addressed in the LaTeX draft.
   - Added compact training protocol table.

4. **Failure modes should be explicit.** Addressed in the LaTeX draft.
   - Added explicit discussion of false positives, sensitivity-biased behavior, and limited specificity.

Medium priority:

5. **Dataset source should be more explicit.** Addressed in the LaTeX draft.
   - Introduction now mentions the Kermany pediatric chest X-ray dataset context while still emphasizing local audit.

6. **Visualization techniques need framing.**
   - We have training curves, ROC curves, and metric comparison figures.
   - We do not have Grad-CAM, so mention Grad-CAM only as future work unless implemented.

7. **Related Work difference sentence can be sharper.**
   - Current version is acceptable but can better state how our project differs: smaller classroom experiment, reproducibility focus, threshold discipline, and final CNN vs ResNet tradeoff analysis.

Layout priority:

8. **Avoid too many floats in the main paper.**
   - Confusion matrix figure was removed because it floated into references.
   - The final results table already contains TP/TN/FP/FN, so confusion matrices can stay in slides/supplementary material.

## Proposed Next Editing Pass

1. Recompile in WSL and check page count/float placement.
2. If the paper exceeds 7 pages, compress figures before cutting technical content.
3. Replace author placeholders before final submission.

## Build Check Commands

From WSL:

```bash
cd /mnt/c/Users/nexa/Desktop/school/DL/project/___GroupWork/docs/assignment/latex
pdflatex -interaction=nonstopmode final_report.tex
bibtex final_report
pdflatex -interaction=nonstopmode final_report.tex
pdflatex -interaction=nonstopmode final_report.tex
pdfinfo final_report.pdf | grep Pages
```
