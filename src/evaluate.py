"""Evaluate saved pneumonia-classification checkpoints."""

from __future__ import annotations

import argparse
import csv
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
from sklearn.metrics import roc_auc_score
from torch import nn
from torch.utils.data import DataLoader
from tqdm import tqdm

from .config import DataConfig, INDEX_TO_LABEL
from .dataset import make_test_loader, make_train_val_loaders
from .metrics import binary_metrics
from .models import SimpleCNN, build_resnet50
from .utils import get_device, set_seed, write_json


def build_model(model_name: str) -> nn.Module:
    if model_name == "cnn":
        return SimpleCNN(num_classes=2)
    if model_name == "resnet50_frozen":
        return build_resnet50(
            freeze_backbone=True,
            fine_tune_layer4=False,
            pretrained=False,
        )
    if model_name == "resnet50_layer4":
        return build_resnet50(
            freeze_backbone=True,
            fine_tune_layer4=True,
            pretrained=False,
        )
    raise ValueError(f"Unknown model: {model_name}")


def make_loader(split: str, config: DataConfig) -> DataLoader:
    if split == "val":
        _train_loader, val_loader = make_train_val_loaders(config)
        return val_loader
    if split == "test":
        return make_test_loader(config)
    raise ValueError(f"Unknown split: {split}")


@torch.no_grad()
def collect_predictions(
    model: nn.Module,
    loader: DataLoader,
    device: torch.device,
    max_batches: int | None = None,
) -> dict[str, np.ndarray]:
    model.eval()
    y_true: list[int] = []
    probabilities: list[float] = []

    progress = tqdm(loader, desc="evaluate", leave=False)
    for batch_index, (images, labels) in enumerate(progress, start=1):
        images = images.to(device, non_blocking=True)
        logits = model(images)
        batch_probabilities = torch.softmax(logits, dim=1)[:, 1]

        y_true.extend(labels.numpy().astype(int).tolist())
        probabilities.extend(batch_probabilities.cpu().numpy().astype(float).tolist())

        if max_batches is not None and batch_index >= max_batches:
            break

    return {
        "y_true": np.asarray(y_true, dtype=int),
        "probabilities": np.asarray(probabilities, dtype=float),
    }


def metrics_at_threshold(
    y_true: np.ndarray,
    probabilities: np.ndarray,
    threshold: float,
) -> dict[str, float | int]:
    y_pred = (probabilities >= threshold).astype(int)
    metrics = binary_metrics(y_true, y_pred)
    metrics["threshold"] = threshold
    try:
        metrics["roc_auc"] = float(roc_auc_score(y_true, probabilities))
    except ValueError:
        metrics["roc_auc"] = float("nan")
    return metrics


def threshold_sweep(
    y_true: np.ndarray,
    probabilities: np.ndarray,
    start: float = 0.05,
    stop: float = 0.95,
    step: float = 0.05,
) -> list[dict[str, float | int]]:
    thresholds = np.arange(start, stop + step / 2, step)
    return [
        metrics_at_threshold(y_true, probabilities, float(round(threshold, 4)))
        for threshold in thresholds
    ]


def write_probabilities_csv(
    path: Path,
    loader: DataLoader,
    y_true: np.ndarray,
    probabilities: np.ndarray,
    threshold: float,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    items = getattr(loader.dataset, "items", [])[: len(y_true)]
    predictions = (probabilities >= threshold).astype(int)

    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "path",
                "true_label",
                "true_class",
                "p_pneumonia",
                "pred_label",
                "pred_class",
            ],
        )
        writer.writeheader()
        for index, (true_label, probability, pred_label) in enumerate(
            zip(y_true, probabilities, predictions, strict=True)
        ):
            item = items[index] if index < len(items) else {}
            writer.writerow(
                {
                    "path": item.get("path", ""),
                    "true_label": int(true_label),
                    "true_class": INDEX_TO_LABEL[int(true_label)],
                    "p_pneumonia": float(probability),
                    "pred_label": int(pred_label),
                    "pred_class": INDEX_TO_LABEL[int(pred_label)],
                }
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate a saved pneumonia classifier.")
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument(
        "--model",
        choices=("cnn", "resnet50_frozen", "resnet50_layer4"),
        default=None,
        help="Defaults to the model recorded in checkpoint metadata.",
    )
    parser.add_argument("--split", choices=("val", "test"), default="val")
    parser.add_argument("--batch-size", type=int, default=DataConfig.batch_size)
    parser.add_argument("--num-workers", type=int, default=DataConfig.num_workers)
    parser.add_argument("--image-size", type=int, default=DataConfig.image_size)
    parser.add_argument("--seed", type=int, default=DataConfig.seed)
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--max-batches", type=int, default=None)
    parser.add_argument("--output-dir", type=Path, default=Path("results/evaluations"))
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--export-probabilities", action="store_true")
    parser.add_argument("--sweep-thresholds", action="store_true")
    parser.add_argument("--threshold-start", type=float, default=0.05)
    parser.add_argument("--threshold-stop", type=float, default=0.95)
    parser.add_argument("--threshold-step", type=float, default=0.05)
    args = parser.parse_args()

    set_seed(args.seed)
    device = get_device()
    checkpoint = torch.load(args.checkpoint, map_location=device, weights_only=False)
    checkpoint_metadata = checkpoint.get("metadata", {})
    model_name = args.model or checkpoint_metadata.get("model")
    if model_name is None:
        raise SystemExit("Model was not supplied and checkpoint metadata has no model name.")

    data_config = DataConfig(
        image_size=args.image_size,
        batch_size=args.batch_size,
        num_workers=args.num_workers,
        seed=args.seed,
    )
    loader = make_loader(args.split, data_config)
    model = build_model(model_name).to(device)
    model.load_state_dict(checkpoint["model_state_dict"])

    prediction_data = collect_predictions(
        model,
        loader,
        device,
        max_batches=args.max_batches,
    )
    y_true = prediction_data["y_true"]
    probabilities = prediction_data["probabilities"]
    metrics = metrics_at_threshold(y_true, probabilities, args.threshold)

    run_id = args.run_id or f"{args.checkpoint.stem}_{args.split}"
    output_dir = args.output_dir / run_id
    output = {
        "metadata": {
            "run_id": run_id,
            "checkpoint": str(args.checkpoint),
            "checkpoint_epoch": checkpoint.get("epoch"),
            "checkpoint_metadata": checkpoint_metadata,
            "model": model_name,
            "split": args.split,
            "data_config": {key: str(value) for key, value in asdict(data_config).items()},
            "threshold": args.threshold,
            "device": str(device),
            "torch_version": torch.__version__,
            "cuda_available": torch.cuda.is_available(),
            "cuda_device": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
            "num_examples": int(len(y_true)),
            "max_batches": args.max_batches,
        },
        "metrics": metrics,
    }

    if args.sweep_thresholds:
        output["threshold_sweep"] = threshold_sweep(
            y_true,
            probabilities,
            start=args.threshold_start,
            stop=args.threshold_stop,
            step=args.threshold_step,
        )

    write_json(output, output_dir / "metrics.json")

    if args.export_probabilities:
        write_probabilities_csv(
            output_dir / "probabilities.csv",
            loader,
            y_true,
            probabilities,
            args.threshold,
        )

    print(f"Evaluated {model_name} on {args.split} split with {len(y_true)} examples.")
    print(
        "threshold={threshold:.3f} accuracy={accuracy:.4f} precision={precision:.4f} "
        "recall={recall_sensitivity:.4f} specificity={specificity:.4f} "
        "f1={f1:.4f} roc_auc={roc_auc:.4f}".format(**metrics)
    )
    print(
        "confusion: TP={tp} TN={tn} FP={fp} FN={fn}".format(**metrics)
    )
    print(f"Evaluation artifacts: {output_dir}")


if __name__ == "__main__":
    main()
