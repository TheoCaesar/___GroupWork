"""Audit an image-folder chest X-ray dataset.

Expected layout:

data/
  train/NORMAL/
  train/PNEUMONIA/
  val/NORMAL/
  val/PNEUMONIA/
  test/NORMAL/
  test/PNEUMONIA/
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

from PIL import Image, UnidentifiedImageError


SPLITS = ("train", "val", "test")
CLASSES = ("NORMAL", "PNEUMONIA")
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def image_files(folder: Path) -> list[Path]:
    return sorted(
        path
        for path in folder.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def summarize_numbers(values: list[int]) -> dict[str, int | float | None]:
    if not values:
        return {"min": None, "median": None, "max": None}
    return {
        "min": min(values),
        "median": median(values),
        "max": max(values),
    }


def audit_dataset(
    data_dir: Path,
    compute_hashes: bool = True,
    verify_images: bool = False,
) -> dict:
    summary: dict = {
        "data_dir": str(data_dir.resolve()),
        "splits": {},
        "totals_by_class": {class_name: 0 for class_name in CLASSES},
        "total_images": 0,
        "extensions": {},
        "modes": {},
        "width": {},
        "height": {},
        "unreadable": [],
        "duplicates": [],
        "duplicate_detection": "sha256" if compute_hashes else "not_run",
        "missing_expected_dirs": [],
    }

    extension_counter: Counter[str] = Counter()
    mode_counter: Counter[str] = Counter()
    widths: list[int] = []
    heights: list[int] = []
    hashes: dict[str, list[str]] = defaultdict(list)

    for split in SPLITS:
        split_total = 0
        summary["splits"][split] = {}

        for class_name in CLASSES:
            class_dir = data_dir / split / class_name
            if not class_dir.exists():
                summary["missing_expected_dirs"].append(str(class_dir))
                summary["splits"][split][class_name] = 0
                continue

            files = image_files(class_dir)
            count = len(files)
            split_total += count
            summary["splits"][split][class_name] = count
            summary["totals_by_class"][class_name] += count

            for index, path in enumerate(files, start=1):
                extension_counter[path.suffix.lower()] += 1
                relative_path = str(path.relative_to(data_dir))

                try:
                    with Image.open(path) as image:
                        mode_counter[image.mode] += 1
                        widths.append(image.width)
                        heights.append(image.height)
                        if verify_images:
                            image.verify()
                except (OSError, UnidentifiedImageError) as exc:
                    summary["unreadable"].append(
                        {"path": relative_path, "error": str(exc)}
                    )
                    continue

                if compute_hashes:
                    hashes[sha256_file(path)].append(relative_path)

                if index % 500 == 0:
                    print(
                        f"  processed {split}/{class_name}: {index}/{count}",
                        flush=True,
                    )

            print(
                f"Audited {split}/{class_name}: {count} files",
                flush=True,
            )

        summary["splits"][split]["total"] = split_total
        summary["total_images"] += split_total

    summary["extensions"] = dict(sorted(extension_counter.items()))
    summary["modes"] = dict(sorted(mode_counter.items()))
    summary["width"] = summarize_numbers(widths)
    summary["height"] = summarize_numbers(heights)

    total = summary["total_images"]
    summary["class_distribution_percent"] = {
        class_name: round((count / total) * 100, 2) if total else 0.0
        for class_name, count in summary["totals_by_class"].items()
    }

    if compute_hashes:
        duplicate_groups = [paths for paths in hashes.values() if len(paths) > 1]
        summary["duplicates"] = duplicate_groups
        summary["duplicate_group_count"] = len(duplicate_groups)
        summary["duplicate_image_count"] = sum(len(group) for group in duplicate_groups)
    else:
        summary["duplicate_group_count"] = None
        summary["duplicate_image_count"] = None

    val_total = summary["splits"].get("val", {}).get("total", 0)
    summary["validation_warning"] = (
        "Validation split is very small for reliable model selection."
        if val_total < 100
        else ""
    )

    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit chest X-ray image dataset.")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path("data"),
        help="Dataset root containing train/val/test directories.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/dataset_audit.json"),
        help="Path to write JSON audit output.",
    )
    parser.add_argument(
        "--skip-hashes",
        action="store_true",
        help="Skip exact duplicate detection by file hash.",
    )
    parser.add_argument(
        "--verify-images",
        action="store_true",
        help="Run Pillow verification on each image. Slower but stricter.",
    )
    args = parser.parse_args()

    summary = audit_dataset(
        args.data_dir,
        compute_hashes=not args.skip_hashes,
        verify_images=args.verify_images,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
