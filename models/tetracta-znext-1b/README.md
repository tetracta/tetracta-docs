---
license: other
license_name: tetracta-evaluation-only
license_link: https://www.tetracta.ai
language:
- en
pipeline_tag: text-generation
tags:
- z-next
- attention-free
- kv-cache-free
- constant-memory-inference
- long-context
- research
- benchmarks
- weights-not-released
datasets:
- HuggingFaceFW/fineweb-edu
- wikimedia/wikipedia
metrics:
- accuracy
- perplexity
inference: false
extra_gated_prompt: >-
  Not applicable. No model weights are hosted in this repository, so there is
  nothing to gate. This repository is a documentation and benchmark card only.
  Access to the model is currently provided through the public live demo linked
  below, and to research/commercial partners under direct agreement.
---

# Tetracta Z-Next 1B (v4.3)

**In four lines**

- **Fixed state per conversation.** No attention layer and no KV cache: each conversation keeps a state of about 5.2 MiB, and it was the same size, to the byte, at every input length from 952 to 31,926 tokens.
- **No quality cost at this size.** On ten standard zero-shot benchmarks it scores 45.24, statistically level with a same-size transformer we trained on the same corpus (+0.62, 95% CI [−0.06, +1.28]). The two training recipes were not identical, so read this as no quality cost, not as an architectural win.
- **You can talk to it.** Research demo, switched on by hand, so it is sometimes off: https://www.tetracta.ai/zchat
- **Evaluation access, custom models and research partnerships:** hello@tetracta.ai. We reply within one working day.

> **This repository contains no model weights.**
> It is a **model information card**: architecture class, measured benchmarks,
> measured memory/concurrency behaviour, training provenance, and a list
> of limitations. The weights are not published. Under NDA we show enough of the architecture's properties for a technical evaluation.

> **Full results page (tables, fairness gates, limitations):** https://www.tetracta.ai/models/z-next-1b.html
> **You can run the model yourself:** **https://www.tetracta.ai/zchat**

*Model X-Ray notes: a dated correction (6 Sep 2026) and the current scope and service status are kept at the [end of this card](#corrections-and-scope-notes).*

---


## What is claimed here

Z-Next is our own design. Mamba and RWKV are the best-known published models that also keep a fixed state, and that is what Z-Next shares with them. It is not a variant of either. It has no attention layer, and the way it writes to its state and the way it learns are our own design. We explain both under NDA.

The claim of this card is narrow and checkable: a set of **measurements** that, as far as we
can tell, are not published elsewhere in this form.

1. **A same-data transformer twin, trained by us, as a control.** Architecture papers are
   usually compared against public checkpoints trained by other teams on other corpora with
   other tokenizers and recipes. We trained a deliberately ordinary transformer on the *same
   corpus, same tokenizer, a matched budget, same harness* — and we publish it, including the rows
   where it beats us.
2. **Robustness to instruction tuning appears to differ by architecture.** One recipe, applied
   unchanged to both models, moved them in opposite directions: ours **+0.51 pp**
   (95% CI [+0.04, +0.98]), the transformer twin **−1.39** ([−1.97, −0.79]). One run per architecture, one recipe, no seed repeats — we
   do not know yet whether it generalises.
3. **The memory figure is a measurement on a real server, not an asymptotic argument.**
   Per-session state was measured on one consumer card running a public chat service,
   and we publish the limits of that measurement.
4. **We publish where our own measurements come out negative.** The limitations section is
   longer than the results section.

**What we do _not_ claim.** We have **not** run a budget-matched
head-to-head against Mamba or RWKV. We ran `state-spaces/mamba-1.4b-hf` through our own
harness and it scores **56.40** macro against our **45.24**. The Mamba model is larger (1.37B parameters
against 0.95B) and was trained on far more than 10 billion tokens, so this is not a like-for-like comparison.

## Model summary

| Field | Value |
|---|---|
| Name | Tetracta Z-Next 1B, version 4.3 |
| Developer | Tetracta ([tetracta.ai](https://www.tetracta.ai)) |
| Class | Autoregressive decoder-only language model, **attention-free** |
| Parameters | **947,153,897** |
| Pre-training budget | **10.00B tokens** |
| Pre-training wall-clock | **29.97 hours** on **4×H200** (single node, single continuous run) |
| Throughput | ~**92.7k tokens/s** aggregate, stable across the full run |
| Language | English |
| Weights | **Not released.** Live demo available. |
| Checkpoints described here | (a) pre-trained base, (b) instruction-tuned, (c) an earlier chat-tuned build (20 Aug — the one every chat/tool measurement below was run on), (d) a newer chat-tuned build (21 Aug — its chat/tool acceptance gates **have** been measured and are reported under *Limitations*), (e) the product chat variant that runs the live demo and Z-Town (classic suite: 45.34 macro) |

### What it is, in one paragraph

Z-Next is a **decoder-only language model that does not use attention and keeps no
KV cache**. A conversation is carried in a **fixed-size session state** — the memory a
session occupies does not grow with the length of the conversation or the length of
the input. How it relates to Mamba and RWKV is stated under *What is claimed here*;
the mechanism is not disclosed. **The claim of this page is not "better quality".
It is a measured cost/behaviour profile at matched training budget** — and the
measurements, including the unflattering ones, are given below.

---

## Intended use

**Intended.** Research into attention-free / constant-memory sequence models;
evaluation of the class at 1B scale; benchmarking against budget-matched baselines;
technical due diligence by potential research or commercial partners; hands-on
inspection of runtime memory behaviour through the live demo.

**Not intended.** Production deployment, factual question answering, anything
safety-critical, or any use that depends on the output being correct. This is a
1B-parameter model trained on 10B tokens. It hallucinates heavily and in a manner
appropriate to that scale (see *Limitations*). There is no safety tuning, no RLHF,
and no content filtering beyond what the pre-training corpus implies.

**Out of scope.** Non-English use. The corpus is English (FineWeb-Edu + English
Wikipedia) and every evaluation reported here is English.

---

## What is different — stated only through measurements

Three things are measured, and only these three are claimed:

1. **Session state is constant.** A session's state occupies **about 5.2 MiB and does not
   change with context length.** This was verified by raising the input from 952 to
   31,926 tokens: the session state was the same size, to the byte, at every point (table below).
   This is a measurement, not a projection.
2. **On one 16 GB consumer GPU the weights take 3,651 MiB, and each further open
   conversation adds the same fixed state of about 5.2 MiB.** This says nothing about
   throughput: generation on one GPU is serialised.
3. **At a matched (in fact slightly unfavourable) token budget, quality is not the
   price paid.** The macro score over 10 standard zero-shot tasks is **above** both
   budget-matched Pythia reference points with intervals clear of zero, and **level
   with** the same-data transformer baseline base-to-base (+0.62, 95% CI [−0.06, +1.28]
   — a tie, not a win). After the same instruction-tuning recipe the gap against that
   baseline is +2.51 [+1.79, +3.25], but read that one together with the fact that the
   recipe *cost* the twin 1.39 points. The two pre-training recipes were also not
   identical: same corpus and tokenizer, but a small share of Z-Next's pre-training windows also carried program-generated material that the transformer did not see (see Corpus). The
   defensible claim is "quality is not the price paid", not "quality is better" and not
   an architectural win.

Everything else on this page is context, caveat, or a negative result.

---

## Benchmarks

### Evaluation contract

* 10 standard zero-shot tasks, **full test/validation sets, no sub-sampling**
  (`n_limit = 0`): LAMBADA 5,153 · HellaSwag 10,042 · PIQA 1,838 · WinoGrande 1,267 ·
  ARC-Easy 2,376 · ARC-Challenge 1,172 · OpenBookQA 500 · SciQ 1,000 · BoolQ 3,270 ·
  MMLU 14,042.
* Single metric contract applied identically to **every** row:
  `acc` for LAMBADA, WinoGrande, ARC-Easy, BoolQ, MMLU; `acc_norm` for HellaSwag,
  PIQA, ARC-Challenge, OpenBookQA, SciQ.
  *(Using `acc` for PIQA instead moves every macro by ≤0.14 p.p and changes no
  conclusion. We recomputed every row from the raw per-item outputs under one
  contract rather than copying numbers between reports.)*
* Same harness, same seed (1234), pure fp32, TF32 disabled, context ceiling 1024
  for all models.
* Macro = unweighted mean of the 10 task scores. **Per-model 1σ on the macro ≈ 0.38 p.p.**
  For differences between two models we report **paired bootstrap 95% CIs over
  per-item correctness** (4,000 resamples), not the single-model σ.

### Main table

| Model | Tokens seen | LAMB | Hella | PIQA | Wino | ARC-e | ARC-c | OBQA | SciQ | BoolQ | MMLU | **Macro** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Z-Next v4.3 1B — instruction-tuned** | 10.00B | 30.5 | 41.8 | 66.9 | 50.5 | 56.6 | 30.6 | 32.8 | 68.8 | 55.6 | 23.4 | **45.8** |
| **Z-Next v4.3 1B — base** | 10.00B | 30.5 | 40.1 | 67.0 | 51.6 | 57.2 | 29.0 | 33.0 | 65.9 | 54.5 | 23.5 | **45.2** |
| Z-Next v4.3 1B — base @74% of budget | 7.42B | 29.2 | 39.1 | 66.2 | 49.6 | 54.8 | 29.0 | 33.6 | 64.2 | 57.6 | 23.5 | 44.7 |
| Transformer twin 1B — base (same corpus, matched budget) | 10.32B | 31.0 | 38.2 | 63.5 | 53.2 | 52.8 | 26.1 | 31.8 | 64.6 | 59.8 | 25.1 | 44.6 |
| Transformer twin 1B — instruction-tuned (same recipe) | 10.32B | 22.5 | 39.9 | 62.5 | 53.7 | 51.2 | 29.4 | 29.2 | 64.7 | 54.2 | 24.9 | 43.2 |
| Pythia-1.4B (`step5000`) | 10.49B | 42.2 | 32.5 | 62.2 | 50.6 | 46.4 | 23.9 | 28.0 | 69.8 | 56.1 | 23.2 | 43.5 |
| Pythia-1B (`step5000`) | 10.49B | 36.6 | 31.8 | 62.4 | 53.2 | 44.6 | 22.7 | 26.6 | 69.4 | 53.7 | 23.0 | 42.4 |

**Pythia rows were measured by us with the same harness**, not copied from the
literature (`EleutherAI/pythia-1b` and `EleutherAI/pythia-1.4b`, revision `step5000`
= 10.49B tokens, chosen to match our budget).

### Paired differences (95% CI, paired bootstrap over per-item correctness)

| Comparison | Δ macro (p.p) | 95% CI | Reading |
|---|---:|---|---|
| Z-Next v4.3 base vs Pythia-1B @10.49B | **+2.83** | [+2.10, +3.57] | ahead |
| Z-Next v4.3 base vs Pythia-1.4B @10.49B | **+1.74** | [+1.03, +2.43] | ahead |
| Z-Next v4.3 base vs transformer twin **base** | +0.62 | [−0.06, +1.28] | **statistically equal** |
| Z-Next v4.3 instruction-tuned vs transformer twin **base** (the twin's own best checkpoint) | **+1.13** | [+0.42, +1.81] | ahead |
| Z-Next v4.3 instruction-tuned vs transformer twin instruction-tuned | **+2.51** | [+1.79, +3.25] | ahead |
| Z-Next v4.3 @74% budget vs **finished** transformer twin | +0.06 | [−0.59, +0.73] | **statistically equal** |
| Effect of the same instruction-tuning recipe on Z-Next v4.3 | **+0.51** | [+0.04, +0.98] | small but positive |
| Effect of the same recipe on the transformer twin | **−1.39** | [−1.97, −0.79] | it cost the twin |

The last two rows are the plain form of a frequently over-claimed point. We do
**not** appeal to a literature generalisation about instruction tuning lowering
zero-shot benchmarks. We ran the same recipe on both models and report what
happened: it lowered the twin and raised Z-Next.

### The budget comparison is tilted against us

| Model | Tokens seen | Parameters |
|---|---:|---:|
| Z-Next v4.3 1B | **10.00B** | **947,153,897** |
| Transformer twin 1B | 10.32B (+3.2%) | 936,609,792 |
| Pythia-1B | 10.49B (+4.9%) | 1,011,781,632 (+6.8%) |
| Pythia-1.4B | 10.49B (+4.9%) | 1,414,647,808 (+49%) |

Z-Next saw the **fewest** tokens of any model in the table. It is also smaller than
both Pythia reference points. We are not claiming an equal-budget comparison; we are
claiming a comparison in which our side had less budget.

### Two models we measured and deliberately left out of the table

The same harness, seed, 1,024-token ceiling and gates were also run on two **fully
trained** public releases. Under the identical metric contract:

| Model (not budget-matched) | Params | Macro |
|---|---:|---:|
| `state-spaces/mamba-1.4b-hf` | 1,372M | **56.40** |
| `TinyLlama/TinyLlama_v1.1` | 1,100M | **48.55** |

That is **11.2 and 3.3 points above our base model.** They are excluded from the main
table because both were trained on far more than 10 billion tokens, so they do not belong in a budget-matched table. We show them here rather than leave them out.

At 1B scale we have no quality argument against a constant-state model trained on far
more data. What this
card claims is a matched-budget comparison and a memory profile, not a quality win over
the fully-trained field. We did not independently verify either model's token budget, so
we quote no number for it.

Additionally, the 1024-token context ceiling in this suite comes from the
transformer twin's positional limit and is imposed on everyone. Z-Next's own context
behaviour is therefore **not exercised at all** by this benchmark suite.

### Perplexity

**WikiText-103** — word-level perplexity and bits-per-byte are **tokenizer-independent**,
so this comparison is methodologically valid across all models including Pythia.

| Model | Word PPL ↓ | bits/byte ↓ |
|---|---:|---:|
| Transformer twin 1B — base, finished | 29.76 | 0.9151 |
| Z-Next v4.3 1B — **@94% of budget (9.39B tokens)** | 29.88 | 0.9162 |
| Pythia-1.4B @10.49B | 39.59 | 0.9921 |
| Pythia-1B @10.49B | 41.20 | 1.0029 |

> ⚠ **Version caveat, stated plainly:** WikiText-103 was **never measured on the
> finished 10.00B Z-Next v4.3 checkpoint.** The most advanced point we measured is
> 94% of the budget. It is shown here labelled as such and must not be attributed to
> the final model. Against the budget-matched Pythias, the gap is large and the
> comparison is sound; against our own twin, the gap
> at 94% is practically closed (+0.4%) but **not** closed in our favour.

**LAMBADA perplexity** — this is a *token-level* PPL, so it is comparable **only**
between models sharing our tokenizer. Pythia is deliberately excluded.

| Model (shared tokenizer only) | LAMBADA PPL ↓ |
|---|---:|
| Z-Next v4.3 1B — base (finished) | 42.54 |
| Z-Next v4.3 1B — instruction-tuned | 46.61 |
| Transformer twin 1B — base | 62.68 |
| Transformer twin 1B — instruction-tuned | 160.97 |

Note the asymmetry that runs through this whole card: on LAMBADA **accuracy** the
model is clearly *behind* Pythia (30.5 vs 36.6 and 42.2), while on LAMBADA
**perplexity** it is well ahead of the twin. Accuracy-based benchmarks do not flatter
this architecture; we did not select a metric that does.

### Long context — identical windows, last 256 tokens scored (loss, nats, lower is better)

| Context T | Z-Next v4.3 **@74% budget** | Transformer twin, **finished** |
|---:|---:|---:|
| 512 | 2.8084 | 2.8558 |
| 1,024 | 2.7750 | 2.8036 |
| 2,048 | 2.7694 | 2.7904 |
| 4,096 | 2.7656 | 2.7866 |
| 8,192 | 2.7656 | 2.7873 |
| context gain 512→8192 | −0.043 nats | −0.069 nats |

Z-Next v4.3, at **74%** of its budget,
had lower loss than the **finished** transformer twin at every length.

> ⚠ **Two limits on this table.** (i) The windows are drawn from the **same corpus both
> models were trained on** — this is not a held-out set, so none of these numbers
> is a generalisation measurement. The text is identical for both, which keeps the
> comparison symmetric, but the two models did not consume identical fractions of that
> corpus (10.00B draws for us, 10.32B for the twin). (ii) **No confidence interval
> was computed.** Each cell is 16 windows × 256 scored tokens and the differences being
> pointed at are 0.02–0.05 nats. The evidence is that the ordering is consistent across
> all five lengths, not that any single gap was interval-tested.

---

## Memory and concurrency

**Hardware:** one NVIDIA GeForce RTX 5070 Ti. Torch reports 15,851 MiB total,
15,608 MiB free at idle. Weights are fp32.

| | Z-Next v4.3 1B |
|---|---:|
| Weights | 3,651 MiB |
| Per-session cost | **about 5.2 MiB, constant** |
| Shared transient working memory (peak measured) | 266 MiB |

**Constant state under growing input, measured directly:**

| Input | Transient VRAM | Session state |
|---:|---:|---:|
| 952 tok | 247 MiB | about 5.2 MiB |
| 4,012 | 266 MiB | same, to the byte |
| 9,928 | 266 MiB | same, to the byte |
| 19,924 | 266 MiB | same, to the byte |
| **31,926** | **266 MiB** | **same, to the byte** |

A 33× longer input leaves the session state the same size, to the byte. The 266 MiB is
*shared transient* working memory, not per-session.

Measured in the live demo on 11 November 2026: a session of the transformer twin takes 256 MiB
at its 1,024-token context limit, against about 5.2 MiB for a Z-Next session.

### Speed and session counts

* **These measurements say nothing about speed.** On one NVIDIA RTX 5070 Ti (16 GB), sustained
  generation is roughly 48 tokens per second, single-stream and unoptimised; each step is slower
  than in a comparable transformer, and batched serving across hundreds of live sessions has not
  been measured.
* **The highest number of Z-Next sessions actually opened live is 20**, at which point
  VRAM linearity was confirmed to within ±1 MiB.
* **Removed on 10 November 2026:** earlier versions of this card quoted a head-to-head
  session count and ratio against the transformer twin. That ratio depended mostly on how the baseline allocates its KV cache
  (full pre-allocation to a declared ceiling); a paged KV cache would host many more
  short sessions. We no longer publish a session ratio. The constant-state measurement
  above does not depend on that choice and stands.

---

## Training

### Pre-training

| | |
|---|---|
| Tokens | **10,000,007,168** (10.00B) |
| Hardware | 4×NVIDIA H200, single node, rented cloud pod |
| Wall-clock | **29.97 h** (independently re-derived from telemetry as 29.95 h) |
| Compute | **≈120 H200-GPU-hours** ⇒ 83.4M tokens per GPU-hour |
| Throughput | ~92.7k tok/s aggregate; marginal throughput 92,989 tok/s over the 20–100% span and 92,713 tok/s over the last 10% — i.e. **less than 0.4% drift across 30 hours** |
| Loss (EMA) | 11.52 → **≈2.78** (last 20 records oscillate 2.750–2.784; PPL ≈ 16.2) |
| Run health | **One continuous run.** 15,258 telemetry records: zero NaN/inf, zero EMA spikes after u>20k, monotonic uninterrupted update counter, no resume, no rollback, no intervention. |
| Pre-flight | All 4 GPUs health-probed before launch: 744.4 / 745.2 / 745.3 / 747.3 ms per step — 0.4% spread across cards |

### Corpus

* **10.33B tokens**, from two fully public sources: **`HuggingFaceFW/fineweb-edu`**
  (`sample-100BT`) and **`wikimedia/wikipedia`** (`20231101.en`).
* **Correction, 10 November 2026.** This card used to say "No synthetic data". That
  was wrong. The corpus file contains no synthetic text, but a small share of Z-Next's pre-training windows also carried program-generated material that the transformer did not see.
  That material is synthetic data. The transformer twin saw plain language modelling only, so
  the two pre-training recipes are not identical.
* The corpus is English; every evaluation on this page is English.
* Training windows were sampled at random with replacement. **We therefore do not
  claim "one epoch" or "no data repetition"**; expected corpus coverage is ≈62%. The
  defensible statement is: the corpus holds 10.33B tokens and the model consumed
  10.00B, so this run does not rely on volume-scale data repetition.
* The mixture ratio between the two sources was a collection target and the realised
  ratio was never measured, so no ratio is quoted.

### Instruction / chat tuning

| Checkpoint | Examples | Tokens | Hardware | Wall-clock |
|---|---:|---:|---|---:|
| Instruction-tuned (**the one benchmarked above**) | 12,546 | 3.31M | 1×H200 | 60.1 min |
| Chat-tuned (**the newer chat-tuned build, 21 Aug**) | 18,005 | 7.45M | 1×H200 | 69.2 min |

The benchmarked instruction-tuned checkpoint saw instruction data equal to **0.033%**
of the pre-training token budget.

---

## Evaluation methodology — fairness gates

Every benchmark run records four gates alongside the scores:

| Gate | What it checks | Threshold | Measured |
|---|---|---|---|
| **K1** padding immunity | right-padding must not change the logits of earlier positions (i.e. batching gives no one an advantage) | < 1e-2 | 0.00 – 2.37e-04 across all models |
| **K2** narrow-output identity | scoring a restricted output set must match full-vocabulary scoring | < 1e-3 | 1.43e-05 – 1.43e-04 across all models |
| **K3** context ceiling | identical ceiling for every model | 1,024 for all | items truncated: 0 for our models and the twin; 2 of 40,660 for Pythia; 22 for TinyLlama |
| **K4** fast-path parity | our accelerated inference path must agree with the reference computation | < 1e-2 | 9.16e-05 – 2.75e-04 |

**Note on K4:** it only applies to models that have an accelerated path of
ours. For the transformer twin and for Pythia the field is `null` — the question does
not exist for them. So the correct statement is *not* "all four gates passed for all
models"; it is "K1–K3 passed for every model, and K4 is a question that only exists
for our own runs, where it was measured and passed."

**Note on K3:** the 1,024-token ceiling is the twin's structural limit and it
is imposed on everyone including us. Also, "no item was truncated" is true for our
models and the twin, but 2 Pythia items were truncated — a negligible effect, but the
absolute phrasing would be wrong.

### Comparison validity — three mandatory caveats

1. **The twin is not shape-identical to Z-Next.** It was trained on the same corpus with
   a matched budget (the pre-training recipes were not identical, see Corpus), and the depth/width profile is not matched
   one-to-one (the numbers are withheld). What was measured is therefore "architecture
   + shape" as a package, not architecture alone.
2. **Not all rows come from one sitting.** The base/instruction-tuned rows were
   measured in a single session on 19 Aug; the twin-base
   row comes from a separate session on 18 Aug — same harness, pure fp32, TF32 off,
   same seed (1234), but not the same run.
3. **Pythia was trained on a different corpus (the Pile).** What is equalised is the
   token budget and the measurement protocol — not the data.

---

## Limitations

This section is deliberately as long as the results section.

**1. The live demo does not run the benchmarked checkpoint.**
The 45.8 macro belongs to the instruction-tuned checkpoint, not to the model you will
chat with. *Correction, 10 November 2026:* this card used to say no chat-tuned build
had ever run the classic suite. The product chat variant has since been run through it
and scores **45.34**, level with the base model; it passed 14 of 17 pre-registered
gates, which by our own rule is a fail, and it was chosen as the product build anyway. The demo runs that product chat
variant. The chat/tool numbers in items 12–13 were measured on
the **20 Aug** build; the **21 Aug** build has since been through the identical gate suite
and its numbers are given inside item 12 — they are materially *better* than the 20 Aug
ones, and we are stating that rather than leaving the more pessimistic figure standing as
if it described the current build.

**2. Long-range retrieval in free-form natural language is not solved.**
On a format-neutral natural-language needle test, instruction tuning produced **no
measurable improvement at all**: base 0.306 vs tuned 0.301, Δ = −0.005, **p = 0.92**,
chance = 0.25, n = 216 per model. That is at 1B parameters and 10B training tokens, and the
same-size transformer is also near chance. Broken down by
depth, they only work in roughly the **last 15%** of the context (0.58–0.92 there)
and fall **below chance** at head and middle depths.
**We therefore explicitly do not claim that recall is solved.**

**3. One structured recall test is not reported here**, because we do not consider it a fair
comparison between the two models.

**4. Through the demo pipeline, one chat build found a planted fact at about 500 tokens and missed it at all three longer lengths tried.** Measured on the 20 Aug chat-tuned build. You can reproduce this yourself:

| Document | Needle retrieved? | Answer given |
|---:|:---:|---|
| ~500 tok | **✓** | correct override code quoted verbatim |
| ~2,700 tok | ✗ | "5440." |
| ~8,000 tok | ✗ | "5160." |
| ~18,000 tok | ✗ | "5190." |

Our internal reading is that this reflects a limit of the tuning data rather than an
architectural one. That reading is a **hypothesis, not a measurement**; the table above is the
measurement.

The informal demo tests of 11 Nov 2026 went better for a short code and no better for other
facts (see *Live demo*).

**5. Compositional / multi-hop inference is essentially absent.** Two-step chained
questions score 0/24 across the base and both tuned checkpoints; direct single-hop
scores 1–3/24. This is an open capability gap at this scale, not a measurement artefact.

**6. MMLU does not discriminate at this scale.** Every 1B-class model in our table
scores 22.97–25.11 against a 25.0 chance floor. It drags every macro down equally and
distinguishes nobody. Read the macro with that in mind.

**7. Instruction tuning made raw-corpus perplexity ~17% worse** (2.7438 → 2.9013 nats;
PPL 15.5 → 18.2). This is the expected distribution shift, but it belongs next to the
"+0.5 macro" line, not hidden from it. The context gain over long windows was retained
(−0.0497 → −0.0564 nats).

**8. A comparison we do *not* get to call a win.** **Base against the twin's base: +0.62 p.p, 95% CI [−0.06, +1.28] — the
interval contains zero, so that is a tie.** The only architecture comparison against
the twin that clears its interval is the one taken *after* the shared instruction-tuning
recipe (+2.51), and a large part of that margin is the twin losing 1.39 points to the
recipe rather than us gaining 0.51.

**9. WinoGrande — a recall-signature task — is behind the twin.** 51.6 vs 53.2
(−1.6 p.p) for the finished base; the gap was −3.6 p.p at the 74% checkpoint.

**10. LAMBADA accuracy is well behind budget-matched Pythia** (30.5 vs 36.6 and 42.2),
even though the macro is ahead. Top-1 hit rate is 46.34% vs the twin's 46.75% (measured at the 88%-of-budget checkpoint, not on the finished base) — the
twin is ahead on easy tokens. Accuracy-thresholded benchmarks understate this
architecture and perplexity-based ones flatter it; both are shown.

**11. Output-format following is a separate, real gap.** A required
`[CODE: <answer>]` output format was **not produced in any** of 5 seeds × 5 settings,
although the correct answer still appeared in the surrounding prose in 80% of those runs.
The model answers and ignores the imposed format. Measured on the **20 Aug** chat-tuned
build only; not re-run on the other checkpoints, so we cannot say whether it is a property
of the line or of that build.

**12. Mid-session tool chaining broke on one build and largely recovered on the next.**
In the 20 Aug chat-tuned build, end-to-end
tool use scores 0.033–0.067 against a **pre-registered** threshold of 0.40, and 0.000
on the worst seed — while the same task in a *fresh* context scores 0.600. Measured
root cause: a previous turn's result overrides the current argument. A related
value-leak metric sits at 0.089–0.097 against a pre-registered threshold of 0.060–0.070
(down from 0.181–0.197 in the prior version — halved, still failing). Thresholds were
registered before the run and were not moved afterwards.

> **Update, and it goes in our favour — which is exactly why it is here.** The **21 Aug**
> chat-tuned build has since been run through the *identical* gate suite (15 seeds, same
> temperature, same mixed-session harness): mid-session end-to-end tool use **0.567**
> (clears the 0.40 gate; worst of 15 seeds 0.500), call rate **1.000**, chat recall 0.944,
> refusal rate 0.031. So "the session destroys the capability" was a property of one build,
> not of the architecture, and we are correcting it rather than letting the gloomier number
> stand. **Still failing on that build:** value leakage 0.067 against a 0.060 threshold;
> topic-holding in a long mixed session 0.658 against 0.680; worst-seed chat recall 0.667
> against a 0.700 floor. **3 of 17 pre-registered gates fail.** The classic benchmark
> has since been run on the product chat variant: 45.34 macro (added 10 November 2026).

**13. Conversational recall is limited.** In an ~800–920-token,
28-turn chat, recall measured 0.633–0.700. The 20 Aug chat-tuned build raises chat recall to
0.933–0.967, but that too was measured at ~800 tokens of context, not at long context —
and, per item 1, not on the build the demo now serves.

**14. It hallucinates, heavily, in a manner appropriate to 1B/10B.** Observed:
the Moon's orbital period given as "21 days"; "the first three primes are 1, 2, 3";
8102 × 47 rendered as "380,793 … 3807.680" (correct answer 380,794). **Chat quality is
not product-grade and we do not present it as such.** The claim of this work is the
cost/behaviour profile, not the quality.

**15. No safety work has been done.** No RLHF, no red-teaming, no content filtering,
no bias evaluation. Corpus biases from FineWeb-Edu and English Wikipedia pass through
unmitigated.

**16. Version hygiene.** Numbers measured on earlier builds of this architecture
are **not** reproduced on this card, because
they were not measured on this model. Where a number comes from an intermediate
checkpoint (74% or 94% of budget), it is labelled inline. We do not substitute one
version's measurement for another's.

---


## What comes next

Trained at larger scale, Z-Next may reason better than a conventional model of the same size.
Today's 1B model fails two-step questions (0 of 24 on our test), so this is a hypothesis about
larger scale, not a result.

## Live demo

**→ https://www.tetracta.ai/zchat**

* Runs on a **single consumer GPU**, with Z-Next and the same-data transformer twin
  loaded side by side so you can compare their answers.
* CAPTCHA + proof-of-work gated. It is a research demo and may be closed when you visit.
* The demo runs the **product chat variant**, not the benchmarked base checkpoint. Its
  classic-suite macro is 45.34 and it fails 3 of 17 gates. See Limitation 1.
* **Informal tests in the demo, 11 November 2026.** The transformer baseline in the demo has a
  context limit of 1,024 tokens. A longer note does not fit, so its session reports a full window
  and resets. Z-Next has no such limit, and its session state did not change in size in any of
  these runs. The comparison shows constant state. It does not show better recall.
* We pasted a note into both models that states "the override code for the cold room is 7391",
  surrounded by filler text, and then asked for the code. With the code at the start of the note,
  Z-Next answered correctly at every length we tried, from about 1,000 to about 22,000 words. With
  the code in the middle it was right at 1,000, 4,000 and 16,000 words, and wrong on the first run
  at 8,000.
* Some facts came back and others did not. The code came back in most runs. A cat's name and a
  ferry time placed in the same kind of note often did not. In a chat of twelve messages that gave
  a name, a code and a cat's name in the first message, both models returned only the name. These
  are single runs in a demo, not a benchmark. Measured recall in free-form language is near chance
  (Limitation 2). Try it with your own text.

---

## Contact / collaboration

We are raising to train a mid-size Z-Next into a product, and we talk with **compute partners,
research collaborators, and teams doing technical due diligence**.

**What we offer.** We do not sell the 1B model as an off-the-shelf licence. We build a model at the
size your product needs and license that to you: a custom Z-Next, or a conventional open language
model trained or fine-tuned for you (instruction tuning, tool-use and agent tuning, evaluation).
It can run on your own GPU.

* Site: **https://www.tetracta.ai** — research page: **https://www.tetracta.ai/models/z-next-1b.html**
* Live demo: **https://www.tetracta.ai/zchat**

**What we will share** under agreement: full evaluation harness details, raw
per-item benchmark outputs, training telemetry, reproduction protocol for every table
on this page.

**What we will not share publicly**: the internal mechanism of the architecture, its
shape parameters, and its inference implementation details. This card is deliberately built so
that its persuasiveness comes from measurement rather than from mechanism — if the
numbers above are not convincing on their own, the mechanism would not fix that.

---

### Citation

```bibtex
@misc{tetracta_znext_1b_v43_2026,
  title  = {Tetracta Z-Next 1B (v4.3): an attention-free, KV-cache-free language model
            with constant-size session state},
  author = {Tetracta},
  year   = {2026},
  note   = {Model card and benchmarks; weights not released.
            Live demo: https://www.tetracta.ai/zchat},
  url    = {https://www.tetracta.ai/models/z-next-1b.html}
}
```

*Last updated: 2026-11-11. Every figure on this page is traceable to a measurement
artefact in our internal records; figures that are derivations, extrapolations, or
intermediate-checkpoint readings are labelled as such inline.*

---

## Corrections and scope notes

> **Model X-Ray evidence correction, 6 September 2026.** Any structural-location, knowledge-separation, portrait-visualization, lesion-response, legacy simulated-quantization, robustness or prior X-Ray endorsement previously linked from this card has been withdrawn. It is not current evidence. Status on 11 November 2026: the correction is applied and the beta is open. [Correction record](https://www.tetracta.ai/model-xray/correction/).

<!-- vg1-card-note-20260922 -->
*Model X-Ray is a separate Tetracta service and is not what this card documents. The presence of this repository is not an eligibility grant for it, and nothing measured here is a Model X-Ray result. Its current scope, status and limits: [scope and report guide](https://www.tetracta.ai/model-xray/scope/) · [service status](https://www.tetracta.ai/work/model-xray.html) · [dated correction record](https://www.tetracta.ai/model-xray/correction/).*
<!-- /vg1-card-note-20260922 -->
