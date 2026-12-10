---
title: Model X-Ray VG1 — current report examples
short_description: VG1 report examples and measurement scope
emoji: 🩻
colorFrom: gray
colorTo: blue
sdk: static
pinned: false
---

# VG1 report examples

**Status on 11 November 2026: the correction is applied and the beta is open.** The open beta reads public models from Hugging Face by name, up to the 7B class, and scans them on our own GPUs, free within a monthly allowance of 20 browser scans and five distinct source models per account. The eligible repositories are listed on the [scope page](https://www.tetracta.ai/model-xray/scope/#eligible-models). A 7B-class model runs as a quantization simulation of that one model. Larger models are scanned on request, outside the free beta. Results are research-stage and payments are disabled. Earlier withdrawn findings stay withdrawn; see the [correction record](https://www.tetracta.ai/model-xray/correction/).

Earlier status entry, 22 September 2026: the 7B class opened on 21 September 2026, and scans moved to Tetracta-operated local GPU workers; no cloud GPU is used in this beta. SmolLM3 (HuggingFaceTB/SmolLM3-3B-Base and HuggingFaceTB/SmolLM3-3B) was added on 22 September 2026; the instrument release of that date did not support this tokenizer contract, so write to us before submitting one.

The examples below are genuine measurements rendered through the current VG1 customer-report code. Reports 07–13 were produced by the live service on 21–22 September 2026 and each links to its own operational receipt; report 14 is a labelled research run without a receipt; the earlier examples are unsigned public copies of retained measurements. Original measurement times and evidence limits remain in each report; the catalog date is not a new measurement date. Knowledge scans remain unavailable. No model-quality ranking, safety verdict, causal localization or risk grade is supplied. Hallucination, undertraining and overtraining remain research questions, not measured product features.

Report contract **rs-1.7 / mv-1.4**. Catalog updated 22 September 2026.

## Note · 22 September 2026 — what our published count does not do

Every count we have published under the current contract, in one table, with what it has and has not distinguished; the controls read in one direction only; the negative result we have not resolved; the open reviewer question answered; this week's defects with dates; and exactly what each file in this catalog is. [Read the note](notes/2026-09-22-count.html).

## New Twin study · measured 12 September 2026

Seven new scans of five published checkpoints, with repeat and training-seed controls. Both same-checkpoint repeat comparisons showed no difference; all four within-family seed comparisons and both cross-family comparisons showed response and output changes. The cross-family result does not isolate an architecture effect or rank model quality. These are unsigned research reports.

[Open the results table and ten reports](https://tetracta-model-xray-sample-reports.static.hf.space/current/twin-vg1-20260912/index.html) · [Pinned report files](https://huggingface.co/tetracta/llm-xray-twin-study-1b/tree/a21ee6d043f53dab8de5f23f6ea62603ee8f7519/vg1-20260912)

## Report examples (live-service reports first)

| Example | Artifacts | Record scope |
|---|---|---|
| [Checkpoint comparison · live service](current/07-mukayese-smollm2-360m.html) | SmolLM2-360M @ f8027fd0 → SmolLM2-360M-Instruct @ a10cc151 | Live-service report, 22 September 2026. Difference observed at 29 of 29 evaluated positions; text output withheld (output contracts differ); overall relative weight change 7.938%. Combined artifact change. |
| [Checkpoint comparison · live service](current/08-mukayese-qwen25-1.5b-coder.html) | Qwen2.5-1.5B @ 8faed761 → Qwen2.5-Coder-1.5B-Instruct @ 2e1fd397 | Live-service report, 22 September 2026. Difference observed at 25 of 25 evaluated positions; text output withheld; overall relative weight change 62.96%. Combined artifact change. |
| [Checkpoint comparison · live service](current/09-mukayese-qwen25-1.5b-math.html) | Qwen2.5-1.5B @ 8faed761 → Qwen2.5-Math-1.5B-Instruct @ aafeb0fc | Live-service report, 22 September 2026. Difference observed at 25 of 25 evaluated positions; text output withheld; overall relative weight change 100.4%. Combined artifact change. |
| [Quantization simulation · live service · 7B class](current/10-nicemleme-qwen25-7b-instruct.html) | Qwen2.5-7B-Instruct @ a09a3545 → partial in-memory INT8 weight simulation | Live-service report, 21 September 2026. Difference observed at 25 of 25 evaluated positions; text output changed on the evaluated inputs; overall relative weight change 0.7875%. Partial in-memory simulation, not a deployed quantized artifact. |
| [Quantization simulation · live service · 7B class](current/11-nicemleme-qwen25-7b-base.html) | Qwen2.5-7B @ d1497293 → partial in-memory INT8 weight simulation | Live-service report, 22 September 2026. Difference observed at 25 of 25 evaluated positions; text output changed on the evaluated inputs; overall relative weight change 0.7878%. Partial in-memory simulation, not a deployed quantized artifact. |
| [Quantization simulation · live service · 7B class](current/12-nicemleme-mistral-7b-instruct.html) | Mistral-7B-Instruct-v0.3 @ c170c708 → partial in-memory INT8 weight simulation | Live-service report, 22 September 2026. Difference observed at 29 of 29 evaluated positions; text output changed on the evaluated inputs; overall relative weight change 0.2098% over 291 parameter tensors. Partial in-memory simulation, not a deployed quantized artifact. |
| [Checkpoint comparison · live service](current/13-mukayese-qwen3-4b.html) | Qwen3-4B-Base @ 906bfd4b → Qwen3-4B @ 1cfa9a72 | Live-service report, 22 September 2026. Difference observed at 33 of 33 evaluated positions; text output withheld (output contracts differ); overall relative weight change 9.491% over 398 parameter tensors. Combined artifact change. |
| [Checkpoint comparison · research run (unsigned)](current/14-arastirma-mistral-7b-cift.html) | Mistral-7B-v0.3 @ caa1feb0 → Mistral-7B-Instruct-v0.3 @ c170c708 | Research run, 22 September 2026, same instrument release outside the customer path (the customer path failed for a pair of two 7B checkpoints that day). Difference observed; this unsigned copy is rendered by the older standalone template and carries no depth view, so it prints no "N of N" summary line. Its per-block record shows a difference at all 29 evaluated positions, which is how that figure is quoted elsewhere; its own printed "24 probes evaluated" is the size of the evaluated set at its reporting depth, not a count of what differed. Text output withheld (tokenizer contracts differ); overall relative weight change 0.4330% over 291 parameter tensors. Combined artifact change. No operational receipt. |
| [Checkpoint comparison](current/01-mukayese.html) | SmolLM2-135M → SmolLM2-135M-Instruct | Recorded comparison; measurement time is unavailable in this record. |
| [Quantization simulation · depth view](current/02-nicemleme-haritali.html) | Qwen2.5-7B | In-memory 8-bit simulation. Same original measurement as the compact view. |
| [Quantization simulation · compact view](current/03-nicemleme-haritasiz.html) | Qwen2.5-7B | The same measurement as the depth view, presented without the depth map; not another experiment. |
| [Same-artifact control](current/05-ayni-model-kontrolu.html) | Qwen2.5-7B → itself | Original same-artifact observations. Repeat and negative-control summaries use the same measurements. |
| [Weight-summary example · same-artifact control](current/06-weight-self-control.html) | Qwen2.5-7B → itself | Weight-summary output from a separate retained same-artifact qualification; the report is labelled a validation-pending descriptive result. It does not establish changed-model sensitivity. |
| [Larger-model qualification example](current/04-nicemleme-70b.html) | Llama-3.3-70B-Instruct | A retained 70B in-memory simulation; not a free-beta eligibility grant or a new customer result. No 7B control is transferred to this example. |

[Open the catalog](index.html#current-reports) · [Current scope](https://www.tetracta.ai/model-xray/scope/) · [Correction](https://www.tetracta.ai/model-xray/correction/#follow-up-0912)

<details>
<summary>Historical archive: original 13 reports and documentation</summary>

Availability statements below are historical and superseded by the status above.


# History: earlier status notes

<!-- vg1-current-status-20260912 -->
## VG1 status · 12 September 2026 (Europe/Istanbul)

**VG1 has been deployed. Customer scan-to-report acceptance is still pending.**

The free first-beta scope is eligible public models up to and including 7B, within the account allowance, for checkpoint comparisons and in-memory quantization simulations. Customer jobs run on RunPod. (Superseded on 22 September 2026: scans run on Tetracta-operated local GPU workers; no cloud GPU is used in this beta.) The service selector defines the supported revisions and scan types. Later Pro access above 7B requires an explicit grant and remains limited to the models and allowance enabled for that account.

The thirteen existing sample reports retain their own dates, versions and recorded evidence. They are not results of the current customer acceptance test. The 7 September sample documentation below is retained as historical context and is superseded in more than its coverage wording. Read it only as a record of what we published on that date. In particular: on 12 September 2026 we corrected the characterization of the unmeasured positions — describing them as lying below an instrument floor was wrong; it was a scanner-coverage limit, and the current report format says "not evaluated" instead. The depth and location wording below, including onset depth and the comparison of a fine-tune with a structural lesion, is not how the current release describes itself, and no claim below is reinstated by its presence here. The standing record is the dated correction page: https://www.tetracta.ai/model-xray/correction/

A report describes its recorded artifacts and measurement conditions; it is not a model-quality ranking, safety certificate or deployment verdict. A quantization simulation does not create a deployable quantized model. Knowledge scans remain unavailable and earlier withdrawn claims remain withdrawn. Hallucination, undertraining and overtraining remain research questions, not measured product features.

[Service status](https://www.tetracta.ai/work/model-xray.html) · [Current scope and report guide](https://www.tetracta.ai/model-xray/scope/) · [12 September correction](https://www.tetracta.ai/model-xray/correction/#follow-up-0912)
<!-- /vg1-current-status-20260912 -->

# Model X-Ray — sample reports (report schema rs-1.7 · Part 3 update of 7 September 2026, Europe/Istanbul)

**Status on 7 September 2026 (superseded by the status at the top of this page).** New scans were paused while validation was pending. The thirteen reports below are the current sample reports. Every earlier sample file in this Space and in the `tetracta/model-xray-gallery` dataset was withdrawn on 4 September 2026 and has been removed from this tree; it remains in the repository history as withdrawn material and must not be read as current evidence. Correction record: https://www.tetracta.ai/model-xray/correction/ · Scope & Limitations: https://www.tetracta.ai/model-xray/scope/

**Part 3 (7 September 2026, Europe/Istanbul).**

When a public model was fine-tuned by us on four consecutive decoder blocks at a known depth (LoRA r=8 on blocks LO..LO+3, merged; three depths), the reported onset matched the first fine-tuned block in 3 of 3 cells (blocks are numbered from 1). This does not establish behaviour on fine-tunes produced by others, whose depth and magnitude are unknown.

Frozen B7 preregistration SHA-256: 1028eedb853fb662aeb85a6d5f0404df1dcf99d367088bc2c94a9000a3243977.

Two controls were run first: one artifact, re-serialized into a different shard layout with identical tensor values, was reported as no difference; a known lesion reported a difference at the expected depth. In 3 controlled micro-fine-tune pairs (single model family), every difference this instrument reported was also visible in the model's output text. We have not yet produced a case where the instrument reports a difference that a plain output comparison would miss. Until we do, we make no claim that it can.

Frozen B8-SD preregistration SHA-256: d2dae32fa361f16a9f660241181b4a5bd19ca44338d284b15dbfc57e0c7a6d9d.

Onset localization works on our controlled fine-tunes; added value over plain output comparison is not yet shown.

The reading tells you where a change first becomes observable. It does not tell you how large the change is, or what kind of change it was: in our controlled tests, a fine-tune and a structural lesion at the same location produced the same reading.

Configuration comparison is limited to the compared fields. Numeric-precision fields are not compared here; any file difference is recorded in the artifact identity.

**Part 2 (7 September 2026, Europe/Istanbul) — what changed.** Reports produced under instrument release `xray_vg1` now state **where a recorded difference first appears** (onset depth: the output of decoder block *k* of *N*, blocks numbered from 1), a categorical **depth map** (for each profile position: below the instrument floor / no difference observed / difference observed), and the **extent** of the observable difference. This follows a pre-registered control experiment (identity `cd0171cf`, criterion frozen before any result was seen) in which changes of known size were introduced at known depths of three public models: exact onset predicted and observed in 6 of 6 controlled cells on each of three public models (Qwen2.5-0.5B-Instruct, SmolLM2-1.7B, TinyLlama-1.1B-Chat-v1.0); cross-board agreement on onset 4 of 4 cells. The first four profile positions — the embedding output and the outputs of blocks 1 to 3 — are below the instrument floor; the output of block 4 is the first evaluable position. Where a difference is already present there, no starting depth is reported: it may begin earlier, below the floor. The control experiment does not establish how the instrument behaves on changes that arise naturally, and it does not measure the rate at which real differences go unreported; see the Scope page. The eight reports of 6 September were re-rendered with the same recorded measurements under the updated report template; two new pairs were added (rows 9–10).

**What a sample report contains.** Two pinned public artifacts (exact revisions), the card class and runtime the comparison ran on, and the result fields under the fixed measurement contract (mv-1.4 / paired-artifacts-2.0): `difference_observed`; `output_text_change_observed` where the two artifacts share an output contract, otherwise *withheld*; onset depth and the depth map (categorical); the number of probes evaluated (the size of the evaluated set, not a count of probes that differed); the recorded differences in configuration, tokenizer and generation settings; and the recorded pair relation. No magnitude, quality, or deployment verdict, and no assessment of fitness for use.

**A/A null control (same artifact on both sides).** 16 of 16 comparisons completed across four models (Qwen2.5-0.5B-Instruct, Qwen2.5-1.5B-Instruct, SmolLM2-1.7B, TinyLlama-1.1B-Chat; two transformer architecture families) on two card classes: 0 observed differences, 0 output-text changes; two-sided exact 95% Clopper–Pearson interval 0–20.59%. This describes the tested matrix, not a population error rate. A/A runs are engineering controls and are not published as sample reports.

**Sample reports.**

| # | Pair (exact revisions) | Card class · runtime | Pair relation | difference_observed | output_text_change_observed | Onset | Probes evaluated | Report |
|---|---|---|---|---|---|---|---:|---|
| 1 | Qwen/Qwen2.5-0.5B @ 060db6499f32 → Qwen/Qwen2.5-0.5B-Instruct @ 7ae557604adf | RTX 5070 Ti · PyTorch 2.11.0+cu128 / Transformers 5.10.1 | combined artifact change (configs differ) | yes | withheld | already present at the first evaluable position | 24 | reports/qwen25-0.5b-base-instruct-5070.html |
| 2 | same pair | RTX 4060 · PyTorch 2.9.1+cu128 / Transformers 5.5.4 | combined artifact change (configs differ) | yes | withheld | already present at the first evaluable position | 24 | reports/qwen25-0.5b-base-instruct-4060.html |
| 3 | Qwen/Qwen2.5-1.5B @ 8faed761d45a → Qwen/Qwen2.5-1.5B-Instruct @ 989aa7980e4c | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (configs differ) | yes | withheld | already present at the first evaluable position | 24 | reports/qwen25-1.5b-base-instruct-5070.html |
| 4 | same pair | RTX 4060 · 2.9.1+cu128 / 5.5.4 | combined artifact change (configs differ) | yes | withheld | already present at the first evaluable position | 24 | reports/qwen25-1.5b-base-instruct-4060.html |
| 5 | HuggingFaceTB/SmolLM2-1.7B @ effd688a1292 → HuggingFaceTB/SmolLM2-1.7B-Instruct @ 31b70e2e869a | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (configs differ) | yes | withheld | already present at the first evaluable position | 24 | reports/smollm2-1.7b-base-instruct-5070.html |
| 6 | same pair | RTX 4060 · 2.9.1+cu128 / 5.5.4 | combined artifact change (configs differ) | yes | withheld | already present at the first evaluable position | 24 | reports/smollm2-1.7b-base-instruct-4060.html |
| 7 | TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T @ 59f6f375b26b → TinyLlama/TinyLlama-1.1B-Chat-v1.0 @ fe8a4ea1ffed | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (configuration identical in the compared fields; tokenizer semantics differ) | yes | withheld | already present at the first evaluable position | 24 | reports/tinyllama-1.1b-base-chat-5070.html |
| 8 | same pair | RTX 4060 · 2.9.1+cu128 / 5.5.4 | combined artifact change (configuration identical in the compared fields; tokenizer semantics differ) | yes | withheld | already present at the first evaluable position | 24 | reports/tinyllama-1.1b-base-chat-4060.html |
| 9 | Qwen/Qwen2.5-0.5B-Instruct @ 7ae557604adf → KingNish/Qwen2.5-0.5b-Test-ft @ 7917c64eeab3 | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (no difference recorded in the compared configuration fields) | yes | yes | already present at the first evaluable position | 24 | reports/qwen25-0.5b-instruct-kingnish-ft-5070.html |
| 10 | HuggingFaceTB/SmolLM2-1.7B-Instruct @ 1dfd32118ef1 (revision of 4 December 2024) → motexture/SmolLCoder-1.7B-Instruct @ d9b7eb7b380d | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (no difference recorded in the compared configuration fields) | yes | yes | already present at the first evaluable position | 24 | reports/smollm2-1.7b-instruct-smollcoder-5070.html |
| 11 | Qwen/Qwen2.5-0.5B-Instruct @ 7ae557604adf → tetracta/qwen2.5-0.5b-instruct-lora-blocks-11-14 @ 3bef74e68554 (local checkpoint SHA-256) | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (configuration identical in the compared fields) | yes | yes | first observable at decoder block 12 of 24 | 24 | reports/FT-M.public.k31.html |
| 12 | Qwen/Qwen2.5-0.5B-Instruct @ 7ae557604adf → tetracta/qwen2.5-0.5b-instruct-lora-blocks-5-8 @ b3100da75e1f (local checkpoint SHA-256) | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (configuration identical in the compared fields) | yes | yes | first observable at decoder block 6 of 24 | 24 | reports/FT-E.public.k31.html |
| 13 | Qwen/Qwen2.5-0.5B-Instruct @ 7ae557604adf → tetracta/qwen2.5-0.5b-instruct-lora-blocks-18-21 @ 8cc3c44c6b45 (local checkpoint SHA-256) | RTX 5070 Ti · 2.11.0+cu128 / 5.10.1 | combined artifact change (configuration identical in the compared fields) | yes | yes | first observable at decoder block 19 of 24 | 24 | reports/FT-L.public.k31.html |

Rows 9–10: numeric precision (torch_dtype) differs; recorded in the artifact identity. The recorded compared-field result is unchanged.

Rows 11–13 are controlled fine-tunes produced for calibration; not for use. Their B identifiers are local checkpoint SHA-256 values, not Hugging Face revisions. No checkpoint files are included in this publication. The block ranges in their artifact labels are zero-based; report block numbers are one-based. Their report evidence is limited to one model family and one card class.

Revision strings are shortened in this table; `reports/index.json` carries the full revisions. Rows 9–10 were also run on the RTX 4060 card class with the same categorical result (`difference_observed`, output-text status and onset); those runs are recorded in `reports/index.json` and not published as separate files. Row 10 uses the SmolLM2-1.7B-Instruct revision of 4 December 2024 because it matches the derivative's tokenizer length and chat contract; the current revision of that repository uses a different context length and would record a configuration difference. TinyLlama rows: the measurement is published as recorded; rights review for *commercial service admission* of these artifacts is still pending and is separate from this publication. Rows 9–10: the two artifacts share a comparable output contract (recorded), so the output text was compared; the pair relation is recorded as a combined artifact change because no weights-only attribution is made. The training claims of rows 9–10 are the authors' descriptions and were not independently checked; the recorded configuration comparison found no difference in the compared fields.

**How to read rows 1–10.** For every base → instruct pair (rows 1–8) the output-text field is withheld by contract (the two artifacts do not share an output contract). For rows 9–10 the two artifacts share an output contract, so the recorded output text was compared and differs. In all ten rows the recorded difference is already present at the first evaluable position (the output of block 4), so no starting depth is reported for these pairs, and the depth map records a difference at every evaluable position. In the first pairs of this kind that we measured, that was the case. "Combined artifact change" records that no weights-only attribution is made: the instrument does not attribute an observed difference to fine-tuning alone (for rows 1–8 the configurations or output contracts also differ; for rows 9–10 no difference in the compared configuration fields was recorded). 7B-class pairs are pending compute access and are not listed.

**Agreement on the sample pairs across card classes.** All 4 base → instruct pairs and both rows 9–10 pairs were run on two card classes and gave the same categorical result: `difference_observed` 6 of 6 pairs; onset status 6 of 6 pairs; output-text status 6 of 6 pairs. (The control experiment's agreement across card classes, 4 of 4 cells, is a separate count.) Numerical profiles are private; no numerical equivalence across boards or runtimes is claimed.

**How to read a report responsibly.** Compare A to B only; do not compare numbers across reports. "Difference observed" is a prompt to run your own task evaluation on the change, not a substitute for it. "No difference observed" means this instrument did not observe one under the stated contract; it is not a statement that the two artifacts are the same. Onset depth and the depth map are categorical: they say where a difference is observable, not how large it is or why it happened. These standalone HTML files carry no attestation.

**Correction in this update.** Rows 7–8 (TinyLlama) previously read "configs differ"; the recorded configuration comparison for that pair is identical in the compared fields and the withheld output-text field follows from differing tokenizer semantics. The cell now states the recorded relation. No measured field changed.

**Withdrawn and restored.** Knowledge, portrait, lesion-response and simulated-quantization claims published before 4 September 2026 remain withdrawn. The location claim withdrawn on 4 September is restored on 7 September 2026 (Europe/Istanbul) only in the calibrated, categorical form described above (onset depth under the published calibration and scope limits); the earlier numerical location statements remain withdrawn. This publication does not announce service reopening or payment activation. Dated record: https://www.tetracta.ai/model-xray/correction/

— Tetracta · 7 September 2026 (Europe/Istanbul)

</details>
