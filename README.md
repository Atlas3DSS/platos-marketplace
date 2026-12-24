# Plato's Marketplace — Global 92 KB Voices & 4–8 Bit UI/UX Primitives

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE).
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Built on 8 pre-1925 global public-domain authors across Africa, China, Japan, India, the Middle East, Brazil, the Philippines, and Russia, frozen `Qwen3.5-4B`, and `Qwen3-TTS-12Hz-1.7B-VoiceDesign`.

## 1. Wins Up Front — Press Play & Remix

Zero-install UI/UX playground ([docs/index.html](docs/index.html)) for designers and builders:

- **Global Plato's Lace Studio (`NO_MASK`, `92.03 KB` INT4):** 8 global voices + 4 cross-continental 50/50 Dual-Laces (`184 KB`, zero retraining) reacting to Dec 14–20, 2026 news with zero system-prompt cosplay, plus live **Popped vs Lifted** token chips.
- **5 Playable 4–8 Bit Primitives:** 2-bit TLPQ dial (`66/92/144 KB`), 1-bit entropy wake-up meter (`-31.4%` big-model calls on `enwik8` at `tau=1.5` bits; token-chip stream in `docs/index.html` / `docs/app.js` uses explicitly labeled synthetic/illustrative demo entropies), empirical finite-sample fuzz-horizon meter (`d <= log2(N/12.5)`, observed leaf floor `~12–15` samples), Flat vs Quotient tokenizer diff, and `2.125 KB` cross-model teleport (`97.92%`, `141/144`) + `0.0%`-flip `ExecVL` Verified Ledger toggle.
- **Product boundary:** Supports a consenting **Personal Diary Inner Voice** (lossy lace + exact n-gram + Verified Ledger) — never marketed as a "digital twin."
- **Active Intervention Policy (`<=4B`, `Toggle-OFF=0.0`):** Active weight/Flea training under current PVF-World safety policy is scoped strictly `<=4B` (`>=27B` frozen) with exact `Toggle-OFF=0.0` reversibility (`alpha=0`). Any reference to `Qwen2.5-7B` (`att-7faaebf2`) is archived historical prior evidence only, not a recommended active training target.

## 2. Hardware, Compute & Runtime Costs

- **TLPQ Rank-Knee Dials (`66.02 / 92.03 / 144.06 KB`, `fit_s = 9.47 / 9.21 / 9.25 s`, `att-998711ef` / `att-4dafad4d`):** Measured on `Tesla V100-PCIE-32GB` (`32 GiB` VRAM, SM70, `torch.float16`, `cudnn` disabled) over frozen `Qwen/Qwen3.5-4B` (`~8.0 GB` nominal FP16 weights), last 8 attention `o_proj` layers, INT4 grouped symmetric weights, `batch_size=1`, `max_length=224`, `steps=36` AdamW (`lr=2.5e-3`, `wd=0.01`, study `elapsed_s=551.8 s`; regularized GR-03 setting: `<=20–28` steps, `lr=1.0e-3..1.2e-3`, `wd=0.05`). Peak GPU VRAM and host RAM were not logged in the original run.
- **Marketplace Voice Generation & TTS (`docs/marketplace_data.json`, 31 MP3 clips):** Text reactions generated on frozen `Qwen/Qwen3.5-4B` across `2x Tesla V100-PCIE-32GB` shards (`alpha_gen=1.35`; per-voice lace `fit_s` recorded in `docs/marketplace_data.json`, e.g., `6.58 s` for Equiano). Audio clips synthesized via `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` (`torch.float32`, `Tesla V100-PCIE-32GB`, seed `20261220`, `libmp3lame -qscale:a 5`). Aggregate base-model decode wall time, per-clip TTS synthesis wall time, and peak VRAM/RAM were not persisted in `docs/marketplace_data.json`.
- **1-Bit Entropy Wake-Up Gate (`-31.4%` big-model calls at `tau=1.5` bits, `monkey-fleas`):** Measured on `NVIDIA GeForce RTX 3090` (`24 GiB` VRAM), matched `3,600`-step control over `65,536` held-out `enwik8` bytes (`study elapsed_s=68.22 s`), gating a `2.07M`-param (`1.16 MB` INT4+zlib) trunk with a `380K`-param (`223 KB` INT4+zlib) Flea (`31.4%` solo, `68.6%` wake, `+0.015462 bpb`; single-core CPU AVX2 INT8 reference `~7 us/step`; peak VRAM/RAM not logged in original run). In `docs/app.js`, `tau=2.5` is extrapolated and the interactive token-chip stream is synthetic/illustrative.
- **`2.125 KB` Cross-Model Teleport (`97.92%` = `141/144`, `att-6ff712f3`):** Measured on `Tesla V100-PCIE-32GB` (`elapsed_s=199.41 s`; peak VRAM/RAM not logged), `k=64` INT4 Procrustes core calibrated on 15 disjoint authors and evaluated zero-shot across 12 unseen authors x 12 directed model pairs (`2/3 PASS`: `LT1` PASS, `LT2` PASS, `LT3` INT4-lossless FLOP).

## 3. Losses in the Middle — Verified Product Guardrails

Six live-silicon fail tests shipped as builder guardrails: `0/12` naive global collar (`att-cd293667`), fuzz horizon `d <= log2(N/12.5)` (`>=3.5%` minimum fuzz; ancient figures are echoes, `att-9086272b`), short-corpus overfit (`att-998711ef`), tokenizer `K1`/`+5.0%` decode trade-off, `REINFORCE-K` `0/3` FLOP on 28 KB fleas (`att-dae0adc1`), and `4/11` cross-era curvature breaks (`att-3aecfa91`).

## 4. The Attic — Run, Verify, & Break It

Python `3.10+`, CPU-only, zero third-party packages:

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
python3 -B -m platos_marketplace.cli audit
python3 -B -m platos_marketplace.cli serve --port 8798
```

Hard-math backing repos: [gutenbergs-slide-deck](https://github.com/Atlas3DSS/gutenbergs-slide-deck) · [platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope) · [gutenbergs-manifold](https://github.com/Atlas3DSS/gutenbergs-manifold) · [monkey-fleas](https://github.com/Atlas3DSS/monkey-fleas) · [quotient-manifold-bridges](https://github.com/Atlas3DSS/quotient-manifold-bridges) · [frm-experiment-viewer](https://github.com/Atlas3DSS/frm-experiment-viewer). `certifies_zero_unknowns: false`.
