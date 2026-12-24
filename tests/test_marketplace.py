"""Pure-stdlib offline verification suite for Atlas3DSS/platos-marketplace."""

from __future__ import annotations

import json
import pathlib
import unittest

from platos_marketplace import (
    GUARDRAILS,
    HARDWARE_AND_COST_SPECS,
    TLPQ_DIALS,
    compare_flat_vs_quotient_tokens,
    entropy_gate_decision,
    fuzz_horizon_depth,
)

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestPlatosMarketplace(unittest.TestCase):
    def test_tlpq_dials_monotonic_size(self) -> None:
        self.assertLess(TLPQ_DIALS["POCKET_R1"]["size_kb"], TLPQ_DIALS["BALANCED_KNEE_R2"]["size_kb"])
        self.assertLess(TLPQ_DIALS["BALANCED_KNEE_R2"]["size_kb"], TLPQ_DIALS["HIGH_FIDELITY_R4"]["size_kb"])

    def test_fuzz_horizon_regimes(self) -> None:
        echoes = fuzz_horizon_depth(20)
        self.assertEqual(echoes["regime"], "TOO_SPARSE_ECHOES_ONLY")
        diary = fuzz_horizon_depth(400)
        self.assertEqual(diary["regime"], "SAFE_LOSSY_PROJECTION")
        self.assertEqual(diary["d_safe_splits"], 5)

    def test_entropy_gate_1bit(self) -> None:
        self.assertEqual(entropy_gate_decision(0.4, 1.5)["bit"], 0)
        self.assertEqual(entropy_gate_decision(2.2, 1.5)["bit"], 1)

    def test_quotient_tokenizer_dedups_case_and_tags(self) -> None:
        res = compare_flat_vs_quotient_tokens("<page> The ocean and the OCEAN </page>")
        self.assertLess(res["quotient_unique_roots"], res["flat_unique_types"])
        self.assertGreater(res["vocab_dedup_pct"], 0.0)

    def test_guardrails_nonempty_and_cited(self) -> None:
        self.assertGreaterEqual(len(GUARDRAILS), 6)
        for gr in GUARDRAILS:
            self.assertTrue(gr["receipt"].startswith("att-"))
            self.assertTrue(gr["repo"].startswith("https://github.com/Atlas3DSS/"))

    def test_marketplace_data_and_real_audio_clips_exist(self) -> None:
        data_p = ROOT / "docs" / "marketplace_data.json"
        self.assertTrue(data_p.exists(), "docs/marketplace_data.json missing")
        data = json.loads(data_p.read_text(encoding="utf-8"))
        self.assertEqual(data["contract"], "NO_MASK_PLATOS_LACE_NORM_CONSERVED_INT4")
        self.assertEqual(len(data["stories"]), 3)
        self.assertEqual(len(data["voices"]), 8)
        self.assertEqual(len(data["blends"]), 4)
        self.assertFalse(data["certifies_zero_unknowns"])
        regions = {v["region"] for v in data["voices"]}
        self.assertGreaterEqual(len(regions), 6, "Must span global regions, not just Western")
        for v in data["voices"]:
            self.assertAlmostEqual(v["lace_kb"], 92.03, places=1)
            self.assertGreater(v["own_nll_gain"], 0.0)
            self.assertTrue(len(v["pop_and_lift"]["popped_tokens"]) >= 1)
            for st in data["stories"]:
                rx = v["reactions"][st["id"]]
                self.assertNotIn("<think>", rx)
                self.assertGreater(len(rx), 20)
        clips = data.get("audio_clips", [])
        self.assertGreaterEqual(len(clips), 13)
        for cl in clips:
            mp3 = ROOT / "docs" / cl["audio_relpath"]
            self.assertTrue(mp3.exists(), f"Missing audio clip: {mp3}")
            self.assertGreater(mp3.stat().st_size, 2000, f"Empty/corrupt audio clip: {mp3}")

    def test_no_private_local_paths_in_docs_or_code(self) -> None:
        for rel in ("README.md", "ACKNOWLEDGEMENTS.md", "docs/index.html", "docs/app.js", "docs/marketplace_data.json"):
            txt = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotIn("/home/orwel", txt, f"Local path leaked in {rel}")
            self.assertNotIn("/mnt/", txt, f"Mount path leaked in {rel}")

    def test_pvf_compliance_metadata_and_synthetic_demo_label(self) -> None:
        for dial in TLPQ_DIALS.values():
            self.assertEqual(dial["gpu"], "Tesla V100-PCIE-32GB")
            self.assertIn("train_steps", dial)
        for key in ("tlpq_dials", "marketplace_generation_and_tts", "enwik8_entropy_gate", "cross_model_teleport"):
            self.assertIn(key, HARDWARE_AND_COST_SPECS)
        gr03 = next(g for g in GUARDRAILS if g["id"] == "GR-03")
        self.assertIn("<=4B", gr03["designer_rule"])
        self.assertIn("Toggle-OFF=0.0", gr03["designer_rule"])
        app_js = (ROOT / "docs" / "app.js").read_text(encoding="utf-8")
        self.assertIn("GATE_SAMPLE_TOKENS_SYNTHETIC_DEMO", app_js)
        self.assertIn("Synthetic/illustrative demo entropies", app_js)


if __name__ == "__main__":
    unittest.main()
