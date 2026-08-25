"""Project configuration defaults."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataConfig:
    data_dir: Path = Path("data")
    split_file: Path = Path("results/splits/train_val_split_seed42.json")
    image_size: int = 224
    batch_size: int = 32
    num_workers: int = 2
    seed: int = 42


@dataclass(frozen=True)
class TrainConfig:
    epochs: int = 15
    learning_rate: float = 1e-3
    weight_decay: float = 1e-4
    patience: int = 5
    checkpoint_dir: Path = Path("checkpoints")
    results_dir: Path = Path("results")


CLASSES = ("NORMAL", "PNEUMONIA")
LABEL_TO_INDEX = {"NORMAL": 0, "PNEUMONIA": 1}
INDEX_TO_LABEL = {0: "NORMAL", 1: "PNEUMONIA"}

