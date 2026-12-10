"""reproduce_weight_error.py — verifies the "equal damage" precondition of the 4.4x finding.

The case study claims that under identical int8 quantization the *damage applied* to both arms is
effectively equal, so the 4.4x smaller internal disturbance in the rational arm is dynamic absorption,
not an artifact of hitting one model harder. This script reproduces that check from the PUBLISHED
weights: it applies the same per-row round-to-nearest (RTN) quantization used by the scan and reports
the mean relative weight error per arm.

Run from the repo root (needs `pip install torch safetensors`):
    python3 reproduce_weight_error.py
Expected (float32 weights): int8 ~0.955% for both arms; int4 ~16.2% for both arms.
"""
import os
import torch
from safetensors.torch import load_file

HERE = os.path.dirname(os.path.abspath(__file__))


def rtn(w, bit):                                   # per-row absmax round-to-nearest, dequantized back
    n = 2 ** bit - 1
    wf = w.float()
    mx = wf.abs().amax(dim=1, keepdim=True) + 1e-12
    return (torch.round(wf / mx * (n / 2)) / (n / 2) * mx).to(w.dtype)


def arm_error(safetensors_path, bit):
    sd = load_file(safetensors_path)
    num = den = 0.0
    for k, w in sd.items():                        # attention + FFN projection matrices only
        if not k.startswith("blocks.") or not k.endswith(".weight") or w.ndim != 2:
            continue
        if "_norm" in k or "gate." in k:
            continue
        q = rtn(w, bit)
        num += (q - w).abs().sum().item()
        den += w.abs().sum().item()
    return 100.0 * num / den


for arm in ("vanilla", "rational"):
    path = os.path.join(HERE, arm, "model-step30000.safetensors")
    if not os.path.exists(path):
        print(f"! missing {path} — run from the repo root"); continue
    print(f"{arm:9s}  int8 {arm_error(path, 8):.4f}%   int4 {arm_error(path, 4):.4f}%")
