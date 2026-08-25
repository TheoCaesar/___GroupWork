"""Training entry point.

This file will be expanded after the dataset/preprocessing layer is verified
in an environment with PyTorch installed.
"""

from __future__ import annotations

import argparse

import torch
from torch import nn

from .config import DataConfig, TrainConfig
from .dataset import make_train_val_loaders
from .models import SimpleCNN, build_resnet50
from .utils import count_trainable_parameters, get_device, set_seed


def build_model(model_name: str) -> nn.Module:
    if model_name == "cnn":
        return SimpleCNN(num_classes=2)
    if model_name == "resnet50_frozen":
        return build_resnet50(freeze_backbone=True, fine_tune_layer4=False)
    if model_name == "resnet50_layer4":
        return build_resnet50(freeze_backbone=True, fine_tune_layer4=True)
    raise ValueError(f"Unknown model: {model_name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Train pneumonia classifier.")
    parser.add_argument(
        "--model",
        choices=("cnn", "resnet50_frozen", "resnet50_layer4"),
        required=True,
    )
    args = parser.parse_args()

    data_config = DataConfig()
    train_config = TrainConfig()
    set_seed(data_config.seed)

    device = get_device()
    train_loader, val_loader = make_train_val_loaders(data_config)
    model = build_model(args.model).to(device)

    print(f"Device: {device}")
    print(f"Train batches: {len(train_loader)}")
    print(f"Validation batches: {len(val_loader)}")
    print(f"Trainable parameters: {count_trainable_parameters(model):,}")
    print(f"Default epochs: {train_config.epochs}")
    print("Full training loop will be implemented after loader verification.")

    # Keep an explicit dry forward pass here for quick shape validation.
    images, _labels = next(iter(train_loader))
    with torch.no_grad():
        logits = model(images.to(device))
    print(f"Batch shape: {tuple(images.shape)}")
    print(f"Logit shape: {tuple(logits.shape)}")


if __name__ == "__main__":
    main()

