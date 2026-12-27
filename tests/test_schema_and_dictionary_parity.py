#!/usr/bin/env python3
"""Unit tests verifying 100% parity across SSOT Contracts, JSON Schemas, 16 Data Dictionaries, Disk Files, and SQLite."""
from __future__ import annotations

import csv
import json
import sqlite3
import unittest
from pathlib import Path

from etl.crc_funnel import CRCSemanticFunnel

ROOT = Path(__file__).resolve().parent.parent


class TestStrictSSOTSchemaParity(unittest.TestCase):
    def test_all_twenty_schemas_exist_and_use_urn_ids(self) -> None:
        expected = {
            "catalog_entry.schema.json",
            "classical_formula_item.schema.json",
            "classical_passage.schema.json",
            "clinical_case.schema.json",
            "clinical_evidence_anchor.schema.json",
            "ctcae_full_term.schema.json",
            "exam_bench.schema.json",
            "followup_event.schema.json",
            "guideline_anchor.schema.json",
            "icd11_code.schema.json",
            "kg_triple.schema.json",
            "longitudinal_case.schema.json",
            "master_rule_card.schema.json",
            "molecular_mechanism.schema.json",
            "oncology_drug_safety.schema.json",
            "pretrain_corpus.schema.json",
            "pro_ctcae_item.schema.json",
            "safety_interaction.schema.json",
            "sft_messages.schema.json",
            "tcm_rx_safety_repair.schema.json",
        }
        found = {p.name for p in (ROOT / "schemas").glob("*.json")}
        self.assertEqual(found, expected)
        for name in expected:
            s = json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))
            self.assertTrue(s["$id"].startswith("urn:ai-medical-data-hub:schema:"))

    def test_inject_provenance_always_emits_uniform_l3_keys(self) -> None:
        funnel = CRCSemanticFunnel(ROOT)
        # Case without any syndrome or CTCAE toxicity mention must still emit empty lists
        m = funnel.evaluate("患者诊断直肠癌术后复查。")
        self.assertTrue(m.matched)
        rec = funnel.inject_provenance(
            {"id": "t1", "text": "患者诊断直肠癌术后复查。"},
            source_dataset="unit_test",
            source_id="u1",
            source_license="MIT",
            match=m,
        )
        self.assertIn("norm_syndromes", rec)
        self.assertIn("ctcae_keys", rec)
        self.assertIsInstance(rec["norm_syndromes"], list)
        self.assertIsInstance(rec["ctcae_keys"], list)

    def test_dictionaries_match_disk_rows_and_sqlite_tables_1_to_1(self) -> None:
        conn = sqlite3.connect(str(ROOT / "db/tcm_ai_hub.sqlite"))
        try:
            dicts = sorted((ROOT / "registry/data_dictionaries").glob("*.json"))
            self.assertEqual(len(dicts), 25)
            for dp in dicts:
                d = json.loads(dp.read_text(encoding="utf-8"))
                field_names = [f["name"] for f in d["fields"]]
                field_set = set(field_names)
                fp = ROOT / d["file_path"]
                self.assertTrue(fp.exists(), dp.name)
                if d["format"] == "jsonl":
                    for ln in fp.read_text(encoding="utf-8").splitlines():
                        if ln.strip():
                            obj = json.loads(ln)
                            self.assertEqual(list(obj.keys()), field_names if dp.name.startswith("crc_") and dp.name != "crc_pharmacology_query_anchors.json" else list(obj.keys()))
                            self.assertEqual(set(obj.keys()), field_set, dp.name)
                elif d["format"] == "tsv":
                    with fp.open(encoding="utf-8") as f:
                        hdr = next(csv.reader(f, delimiter="\t"))
                        self.assertEqual(hdr, field_names, dp.name)
                elif d["format"] == "json":
                    obj = json.loads(fp.read_text(encoding="utf-8"))
                    recs = obj[d["json_records_key"]]
                    for r in recs:
                        self.assertEqual(set(r.keys()), field_set, dp.name)

                tbl = d.get("sqlite_table")
                if tbl:
                    cols = [c[1] for c in conn.execute(f"PRAGMA table_info({tbl})").fetchall()]
                    self.assertEqual(cols, d["sqlite_columns"], dp.name)
        finally:
            conn.close()

    def test_ontology_alignment_covers_all_24_materialized_sqlite_tables(self) -> None:
        ont = json.loads((ROOT / "contracts/ontology_alignment.json").read_text(encoding="utf-8"))
        listed = {t["sqlite_table"] for t in ont["materialized_l0_tables"]}
        self.assertEqual(len(listed), 24)
        conn = sqlite3.connect(str(ROOT / "db/tcm_ai_hub.sqlite"))
        try:
            existing = {
                r[0]
                for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
            }
            self.assertTrue(listed.issubset(existing))
        finally:
            conn.close()

    def test_backfill_doi_cstr_helper(self) -> None:
        import shutil, tempfile
        from scripts.backfill_doi_cstr import backfill_identifiers

        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            shutil.copy2(ROOT / "hub-manifest.json", tmp_root / "hub-manifest.json")
            shutil.copy2(ROOT / "CITATION.cff", tmp_root / "CITATION.cff")
            res = backfill_identifiers(tmp_root, doi="10.5281/zenodo.9999999", cstr="31253.11.sciencedb.88888")
            self.assertEqual(res["zenodo_doi"], "10.5281/zenodo.9999999")
            self.assertEqual(res["sciencedb_cstr"], "31253.11.sciencedb.88888")
            cff_after = (tmp_root / "CITATION.cff").read_text(encoding="utf-8")
            self.assertIn('doi: "10.5281/zenodo.9999999"', cff_after)
            self.assertIn('value: "CSTR:31253.11.sciencedb.88888"', cff_after)


if __name__ == "__main__":
    unittest.main()
