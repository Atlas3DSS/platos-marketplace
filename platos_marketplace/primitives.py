"""Pure-stdlib 4-8 bit primitive math powering Plato's Marketplace demos and offline verification."""

from __future__ import annotations

import math
import re
from typing import Any


# Measured Qwen3.5-4B TLPQ rank-knee preset dials (PVFT-GUTENBERGS-SLIDE-DECK-27GLOBAL-01, att-998711ef / att-4dafad4d)
# Hardware: Tesla V100-PCIE-32GB (32 GiB VRAM, SM70, torch.float16, cudnn disabled); frozen Qwen/Qwen3.5-4B (~8.0 GB FP16 weights).
# Settings: last 8 attention o_proj layers, INT4 grouped symmetric weights, batch_size=1, max_length=224, steps=36 AdamW (lr=2.5e-3, wd=0.01), study elapsed_s=551.8s.
# Peak GPU VRAM and host RAM were not logged in the original V100 sweep.
TLPQ_DIALS: dict[str, dict[str, Any]] = {
    "POCKET_R1": {
        "rank": 1,
        "bits_dial": "00",
        "size_kb": 66.02,
        "fit_s": 9.47,
        "mean_nll_gain": 0.03182,
        "gpu": "Tesla V100-PCIE-32GB",
        "dtype": "torch.float16",
        "batch_size": 1,
        "max_length": 224,
        "train_steps": 36,
        "base_weights_gb_nominal": 8.0,
        "peak_vram_gb": "not_logged_in_original_run",
        "peak_host_ram_gb": "not_logged_in_original_run",
        "use_case": "Ultra-light mobile / WebAssembly / IoT voice pack",
    },
    "BALANCED_KNEE_R2": {
        "rank": 2,
        "bits_dial": "01",
        "size_kb": 92.03,
        "fit_s": 9.21,
        "mean_nll_gain": 0.04440,
        "gpu": "Tesla V100-PCIE-32GB",
        "dtype": "torch.float16",
        "batch_size": 1,
        "max_length": 224,
        "train_steps": 36,
        "base_weights_gb_nominal": 8.0,
        "peak_vram_gb": "not_logged_in_original_run",
        "peak_host_ram_gb": "not_logged_in_original_run",
        "use_case": "Default sweet spot: 36/36 diagonal wins across 3 labs (active policy <=4B), smaller than 1 JPEG",
    },
    "HIGH_FIDELITY_R4": {
        "rank": 4,
        "bits_dial": "10",
        "size_kb": 144.06,
        "fit_s": 9.25,
        "mean_nll_gain": 0.07249,
        "gpu": "Tesla V100-PCIE-32GB",
        "dtype": "torch.float16",
        "batch_size": 1,
        "max_length": 224,
        "train_steps": 36,
        "base_weights_gb_nominal": 8.0,
        "peak_vram_gb": "not_logged_in_original_run",
        "peak_host_ram_gb": "not_logged_in_original_run",
        "use_case": "Studio narration, dense author cadences, long-form character cartridges",
    },
}

# Explicit hardware, footprint, and wall-time provenance for headline claims (C3 stratified layer cost)
HARDWARE_AND_COST_SPECS: dict[str, dict[str, Any]] = {
    "tlpq_dials": {
        "study_id": "PVFT-GUTENBERGS-SLIDE-DECK-27GLOBAL-01",
        "receipts": ["att-998711ef", "att-4dafad4d"],
        "gpu": "Tesla V100-PCIE-32GB",
        "dtype": "torch.float16",
        "base_model": "Qwen/Qwen3.5-4B",
        "base_weights_gb_nominal": 8.0,
        "target_layers": "last 8 attention o_proj",
        "batch_size": 1,
        "max_length": 224,
        "sweep_steps": 36,
        "sweep_optimizer": "AdamW(lr=2.5e-3, wd=0.01)",
        "regularized_rule": "<=20-28 steps, lr=1.0e-3..1.2e-3, wd=0.05, spherical norm conservation, <=4B active cap, Toggle-OFF=0.0",
        "study_elapsed_s": 551.8,
        "peak_vram_gb": "not_logged_in_original_run",
        "peak_host_ram_gb": "not_logged_in_original_run",
    },
    "marketplace_generation_and_tts": {
        "text_model": "Qwen/Qwen3.5-4B",
        "text_gpu_shards": ["Tesla V100-PCIE-32GB", "Tesla V100-PCIE-32GB"],
        "alpha_gen": 1.35,
        "tts_model": "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",
        "tts_gpu": "Tesla V100-PCIE-32GB",
        "tts_dtype": "torch.float32",
        "tts_seed": 20261220,
        "tts_codec": "libmp3lame -qscale:a 5 (31 clips)",
        "base_decode_and_tts_wall_s": "per-voice lace fit_s recorded in docs/marketplace_data.json (e.g., 6.58s Equiano); aggregate decode/TTS wall time and peak VRAM/RAM not persisted in marketplace_data.json",
    },
    "enwik8_entropy_gate": {
        "source_repo": "https://github.com/Atlas3DSS/monkey-fleas",
        "gpu": "NVIDIA GeForce RTX 3090 (24 GiB VRAM)",
        "cpu_reference": "single-core AVX2 INT8 (~7 us/step for 380K Flea)",
        "dataset": "enwik8 (65,536 held-out bytes, matched 3,600-step control)",
        "flea_model": "380K params (223 KB INT4+zlib)",
        "trunk_model": "2.07M params (1.16 MB INT4+zlib)",
        "tau_1p5_solo_pct": 31.4,
        "tau_1p5_wake_pct": 68.6,
        "tau_1p5_delta_bpb": 0.015462,
        "study_elapsed_s": 68.22,
        "peak_vram_gb": "not_logged_in_original_run",
        "peak_host_ram_gb": "not_logged_in_original_run",
        "note": "docs/app.js GATE_SAMPLE_TOKENS are synthetic/illustrative demo entropies; GATE_TABLE tau=2.5 is extrapolated.",
    },
    "cross_model_teleport": {
        "study_id": "PVFT-LOCAL-TANGENT-BULLION-TELEPORT-01",
        "receipt": "att-6ff712f3",
        "gpu": "Tesla V100-PCIE-32GB",
        "core_int4_kb": 2.125,
        "tangent_k": 64,
        "zeroshot_acc_pct": 97.92,
        "zeroshot_hits": "141/144 (12 directed pairs x 12 unseen authors)",
        "study_elapsed_s": 199.41,
        "verdict_summary": "2/3 PASS (LT1 PASS, LT2 PASS, LT3 INT4-lossless FLOP)",
        "peak_vram_gb": "not_logged_in_original_run",
        "peak_host_ram_gb": "not_logged_in_original_run",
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
        "designer_rule": "Lock active weight/Flea training to <=4B base models under PVF-World safety policy (>=27B frozen) with Toggle-OFF=0.0 reversibility, <=20-28 regularized steps (lr=1.0e-3..1.2e-3, wd=0.05), and spherical norm conservation -> 36/36 diagonal wins across Qwen3.5-4B, Llama-3-3B, and historical prior Qwen2.5-7B evidence (att-7faaebf2; Qwen2.5-7B cited strictly as archived prior evidence, not an active training target).",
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
    """Empirical finite-sample fuzz-horizon estimate (leaf_floor=12.5, observed range ~12-15 samples) from PVFT-FOUR-SPLIT-100K-13LANG-01 (att-9086272b)."""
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
