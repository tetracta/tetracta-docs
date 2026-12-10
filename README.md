# Tetracta

We design and train language models from scratch, and we publish what we
measure, including the results that did not hold up.

[Website](https://www.tetracta.ai) · [Hugging Face](https://huggingface.co/tetracta) · [X](https://x.com/tetractai) · [Talk to Z-Next](https://www.tetracta.ai/zchat) · [Visit Z-Town](https://ztown.tetracta.ai)

This repository mirrors the documentation we publish on Hugging Face: model
cards, dataset cards, measurement protocols, figures and report examples.
Hugging Face is the source of truth. Model weights, tokenizers and video are
not copied here; follow the link in each row to get them.

## Z-Next 1B: a language model with a fixed-size memory

Z-Next has no attention layer and no KV cache. Each conversation keeps a state
of about 5.2 MiB, and that state was the same size, to the byte, at every input
length we measured from 952 to 31,926 tokens.

![Concurrent sessions that fit on half of a 16 GB GPU: Z-Next 1B and a same-data transformer twin](models/tetracta-znext-1b/figures/g1_bellek.png)

On ten standard zero-shot benchmarks the base model scores 45.24, statistically
level with a same-size transformer we trained on the same corpus (+0.62, 95% CI
[-0.06, +1.28]). The two training recipes were not identical, so we read this
as no quality cost at this size, not as an architectural win.

![Macro average over ten benchmarks for Z-Next, its transformer twin and two Pythia baselines](models/tetracta-znext-1b/figures/g2_bench.png)

The card is an information card and ships no weights:
[models/tetracta-znext-1b](models/tetracta-znext-1b). The demo is switched on by
hand, so it is sometimes off.

## What else is here

- **Z-Town.** 25 AI residents and 5 pets in a small 3D village whose decisions
  come from Z-Next. The whole village runs on one PC with one RTX 5070 Ti.
  [Card](spaces/z-town) · [Live village](https://ztown.tetracta.ai) (visitors aged 18 and over)
- **Model X-Ray.** A measurement service that scans public models up to the 7B
  class and reports what it recorded. A report is not a quality ranking or a
  safety certificate. [Report examples](spaces/model-xray-sample-reports) ·
  [Scope](https://www.tetracta.ai/model-xray/scope/)
- **A retraction we kept in public.** Our twin-model study first reported
  differences inside two models. An independent-seed control put every one of
  those claims inside ordinary run-to-run noise, and we withdrew them. The card
  documents the claims, the control and what survived:
  [models/llm-xray-twin-study-1b](models/llm-xray-twin-study-1b)
- **VAN-1B.** The deliberately plain transformer we train on the same data, so
  that comparisons with Z-Next mean something. [Card](models/tetracta-van-1b)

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

Evaluation access, custom models and research partnerships:
hello@tetracta.ai · [tetracta.ai/contact](https://www.tetracta.ai/contact/)
