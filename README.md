# Plato's Marketplace — Global 92 KB Voices & 4–8 Bit UI/UX Primitives

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE).
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Built on 8 pre-1925 global public-domain authors across Africa, China, Japan, India, the Middle East, Brazil, the Philippines, and Russia, frozen `Qwen3.5-4B`, and `Qwen3-TTS-12Hz-1.7B-VoiceDesign`.

## 1. Wins Up Front — Press Play & Remix

Zero-install UI/UX playground ([docs/index.html](docs/index.html)) for designers and builders:

- **Global Plato's Lace Studio (`NO_MASK`, `92.03 KB` INT4):** 8 global voices + 4 cross-continental 50/50 Dual-Laces (`184 KB`, zero retraining) reacting to Dec 14–20, 2026 news with zero system-prompt cosplay, plus live **Popped vs Lifted** token chips.
- **5 Playable 4–8 Bit Primitives:** 2-bit TLPQ dial (`66/92/144 KB`), 1-bit entropy wake-up meter (`-31%` big-model calls), fuzz-horizon meter (`d <= log2(N/12.5)`), Flat vs Quotient tokenizer diff, and `2.125 KB` cross-model teleport (`97.92%`) + `0.0%`-flip `ExecVL` Verified Ledger toggle.
- **Product boundary:** Supports a consenting **Personal Diary Inner Voice** (lossy lace + exact n-gram + Verified Ledger) — never marketed as a "digital twin."

## 2. Losses in the Middle — Verified Product Guardrails

Six live-silicon fail tests shipped as builder guardrails: `0/12` naive global collar (`att-cd293667`), fuzz horizon `d <= log2(N/12.5)` (`>=3.5%` minimum fuzz; ancient figures are echoes, `att-9086272b`), short-corpus overfit (`att-998711ef`), tokenizer `K1`/`+5.0%` decode trade-off, `REINFORCE-K` `0/3` FLOP on 28 KB fleas (`att-dae0adc1`), and `4/11` cross-era curvature breaks (`att-3aecfa91`).

## 3. The Attic — Run, Verify, & Break It

Python `3.10+`, CPU-only, zero third-party packages:

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
python3 -B -m platos_marketplace.cli audit
python3 -B -m platos_marketplace.cli serve --port 8798
```

Hard-math backing repos: [gutenbergs-slide-deck](https://github.com/Atlas3DSS/gutenbergs-slide-deck) · [platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope) · [gutenbergs-manifold](https://github.com/Atlas3DSS/gutenbergs-manifold) · [monkey-fleas](https://github.com/Atlas3DSS/monkey-fleas) · [quotient-manifold-bridges](https://github.com/Atlas3DSS/quotient-manifold-bridges) · [frm-experiment-viewer](https://github.com/Atlas3DSS/frm-experiment-viewer). `certifies_zero_unknowns: false`.
