# Literature Review Notes

Last updated: 2026-08-26

Only add verified sources. Do not invent citations, venues, metrics, or conclusions.

## Source Strategy

Preferred source hierarchy for this project:

1. PubMed / PubMed Central / peer-reviewed biomedical journals.
2. IEEE / CVF / ACM / Springer / Nature-family venues.
3. arXiv only when a work is important and no peer-reviewed or publisher source is available.

The final report is limited to 5-7 pages, so the related work section should be compact. Recommended target: 2-4 short paragraphs, not a long survey.

## Report Format Requirements That Affect The Literature Review

From `docs/assignment/Final Report Format.pdf`:

- Final paper must use the provided LaTeX template.
- Page limit: 5-7 pages, excluding references.
- Related Work is worth 10%.
- Related Work should discuss published work related to the project and explain how this project is similar to or different from prior work.

From `docs/assignment/additional_latex_requirements.pdf` and `docs/assignment/latex/final_report.tex`:

- Template follows CVPR-style two-column formatting.
- Citations are numeric, IEEE-style, via `\bibliographystyle{ieee}` and `\bibliography{references}`.
- Keep multiple citations in numerical order after BibTeX compilation.

## Recommended Related Work Structure

Paragraph 1: Deep learning and transfer learning in medical imaging.

- Use Litjens et al. for the broader role of CNNs in medical image analysis.
- Use Shin et al. and/or Irfan et al. for transfer learning in medical imaging and chest X-ray pneumonia classification.
- Use He et al. and Russakovsky et al. briefly to justify ResNet-50 and ImageNet pretraining.

Paragraph 2: Chest radiograph pneumonia/deep learning studies.

- Use Kermany et al. because the project dataset is the pediatric chest X-ray pneumonia dataset associated with that work.
- Use Rajpurkar et al. for large-scale chest radiograph deep learning and radiologist comparison context.
- State that this project is narrower: binary pneumonia classification comparing CNN-from-scratch against ResNet-50 transfer learning under a reproducible classroom setup.

Paragraph 3: Evaluation risks and generalization limits.

- Use Zech et al. to motivate caution about chest radiograph CNN generalization across institutions.
- Use Varoquaux and Cheplygina for general methodological risks in medical imaging ML, including bias, leakage, and evaluation practices.
- Use this to justify the project decisions: derived validation split from training only, final test set frozen until model/threshold selection, exact duplicate audit, and reporting sensitivity-specificity tradeoffs.

## Verified Sources

### Litjens et al. 2017

| Field | Notes |
|---|---|
| Citation key | `litjens2017survey` |
| Venue | Medical Image Analysis |
| Source type | PubMed-indexed review |
| Problem addressed | Broad survey of deep learning in medical image analysis |
| Method/topic | CNNs and other deep learning methods across classification, detection, segmentation, registration, and multiple anatomical domains |
| Major finding/use | Establishes that CNNs became central to medical image analysis and highlights open challenges |
| Relevance to this project | Supports the use of CNNs and transfer learning for medical image classification |
| Limitation/caution | Survey-level source, not pneumonia-specific experimental evidence |

### Kermany et al. 2018

| Field | Notes |
|---|---|
| Citation key | `kermany2018cell` |
| Venue | Cell |
| Source type | PubMed-indexed journal article |
| Problem addressed | Deep learning diagnosis from medical images, including pediatric pneumonia chest X-rays |
| Dataset | Includes pediatric pneumonia chest X-ray classification, related to the public dataset used in this project |
| Method/topic | Transfer learning and image-based deep learning |
| Major finding/use | Demonstrates applicability of transfer learning-based deep learning to pediatric pneumonia screening from chest X-rays |
| Relevance to this project | Provides direct dataset/task context |
| Limitation/caution | Does not remove need for careful local audit and held-out evaluation in this project |

### Shin et al. 2016

| Field | Notes |
|---|---|
| Citation key | `shin2016tmi` |
| Venue | IEEE Transactions on Medical Imaging |
| Source type | IEEE medical imaging journal article |
| Problem addressed | CNN architecture choices, dataset characteristics, and transfer learning for computer-aided detection |
| Method/topic | CNNs and transfer learning in medical imaging |
| Major finding/use | Supports transfer learning as a practical approach when medical datasets are smaller than natural-image datasets |
| Relevance to this project | Justifies comparing a CNN trained from scratch against ImageNet-pretrained ResNet-50 |
| Limitation/caution | Focuses on computer-aided detection contexts, not exactly this binary pneumonia dataset |

### He et al. 2016

| Field | Notes |
|---|---|
| Citation key | `he2016resnet` |
| Venue | IEEE/CVF CVPR |
| Source type | Primary ResNet architecture paper |
| Problem addressed | Training very deep CNNs |
| Method/topic | Residual learning |
| Major finding/use | Introduced residual networks, which enable much deeper architectures such as ResNet-50 |
| Relevance to this project | Technical basis for the ResNet-50 transfer-learning model |
| Limitation/caution | Natural-image benchmark paper, not medical imaging |

### Russakovsky et al. 2015

| Field | Notes |
|---|---|
| Citation key | `russakovsky2015imagenet` |
| Venue | International Journal of Computer Vision, Springer |
| Source type | Primary ImageNet/ILSVRC paper |
| Problem addressed | Large-scale visual recognition benchmark |
| Method/topic | ImageNet dataset and challenge |
| Major finding/use | Establishes ImageNet as the large-scale source dataset behind many pretrained computer vision models |
| Relevance to this project | Supports the meaning of ImageNet-pretrained ResNet-50 |
| Limitation/caution | Natural images differ from medical radiographs; transfer must be evaluated empirically |

### Irfan et al. 2020

| Field | Notes |
|---|---|
| Citation key | `irfan2020embc` |
| Venue | IEEE EMBC |
| Source type | PubMed-indexed IEEE conference paper |
| Problem addressed | Pneumonia classification from chest X-rays using transfer learning |
| Method/topic | ResNet-50, Inception V3, DenseNet121 trained with transfer learning and from scratch |
| Major finding/use | Reports that fine-tuned transfer learning improved AUC over training from scratch in their pneumonia classification experiments |
| Relevance to this project | Closely aligned with our core comparison: CNN-from-scratch versus transfer learning |
| Limitation/caution | Different implementation and experimental setup; our final claims should rely on our held-out test results |

### Rajpurkar et al. 2018

| Field | Notes |
|---|---|
| Citation key | `rajpurkar2018chexnext` |
| Venue | PLOS Medicine |
| Source type | PubMed-indexed, open-access journal article |
| Problem addressed | Multi-label chest radiograph diagnosis with deep learning compared to radiologists |
| Method/topic | CheXNeXt CNN for 14 thoracic pathologies, including pneumonia |
| Major finding/use | Shows broader chest radiograph deep learning context and expert-comparison framing |
| Relevance to this project | Motivates chest radiograph classification as a meaningful medical imaging problem |
| Limitation/caution | Multi-label, larger-scale, radiologist-comparison study; our project is a smaller binary classroom experiment |

### Zech et al. 2018

| Field | Notes |
|---|---|
| Citation key | `zech2018generalization` |
| Venue | PLOS Medicine |
| Source type | PubMed Central / PLOS Medicine |
| Problem addressed | Generalization of pneumonia-screening CNNs across hospital systems |
| Method/topic | Cross-sectional study across multiple chest radiograph sources |
| Major finding/use | Shows that pneumonia CNNs may not generalize consistently across institutions and may exploit site-related signals |
| Relevance to this project | Supports cautious interpretation, leakage control, and avoiding clinical-readiness claims |
| Limitation/caution | Uses multi-institutional datasets unlike our local dataset; we cannot claim external generalization |

### Varoquaux and Cheplygina 2022

| Field | Notes |
|---|---|
| Citation key | `varoquaux2022failures` |
| Venue | npj Digital Medicine, Nature Portfolio |
| Source type | Open-access review |
| Problem addressed | Methodological failures in machine learning for medical imaging |
| Method/topic | Dataset bias, evaluation leakage, benchmarks, clinical relevance |
| Major finding/use | Recommends stronger evaluation practices and awareness of data/evaluation bias |
| Relevance to this project | Supports the project emphasis on reproducibility, dataset audit, test-set discipline, and limitations |
| Limitation/caution | General medical imaging review, not pneumonia-specific |

## Draft Related Work Paragraphs

Deep learning has become a central approach in medical image analysis, particularly through convolutional neural networks for classification, detection, and segmentation tasks. Litjens et al. review this broader shift and identify CNNs as a major methodological foundation across medical imaging applications. Transfer learning is especially relevant in medical imaging because labeled medical datasets are often smaller than natural-image datasets. Shin et al. studied CNN architectures and transfer learning for computer-aided detection, while Irfan et al. specifically investigated transfer learning for pneumonia classification from chest X-rays. Our project follows this line of work by comparing a CNN trained from scratch with an ImageNet-pretrained ResNet-50 model. ResNet-50 is based on residual learning introduced by He et al., and ImageNet pretraining is rooted in the large-scale visual recognition benchmark described by Russakovsky et al.

Prior chest radiograph studies show both the promise and limits of deep learning for pneumonia-related tasks. Kermany et al. demonstrated image-based deep learning for medical diagnosis and included pediatric pneumonia classification from chest X-rays, which is directly related to the dataset used in this project. Rajpurkar et al. developed CheXNeXt for multi-label chest radiograph diagnosis and compared performance with practicing radiologists, showing the broader potential of deep learning for chest X-ray interpretation. Unlike these larger studies, our work is a focused classroom experiment: we audit the local dataset, create a defensible validation split from the original training data, and compare a simple CNN baseline against transfer learning with ResNet-50 for binary `NORMAL` versus `PNEUMONIA` classification.

Medical imaging models also require careful evaluation because high internal performance does not guarantee robust clinical behavior. Zech et al. showed that pneumonia-screening CNNs can have variable generalization across hospital systems and may learn site-specific signals rather than only pathology. Varoquaux and Cheplygina similarly discuss methodological risks in medical imaging machine learning, including dataset bias, leakage, and evaluation practices that can inflate performance estimates. These concerns motivate our test-set discipline, validation-only threshold selection, duplicate audit, and cautious interpretation of results. In particular, our final claims are limited to the held-out test set in this project and do not imply clinical readiness or external generalization.
