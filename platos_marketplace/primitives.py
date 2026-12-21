"""Pure-stdlib 4-8 bit primitive math powering Plato's Marketplace demos and offline verification."""

from __future__ import annotations

import math
import re
from typing import Any


# Measured Qwen3.5-4B TLPQ rank-knee preset dials (att-998711ef / att-4dafad4d)
TLPQ_DIALS: dict[str, dict[str, Any]] = {
    "POCKET_R1": {
        "rank": 1,
        "bits_dial": "00",
        "size_kb": 66.02,
        "fit_s": 9.47,
        "mean_nll_gain": 0.03182,
        "use_case": "Ultra-light mobile / WebAssembly / IoT voice pack",
    },
    "BALANCED_KNEE_R2": {
        "rank": 2,
        "bits_dial": "01",
        "size_kb": 92.03,
        "fit_s": 9.21,
        "mean_nll_gain": 0.04440,
        "use_case": "Default sweet spot: 36/36 diagonal wins across 3 labs, smaller than 1 JPEG",
    },
    "HIGH_FIDELITY_R4": {
        "rank": 4,
        "bits_dial": "10",
        "size_kb": 144.06,
        "fit_s": 9.25,
        "mean_nll_gain": 0.07249,
        "use_case": "Studio narration, dense author cadences, long-form character cartridges",
    },
}

# Verified Middle-Tier Losses / Product Designer Guardrails (honest fail tests!)
GUARDRAILS: list[dict[str, Any]] = [
    {
        "id": "GR-01",
        "title": "Naive Global Cross-Model Collar Fails (0/12 Beat Base)",
        "receipt": "att-cd293667",
        "what_broke": "Fitting one giant 1.41 MB Ridge collar across all of Wikipedia capped alignment at 0.22-0.38 cosine and beat frozen Llama-3-3B base 0/12 times when injected blindly.",
        "designer_rule": "Never ship one flat global adapter across different base LLMs. Use a 2.125 KB local-tangent Procrustes bridge + Exp 10 spherical norm conservation (97.92% zero-shot transfer, 7/12 live logit steering).",
        "repo": "https://github.com/Atlas3DSS/gutenbergs-slide-deck",
    },
    {
        "id": "GR-02",
        "title": "You Cannot Resurrect Echoes: The Dataset Fuzz Horizon d <= log2(N / 12)",
        "receipt": "att-9086272b",
        "what_broke": "Our 100K x 13-language audit falsified a constant d<=4 wall and proved splits hit statistical noise once leaves fall below ~12-15 samples. Sparse ancient echoes (e.g., 2,000-year-old figures) cannot be mapped as living individuals.",
        "designer_rule": "Disclose the fuzz horizon in UI! Dense consented writing or clean surveys support a lossy style projection within log2(N/12); sparse historical texts only support multi-witness Kaleidoscope averaging.",
        "repo": "https://github.com/Atlas3DSS/platos-kaleidoscope",
    },
    {
        "id": "GR-03",
        "title": "Unregularized Short-Corpus Overfit (6/12 Voices Overshot Base)",
        "receipt": "att-998711ef",
        "what_broke": "Training r=2 Fleas for 36 unregularized steps (lr=2.5e-3) caused 6/12 short texts to overshoot frozen base NLL (+0.016 to +0.111 nats).",
        "designer_rule": "Lock training to <=20-28 regularized steps (lr=1.0e-3..1.2e-3, wd=0.05) + spherical norm conservation -> 36/36 wins across Qwen3.5-4B, Llama-3-3B, and Qwen2.5-7B (att-7faaebf2).",
        "repo": "https://github.com/Atlas3DSS/gutenbergs-slide-deck",
    },
    {
        "id": "GR-04",
        "title": "Factored Tokenizer Compression & B=1 Latency Trade-Offs",
        "receipt": "att-a0505a52",
        "what_broke": "Gutenberg's Manifold won 2.0x 124M training speed, yet trailed flat BPE on FineWeb B/tok (5.30 vs 5.97) and B=1 Python/Triton fused decode (+5.0% ms/B). Inline <CAP> tokens cost -11.1% B/tok.",
        "designer_rule": "Never emit inline case tokens; factor case into a zero-extra-token conditional side-channel (QT-v3) and fuse decode kernels in C++/CUDA before shipping low-latency B=1 chat.",
        "repo": "https://github.com/Atlas3DSS/gutenbergs-manifold",
    },
    {
        "id": "GR-05",
        "title": "Tiny Fleas Fail RL (REINFORCE-K 0/3 FLOP) & Rigid Silos Fail (+1.14 bpb)",
        "receipt": "att-dae0adc1",
        "what_broke": "RL on a 28 KB Flea collapsed into degenerate token loops (0/8 unseen exact vs 5/8 SFT). Hard-switching 6 separate 380K silos lost +1.14 bpb vs one shared trunk + Flea.",
        "designer_rule": "Train Fleas with supervised / verified targets, keep ONE frozen shared trunk, and use Fleas as lightweight additive laces + entropy gates — never isolated silos.",
        "repo": "https://github.com/Atlas3DSS/monkey-fleas",
    },
    {
        "id": "GR-06",
        "title": "Cross-Era Curvature Breaks Zero-Shot k=64 Bridges (4/11 FLOP)",
        "receipt": "att-3aecfa91",
        "what_broke": "Applying one era's 2.125 KB chart directly across 2,000-year gaps (Bronze Age <-> Modern Print) dropped accuracy to 23.1%-27.6%; 0.8B era routing flatlined at 51.45%.",
        "designer_rule": "Keep per-era / per-domain local charts and average multiple orthogonal witnesses (Kaleidoscope) rather than assuming one flat global chart fits every century.",
        "repo": "https://github.com/Atlas3DSS/platos-kaleidoscope",
    },
]


def fuzz_horizon_depth(n_samples: int, leaf_floor: float = 12.5) -> dict[str, Any]:
    """Exact information-theoretic fuzz horizon from PVFT-FOUR-SPLIT-100K-13LANG-01 (att-9086272b)."""
    n = max(1, int(n_samples))
    d_exact = max(0.0, math.log2(max(1.0, n / leaf_floor)))
    d_safe = int(math.floor(d_exact))
    max_subgroups = 1 << min(d_safe, 16)
    status = "TOO_SPARSE_ECHOES_ONLY" if d_safe < 2 else ("SAFE_LOSSY_PROJECTION" if d_safe <= 6 else "HIGH_RESOLUTION_ATLAS")
    return {
        "n_samples": n,
        "leaf_floor": leaf_floor,
        "d_fuzz_continuous": round(d_exact, 2),
        "d_safe_splits": d_safe,
        "max_reliable_facets": max_subgroups,
        "regime": status,
    }


def entropy_gate_decision(entropy_bits: float, threshold_bits: float = 1.5) -> dict[str, Any]:
    """1-bit 'Know When to Wake Up' Shannon-entropy gate H(P_flea) <= tau (monkey-fleas)."""
    h = max(0.0, float(entropy_bits))
    tau = max(0.1, float(threshold_bits))
    wake = h > tau
    return {
        "entropy_bits": round(h, 3),
        "threshold_bits": round(tau, 3),
        "bit": 1 if wake else 0,
        "action": "WAKE_BIG_MODEL" if wake else "CRUISE_LOCAL_FLEA",
    }


def compare_flat_vs_quotient_tokens(text: str) -> dict[str, Any]:
    """Illustrative zero-dependency comparison of Flat case-duplicated tokens vs L0/L1 Case-Quotient tokens."""
    words = re.findall(r"<[^>]+>|[A-Za-z]+|[0-9]+|[^\sA-Za-z0-9]", text)
    if not words:
        return {"raw_bytes": 0, "flat_unique_types": 0, "quotient_unique_roots": 0, "case_folded_savings_pct": 0.0, "tokens": []}
    flat_types = set(words)
    quot_roots = set()
    items = []
    for w in words[:48]:
        is_tag = w.startswith("<") and w.endswith(">")
        if is_tag:
            root = f"L0_TAG({w[:10]})"
            c_cls = "0 (tag)"
            bits = 0
        elif not any(c.isalpha() for c in w):
            root = w
            c_cls = "0 (non-alpha)"
            bits = 0
        else:
            root = w.lower()
            na = sum(1 for c in w if c.isalpha())
            if w.islower():
                c_cls = "0 (lower)"
            elif w[0].isupper() and w[1:].islower():
                c_cls = "1 (Title)"
            elif w.isupper():
                c_cls = "2 (ALLCAPS)"
            else:
                c_cls = "3 (mixed)"
            bits = 1 if na == 1 else 2
        quot_roots.add(root)
        items.append({"surface": w, "root": root, "case_class": c_cls, "case_bits": bits})
    savings = (1.0 - (len(quot_roots) / max(len(flat_types), 1))) * 100.0
    return {
        "raw_bytes": len(text.encode("utf-8")),
        "token_count": len(words),
        "flat_unique_types": len(flat_types),
        "quotient_unique_roots": len(quot_roots),
        "vocab_dedup_pct": round(savings, 1),
        "sample_tokens": items,
    }
