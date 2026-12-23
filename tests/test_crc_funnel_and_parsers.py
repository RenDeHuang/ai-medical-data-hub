#!/usr/bin/env python3
"""Deterministic unit tests for etl/crc_funnel.py and etl/parsers/ (PR #2)."""
from __future__ import annotations

import tempfile
import unittest
import zipfile
from pathlib import Path

from etl.crc_funnel import CRCSemanticFunnel
from etl.parsers import (
    build_kg_triple,
    deduplicate_kg_triples,
    iter_delimited,
    iter_json_or_jsonl,
    iter_xlsx_records,
    parse_hash_pseudo_json,
    parse_mcm_book_text,
    repair_symptom_ner_row,
    write_kg_tsv,
    zhongjing_to_sft_messages,
)


def _write_minimal_xlsx(path: Path) -> None:
    content_types = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="xml" ContentType="application/xml"/>
</Types>"""
    shared_strings = """<?xml version="1.0" encoding="UTF-8"?>
<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="4" uniqueCount="4">
  <si><t>id</t></si>
  <si><t>diagnosis</t></si>
  <si><t>PA01</t></si>
  <si><t>结肠癌术后湿热蕴结证</t></si>
</sst>"""
    sheet1 = """<?xml version="1.0" encoding="UTF-8"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetData>
    <row r="1">
      <c r="A1" t="s"><v>0</v></c>
      <c r="B1" t="s"><v>1</v></c>
    </row>
    <row r="2">
      <c r="A2" t="s"><v>2</v></c>
      <c r="B2" t="s"><v>3</v></c>
    </row>
  </sheetData>
</worksheet>"""
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("xl/sharedStrings.xml", shared_strings)
        zf.writestr("xl/worksheets/sheet1.xml", sheet1)


class TestCRCSemanticFunnel(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.funnel = CRCSemanticFunnel()

    def test_l1_modern_crc_and_small_intestine_guard(self) -> None:
        m_ok = self.funnel.evaluate("患者乙状结肠癌术后化疗后手脚发麻，诊断气虚血瘀证。")
        self.assertTrue(m_ok.matched)
        self.assertEqual(m_ok.funnel_tier, "L1-Direct-CRC")
        self.assertIn("zh:结肠癌", m_ok.matched_anchors)
        self.assertIn("气虚血瘀证", m_ok.norm_syndromes)
        self.assertIn("oipn", m_ok.ctcae_keys)

        # Duodenal cancer must NOT match bare 肠癌
        m_duod = self.funnel.evaluate("患者十二指肠癌行胰十二指肠切除术。")
        self.assertFalse(m_duod.matched)
        self.assertEqual(m_duod.exclusion_reason, "non_crc_small_intestine_cancer")

    def test_l1_codes_and_cell_lines_and_checksum_guard(self) -> None:
        m_code = self.funnel.evaluate("Phenotype MeSH D015179 (ICD-10 C18.9) tested on HCT116 and SW480.")
        self.assertTrue(m_code.matched)
        self.assertIn("mesh:CRC", m_code.matched_anchors)
        self.assertIn("icd10:C18-C20", m_code.matched_anchors)
        self.assertIn("cell:HCT116", m_code.matched_anchors)
        self.assertIn("cell:SW480", m_code.matched_anchors)

        m_crc32 = self.funnel.evaluate("Verify packet CRC checksum using CRC32 polynomial.")
        self.assertFalse(m_crc32.matched)

    def test_classical_synonyms_and_benign_exclusions(self) -> None:
        m_suogang = self.funnel.evaluate("锁肛痔，肛门内外如竹节锁紧，便粪细而带扁。")
        self.assertTrue(m_suogang.matched)
        self.assertIn("tcm_classic:锁肛痔", m_suogang.matched_anchors)

        m_benign = self.funnel.evaluate("单纯内痔便血，古称脏毒，予槐花散。")
        self.assertFalse(m_benign.matched)
        self.assertIn("benign_anorectal_exclusion", m_benign.exclusion_reason or "")

        m_zangdu_ambig = self.funnel.evaluate("患者脏毒便血三日。")
        self.assertFalse(m_zangdu_ambig.matched)

        m_zangdu_mass = self.funnel.evaluate("脏毒日久不愈，肛门硬块肿块狭窄，形销骨立。")
        self.assertTrue(m_zangdu_mass.matched)
        self.assertIn("tcm_classic:脏毒", m_zangdu_mass.matched_anchors)

    def test_l2_peri_treatment_and_other_primary_exclusion(self) -> None:
        m_l2 = self.funnel.evaluate("行 FOLFOX6 化疗4周期后出现严重周围神经病变，手足麻木遇冷加重。")
        self.assertTrue(m_l2.matched)
        self.assertEqual(m_l2.funnel_tier, "L2-Peri-Treatment-CRC")
        self.assertIn("oipn", m_l2.ctcae_keys)

        m_gastric = self.funnel.evaluate("胃癌术后行奥沙利铂联合卡培他滨化疗出现手足麻木。")
        self.assertFalse(m_gastric.matched)
        self.assertEqual(m_gastric.exclusion_reason, "other_primary_cancer_regimen")

    def test_traditional_chinese_and_spleen_toxic_heat_guard(self) -> None:
        m_tw = self.funnel.evaluate("85歲患者患大腸癌末期，術後化療手足麻木。")
        self.assertTrue(m_tw.matched)
        self.assertIn("zh:大肠癌", m_tw.matched_anchors)

        m_spleen = self.funnel.evaluate("眼内生疮，是因为脾脏毒热，向上熏蒸，使得眼睑内生疮。")
        self.assertFalse(m_spleen.matched)

    def test_provenance_injection(self) -> None:
        m = self.funnel.evaluate("直肠癌术后湿热下注证")
        rec = self.funnel.inject_provenance(
            {"id": "1", "text": "直肠癌术后湿热下注证"},
            source_dataset="cmtmedqa",
            source_id="j100",
            source_license="Apache-2.0",
            match=m,
        )
        self.assertEqual(rec["source_dataset"], "cmtmedqa")
        self.assertEqual(rec["source_id"], "j100")
        self.assertEqual(rec["source_license"], "Apache-2.0")
        self.assertEqual(len(rec["record_sha256"]), 64)


class TestHeterogeneousParsers(unittest.TestCase):
    def test_hash_pseudo_json_and_tongue_pulse_swap_repair(self) -> None:
        raw = (
            '{"main": "便血#腹痛"# "pulse": "舌红苔黄腻"# '
            '"recipe": {"raw": "白头翁 槐花"# "memo": ""# "title": "白头翁汤"}# '
            '"second": ""# "tongue": "脉弦数"# "western": "直肠癌"}'
        )
        parsed = parse_hash_pseudo_json(raw)
        self.assertEqual(parsed["main"], "便血#腹痛")
        repaired = repair_symptom_ner_row(
            {"id": "205", "title": "直肠癌便血案", "final_content": "直肠癌术后便血", "summary": raw},
            row_index=102,
        )
        self.assertEqual(repaired["four_exams"]["tongue"], "舌红苔黄腻")
        self.assertEqual(repaired["four_exams"]["pulse"], "脉弦数")
        self.assertIn("repaired_hash_pseudo_json", repaired["quality_flags"])
        self.assertIn("auto_fixed_tongue_pulse_swap_row_102", repaired["quality_flags"])
        self.assertEqual(repaired["prescription_herbs"], ["白头翁", "槐花"])

    def test_zhongjing_sft_and_mcm_classics_and_xlsx_and_kg(self) -> None:
        sft = zhongjing_to_sft_messages(
            {
                "id": "j42",
                "cate1": "肿瘤科",
                "instruction": "结肠癌术后吃什么中药调理？",
                "input": "",
                "output": "建议健脾益气。",
                "history": [["做完结肠癌手术一个月虚弱", "术后多属气血两虚。"]],
            }
        )
        self.assertEqual(sft["schema"], "sft_messages.v1")
        self.assertEqual(sft["turn_count"], 2)
        self.assertEqual(len(sft["messages"]), 4)

        book_txt = """<篇名>外科正宗
书名：外科正宗
作者：陈实功
朝代：明
年份：公元1617年
<目录>卷之三
<篇名>脏毒论第二十四
内容：锁肛痔，肛门内外如竹节锁紧，形如海蜇，里急后重。
"""
        passages = parse_mcm_book_text(book_txt, "301-外科正宗")
        self.assertEqual(len(passages), 1)
        self.assertEqual(passages[0].author, "陈实功")
        self.assertEqual(passages[0].chapter, "卷之三")
        self.assertEqual(passages[0].section, "脏毒论第二十四")

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            xlsx_p = tdir / "sample.xlsx"
            _write_minimal_xlsx(xlsx_p)
            rows = list(iter_xlsx_records(xlsx_p))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["id"], "PA01")
            self.assertIn("结肠癌", rows[0]["diagnosis"])

            csv_p = tdir / "dup.csv"
            csv_p.write_text("id,name\n1,黄连\nid,name\n2,半枝莲\n", encoding="utf-8")
            c_rows = list(iter_delimited(csv_p))
            self.assertEqual(len(c_rows), 2)

            jl_p = tdir / "items.jsonl"
            jl_p.write_text('{"a": 1}\n{"a": 2}\n', encoding="utf-8")
            self.assertEqual(len(list(iter_json_or_jsonl(jl_p))), 2)

            t1 = build_kg_triple(
                head="黄连",
                head_type="Herb",
                relation="CONTAINS_INGREDIENT",
                tail="Berberine",
                tail_type="Compound",
                evidence="Inhibits HCT116 proliferation",
                source="cancerhsp-v1-3",
                source_id="HSP_001",
                source_license="Academic-Open",
            )
            deduped = deduplicate_kg_triples([t1, dict(t1)], id_prefix="crc_pharm")
            self.assertEqual(len(deduped), 1)
            out_tsv = tdir / "kg.tsv"
            self.assertEqual(write_kg_tsv(deduped, out_tsv), 1)


if __name__ == "__main__":
    unittest.main()
