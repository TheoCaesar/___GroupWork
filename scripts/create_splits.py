"""Create a stratified train/validation split from data/train only.

The supplied Kaggle validation split for this dataset is often tiny. This
script avoids touching data/test and writes a reproducible JSON split file.
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path


CLASSES = ("NORMAL", "PNEUMONIA")
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def collect_class_files(train_dir: Path, class_name: str) -> list[str]:
    class_dir = train_dir / class_name
    if not class_dir.exists():
        raise FileNotFoundError(f"Missing class directory: {class_dir}")

    paths = sorted(
        path
        for path in class_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )
    return [str(path.relative_to(train_dir.parent)) for path in paths]


def stratified_split(
    files_by_class: dict[str, list[str]],
    val_ratio: float,
    seed: int,
) -> dict[str, list[dict[str, str | int]]]:
    rng = random.Random(seed)
    train_items: list[dict[str, str | int]] = []
    val_items: list[dict[str, str | int]] = []

    for label, class_name in enumerate(CLASSES):
        files = list(files_by_class[class_name])
        rng.shuffle(files)
        val_count = round(len(files) * val_ratio)
        val_files = files[:val_count]
        train_files = files[val_count:]

        train_items.extend(
            {"path": path, "class_name": class_name, "label": label}
            for path in train_files
        )
        val_items.extend(
            {"path": path, "class_name": class_name, "label": label}
            for path in val_files
        )

    rng.shuffle(train_items)
    rng.shuffle(val_items)
    return {"train": train_items, "val": val_items}


def count_by_class(items: list[dict[str, str | int]]) -> dict[str, int]:
    counts = {class_name: 0 for class_name in CLASSES}
    for item in items:
        counts[str(item["class_name"])] += 1
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Create stratified split JSON.")
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--val-ratio", type=float, default=0.15)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/splits/train_val_split_seed42.json"),
    )
    args = parser.parse_args()

    if not 0.0 < args.val_ratio < 1.0:
        raise ValueError("--val-ratio must be between 0 and 1.")

    train_dir = args.data_dir / "train"
    files_by_class = {
        class_name: collect_class_files(train_dir, class_name)
        for class_name in CLASSES
    }
    split = stratified_split(files_by_class, args.val_ratio, args.seed)
    summary = {
        "data_dir": str(args.data_dir.resolve()),
        "source_split": "data/train only",
        "test_split_used": False,
        "original_val_used": False,
        "classes": list(CLASSES),
        "label_mapping": {"NORMAL": 0, "PNEUMONIA": 1},
        "seed": args.seed,
        "val_ratio": args.val_ratio,
        "counts": {
            "train": count_by_class(split["train"]),
            "val": count_by_class(split["val"]),
        },
        "items": split,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(json.dumps({k: v for k, v in summary.items() if k != "items"}, indent=2))


if __name__ == "__main__":
    main()

