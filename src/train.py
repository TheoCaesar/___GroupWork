"""Training entry point for pneumonia classification experiments."""

from __future__ import annotations

import argparse
import csv
from dataclasses import asdict, replace
from datetime import datetime
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader
from tqdm import tqdm

from .config import DataConfig, TrainConfig
from .dataset import make_train_val_loaders
from .metrics import binary_metrics
from .models import SimpleCNN, build_resnet50
from .utils import count_trainable_parameters, get_device, set_seed, write_json


def build_model(model_name: str) -> nn.Module:
    if model_name == "cnn":
        return SimpleCNN(num_classes=2)
    if model_name == "resnet50_frozen":
        return build_resnet50(freeze_backbone=True, fine_tune_layer4=False)
    if model_name == "resnet50_layer4":
        return build_resnet50(freeze_backbone=True, fine_tune_layer4=True)
    raise ValueError(f"Unknown model: {model_name}")


def class_counts_from_loader(loader: DataLoader) -> dict[int, int]:
    counts = {0: 0, 1: 0}
    for item in loader.dataset.items:
        label = int(item["label"])
        counts[label] += 1
    return counts


def build_loss(class_weights: str, train_loader: DataLoader, device: torch.device) -> nn.Module:
    if class_weights == "none":
        return nn.CrossEntropyLoss()

    counts = class_counts_from_loader(train_loader)
    total = sum(counts.values())
    weights = [total / (len(counts) * max(counts[index], 1)) for index in sorted(counts)]
    return nn.CrossEntropyLoss(weight=torch.tensor(weights, dtype=torch.float32, device=device))


def train_one_epoch(
    model: nn.Module,
    loader: DataLoader,
    criterion: nn.Module,
    optimizer: torch.optim.Optimizer,
    device: torch.device,
    max_batches: int | None = None,
) -> float:
    model.train()
    running_loss = 0.0
    seen = 0

    progress = tqdm(loader, desc="train", leave=False)
    for batch_index, (images, labels) in enumerate(progress, start=1):
        images = images.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)

        optimizer.zero_grad(set_to_none=True)
        logits = model(images)
        loss = criterion(logits, labels)
        loss.backward()
        optimizer.step()

        batch_size = images.size(0)
        running_loss += float(loss.item()) * batch_size
        seen += batch_size
        progress.set_postfix(loss=running_loss / max(seen, 1))

        if max_batches is not None and batch_index >= max_batches:
            break

    return running_loss / max(seen, 1)


@torch.no_grad()
def evaluate(
    model: nn.Module,
    loader: DataLoader,
    criterion: nn.Module,
    device: torch.device,
    threshold: float = 0.5,
    max_batches: int | None = None,
) -> dict[str, float | int]:
    model.eval()
    running_loss = 0.0
    seen = 0
    y_true: list[int] = []
    y_pred: list[int] = []

    progress = tqdm(loader, desc="val", leave=False)
    for batch_index, (images, labels) in enumerate(progress, start=1):
        images = images.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)

        logits = model(images)
        loss = criterion(logits, labels)
        probabilities = torch.softmax(logits, dim=1)[:, 1]
        predictions = (probabilities >= threshold).long()

        batch_size = images.size(0)
        running_loss += float(loss.item()) * batch_size
        seen += batch_size
        y_true.extend(labels.cpu().numpy().tolist())
        y_pred.extend(predictions.cpu().numpy().tolist())

        if max_batches is not None and batch_index >= max_batches:
            break

    metrics = binary_metrics(np.asarray(y_true), np.asarray(y_pred))
    metrics["loss"] = running_loss / max(seen, 1)
    return metrics


def save_checkpoint(
    path: Path,
    model: nn.Module,
    optimizer: torch.optim.Optimizer,
    epoch: int,
    val_metrics: dict[str, float | int],
    metadata: dict,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "epoch": epoch,
            "model_state_dict": model.state_dict(),
            "optimizer_state_dict": optimizer.state_dict(),
            "val_metrics": val_metrics,
            "metadata": metadata,
        },
        path,
    )


def write_history_csv(history: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(history[0].keys())
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(history)


def make_run_id(model_name: str) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{timestamp}_{model_name}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Train pneumonia classifier.")
    parser.add_argument(
        "--model",
        choices=("cnn", "resnet50_frozen", "resnet50_layer4"),
        required=True,
    )
    parser.add_argument("--epochs", type=int, default=TrainConfig.epochs)
    parser.add_argument("--batch-size", type=int, default=DataConfig.batch_size)
    parser.add_argument("--lr", type=float, default=TrainConfig.learning_rate)
    parser.add_argument("--weight-decay", type=float, default=TrainConfig.weight_decay)
    parser.add_argument("--patience", type=int, default=TrainConfig.patience)
    parser.add_argument("--num-workers", type=int, default=DataConfig.num_workers)
    parser.add_argument("--image-size", type=int, default=DataConfig.image_size)
    parser.add_argument("--seed", type=int, default=DataConfig.seed)
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--class-weights", choices=("none", "balanced"), default="none")
    parser.add_argument("--best-metric", choices=("f1", "recall_sensitivity", "accuracy"), default="f1")
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--max-train-batches", type=int, default=None)
    parser.add_argument("--max-val-batches", type=int, default=None)
    args = parser.parse_args()

    data_config = DataConfig(
        image_size=args.image_size,
        batch_size=args.batch_size,
        num_workers=args.num_workers,
        seed=args.seed,
    )
    train_config = replace(
        TrainConfig(),
        epochs=args.epochs,
        learning_rate=args.lr,
        weight_decay=args.weight_decay,
        patience=args.patience,
    )
    set_seed(data_config.seed)

    device = get_device()
    train_loader, val_loader = make_train_val_loaders(data_config)
    model = build_model(args.model).to(device)
    trainable_parameters = count_trainable_parameters(model)
    run_id = args.run_id or make_run_id(args.model)
    run_dir = train_config.results_dir / "runs" / run_id
    checkpoint_path = train_config.checkpoint_dir / f"{run_id}_best.pt"
    metadata = {
        "run_id": run_id,
        "model": args.model,
        "data_config": {key: str(value) for key, value in asdict(data_config).items()},
        "train_config": {key: str(value) for key, value in asdict(train_config).items()},
        "threshold": args.threshold,
        "class_weights": args.class_weights,
        "best_metric": args.best_metric,
        "trainable_parameters": trainable_parameters,
        "device": str(device),
        "torch_version": torch.__version__,
        "cuda_available": torch.cuda.is_available(),
        "cuda_device": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
    }

    print(f"Device: {device}")
    print(f"Train batches: {len(train_loader)}")
    print(f"Validation batches: {len(val_loader)}")
    print(f"Trainable parameters: {trainable_parameters:,}")
    print(f"Run ID: {run_id}")

    if args.dry_run:
        images, _labels = next(iter(train_loader))
        with torch.no_grad():
            logits = model(images.to(device))
        print(f"Batch shape: {tuple(images.shape)}")
        print(f"Logit shape: {tuple(logits.shape)}")
        return

    criterion = build_loss(args.class_weights, train_loader, device)
    optimizer = torch.optim.AdamW(
        (parameter for parameter in model.parameters() if parameter.requires_grad),
        lr=train_config.learning_rate,
        weight_decay=train_config.weight_decay,
    )

    history: list[dict] = []
    best_score = -float("inf")
    best_epoch = 0
    epochs_without_improvement = 0

    for epoch in range(1, train_config.epochs + 1):
        print(f"\nEpoch {epoch}/{train_config.epochs}")
        train_loss = train_one_epoch(
            model,
            train_loader,
            criterion,
            optimizer,
            device,
            max_batches=args.max_train_batches,
        )
        val_metrics = evaluate(
            model,
            val_loader,
            criterion,
            device,
            threshold=args.threshold,
            max_batches=args.max_val_batches,
        )
        score = float(val_metrics[args.best_metric])
        row = {
            "epoch": epoch,
            "train_loss": train_loss,
            **{f"val_{key}": value for key, value in val_metrics.items()},
        }
        history.append(row)

        print(
            "train_loss={:.4f} val_loss={:.4f} val_acc={:.4f} "
            "val_recall={:.4f} val_specificity={:.4f} val_f1={:.4f}".format(
                train_loss,
                float(val_metrics["loss"]),
                float(val_metrics["accuracy"]),
                float(val_metrics["recall_sensitivity"]),
                float(val_metrics["specificity"]),
                float(val_metrics["f1"]),
            )
        )

        if score > best_score:
            best_score = score
            best_epoch = epoch
            epochs_without_improvement = 0
            save_checkpoint(checkpoint_path, model, optimizer, epoch, val_metrics, metadata)
            print(f"Saved new best checkpoint: {checkpoint_path}")
        else:
            epochs_without_improvement += 1
            print(f"No improvement for {epochs_without_improvement} epoch(s).")

        write_json({"metadata": metadata, "history": history}, run_dir / "history.json")
        write_history_csv(history, run_dir / "history.csv")

        if epochs_without_improvement >= train_config.patience:
            print(f"Early stopping at epoch {epoch}. Best epoch: {best_epoch}")
            break

    summary = {
        "metadata": metadata,
        "best_epoch": best_epoch,
        "best_metric": args.best_metric,
        "best_score": best_score,
        "checkpoint_path": str(checkpoint_path),
        "final_epoch": history[-1]["epoch"] if history else 0,
    }
    write_json(summary, run_dir / "summary.json")
    print(f"\nBest {args.best_metric}: {best_score:.4f} at epoch {best_epoch}")
    print(f"Run artifacts: {run_dir}")
    print(f"Best checkpoint: {checkpoint_path}")


if __name__ == "__main__":
    main()
