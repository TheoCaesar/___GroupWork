"""Generate academic-style figures and tables from saved project artifacts."""

from __future__ import annotations

import csv
import json
import os
from pathlib import Path

import numpy as np
from sklearn.metrics import auc, roc_curve


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"
TABLES = RESULTS / "tables"
MPL_CACHE = RESULTS / ".matplotlib"
MPL_CACHE.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(MPL_CACHE))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


MODELS = [
    {
        "key": "cnn",
        "label": "CNN baseline",
        "history": RESULTS / "runs" / "cnn_baseline_cuda" / "history.csv",
        "test_metrics": RESULTS / "evaluations" / "cnn_baseline_cuda_test_t050" / "metrics.json",
        "probabilities": RESULTS / "evaluations" / "cnn_baseline_cuda_test_t050" / "probabilities.csv",
        "threshold": 0.50,
    },
    {
        "key": "resnet50_layer4",
        "label": "ResNet-50 layer4",
        "history": RESULTS / "runs" / "resnet50_layer4_cuda" / "history.csv",
        "test_metrics": RESULTS / "evaluations" / "resnet50_layer4_cuda_test_t045" / "metrics.json",
        "probabilities": RESULTS / "evaluations" / "resnet50_layer4_cuda_test_t045" / "probabilities.csv",
        "threshold": 0.45,
    },
]


def ensure_dirs() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    TABLES.mkdir(parents=True, exist_ok=True)


def set_academic_style() -> None:
    plt.rcParams.update(
        {
            "figure.dpi": 150,
            "savefig.dpi": 300,
            "font.size": 10,
            "axes.titlesize": 11,
            "axes.labelsize": 10,
            "legend.fontsize": 9,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linewidth": 0.6,
        }
    )


def read_history(path: Path) -> list[dict[str, float]]:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [{k: float(v) for k, v in row.items()} for row in rows]


def read_metrics(path: Path) -> dict[str, float]:
    with path.open(encoding="utf-8") as f:
        return json.load(f)["metrics"]


def read_probabilities(path: Path) -> tuple[np.ndarray, np.ndarray]:
    y_true: list[int] = []
    y_score: list[float] = []
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            y_true.append(int(row["true_label"]))
            y_score.append(float(row["p_pneumonia"]))
    return np.array(y_true), np.array(y_score)


def savefig(name: str) -> None:
    plt.tight_layout()
    plt.savefig(FIGURES / f"{name}.png", bbox_inches="tight")
    plt.savefig(FIGURES / f"{name}.pdf", bbox_inches="tight")
    plt.close()


def dataset_distribution() -> None:
    audit = json.loads((RESULTS / "dataset_audit.json").read_text(encoding="utf-8"))
    splits = audit["splits"]
    labels = list(splits)
    normal = [splits[split]["NORMAL"] for split in labels]
    pneumonia = [splits[split]["PNEUMONIA"] for split in labels]

    x = np.arange(len(labels))
    width = 0.36

    plt.figure(figsize=(6.2, 4.0))
    plt.bar(x - width / 2, normal, width, label="NORMAL", color="#4C78A8")
    plt.bar(x + width / 2, pneumonia, width, label="PNEUMONIA", color="#F58518")
    plt.xticks(x, [label.title() for label in labels])
    plt.ylabel("Number of images")
    plt.title("Original Dataset Class Distribution")
    plt.legend(frameon=False)
    savefig("dataset_distribution_original")

    split = json.loads((RESULTS / "splits" / "train_val_split_seed42.json").read_text(encoding="utf-8"))
    derived = split["counts"]
    labels = list(derived)
    normal = [derived[name]["NORMAL"] for name in labels]
    pneumonia = [derived[name]["PNEUMONIA"] for name in labels]
    x = np.arange(len(labels))

    plt.figure(figsize=(5.4, 4.0))
    plt.bar(x - width / 2, normal, width, label="NORMAL", color="#4C78A8")
    plt.bar(x + width / 2, pneumonia, width, label="PNEUMONIA", color="#F58518")
    plt.xticks(x, ["Derived train", "Derived validation"])
    plt.ylabel("Number of images")
    plt.title("Derived Train/Validation Split")
    plt.legend(frameon=False)
    savefig("dataset_distribution_derived_split")


def training_curves() -> None:
    for metric, ylabel, filename in [
        ("loss", "Loss", "training_validation_loss"),
        ("accuracy", "Accuracy", "training_validation_accuracy"),
        ("f1", "F1-score", "validation_f1_by_epoch"),
    ]:
        plt.figure(figsize=(6.6, 4.2))
        for model in MODELS:
            rows = read_history(model["history"])
            epochs = [row["epoch"] for row in rows]
            if metric == "loss":
                plt.plot(epochs, [row["train_loss"] for row in rows], label=f"{model['label']} train")
                plt.plot(epochs, [row["val_loss"] for row in rows], linestyle="--", label=f"{model['label']} val")
            else:
                key = f"val_{metric}" if metric != "accuracy" else "val_accuracy"
                plt.plot(epochs, [row[key] for row in rows], marker="o", markersize=3, label=model["label"])
        plt.xlabel("Epoch")
        plt.ylabel(ylabel)
        plt.title(ylabel + " Across Training")
        plt.legend(frameon=False)
        savefig(filename)


def final_metric_table() -> list[dict[str, str]]:
    rows = []
    for model in MODELS:
        metrics = read_metrics(model["test_metrics"])
        rows.append(
            {
                "Model": model["label"],
                "Threshold": f"{model['threshold']:.2f}",
                "Accuracy": f"{metrics['accuracy']:.4f}",
                "Precision": f"{metrics['precision']:.4f}",
                "Recall/Sensitivity": f"{metrics['recall_sensitivity']:.4f}",
                "Specificity": f"{metrics['specificity']:.4f}",
                "F1-score": f"{metrics['f1']:.4f}",
                "ROC-AUC": f"{metrics['roc_auc']:.4f}",
                "TP": str(metrics["tp"]),
                "TN": str(metrics["tn"]),
                "FP": str(metrics["fp"]),
                "FN": str(metrics["fn"]),
            }
        )
    return rows


def write_tables() -> None:
    rows = final_metric_table()
    fields = list(rows[0])
    with (TABLES / "final_test_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    with (TABLES / "final_test_metrics.md").open("w", encoding="utf-8") as f:
        f.write("| " + " | ".join(fields) + " |\n")
        f.write("|" + "|".join(["---"] + ["---:"] * (len(fields) - 1)) + "|\n")
        for row in rows:
            f.write("| " + " | ".join(row[field] for field in fields) + " |\n")


def final_metrics_bar_chart() -> None:
    metrics = ["Accuracy", "Precision", "Recall/Sensitivity", "Specificity", "F1-score", "ROC-AUC"]
    rows = final_metric_table()
    x = np.arange(len(metrics))
    width = 0.36

    plt.figure(figsize=(8.0, 4.4))
    for i, row in enumerate(rows):
        values = [float(row[metric]) for metric in metrics]
        plt.bar(x + (i - 0.5) * width, values, width, label=row["Model"])
    plt.xticks(x, metrics, rotation=20, ha="right")
    plt.ylim(0, 1.05)
    plt.ylabel("Score")
    plt.title("Final Held-Out Test Metrics")
    plt.legend(frameon=False)
    savefig("final_test_metrics_comparison")


def confusion_matrices() -> None:
    for model in MODELS:
        m = read_metrics(model["test_metrics"])
        matrix = np.array([[m["tn"], m["fp"]], [m["fn"], m["tp"]]], dtype=int)
        plt.figure(figsize=(4.4, 3.8))
        plt.imshow(matrix, cmap="Blues")
        plt.colorbar(fraction=0.046, pad=0.04)
        plt.xticks([0, 1], ["Pred NORMAL", "Pred PNEUMONIA"])
        plt.yticks([0, 1], ["Actual NORMAL", "Actual PNEUMONIA"])
        plt.title(f"Confusion Matrix: {model['label']}")
        for (i, j), value in np.ndenumerate(matrix):
            color = "white" if value > matrix.max() * 0.55 else "black"
            plt.text(j, i, str(value), ha="center", va="center", color=color, fontsize=12)
        savefig(f"confusion_matrix_{model['key']}")


def roc_curves() -> None:
    plt.figure(figsize=(5.8, 4.6))
    for model in MODELS:
        y_true, y_score = read_probabilities(model["probabilities"])
        fpr, tpr, _ = roc_curve(y_true, y_score)
        roc_auc = auc(fpr, tpr)
        plt.plot(fpr, tpr, label=f"{model['label']} (AUC={roc_auc:.4f})")
    plt.plot([0, 1], [0, 1], linestyle="--", color="0.45", label="Chance")
    plt.xlabel("False positive rate")
    plt.ylabel("True positive rate")
    plt.title("Final Test ROC Curves")
    plt.legend(frameon=False, loc="lower right")
    savefig("final_test_roc_curves")


def main() -> None:
    ensure_dirs()
    set_academic_style()
    dataset_distribution()
    training_curves()
    write_tables()
    final_metrics_bar_chart()
    confusion_matrices()
    roc_curves()
    print(f"Wrote figures to {FIGURES}")
    print(f"Wrote tables to {TABLES}")


if __name__ == "__main__":
    main()
