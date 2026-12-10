# Tetracta: model, dataset and demo documentation

This repository mirrors the documentation Tetracta publishes on
[Hugging Face](https://huggingface.co/tetracta): model cards, dataset cards,
measurement protocols, figures and report examples.

Hugging Face is the source of truth. Model weights, tokenizers and video are
not copied here; follow the link in each row to get them.

## Models

| Folder | What it is | Hugging Face |
|---|---|---|
| [models/tetracta-znext-1b](models/tetracta-znext-1b) | Information card for Z-Next 1B: a language model with no attention layer and no KV cache, with a fixed-size state per conversation. Benchmarks and memory measurements; no weights. | [tetracta/tetracta-znext-1b](https://huggingface.co/tetracta/tetracta-znext-1b) |
| [models/tetracta-van-1b](models/tetracta-van-1b) | VAN-1B, the deliberately plain transformer we train on the same data as a control. | [tetracta/tetracta-van-1b](https://huggingface.co/tetracta/tetracta-van-1b) |
| [models/llm-xray-twin-study-1b](models/llm-xray-twin-study-1b) | Twin-model study, including the independent-seed control that retracted our first headline claims. | [tetracta/llm-xray-twin-study-1b](https://huggingface.co/tetracta/llm-xray-twin-study-1b) |
| [models/Chimera-1-Qwen2.5-3B](models/Chimera-1-Qwen2.5-3B) | Method demo: two skills merged into one model without training. | [tetracta/Chimera-1-Qwen2.5-3B](https://huggingface.co/tetracta/Chimera-1-Qwen2.5-3B) |

## Datasets

| Folder | What it is | Hugging Face |
|---|---|---|
| [datasets/model-xray-gallery](datasets/model-xray-gallery) | Model X-Ray gallery: measurements of public models, not weights. Includes the correction record for withdrawn legacy material. | [tetracta/model-xray-gallery](https://huggingface.co/datasets/tetracta/model-xray-gallery) |
| [datasets/llm-xray-lesion-scans](datasets/llm-xray-lesion-scans) | Scans of six 1B-class models under one protocol, with the protocol text. | [tetracta/llm-xray-lesion-scans](https://huggingface.co/datasets/tetracta/llm-xray-lesion-scans) |
| [datasets/zfinance-record](datasets/zfinance-record) | SHA-256 fingerprints and RFC 3161 time-stamp tokens for the sealed records of the ZFinance experiment. An experiment, not investment advice. | [tetracta/zfinance-record](https://huggingface.co/datasets/tetracta/zfinance-record) |

## Demos

| Folder | What it is | Hugging Face |
|---|---|---|
| [spaces/z-town](spaces/z-town) | Z-Town: 25 AI residents and 5 pets in a small 3D village, running on one PC with one GPU. | [tetracta/z-town](https://huggingface.co/spaces/tetracta/z-town) |
| [spaces/model-xray-sample-reports](spaces/model-xray-sample-reports) | Model X-Ray report examples and measurement scope. | [tetracta/model-xray-sample-reports](https://huggingface.co/spaces/tetracta/model-xray-sample-reports) |

## Reading the cards here

- Each card starts with the metadata block Hugging Face uses; GitHub shows it as a table.
- Report examples are HTML files. GitHub shows their source; open them from the Hugging Face page to see them rendered.
- Links inside a card that point to weights or other files on Hugging Face only work there.

## Licences

Each folder keeps the licence stated at the top of its own card. They differ
from folder to folder (Apache-2.0, CC BY 4.0, CC BY-NC 4.0, the Qwen research
licence, and Tetracta's evaluation-only terms), so check the card before you
reuse anything.

## Contact

[tetracta.ai](https://www.tetracta.ai) · hello@tetracta.ai
