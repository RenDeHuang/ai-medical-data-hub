#!/usr/bin/env python3
"""Unit tests for Phase 3 (PR #6) HuggingFace Open-CRC-TCM exporter & hf-mirror routing."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from etl.export_hf_dataset import export_open_crc_tcm
from interfaces.cli import _extract_hf_repo_id, _resolve_hf_endpoint_host


class TestHFCloudSync(unittest.TestCase):
    def test_hf_endpoint_and_repo_id_extraction(self) -> None:
        scheme_cn, host_cn = _resolve_hf_endpoint_host("cn")
        scheme_gl, host_gl = _resolve_hf_endpoint_host("global")
        self.assertEqual(scheme_cn, "https")
        self.assertEqual(host_cn, "hf-mirror.com")
        self.assertEqual(scheme_gl, "https")
        self.assertEqual(host_gl, "huggingface.co")
        self.assertEqual(
            _extract_hf_repo_id(f"{scheme_cn}://{host_cn}/datasets/TechTCM/TCMQA"),
            "TechTCM/TCMQA",
        )

    def test_export_open_crc_tcm_bundle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "Open-CRC-TCM"
            res = export_open_crc_tcm(out_dir, pharma_lake=None, prefer_parquet=False)
            self.assertGreaterEqual(res["configs_exported"], 13)
            self.assertTrue((out_dir / "README.md").exists())
            self.assertTrue((out_dir / "LICENSE_DATA.md").exists())
            self.assertTrue((out_dir / "SHA256SUMS.txt").exists())
            card = (out_dir / "README.md").read_text(encoding="utf-8")
            self.assertIn("configs:", card)
            self.assertIn("config_name: clinical_cases", card)
            self.assertIn("config_name: pharmacology_kg", card)
            self.assertIn("config_name: exam_bench", card)


if __name__ == "__main__":
    unittest.main()
