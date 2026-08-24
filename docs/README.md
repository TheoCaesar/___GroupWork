# Documentation Index

Last updated: 2026-08-24

This folder tracks the evidence, decisions, experiments, and reproducibility details for the pneumonia chest X-ray deep learning project.

## How to Use These Documents

Update documentation as work is completed. Do not wait until the final report to reconstruct what happened from memory.

Recommended workflow:

1. Start each session by reading `../PROJECT_CONTEXT.md`.
2. Check `HANDOFF.md` for the latest dated work log.
3. Record dataset facts in `DATA_AUDIT.md`.
4. Record each training run in `EXPERIMENT_LOG.md`.
5. Move final test results into `RESULTS_TRACKER.md`.
6. Keep setup and reproduction steps current in `REPRODUCIBILITY.md`.
7. Add only verified papers to `LITERATURE_REVIEW.md`.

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
| `HANDOFF.md` | Dated summary of completed work, current status, and next tasks |
| `REPRODUCIBILITY.md` | Environment, dependencies, seeds, commands, and replication checklist |
| `DATA_AUDIT.md` | Dataset counts, image properties, split quality, leakage risks |
| `EXPERIMENT_LOG.md` | Training run records and model-selection notes |
| `RESULTS_TRACKER.md` | Evaluation metrics, confusion matrices, final comparison tables |
| `LITERATURE_REVIEW.md` | Academic references and relevance notes |

