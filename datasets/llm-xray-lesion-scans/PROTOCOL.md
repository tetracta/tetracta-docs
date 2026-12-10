> **Historical protocol — withdrawn Model X-Ray study.** This protocol is retained to explain the archived measurements; it is not the current VG1 measurement contract. Its legacy verdicts are not current product evidence. [Current scope](https://www.tetracta.ai/model-xray/scope/) · [Correction](https://www.tetracta.ai/model-xray/correction/).

# Pre-registration — lesion X-ray of six 1B-class models

> **Written before the runs.** Thresholds and reading rules are fixed here;
> moving a threshold after seeing a result invalidates the finding. We learned
> this the expensive way — see §5.

## Question

**Where does damage sit?** When layers are damaged one at a time, how far does
the output distribution move, and how is that sensitivity distributed across
depth?

This is a question a benchmark cannot answer: two models can score the same and
behave completely differently inside.

## Arms

| arm | what it is | what it isolates |
|---|---|---|
| Z-Next v4.3 (base + SFT) | constant-state model, 10.00B tokens | — |
| VAN-1B twin (base + SFT) | transformer trained on **identical data** | **architecture**, data fixed |
| Qwen2.5-1.5B (base + Instruct) | open transformer, ~18T tokens | **data and scale**, not separable |

The two limitations are different and neither substitutes for the other.

## Method

1. Intact model's next-token distribution over the full output space on 12 fixed
   English prompts → `p`
2. One layer is damaged → `q`
3. Score: **KL(p‖q)**, averaged over the 12 prompts
4. Weights restored exactly; next layer

**Ladder**

| type | levels |
|---|---|
| magnitude pruning (within a layer) | 5 % · 10 % · 20 % · 30 % |
| additive Gaussian noise (σ × weight std) | 0.005 · 0.01 · 0.02 |

## Pre-registered reading rules

**① Depth is reported normalised (0–1), never as a raw layer index.**
Two reasons: the three architectures have different depths, so raw indices are
not comparable; and layer counts describe architecture, which we do not publish.

**② Concentration index.** What share of total damage comes from the most
sensitive **20 %** of depth? This single number makes "concentrated or spread"
comparable across models.

**③ Robustness curve.** Mean KL against pruning fraction. Steepness = fragility.

**④ ★ CONDITION FOR ATTRIBUTING TO ARCHITECTURE.**
A Z-Next ⇄ twin difference **may not be attributed to architecture without
independent-seed controls.** This run has **no seed controls**. The only
permitted statement is *"these two checkpoints differ by X"* — **not** *"the
architecture is X"*. The same applies to the Qwen arm, where data, scale and
architecture differ simultaneously and cannot be decomposed.

**⑤ What may be published.** Normalised depth curves · concentration index ·
robustness curve. **Not published:** layer-internal component names · state
update rule · dimension/head counts · optimiser or learning-rate settings ·
kernel details.

## Declared failure condition

If the arms turn out to be **indistinguishable**, that is a result and will be
reported as one. "We looked and found nothing" is publishable. Presenting a
difference that was searched for and not found is not.

## Prior art on our own error

In July 2026 we published internal differences between two arms of a matched
pair. An independent-seed control — three additional models trained for that
purpose — showed the figures sat within the noise between two ordinary runs of
the same recipe. They were retracted. That correction is why rule ④ exists.
