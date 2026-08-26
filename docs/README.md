# Documentation Index

Last updated: 2026-08-26

This folder tracks the evidence, decisions, experiments, and reproducibility details for the pneumonia chest X-ray deep learning project.

## How to Use These Documents

Update documentation as work is completed. Do not wait until the final report to reconstruct what happened from memory.

Recommended workflow:

1. Start each session by reading `../PROJECT_CONTEXT.md`.
2. Use `../RUNBOOK.md` for the exact terminal workflow.
3. Check `HANDOFF.md` for the latest dated work log.
4. Record dataset facts in `DATA_AUDIT.md`.
5. Record each training run in `EXPERIMENT_LOG.md`.
6. Move final test results into `RESULTS_TRACKER.md`.
7. Keep setup and reproduction steps current in `REPRODUCIBILITY.md`.
8. Use `PRESENTATION_STORY.md` for report, slides, and viva narrative.
9. Use `REPORT_RESULTS_SECTION.md` as the draft academic results section.
10. Use `FINAL_REPORT_REQUIREMENTS_CHECKLIST.md` before each final-paper editing pass.
11. Use `FIGURES_AND_TABLES.md` to track generated academic figures/tables.
12. Add only verified papers to `LITERATURE_REVIEW.md`.

## Documentation Principles

- Separate facts from assumptions.
- Record exact commands when possible.
- Record paths to datasets, checkpoints, logs, and result files.
- Never modify final test results after reporting unless a documented bug is found.
- Do not include invented numbers or citations.
- Mark unknowns explicitly as `TBD`.

## Files

| File | Role |
|---|---|
| `../RUNBOOK.md` | Step-by-step terminal workflow for running the project without Codex |
| `HANDOFF.md` | Dated summary of completed work, current status, and next tasks |
| `REPRODUCIBILITY.md` | Environment, dependencies, seeds, commands, and replication checklist |
| `DATA_AUDIT.md` | Dataset counts, image properties, split quality, leakage risks |
| `EXPERIMENT_LOG.md` | Training run records and model-selection notes |
| `RESULTS_TRACKER.md` | Evaluation metrics, confusion matrices, final comparison tables |
| `FIGURES_AND_TABLES.md` | Generated academic figures/tables and regeneration command |
| `REPORT_RESULTS_SECTION.md` | Draft academic results section with figure/table references |
| `FINAL_REPORT_REQUIREMENTS_CHECKLIST.md` | Cross-reference between assignment requirements and current LaTeX draft |
| `PRESENTATION_STORY.md` | Presentation-friendly story of what was done, why, how, results, and limitations |
| `LITERATURE_REVIEW.md` | Academic references and relevance notes |
