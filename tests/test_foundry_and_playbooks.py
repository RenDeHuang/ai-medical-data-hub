#!/usr/bin/env python3
"""Unit tests for Phase 4 (PR #8) SOP-02 feedback fixes & med-autoscience Foundry adapter."""
from __future__ import annotations

import unittest

from interfaces.foundry_adapter import build_study_evidence_bundle


class TestFoundryAndPlaybooks(unittest.TestCase):
    def test_oipn_study_bundle_enforces_trap013_and_excludes_tier_d(self) -> None:
        b = build_study_evidence_bundle(
            "结直肠癌 奥沙利铂 周围神经毒性 OIPN 中药熏洗与内服随访智能体",
            study_id="test-oipn",
        )
        self.assertEqual(b["domain_id"], "medautoscience")
        self.assertEqual(b["item_id"], "medautoscience:study:test-oipn")
        self.assertTrue(all(r["hosting_tier"] != "Tier-D-BrokenOrDemo" for r in b["curated_resources"]))
        trap_ids = {t["trap_id"] for t in b["enforced_traps"]}
        self.assertIn("TRAP-001", trap_ids)
        self.assertIn("TRAP-013", trap_ids)
        self.assertEqual(b["live_l0_sqlite_baseline"]["materialized_table_counts"]["crc_clinical_cases"], 292)

    def test_pmmr_microbiome_bundle_matches_keywords_and_trap014(self) -> None:
        b = build_study_evidence_bundle(
            "pMMR MSS 结直肠癌 葛根芩连汤 肠道菌群 具核梭杆菌 丁酸盐 PD-1 免疫增敏",
            study_id="test-pmmr-io",
        )
        pb_ids = [p["id"] for p in b["matched_playbooks"]]
        self.assertIn("crc_pharmacology_microbiome_mechanism", pb_ids)
        self.assertNotIn("npact", [r["id"] for r in b["curated_resources"]])
        trap_ids = {t["trap_id"] for t in b["enforced_traps"]}
        self.assertIn("TRAP-014", trap_ids)
        self.assertGreater(b["live_l0_sqlite_baseline"]["materialized_table_counts"]["crc_pharmacology_kg"], 15000)


if __name__ == "__main__":
    unittest.main()
