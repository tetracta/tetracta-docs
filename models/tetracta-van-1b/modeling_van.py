"""
Tetracta VAN-1B — reference implementation (standard decoder-only transformer).

Nothing here is exotic: RMSNorm pre-norm, RoPE, causal SDPA, GELU-MLP (4x), tied embeddings.
The architecture is deliberately vanilla — the point of this model is DATA EFFICIENCY
(10.32B tokens, single epoch), not architectural novelty.

Usage:
    python modeling_van.py --prompt "Write two sentences about the ocean."
    python modeling_van.py            # runs a few built-in prompts
"""
import argparse
import json
import math
import os

import torch
import torch.nn as nn
import torch.nn.functional as F

HERE = os.path.dirname(os.path.abspath(__file__))

# Special token ids are BUILT INTO the tokenizer (no vocab resize was needed for SFT).
BOS, EOS = 1, 2
SYS, USR, AST, END = 4, 5, 6, 7
TOOL_CALL, TOOL_RESULT, THOUGHT = 13, 14, 17

VOCAB = 64000
D_MODEL = 2048
N_LAYER = 16
N_HEAD = 16
MAX_T = 1024          # SFT context. Pre-training used 8192; RoPE extends if you rebuild the cache.


def _rope_tables(t_max: int, head_dim: int, device):
    inv_freq = 1.0 / (10000 ** (torch.arange(0, head_dim, 2, device=device).float() / head_dim))
    freqs = torch.outer(torch.arange(t_max, device=device).float(), inv_freq)
    return freqs.cos(), freqs.sin()


def _apply_rope(x, cos, sin):
    x1, x2 = x[..., ::2], x[..., 1::2]
    return torch.stack([x1 * cos - x2 * sin, x1 * sin + x2 * cos], -1).flatten(-2)


class Block(nn.Module):
    def __init__(self, d: int, n_head: int):
        super().__init__()
        self.n_head, self.head_dim = n_head, d // n_head
        self.n1, self.n2 = nn.RMSNorm(d), nn.RMSNorm(d)
        self.q, self.k, self.v, self.o = (nn.Linear(d, d, bias=False) for _ in range(4))
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))

    def forward(self, x, cos, sin):
        B, S, D = x.shape
        xn = self.n1(x)
        q = self.q(xn).view(B, S, self.n_head, self.head_dim).transpose(1, 2)
        k = self.k(xn).view(B, S, self.n_head, self.head_dim).transpose(1, 2)
        v = self.v(xn).view(B, S, self.n_head, self.head_dim).transpose(1, 2)
        q, k = _apply_rope(q, cos[:S], sin[:S]), _apply_rope(k, cos[:S], sin[:S])
        a = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.o(a.transpose(1, 2).reshape(B, S, D))
        return x + self.mlp(self.n2(x))


class Van1B(nn.Module):
    def __init__(self, d=D_MODEL, n_layer=N_LAYER, n_head=N_HEAD, t_max=MAX_T, vocab=VOCAB):
        super().__init__()
        self.emb = nn.Embedding(vocab, d)
        self.blocks = nn.ModuleList([Block(d, n_head) for _ in range(n_layer)])
        self.norm_f = nn.RMSNorm(d)
        self.head = nn.Linear(d, vocab, bias=False)
        self.head.weight = self.emb.weight              # tied
        cos, sin = _rope_tables(t_max, d // n_head, "cpu")
        self.register_buffer("cos", cos)
        self.register_buffer("sin", sin)

    def forward(self, idx):
        h = self.emb(idx)
        for b in self.blocks:
            h = b(h, self.cos, self.sin)
        return self.head(self.norm_f(h))


# ── loading ──────────────────────────────────────────────────────────────────
# The published checkpoint stores Turkish-named keys (this project is developed in Turkish).
# This map is the only translation needed; shapes are identical.
_KEY_MAP = [
    ("bloklar.", "blocks."), ("son.", "norm_f."), ("cikis.", "head."),
]


def _translate(state_dict):
    out = {}
    for k, v in state_dict.items():
        if k.startswith(("cos", "sin")):
            continue
        nk = k
        for a, b in _KEY_MAP:
            nk = nk.replace(a, b)
        out[nk] = v
    return out


def load(ckpt_path=None, device="cuda"):
    """Loads model.safetensors (instruction-tuned) by default.
    Pass van1b_base.safetensors for the raw pre-trained model, or a .pt checkpoint."""
    ckpt_path = ckpt_path or os.path.join(HERE, "model.safetensors")
    model = Van1B().to(device).eval()
    if ckpt_path.endswith(".safetensors"):
        from safetensors.torch import load_file
        sd = load_file(ckpt_path)
    else:
        ck = torch.load(ckpt_path, map_location="cpu", weights_only=False, mmap=True)
        sd = ck["model"] if "model" in ck else ck
    missing, unexpected = model.load_state_dict(_translate(sd), strict=False)
    # head.weight is tied to emb.weight and is intentionally absent from the file
    critical = [k for k in missing if not k.startswith(("cos", "sin", "head."))]
    if critical:
        raise RuntimeError(f"missing weights: {critical[:5]}")
    model.head.weight = model.emb.weight
    return model


def load_tokenizer():
    import sentencepiece as spm
    return spm.SentencePieceProcessor(model_file=os.path.join(HERE, "tokenizer.model"))


# ── chat template ────────────────────────────────────────────────────────────
def build_prompt(sp, user, system="You are a helpful assistant.", history=None):
    """<s> [<|system|>..<|end|>] (<|user|>..<|end|> <|assistant|>..<|end|>)* <|user|>..<|end|> <|assistant|>"""
    ids = [BOS]
    if system:
        ids += [SYS] + sp.encode(system) + [END]
    for u, a in (history or []):
        ids += [USR] + sp.encode(u) + [END, AST] + sp.encode(a) + [END]
    ids += [USR] + sp.encode(user) + [END, AST]
    return ids


@torch.inference_mode()
def generate(model, sp, ids, max_new_tokens=160, temperature=0.7, top_p=0.9):
    x = torch.tensor([ids], device=next(model.parameters()).device)
    produced = []
    for _ in range(max_new_tokens):
        logits = model(x[:, -MAX_T:])[0, -1].float()
        if temperature <= 0:
            nxt = int(logits.argmax())
        else:
            p = torch.softmax(logits / temperature, -1)
            sp_sorted, idx_sorted = torch.sort(p, descending=True)
            cut = (torch.cumsum(sp_sorted, 0) > top_p).nonzero()
            if len(cut):
                sp_sorted, idx_sorted = sp_sorted[: cut[0] + 1], idx_sorted[: cut[0] + 1]
            nxt = int(idx_sorted[torch.multinomial(sp_sorted / sp_sorted.sum(), 1)])
        if nxt in (END, EOS):
            break
        produced.append(nxt)
        x = torch.cat([x, torch.tensor([[nxt]], device=x.device)], 1)
    return sp.decode(produced).strip()


def chat(model, sp, user, system="You are a helpful assistant.", **kw):
    return generate(model, sp, build_prompt(sp, user, system), **kw)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", default=None)
    ap.add_argument("--prompt", default=None)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--temperature", type=float, default=0.7)
    a = ap.parse_args()

    sp = load_tokenizer()
    model = load(a.ckpt, a.device)
    n = sum(p.numel() for p in model.parameters()) - model.emb.weight.numel()  # tied head counted once
    print(f"[Tetracta VAN-1B] {n + model.emb.weight.numel():,} params · device={a.device}\n")

    prompts = [a.prompt] if a.prompt else [
        "Who are you?",
        "Write two sentences about the ocean.",
        "What is photosynthesis?",
        "How do I report a stolen credit card?",
    ]
    for q in prompts:
        print(f"❯ {q}")
        print(f"→ {chat(model, sp, q, temperature=a.temperature)}\n")
