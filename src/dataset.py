"""Dataset and preprocessing utilities."""

from __future__ import annotations

from pathlib import Path

from PIL import Image
import torch
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms

from .config import CLASSES, DataConfig
from .utils import read_json


IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


class ChestXrayDataset(Dataset):
    def __init__(self, data_dir: Path, items: list[dict], transform=None) -> None:
        self.data_dir = data_dir
        self.items = items
        self.transform = transform

    def __len__(self) -> int:
        return len(self.items)

    def __getitem__(self, index: int) -> tuple[torch.Tensor, int]:
        item = self.items[index]
        image_path = self.data_dir / item["path"]
        label = int(item["label"])

        with Image.open(image_path) as image:
            image = image.convert("RGB")
            if self.transform is not None:
                image = self.transform(image)

        return image, label


def build_transforms(image_size: int, train: bool) -> transforms.Compose:
    if train:
        return transforms.Compose(
            [
                transforms.Resize((image_size, image_size)),
                transforms.RandomRotation(degrees=7),
                transforms.RandomAffine(
                    degrees=0,
                    translate=(0.03, 0.03),
                    scale=(0.95, 1.05),
                ),
                transforms.ToTensor(),
                transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
            ]
        )

    return transforms.Compose(
        [
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
        ]
    )


def load_split_items(split_file: Path) -> dict[str, list[dict]]:
    split_data = read_json(split_file)
    return split_data["items"]


def make_train_val_loaders(config: DataConfig) -> tuple[DataLoader, DataLoader]:
    split_items = load_split_items(config.split_file)
    train_dataset = ChestXrayDataset(
        data_dir=config.data_dir,
        items=split_items["train"],
        transform=build_transforms(config.image_size, train=True),
    )
    val_dataset = ChestXrayDataset(
        data_dir=config.data_dir,
        items=split_items["val"],
        transform=build_transforms(config.image_size, train=False),
    )

    train_loader = DataLoader(
        train_dataset,
        batch_size=config.batch_size,
        shuffle=True,
        num_workers=config.num_workers,
        pin_memory=True,
    )
    val_loader = DataLoader(
        val_dataset,
        batch_size=config.batch_size,
        shuffle=False,
        num_workers=config.num_workers,
        pin_memory=True,
    )
    return train_loader, val_loader


def make_test_loader(config: DataConfig) -> DataLoader:
    items: list[dict] = []
    for label, class_name in enumerate(CLASSES):
        class_dir = config.data_dir / "test" / class_name
        for path in sorted(class_dir.glob("*.jpeg")):
            items.append(
                {
                    "path": str(path.relative_to(config.data_dir)),
                    "class_name": class_name,
                    "label": label,
                }
            )

    test_dataset = ChestXrayDataset(
        data_dir=config.data_dir,
        items=items,
        transform=build_transforms(config.image_size, train=False),
    )
    return DataLoader(
        test_dataset,
        batch_size=config.batch_size,
        shuffle=False,
        num_workers=config.num_workers,
        pin_memory=True,
    )

