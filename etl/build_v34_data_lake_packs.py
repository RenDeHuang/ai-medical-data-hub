#!/usr/bin/env python3
"""build_v34_data_lake_packs.py — Deterministic Materializer for TCM-CRC AI Data Hub v3.4.0.

Compiles 7 high-value, license-clean Pan-TCM / Pan-Oncology / CRC datasets from the
103-module Open Data Lake (Google Drive Mirror: TCM_CRC_Agent_Data_Lake) into strict
SSOT-compliant repo packs, data dictionaries, catalog contracts, and SHA-256 manifest:

  1. clinical_standards/nci_pro_ctcae_zh_cn.jsonl          (pro_ctcae_item.v1, 124 rows)
  2. clinical_standards/nci_ctcae_v5_v6_full.jsonl         (ctcae_full_term.v1, 897 rows)
  3. clinical_standards/tcm_rx_safety_repair_rules.jsonl   (tcm_rx_safety_repair.v1, 342 rows)
  4. classics_rag/classical_formulas_174.jsonl             (classical_formula_item.v1, 1,249 rows)
  5. clinical_standards/who_icd11_tm1_oncology.jsonl       (icd11_code.v1, 510 rows)
  6. clinical_standards/oncology_drug_safety_pgx.jsonl     (oncology_drug_safety.v1, 1,310 rows)
  7. clinical_cases/crc_clinical_evidence_anchors.jsonl    (clinical_evidence_anchor.v1, 303 rows; 0 eval30 leakage)

Also upgrades `174` and `who-icd-11-26-tm1-tm2` in-place to Tier-A-InRepo, registers the
5 new Tier-A-InRepo entries and 18 new Tier-B-OpenDownload Data Lake entries in
`registry/catalog_tcm_crc.jsonl`, and rebuilds `db/packs/crc-tcm/MANIFEST.sha256`.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
from typing import Any, Dict, List

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
PACK_DIR = ROOT / "db" / "packs" / "crc-tcm"
STD_DIR = PACK_DIR / "clinical_standards"
CLASSICS_DIR = PACK_DIR / "classics_rag"
CASES_DIR = PACK_DIR / "clinical_cases"
DICT_DIR = ROOT / "registry" / "data_dictionaries"
CATALOG_PATH = ROOT / "registry" / "catalog_tcm_crc.jsonl"
GDRIVE_MIRROR = "https://drive.google.com/drive/folders/1zuSNMdIaWo5xNjex_cgmKoZgIj--WJi_"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _clean(val: Any, max_len: int = 0) -> str:
    if val is None:
        return ""
    if isinstance(val, float) and val.is_integer():
        s = str(int(val))
    else:
        s = str(val)
    s = " ".join(s.replace("\r", " ").replace("\n", " ").split()).strip()
    if max_len > 0 and len(s) > max_len:
        return s[: max_len - 3].rstrip() + "..."
    return s


def _read_csv(path: Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def _write_jsonl_and_dict(
    rows: List[Dict[str, Any]],
    out_jsonl: Path,
    out_dict: Path,
    meta: Dict[str, Any],
) -> int:
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    field_order = [f["name"] for f in meta["fields"]]
    ordered_rows: List[Dict[str, Any]] = []
    for r in rows:
        ordered_rows.append({k: r[k] for k in field_order})
    out_jsonl.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in ordered_rows) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    meta = dict(meta)
    meta["row_count"] = len(ordered_rows)
    meta["sha256"] = _sha256(out_jsonl)
    meta["sample_record"] = ordered_rows[0] if ordered_rows else {}
    out_dict.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return len(ordered_rows)


# ---------------------------------------------------------------------------
# 1. NCI PRO-CTCAE v1.0 Simplified Chinese (124 patient follow-up questions)
# ---------------------------------------------------------------------------
def build_pro_ctcae(lake: Path) -> List[Dict[str, Any]]:
    base = lake / "03_safety_pharmacopoeia_and_molecular" / "nci_pro_ctcae_v1_official"
    full = json.loads((base / "pro_ctcae_zh_cn_structured.json").read_text(encoding="utf-8"))
    crc = json.loads((base / "crc_core_followup_pro_ctcae_zh_cn.json").read_text(encoding="utf-8"))
    crc_item_nums = {int(it["item_number"]) for it in crc["items"]}
    valid_attrs = {"frequency", "severity", "interference", "amount", "presence", "other"}

    rows: List[Dict[str, Any]] = []
    for it in full["items"]:
        num = int(it["item_number"])
        for q in it["questions"]:
            sub_id = _clean(q.get("sub_id")) or "a"
            attr = _clean(q.get("attribute_type")).lower()
            if attr not in valid_attrs:
                attr = "other"
            rows.append({
                "schema": "pro_ctcae_item.v1",
                "pro_item_id": f"PROCTCAE-ZH-{num:03d}-{sub_id}",
                "item_number": num,
                "symptom_term_en": _clean(it.get("symptom_term_en")),
                "symptom_term_zh": _clean(it.get("symptom_term_zh")),
                "sub_id": sub_id,
                "attribute_type": attr,
                "question_zh": _clean(q.get("question_zh")),
                "options_zh": [_clean(x) for x in (q.get("options_zh") or [])],
                "is_crc_core": num in crc_item_nums,
                "source_version": _clean(full.get("source")) or "NCI PRO-CTCAE v1.0 Simplified Chinese (2025-02-24)",
                "license": "Public Domain (US NCI)",
            })
    return rows


# ---------------------------------------------------------------------------
# 2. NCI CTCAE v5.0 & v6.0 Full Oncology Toxicity Terminology (897 merged terms)
# ---------------------------------------------------------------------------
def build_ctcae_v5_v6(lake: Path) -> List[Dict[str, Any]]:
    base = lake / "03_safety_pharmacopoeia_and_molecular" / "nci_ctcae_v5_v6_official"
    v5_rows = _read_csv(base / "ctcae_v5_0_clean_all.csv")
    v6_rows = _read_csv(base / "ctcae_v6_0_clean_all.csv")
    crc_rows = _read_csv(base / "ctcae_v5_v6_crc_core_crosswalk.csv")
    crc_terms = {_clean(r["ctcae_term"]).lower() for r in crc_rows}

    v5_map = {_clean(r["CTCAE Term/MedDRA LLT v20.1"]).lower(): r for r in v5_rows}
    v6_map = {_clean(r["CTCAE v6.0 MedDRA 28.0 Term"]).lower(): r for r in v6_rows}
    all_keys = sorted(set(v5_map.keys()) | set(v6_map.keys()))

    rows: List[Dict[str, Any]] = []
    for idx, k in enumerate(all_keys, 1):
        r5 = v5_map.get(k)
        r6 = v6_map.get(k)
        primary = r6 or r5
        assert primary is not None
        term_name = _clean(r6["CTCAE v6.0 MedDRA 28.0 Term"]) if r6 else _clean(r5["CTCAE Term/MedDRA LLT v20.1"])
        soc = _clean(r6["CTCAE v6.0 MedDRA 28.0 SOC"]) if r6 else _clean(r5["MedDRA v20.1 SOC"])
        rows.append({
            "schema": "ctcae_full_term.v1",
            "term_id": f"CTCAE-{idx:04d}",
            "ctcae_term": term_name,
            "meddra_v5_code": _clean(r5["MedDRA v20.1 Code"]) if r5 else "",
            "meddra_v6_code": _clean(r6["CTCAE v6.0 MedDRA 28.0 LLT Code"]) if r6 else "",
            "soc": soc,
            "grade_1": _clean(primary.get("Grade 1")),
            "grade_2": _clean(primary.get("Grade 2")),
            "grade_3": _clean(primary.get("Grade 3")),
            "grade_4": _clean(primary.get("Grade 4")),
            "grade_5": _clean(primary.get("Grade 5")),
            "definition": _clean(primary.get("Definition")),
            "in_v5": r5 is not None,
            "in_v6": r6 is not None,
            "is_crc_core": k in crc_terms,
            "license": "Public Domain (US NCI)",
        })
    return rows


# ---------------------------------------------------------------------------
# 3. Zenodo 2026 Pan-TCM Pharmacopoeia Safety Rules, Dose Verification,
#    Processing Aliases & Substitution Repair Groups (342 rows)
# ---------------------------------------------------------------------------
def build_tcm_rx_safety_repair(lake: Path) -> List[Dict[str, Any]]:
    base = lake / "03_safety_pharmacopoeia_and_molecular" / "zenodo_2026_rule_based_rx_repair"
    rows: List[Dict[str, Any]] = []
    source_doi = "Zenodo:10.5281/zenodo.25154944 (ChP 2020/2025 Rule-Based TCM Rx Repair)"

    for idx, r in enumerate(_read_csv(base / "safety_rules_115.csv"), 1):
        rows.append({
            "schema": "tcm_rx_safety_repair.v1",
            "record_id": f"ZSR-RULE-{idx:03d}",
            "record_kind": "safety_rule",
            "rule_type": _clean(r.get("rule_type (规则类型)")),
            "subject_herb": _clean(r.get("subject_herb (主体药物)")),
            "object_or_canonical": _clean(r.get("object_herb (配伍药物)")),
            "trigger_or_processing": _clean(r.get("trigger_condition (触发条件)")),
            "dose_max_g": _clean(r.get("dose_max_g (剂量上限_g)")),
            "action_or_strength": _clean(r.get("action (处置)")),
            "risk_or_toxicity": _clean(r.get("risk_tier (风险档位)")),
            "evidence_text": _clean(r.get("evidence_text (依据原文)")),
            "source_ref": f"{_clean(r.get('source (出处)'))} | {source_doi}",
            "license": "CC BY 4.0",
        })

    for idx, r in enumerate(_read_csv(base / "dose_verification.csv"), 1):
        p_entry = _clean(r.get("pharmacopoeia_entry (药典条目)"))
        p_page = _clean(r.get("pharmacopoeia_page (药典页码)"))
        p_min = _clean(r.get("pharmacopoeia_min_g (药典下限_g)"))
        p_max = _clean(r.get("pharmacopoeia_max_g (药典上限_g)"))
        cur_max = _clean(r.get("current_max_g (现行上限_g)"))
        notes = _clean(r.get("notes (备注)"))
        ev = _clean(r.get("pharmacopoeia_dosage_text (药典用法与用量原文)"))
        if notes:
            ev = f"{ev}（备注：{notes}）" if ev else notes
        rows.append({
            "schema": "tcm_rx_safety_repair.v1",
            "record_id": f"ZSR-DOSE-{idx:03d}",
            "record_kind": "dose_verification",
            "rule_type": f"药典毒性剂量核验({_clean(r.get('rule_id (规则编号)'))})",
            "subject_herb": _clean(r.get("herb (药物)")),
            "object_or_canonical": p_entry,
            "trigger_or_processing": f"药典范围:{p_min}-{p_max}g",
            "dose_max_g": cur_max or p_max,
            "action_or_strength": _clean(r.get("judgement (判定)")),
            "risk_or_toxicity": _clean(r.get("toxicity (毒性)")),
            "evidence_text": ev,
            "source_ref": f"中国药典2020一部 p.{p_page} | {source_doi}",
            "license": "CC BY 4.0",
        })

    for idx, r in enumerate(_read_csv(base / "herb_alias.csv"), 1):
        fam = _clean(r.get("herb_family (药材家族)"))
        orig = _clean(r.get("botanical_origin (基原)"))
        proc = _clean(r.get("processing (炮制)"))
        tox = _clean(r.get("toxicity_change (毒性增减)"))
        notes = _clean(r.get("notes (备注)"))
        rows.append({
            "schema": "tcm_rx_safety_repair.v1",
            "record_id": f"ZSR-ALIAS-{idx:03d}",
            "record_kind": "herb_alias",
            "rule_type": f"饮片炮制与别名映射({fam})" if fam else "饮片炮制与别名映射",
            "subject_herb": _clean(r.get("alias (别名)")),
            "object_or_canonical": _clean(r.get("canonical_name (标准名)")),
            "trigger_or_processing": proc,
            "dose_max_g": "",
            "action_or_strength": orig,
            "risk_or_toxicity": f"toxicity_delta={tox}",
            "evidence_text": notes,
            "source_ref": source_doi,
            "license": "CC BY 4.0",
        })

    for idx, r in enumerate(_read_csv(base / "herb_groups_42.csv"), 1):
        gid = _clean(r.get("group_id (组编号)"))
        gname = _clean(r.get("group_name (组名)"))
        eff = _clean(r.get("efficacy_category (功效类别)"))
        rows.append({
            "schema": "tcm_rx_safety_repair.v1",
            "record_id": f"ZSR-GRP-{idx:03d}",
            "record_kind": "substitution_group",
            "rule_type": f"同类功效替代修复组({gid}:{eff})",
            "subject_herb": gname,
            "object_or_canonical": _clean(r.get("members (成员)")),
            "trigger_or_processing": eff,
            "dose_max_g": "",
            "action_or_strength": _clean(r.get("substitution_strength (替代强度)")),
            "risk_or_toxicity": "repair_candidate",
            "evidence_text": _clean(r.get("basis (依据)")),
            "source_ref": source_doi,
            "license": "CC BY 4.0",
        })

    return rows


# ---------------------------------------------------------------------------
# 4. ScienceDB 2025 174 Classical Formulas w/ Jun-Chen-Zuo-Shi & Verified Doses (1,249 rows)
# ---------------------------------------------------------------------------
def build_classical_formulas_174(lake: Path) -> List[Dict[str, Any]]:
    xlsx = lake / "01_clinical_cases_and_prescriptions" / "scidb_174_classical_formulas_2025" / "174_classical_formulas_scidb_2025.xlsx"
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows: List[Dict[str, Any]] = []
    for idx, rec in enumerate(ws.iter_rows(min_row=2, values_only=True), 1):
        if not any(c is not None and str(c).strip() for c in rec):
            continue
        raw_id = _clean(rec[0])
        rows.append({
            "schema": "classical_formula_item.v1",
            "row_id": f"CF174-{int(raw_id):04d}" if raw_id.isdigit() else f"CF174-{idx:04d}",
            "formula_name": _clean(rec[1]),
            "herb_standard_name": _clean(rec[2]),
            "verified_dose": _clean(rec[3]),
            "dose_unit": _clean(rec[4]),
            "jun_chen_zuo_shi": _clean(rec[5]),
            "source_doi": "10.57760/sciencedb.25857",
            "license": "CC BY 4.0",
        })
    wb.close()
    return rows


# ---------------------------------------------------------------------------
# 5. WHO ICD-11 MMS Chapter 26 TM1 (478) + Colorectal Neoplasms (32) = 510 rows
# ---------------------------------------------------------------------------
def build_who_icd11(lake: Path) -> List[Dict[str, Any]]:
    base = lake / "03_safety_pharmacopoeia_and_molecular" / "who_icd11_mms_and_tm1"
    rows: List[Dict[str, Any]] = []
    for r in _read_csv(base / "icd11_chapter26_tm1_tcm_slice.csv"):
        code = _clean(r["Code"])
        group = "TM1_HERBAL_HARM_PL01" if code.startswith("PL01") else "TM1_DISORDER_OR_PATTERN"
        rows.append({
            "schema": "icd11_code.v1",
            "icd11_code": code,
            "description_en": _clean(r["Description"]),
            "chapter_group": group,
            "is_tm1": True,
            "is_crc": False,
            "source_ref": "WHO ICD-11 MMS Chapter 26 Traditional Medicine Module I (TM1)",
            "license": "CC BY-ND 3.0 IGO (WHO ICD-11 Reference)",
        })
    for r in _read_csv(base / "icd11_colorectal_neoplasms_slice.csv"):
        code = _clean(r["Code"])
        rows.append({
            "schema": "icd11_code.v1",
            "icd11_code": code,
            "description_en": _clean(r["Description"]),
            "chapter_group": "CRC_NEOPLASM_2B90",
            "is_tm1": False,
            "is_crc": True,
            "source_ref": "WHO ICD-11 MMS Chapter 02 Colorectal Neoplasms (2B90-2B93)",
            "license": "CC BY-ND 3.0 IGO (WHO ICD-11 Reference)",
        })
    return rows


# ---------------------------------------------------------------------------
# 6. Unified Oncology Drug Safety, DILI, Pharmacogenomics & Major DDI (1,310 rows)
# ---------------------------------------------------------------------------
def build_oncology_drug_safety(lake: Path) -> List[Dict[str, Any]]:
    base = lake / "03_safety_pharmacopoeia_and_molecular"
    rows: List[Dict[str, Any]] = []

    # 6a. OpenFDA 16 CRC Drug Labels + RxNav WHO ATC
    for idx, r in enumerate(_read_csv(base / "openfda_crc_drug_labels_and_atc" / "crc_16_drugs_safety_atc_summary.csv"), 1):
        bw = _clean(r.get("boxed_warning_snippet"), 220)
        ddi = _clean(r.get("drug_interactions_snippet"), 220)
        parts = []
        if bw:
            parts.append(f"BoxedWarning: {bw}")
        if ddi:
            parts.append(f"DDI: {ddi}")
        sev = "BOXED_WARNING" if _clean(r.get("has_boxed_warning")) == "True" else "LABEL_WARNING"
        rows.append({
            "schema": "oncology_drug_safety.v1",
            "safety_record_id": f"ODS-FDA-{idx:04d}",
            "source_domain": "openfda_label_atc",
            "drug_or_herb": _clean(r.get("drug_name")),
            "partner_or_gene": f"effective:{_clean(r.get('effective_time'))}",
            "who_atc_codes": _clean(r.get("who_atc_classes")),
            "severity_or_grade": sev,
            "evidence_tier": "L1_REGULATORY",
            "summary": " | ".join(parts) or "FDA SPL oncology drug label safety record",
            "source_dataset": "openfda_crc_drug_labels_and_atc",
            "source_url": "https://open.fda.gov/apis/drug/label/",
            "license": "Public Domain (US FDA / NLM RxNav)",
        })

    # 6b. NIH LiverTox DILI (54 CRC & Herbal DILI records)
    for idx, r in enumerate(_read_csv(base / "nih_livertox_dili" / "livertox_crc_and_herbal_dili.csv"), 1):
        kind = "Herbal/Supplement" if _clean(r.get("is_herbal_or_supplement")) == "True" else "CRC_Regimen_Drug"
        excerpt = _clean(r.get("hepatotoxicity_excerpt"), 240)
        ltext = _clean(r.get("dili_likelihood_text"))
        rows.append({
            "schema": "oncology_drug_safety.v1",
            "safety_record_id": f"ODS-LTOX-{idx:04d}",
            "source_domain": "nih_livertox_dili",
            "drug_or_herb": _clean(r.get("agent_name")),
            "partner_or_gene": kind,
            "who_atc_codes": "",
            "severity_or_grade": f"LiverTox_Grade_{_clean(r.get('dili_likelihood_grade'))}",
            "evidence_tier": "L1_REGULATORY",
            "summary": f"{ltext} | {excerpt}" if excerpt else ltext,
            "source_dataset": "nih_livertox_dili",
            "source_url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/",
            "license": "Public Domain (US NIH/NIDDK LiverTox)",
        })

    # 6c. US FDA DILIrank v2 & DILIst (14 CRC drugs)
    for idx, r in enumerate(_read_csv(base / "fda_dilirank_dilist_official" / "crc_fda_dilirank_dilist_slice.csv"), 1):
        rows.append({
            "schema": "oncology_drug_safety.v1",
            "safety_record_id": f"ODS-DILI-{idx:04d}",
            "source_domain": "fda_dilirank_dilist",
            "drug_or_herb": _clean(r.get("CompoundName")),
            "partner_or_gene": f"LTKBID:{_clean(r.get('LTKBID'))}",
            "who_atc_codes": "",
            "severity_or_grade": f"{_clean(r.get('vDILI-Concern'))} (Severity={_clean(r.get('SeverityClass'))}, DILIst={_clean(r.get('DILIst_Classification'))})",
            "evidence_tier": "L1_REGULATORY",
            "summary": f"FDA LabelSection={_clean(r.get('LabelSection'))}; Route={_clean(r.get('Route'))}",
            "source_dataset": "fda_dilirank_dilist_official",
            "source_url": "https://www.fda.gov/science-research/liver-toxicity-knowledge-base-ltkb/drug-induced-liver-injury-rank-dilirank-2-dataset",
            "license": "Public Domain (US FDA LTKB)",
        })

    # 6d. ClinPGx / PharmGKB CRC & CYP450 Clinical Annotations (733 rows)
    for idx, r in enumerate(_read_csv(base / "pharmgkb_clinpgx_official" / "crc_and_cyp_clinpgx_annotations.csv"), 1):
        ann_id = _clean(r.get("Clinical Annotation ID"))
        gene = _clean(r.get("Gene"))
        var = _clean(r.get("Variant/Haplotypes"))
        lvl = _clean(r.get("Level of Evidence"))
        cat = _clean(r.get("Phenotype Category"))
        pheno = _clean(r.get("Phenotype(s)"), 120)
        pmids = _clean(r.get("PMID Count"))
        rows.append({
            "schema": "oncology_drug_safety.v1",
            "safety_record_id": f"ODS-PGX-{idx:04d}",
            "source_domain": "clinpgx_pgx",
            "drug_or_herb": _clean(r.get("Drug(s)")),
            "partner_or_gene": f"{gene} ({var})" if var else gene,
            "who_atc_codes": "",
            "severity_or_grade": f"ClinPGx_Level_{lvl}",
            "evidence_tier": "L2_CLINICAL_PGX",
            "summary": f"AnnotationID={ann_id}; Category={cat}; PMIDs={pmids}" + (f"; Phenotypes={pheno}" if pheno else ""),
            "source_dataset": "pharmgkb_clinpgx_official",
            "source_url": _clean(r.get("URL")) or "https://www.clinpgx.org/",
            "license": "CC BY-SA 4.0 (ClinPGx / PharmGKB)",
        })

    # 6e. DDInter 2.0 CRC Core Regimen Major DDI (493 Major rows)
    ddi_major = [r for r in _read_csv(base / "ddinter2_western_ddi" / "crc_core_regimen_ddi_slice.csv") if _clean(r.get("Level")) == "Major"]
    for idx, r in enumerate(ddi_major, 1):
        atc_file = _clean(r.get("source_atc_file"))
        atc_code = atc_file.replace("ddinter_downloads_code_", "").replace(".csv", "")
        rows.append({
            "schema": "oncology_drug_safety.v1",
            "safety_record_id": f"ODS-DDI-{idx:04d}",
            "source_domain": "ddinter2_major_ddi",
            "drug_or_herb": _clean(r.get("Drug_A")),
            "partner_or_gene": _clean(r.get("Drug_B")),
            "who_atc_codes": f"ATC_Group:{atc_code}",
            "severity_or_grade": "Major",
            "evidence_tier": "L2_CURATED_DDI",
            "summary": f"DDInter2 Major DDI: {_clean(r.get('DDInterID_A'))} ({_clean(r.get('Drug_A'))}) x {_clean(r.get('DDInterID_B'))} ({_clean(r.get('Drug_B'))})",
            "source_dataset": "ddinter2_western_ddi",
            "source_url": "https://ddinter2.scbdd.com/",
            "license": "CC BY-NC 4.0 / Academic Open (DDInter 2.0)",
        })

    return rows


# ---------------------------------------------------------------------------
# 7. CRC + TCM Clinical Trials, PMC-OA Studies & Dev70 Case Reports (303 rows)
#    HARD ZERO-LEAKAGE GUARD: strictly excludes all eval30 PMCIDs!
# ---------------------------------------------------------------------------
def build_crc_clinical_evidence_anchors(lake: Path) -> List[Dict[str, Any]]:
    d01 = lake / "01_clinical_cases_and_prescriptions"
    d04 = lake / "04_public_validation_benchmarks_eval_only"

    # Load eval30 PMCIDs to enforce zero-leakage isolation
    eval30_path = d04 / "track2_syndrome_and_rx_eval" / "pmc_oa_crc_case_reports_eval30" / "pmc_oa_crc_case_reports_eval30.jsonl"
    eval30_pmcids = {
        _clean(json.loads(ln).get("pmcid"))
        for ln in eval30_path.read_text(encoding="utf-8").splitlines()
        if ln.strip()
    }
    assert len(eval30_pmcids) == 12, f"Expected 12 eval30 PMCIDs, got {len(eval30_pmcids)}"

    dev70_path = d01 / "crc_mined_subsets" / "pmc_oa_crc_case_reports_dev70.jsonl"
    dev70_rows = [json.loads(ln) for ln in dev70_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    dev70_pmcids = {_clean(r.get("pmcid")) for r in dev70_rows}
    assert not (dev70_pmcids & eval30_pmcids), "CRITICAL LEAKAGE: dev70 overlaps eval30!"

    rows: List[Dict[str, Any]] = []

    # 7a. ClinicalTrials.gov CRC + TCM studies (82 rows)
    for idx, r in enumerate(_read_csv(d01 / "clinicaltrials_crc_tcm" / "clinicaltrials_crc_tcm_studies.csv"), 1):
        status = _clean(r.get("status"))
        phases = _clean(r.get("phases"))
        enroll = _clean(r.get("enrollment"))
        rows.append({
            "schema": "clinical_evidence_anchor.v1",
            "evidence_id": f"CEA-NCT-{idx:04d}",
            "evidence_type": "clinicaltrials_nct",
            "registry_or_pmcid": _clean(r.get("nct_id")),
            "pmid_or_status": f"{status} | {phases or 'NA'} | N={enroll or 'NA'}",
            "year_or_start": _clean(r.get("start_date")),
            "title": _clean(r.get("brief_title")),
            "interventions": _clean(r.get("interventions"), 280),
            "outcomes_or_toxicities": _clean(r.get("primary_outcomes"), 280),
            "split_guard": "open_registry",
            "source_url": _clean(r.get("url")),
            "license": "Public Domain (ClinicalTrials.gov)",
        })

    # 7b. PMC-OA CRC + TCM peer-reviewed studies (excluding eval30 and dev70 for 0 leakage & 0 dup)
    pmc_idx = 0
    for r in _read_csv(d01 / "pmc_oa_crc_tcm_evidence_pubtator3" / "pmc_oa_crc_tcm_evidence_corpus.csv"):
        pmcid = _clean(r.get("pmcid"))
        if pmcid in eval30_pmcids or pmcid in dev70_pmcids:
            continue
        pmc_idx += 1
        chemo = _clean(r.get("chemo_regimens"))
        tcm = _clean(r.get("tcm_interventions"))
        interv = "; ".join(x for x in [f"TCM:{tcm}" if tcm else "", f"Chemo:{chemo}" if chemo else ""] if x)
        tox = _clean(r.get("toxicities"))
        cat = _clean(r.get("evidence_category"))
        genes = _clean(r.get("pubtator3_genes"), 120)
        out_str = "; ".join(x for x in [f"Cat:{cat}" if cat else "", f"Tox:{tox}" if tox else "", f"Genes:{genes}" if genes else ""] if x)
        rows.append({
            "schema": "clinical_evidence_anchor.v1",
            "evidence_id": f"CEA-PMC-{pmc_idx:04d}",
            "evidence_type": "pmc_oa_study",
            "registry_or_pmcid": pmcid,
            "pmid_or_status": f"PMID:{_clean(r.get('pmid'))}" if _clean(r.get("pmid")) else "PMC-OA",
            "year_or_start": _clean(r.get("year")),
            "title": _clean(r.get("title")),
            "interventions": _clean(interv, 280),
            "outcomes_or_toxicities": _clean(out_str, 280),
            "split_guard": "open_evidence",
            "source_url": _clean(r.get("url")),
            "license": "CC BY 4.0 (PMC Open Access)",
        })

    # 7c. PMC-OA Dev70 Case Reports (18 rows, strictly disjoint from eval30)
    for idx, r in enumerate(dev70_rows, 1):
        pmcid = _clean(r.get("pmcid"))
        assert pmcid not in eval30_pmcids, f"LEAKAGE DETECTED: {pmcid}"
        chemo = ", ".join(r.get("chemo_regimens_mentioned") or [])
        tcm = ", ".join(r.get("tcm_terms_mentioned") or [])
        tox = ", ".join(r.get("toxicities_mentioned") or [])
        interv = "; ".join(x for x in [f"TCM:{tcm}" if tcm else "", f"Chemo:{chemo}" if chemo else ""] if x)
        rows.append({
            "schema": "clinical_evidence_anchor.v1",
            "evidence_id": f"CEA-DEV-{idx:04d}",
            "evidence_type": "pmc_oa_case_dev70",
            "registry_or_pmcid": pmcid,
            "pmid_or_status": f"PMID:{_clean(r.get('pmid'))}" if _clean(r.get("pmid")) else "PMC-OA-DEV70",
            "year_or_start": _clean(r.get("year")),
            "title": _clean(r.get("title")),
            "interventions": _clean(interv, 280),
            "outcomes_or_toxicities": _clean(f"Tox:{tox}" if tox else "CaseReport(dev70)", 280),
            "split_guard": "dev70_disjoint_from_eval30",
            "source_url": _clean(r.get("source_url")),
            "license": "CC BY 4.0 (PMC Open Access)",
        })

    # Final hard assertion: zero eval30 leakage
    emitted_ids = {r["registry_or_pmcid"] for r in rows}
    assert not (emitted_ids & eval30_pmcids), "CRITICAL LEAKAGE in crc_clinical_evidence_anchors!"
    return rows


# ---------------------------------------------------------------------------
# Catalog Upsert (7 Tier-A-InRepo + 18 Tier-B-OpenDownload Data Lake entries)
# ---------------------------------------------------------------------------
def _tier_b_entry(
    *,
    eid: str,
    name: str,
    crc_tier: str,
    pillar: str,
    domain: str,
    data_type: str,
    method: str,
    primary_url: str,
    license_str: str,
    size_tier: str,
    scale_summary: str,
    modality: str,
    ai_tasks: List[str],
    tracks: List[str],
    schema_ref: str,
    join_keys: List[str],
    notes: str,
    medical_system: str = "tcm-integrative",
    total_records: int | None = None,
    crc_records: int | None = None,
) -> Dict[str, Any]:
    return {
        "id": eid,
        "medical_system": medical_system,
        "name": name,
        "crc_tier": crc_tier,
        "resource_pillar": pillar,
        "domain": domain,
        "data_type": data_type,
        "hosting_tier": "Tier-B-OpenDownload",
        "quality_badge": "🟢 AI-Ready",
        "acquisition": {
            "method": method,
            "primary_url": primary_url,
            "all_urls": [primary_url, GDRIVE_MIRROR],
            "mirror_url": GDRIVE_MIRROR,
            "download_cmd": f"# 官方入口下载或从团队 Google Drive 数据湖同步（TCM_CRC_Agent_Data_Lake）: {primary_url}",
            "access": "开放（已全量镜像至 Google Drive 数据湖）",
            "license": license_str,
            "auth_required": False,
            "size_tier": size_tier,
            "crc_extraction_rule": "按结直肠癌 16 个核心化疗/靶向药、CYP450 代谢酶及 MeSH:D015179 过滤切片" if crc_tier != "L2-TCM-Foundation" else None,
        },
        "inventory": {
            "scale_summary": scale_summary,
            "modality": modality,
            "materialized_in_repo": False,
            "total_records": total_records,
            "crc_records": crc_records,
            "limitations": [
                "全量原始数据超过 GitHub 轻量化仓内上限，完整归档存放于 Google Drive 数据湖，核心切片已按 SSOT 编译入仓内 SQLite"
            ],
        },
        "research_utility": {
            "ai_tasks": ai_tasks,
            "crc_research_tracks": tracks,
            "recommended_for": [f"支持 {', '.join(ai_tasks)} 任务与 {domain} 维度循证及 NAR 跨库桥接"],
            "not_suitable_for": ["不可替代多中心前瞻性随机对照临床试验"],
        },
        "structure": {
            "format": modality,
            "schema_ref": schema_ref,
            "dictionary_ref": None,
            "primary_key": None,
            "join_keys": join_keys,
            "known_trap_ids": [],
        },
        "notes": notes,
        "doc_views": ["docs/DATA_LAKE_FULL_CATALOG.md"],
    }


def upsert_catalog(counts: Dict[str, int]) -> int:
    lines = [json.loads(ln) for ln in CATALOG_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    by_id = {x["id"]: i for i, x in enumerate(lines)}

    upserts: List[Dict[str, Any]] = [
        # --- 7 Materialized Tier-A-InRepo entries (5 new + 2 upgraded in-place: 174, who-icd-11-26-tm1-tm2) ---
        {
            "id": "nci-pro-ctcae-zh-cn-v1",
            "medical_system": "tcm-integrative",
            "name": "NCI PRO-CTCAE v1.0 简体中文官方肿瘤患者自报告随访量表（仓内已物化）",
            "crc_tier": "L0-CRC-Core",
            "resource_pillar": "guidelines-and-standards",
            "domain": "guidelines-standards",
            "data_type": "Clinical-Guideline-Standard",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "🟢 AI-Ready",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl",
                    "https://healthcaredelivery.cancer.gov/pro-ctcae/",
                    GDRIVE_MIRROR,
                ],
                "mirror_url": GDRIVE_MIRROR,
                "download_cmd": "git clone --depth 1 https://github.com/RenDeHuang/ai-medical-data-hub.git # 仓内直读 db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl",
                "access": "完全开放（仓内直读）",
                "license": "Public Domain (US NCI)",
                "auth_required": False,
                "size_tier": "small(<50MB)",
                "crc_extraction_rule": "is_crc_core=true 标记 30 个结直肠癌核心随访症状组（OIPN/CID/HFS/黏膜炎/乏力等）",
            },
            "inventory": {
                "scale_summary": f"80 症状组 / {counts['nci_pro_ctcae_zh_cn']} 条官方简体中文随访问卷条目（含 30 组结直肠癌核心随访标记与 5 级选项）",
                "modality": "JSONL / SQLite",
                "materialized_in_repo": True,
                "total_records": counts["nci_pro_ctcae_zh_cn"],
                "crc_records": 52,
                "limitations": ["仅提供临床验证过的患者自报告随访问句与分级选项，不包含真实患者纵向前瞻随访作答记录"],
            },
            "research_utility": {
                "ai_tasks": ["Agent-EHR", "Guideline-Anchor"],
                "crc_research_tracks": ["crc_chemo_toxicity_management", "crc_syndrome_ehr_agent"],
                "recommended_for": ["Agent 3 院外随访问句标准模板", "患者口语淡化识别与 PRO-CTCAE -> CTCAE 对齐"],
                "not_suitable_for": ["替代医生实验室检验分级"],
            },
            "structure": {
                "format": "JSONL (pro_ctcae_item.v1)",
                "schema_ref": "schemas/pro_ctcae_item.schema.json",
                "dictionary_ref": "registry/data_dictionaries/nci_pro_ctcae_zh_cn.json",
                "primary_key": "pro_item_id",
                "join_keys": ["symptom_term_en", "symptom_term_zh", "item_number"],
                "known_trap_ids": [],
            },
            "notes": "✅ 2025-02-24 官方 NCI 简体中文 PDF 零页眉残留精解析入仓，直接驱动任务 1.4 院外随访智能体",
            "doc_views": ["docs/generated/CRC_CORE_DATASETS.md", "docs/generated/OPEN_MODELS_AND_GUIDELINES.md"],
        },
        {
            "id": "nci-ctcae-v5-v6-full",
            "medical_system": "tcm-integrative",
            "name": "NCI CTCAE v5.0 & v6.0 全量肿瘤不良事件分级与 MedDRA 跨版本映射表（仓内已物化）",
            "crc_tier": "L1-CRC-Adjacent",
            "resource_pillar": "guidelines-and-standards",
            "domain": "guidelines-standards",
            "data_type": "Clinical-Guideline-Standard",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "🟢 AI-Ready",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl",
                    "https://ctep.cancer.gov/protocoldevelopment/electronic_applications/ctc.htm",
                    GDRIVE_MIRROR,
                ],
                "mirror_url": GDRIVE_MIRROR,
                "download_cmd": "git clone --depth 1 https://github.com/RenDeHuang/ai-medical-data-hub.git # 仓内直读 db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl",
                "access": "完全开放（仓内直读）",
                "license": "Public Domain (US NCI)",
                "auth_required": False,
                "size_tier": "small(<50MB)",
                "crc_extraction_rule": "is_crc_core=true 标记 28 项结直肠癌高频化疗/靶向毒副反应术语",
            },
            "inventory": {
                "scale_summary": f"合并 CTCAE v5.0（837 项）与 v6.0（850 项）共 {counts['nci_ctcae_v5_v6_full']} 条全瘤种不良事件 1–5 级标准与 MedDRA 编码",
                "modality": "JSONL / SQLite",
                "materialized_in_repo": True,
                "total_records": counts["nci_ctcae_v5_v6_full"],
                "crc_records": 28,
                "limitations": ["英文官方术语标准，临床交互中建议与 nci_pro_ctcae_zh_cn 及 ctcae_grades 中文定义联用"],
            },
            "research_utility": {
                "ai_tasks": ["Agent-EHR", "Guideline-Anchor", "RAG-KG"],
                "crc_research_tracks": ["crc_chemo_toxicity_management"],
                "recommended_for": ["泛肿瘤减毒增效 NAR 数据库统一毒性锚点", "CTCAE v5/v6 跨版本 MedDRA 编码对齐"],
                "not_suitable_for": ["替代个体化临床急救决策"],
            },
            "structure": {
                "format": "JSONL (ctcae_full_term.v1)",
                "schema_ref": "schemas/ctcae_full_term.schema.json",
                "dictionary_ref": "registry/data_dictionaries/nci_ctcae_v5_v6_full.json",
                "primary_key": "term_id",
                "join_keys": ["ctcae_term", "meddra_v5_code", "meddra_v6_code"],
                "known_trap_ids": [],
            },
            "notes": "✅ 覆盖泛肿瘤全量 CTCAE v5.0 + v6.0 升级对照，直接支撑 NAR 泛肿瘤安全数据库与 1.4 随访分级",
            "doc_views": ["docs/generated/OPEN_MODELS_AND_GUIDELINES.md"],
        },
        {
            "id": "zenodo-2026-tcm-rx-safety-repair",
            "medical_system": "tcm",
            "name": "中国药典 115 条中药审方安全规则、毒性极量核验、155 炮制别名与 42 替代修复组（仓内已物化）",
            "crc_tier": "L2-TCM-Foundation",
            "resource_pillar": "guidelines-and-standards",
            "domain": "pharmacopoeia",
            "data_type": "Clinical-Guideline-Standard",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "🟢 AI-Ready",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl",
                    "https://zenodo.org/records/25154944",
                    GDRIVE_MIRROR,
                ],
                "mirror_url": GDRIVE_MIRROR,
                "download_cmd": "git clone --depth 1 https://github.com/RenDeHuang/ai-medical-data-hub.git # 仓内直读 db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl",
                "access": "完全开放（仓内直读）",
                "license": "CC BY 4.0",
                "auth_required": False,
                "size_tier": "small(<50MB)",
                "crc_extraction_rule": None,
            },
            "inventory": {
                "scale_summary": f"{counts['tcm_rx_safety_repair_rules']} 条结构化药典审方与处方自动修复记录（115 安全规则 + 30 毒性剂量核验 + 155 炮制别名毒变映射 + 42 功效替代组）",
                "modality": "JSONL / SQLite",
                "materialized_in_repo": True,
                "total_records": counts["tcm_rx_safety_repair_rules"],
                "crc_records": None,
                "limitations": ["属泛中医通用药典审方与修复底座，肿瘤中西药交互仍须联合 tcm_safety_interactions 与 oncology_drug_safety_pgx"],
            },
            "research_utility": {
                "ai_tasks": ["Agent-EHR", "Guideline-Anchor", "RAG-KG", "Eval"],
                "crc_research_tracks": ["crc_syndrome_ehr_agent", "crc_chemo_toxicity_management"],
                "recommended_for": ["五维审方门禁炮制别名穿透解析", "处方违规自动安全替代修复（Rule-Based Repair）"],
                "not_suitable_for": ["绕过临床执业药师与医生双签审核"],
            },
            "structure": {
                "format": "JSONL (tcm_rx_safety_repair.v1)",
                "schema_ref": "schemas/tcm_rx_safety_repair.schema.json",
                "dictionary_ref": "registry/data_dictionaries/tcm_rx_safety_repair_rules.json",
                "primary_key": "record_id",
                "join_keys": ["subject_herb", "object_or_canonical", "record_kind"],
                "known_trap_ids": ["TRAP-013"],
            },
            "notes": "✅ Zenodo 25154944（2026）开源中国药典规则化处方修复知识库全量物化，含 155 条饮片炮制毒性增减映射",
            "doc_views": ["docs/generated/OPEN_MODELS_AND_GUIDELINES.md"],
        },
        {
            "id": "174",
            "medical_system": "tcm",
            "name": "174 首经典名方君臣佐使与药典核对剂量结构化数据集（仓内已物化）",
            "crc_tier": "L2-TCM-Foundation",
            "resource_pillar": "classics-and-knowledge",
            "domain": "formulas",
            "data_type": "Knowledge-Graph-Triples",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "🟢 AI-Ready",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/classics_rag/classical_formulas_174.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/classics_rag/classical_formulas_174.jsonl",
                    "https://www.scidb.cn/en/detail?dataSetId=975ad8c99352465da519add9135ca105",
                    "https://doi.org/10.57760/sciencedb.25857",
                    GDRIVE_MIRROR,
                ],
                "mirror_url": GDRIVE_MIRROR,
                "download_cmd": "git clone --depth 1 https://github.com/RenDeHuang/ai-medical-data-hub.git # 仓内直读 db/packs/crc-tcm/classics_rag/classical_formulas_174.jsonl",
                "access": "完全开放（仓内直读）",
                "license": "CC BY 4.0",
                "auth_required": False,
                "size_tier": "small(<50MB)",
                "crc_extraction_rule": None,
            },
            "inventory": {
                "scale_summary": f"174 首经典名方共 {counts['classical_formulas_174']} 条规范化药味组成、药典核对克重剂量与『君臣佐使』角色标注",
                "modality": "JSONL / SQLite",
                "materialized_in_repo": True,
                "total_records": counts["classical_formulas_174"],
                "crc_records": None,
                "limitations": ["属泛中医经典名方组成底座，临床加减须结合结直肠癌分期与个体化检验红线"],
            },
            "research_utility": {
                "ai_tasks": ["Agent-EHR", "RAG-KG"],
                "crc_research_tracks": ["crc_syndrome_ehr_agent", "crc_classics_rag_knowledge"],
                "recommended_for": ["方剂君臣佐使配伍结构约束", "智能体基础方剂量先验校验与可解释配伍理由生成"],
                "not_suitable_for": ["未经辨证直接套方开具肿瘤处方"],
            },
            "structure": {
                "format": "JSONL (classical_formula_item.v1)",
                "schema_ref": "schemas/classical_formula_item.schema.json",
                "dictionary_ref": "registry/data_dictionaries/classical_formulas_174.json",
                "primary_key": "row_id",
                "join_keys": ["formula_name", "herb_standard_name"],
                "known_trap_ids": [],
            },
            "notes": "✅ 升级为 Tier-A 仓内直读（ScienceDB DOI 10.57760/sciencedb.25857），填补高质量君臣佐使与核对克重空白",
            "doc_views": ["docs/tcm/formulas.md"],
        },
        {
            "id": "who-icd-11-26-tm1-tm2",
            "medical_system": "tcm-integrative",
            "name": "WHO ICD-11 第 26 章传统医学病证本体（TM1 478 码）与结直肠癌 2B90–2B93 编码表（仓内已物化）",
            "crc_tier": "L0-CRC-Core",
            "resource_pillar": "guidelines-and-standards",
            "domain": "syndrome-ontology",
            "data_type": "Ontology-Terminology-Standard",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "🟢 AI-Ready",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl",
                    "https://icd.who.int/icdapi",
                    GDRIVE_MIRROR,
                ],
                "mirror_url": GDRIVE_MIRROR,
                "download_cmd": "git clone --depth 1 https://github.com/RenDeHuang/ai-medical-data-hub.git # 仓内直读 db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl",
                "access": "完全开放（仓内直读）",
                "license": "CC BY-ND 3.0 IGO (WHO ICD-11 Reference)",
                "auth_required": False,
                "size_tier": "small(<50MB)",
                "crc_extraction_rule": "is_crc=true 标记 32 个 2B90-2B93 结直肠癌码；chapter_group=TM1_HERBAL_HARM_PL01 标记 6 个中药不良事件码",
            },
            "inventory": {
                "scale_summary": f"{counts['who_icd11_tm1_oncology']} 条官方 WHO ICD-11 编码（478 条第 26 章 TM1 病证及 PL01 中药不良事件码 + 32 条结直肠癌 2B90–2B93 码）",
                "modality": "JSONL / SQLite",
                "materialized_in_repo": True,
                "total_records": counts["who_icd11_tm1_oncology"],
                "crc_records": 32,
                "limitations": ["仅含官方英文编码与描述，中文临床证候对齐须联用 syndromes 表与 GB/T 16751"],
            },
            "research_utility": {
                "ai_tasks": ["RAG-KG", "Agent-EHR", "Guideline-Anchor"],
                "crc_research_tracks": ["crc_syndrome_ehr_agent"],
                "recommended_for": ["国际论文与 NAR 数据库中西医双重编码（ICD-11 2B90 + TM1 SA00–SJ1Z + PL01）"],
                "not_suitable_for": ["替代医院医保结算主编码系统"],
            },
            "structure": {
                "format": "JSONL (icd11_code.v1)",
                "schema_ref": "schemas/icd11_code.schema.json",
                "dictionary_ref": "registry/data_dictionaries/who_icd11_tm1_oncology.json",
                "primary_key": "icd11_code",
                "join_keys": ["icd11_code", "chapter_group"],
                "known_trap_ids": [],
            },
            "notes": "✅ 升级为 Tier-A 仓内直读，完整纳入 478 条 WHO ICD-11 Chapter 26 TM1 编码（含 PL01 中药损伤码）与 32 条肠癌肿瘤码",
            "doc_views": ["docs/generated/CRC_CORE_DATASETS.md", "docs/tcm/syndrome.md"],
        },
        {
            "id": "oncology-drug-safety-pgx-v1",
            "medical_system": "tcm-integrative",
            "name": "肿瘤核心药物 FDA 说明书/ATC、肝毒性(LiverTox/DILIrank)、药物基因组学(ClinPGx)与 Major DDI 融合安全库（仓内已物化）",
            "crc_tier": "L1-CRC-Adjacent",
            "resource_pillar": "pharmacology-and-omics",
            "domain": "metabolism-tox",
            "data_type": "Pharmacology-Omics-Relational",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "🟢 AI-Ready",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl",
                    "https://open.fda.gov/apis/drug/label/",
                    "https://www.clinpgx.org/",
                    "https://ddinter2.scbdd.com/",
                    GDRIVE_MIRROR,
                ],
                "mirror_url": GDRIVE_MIRROR,
                "download_cmd": "git clone --depth 1 https://github.com/RenDeHuang/ai-medical-data-hub.git # 仓内直读 db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl",
                "access": "完全开放（仓内直读）",
                "license": "Layered Open (US Public Domain / CC BY-SA 4.0 / CC BY-NC 4.0)",
                "auth_required": False,
                "size_tier": "small(<50MB)",
                "crc_extraction_rule": "聚焦结直肠癌 16 核心化疗/靶向/免疫药物、肝毒性草药及 DPYD/UGT1A1/CYP450 代谢轴",
            },
            "inventory": {
                "scale_summary": f"{counts['oncology_drug_safety_pgx']} 条官方监管与药理安全记录（16 OpenFDA 说明书/ATC + 54 NIH LiverTox 肝损 + 14 FDA DILIrank/DILIst + 733 ClinPGx 药物基因组注释 + 493 DDInter 2.0 Major DDI）",
                "modality": "JSONL / SQLite",
                "materialized_in_repo": True,
                "total_records": counts["oncology_drug_safety_pgx"],
                "crc_records": counts["oncology_drug_safety_pgx"],
                "limitations": ["DDInter 2.0 子集遵循非商业学术许可（CC BY-NC 4.0），商业使用须遵守各分源上游协议"],
            },
            "research_utility": {
                "ai_tasks": ["Agent-EHR", "RAG-KG", "Guideline-Anchor"],
                "crc_research_tracks": ["crc_chemo_toxicity_management", "crc_pharmacology_microbiome_mechanism"],
                "recommended_for": ["中西药联用肝毒性(DILI)与 CYP450/DPYD/UGT1A1 代谢酶冲突审方", "NAR 肿瘤中西医安全数据库核心监管证据表"],
                "not_suitable_for": ["替代个体化基因检测实验室报告"],
            },
            "structure": {
                "format": "JSONL (oncology_drug_safety.v1)",
                "schema_ref": "schemas/oncology_drug_safety.schema.json",
                "dictionary_ref": "registry/data_dictionaries/oncology_drug_safety_pgx.json",
                "primary_key": "safety_record_id",
                "join_keys": ["drug_or_herb", "partner_or_gene", "who_atc_codes", "source_domain"],
                "known_trap_ids": [],
            },
            "notes": "✅ 五源权威监管与药物基因组学证据统一入仓（FDA + NIH LiverTox + DILIrank + ClinPGx + DDInter2 Major）",
            "doc_views": ["docs/generated/CATALOG_SUMMARY.md", "docs/DATA_LAKE_FULL_CATALOG.md"],
        },
        {
            "id": "crc-clinical-evidence-anchors-v1",
            "medical_system": "tcm-integrative",
            "name": "结直肠癌中医药注册临床试验(82)、PMC-OA 循证文献(203)与 Dev70 病例报告锚点表（仓内已物化·零 Eval30 泄漏）",
            "crc_tier": "L0-CRC-Core",
            "resource_pillar": "clinical-datasets",
            "domain": "crc-oncology",
            "data_type": "Unstructured-Text-Corpus",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "🟢 AI-Ready",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl",
                    "https://clinicaltrials.gov/",
                    "https://pmc.ncbi.nlm.nih.gov/",
                    GDRIVE_MIRROR,
                ],
                "mirror_url": GDRIVE_MIRROR,
                "download_cmd": "git clone --depth 1 https://github.com/RenDeHuang/ai-medical-data-hub.git # 仓内直读 db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl",
                "access": "完全开放（仓内直读）",
                "license": "Public Domain / CC BY 4.0",
                "auth_required": False,
                "size_tier": "small(<50MB)",
                "crc_extraction_rule": "硬校验物理排除 04_eval_only/pmc_oa_crc_case_reports_eval30 中的全部 12 篇评测 PMCID（overlap=0）",
            },
            "inventory": {
                "scale_summary": f"{counts['crc_clinical_evidence_anchors']} 条结直肠癌中医药循证锚点（82 ClinicalTrials.gov 试验 + 203 PMC-OA 同行评审研究 + 18 PMC-OA Dev70 病例报告，与 Eval30 零重叠）",
                "modality": "JSONL / SQLite",
                "materialized_in_repo": True,
                "total_records": counts["crc_clinical_evidence_anchors"],
                "crc_records": counts["crc_clinical_evidence_anchors"],
                "limitations": ["仅收录开发与检索用循证元数据及 Dev70 病例锚点；12 篇 Eval30 盲测病例已严格隔离在 Google Drive 04_ 评测区"],
            },
            "research_utility": {
                "ai_tasks": ["RAG-KG", "Agent-EHR", "Guideline-Anchor"],
                "crc_research_tracks": ["crc_syndrome_ehr_agent", "crc_chemo_toxicity_management", "crc_evidence_meta_analysis"],
                "recommended_for": ["Agent 2 Linked Evidence 实时临床试验与文献引用检索", "NAR 数据库循证溯源层"],
                "not_suitable_for": ["替代真实医院脱敏纵向 EMR 病历"],
            },
            "structure": {
                "format": "JSONL (clinical_evidence_anchor.v1)",
                "schema_ref": "schemas/clinical_evidence_anchor.schema.json",
                "dictionary_ref": "registry/data_dictionaries/crc_clinical_evidence_anchors.json",
                "primary_key": "evidence_id",
                "join_keys": ["registry_or_pmcid", "evidence_type", "split_guard"],
                "known_trap_ids": [],
            },
            "notes": "✅ 强制物理隔离 12 篇 Eval30 评测病例（脚本断言 0 重叠），保障智能体 RAG 引用与盲测评测绝对干净",
            "doc_views": ["docs/generated/CRC_CORE_DATASETS.md"],
        },
        # --- 18 New Tier-B-OpenDownload Data Lake Catalog Resources ---
        _tier_b_entry(
            eid="nih-livertox-dili",
            name="NIH NCBI LiverTox 药物与中草药肝毒性全量 XML 语料库",
            crc_tier="L1-CRC-Adjacent",
            pillar="pharmacology-and-omics",
            domain="metabolism-tox",
            data_type="Pharmacology-Omics-Relational",
            method="rest_api",
            primary_url="https://ftp.ncbi.nlm.nih.gov/pub/litarch/29/31/",
            license_str="Public Domain (US NIH/NIDDK)",
            size_tier="medium(50MB-2GB)",
            scale_summary="1,300+ 药物与草药/膳食补充剂肝毒性 A–E 分级官方 NXML 章节（54 条 CRC+草药核心切片已物化入仓）",
            modality="NXML / CSV",
            ai_tasks=["RAG-KG", "Agent-EHR", "Guideline-Anchor"],
            tracks=["crc_chemo_toxicity_management", "crc_pharmacology_microbiome_mechanism"],
            schema_ref="schemas/oncology_drug_safety.schema.json",
            join_keys=["agent_name", "dili_likelihood_grade"],
            notes="✅ 已全量归档至 Google Drive 03_/nih_livertox_dili，54 条核心记录已编译进 oncology_drug_safety_pgx",
            total_records=1300,
            crc_records=54,
        ),
        _tier_b_entry(
            eid="fda-dilirank-dilist-v2",
            name="US FDA DILIrank v2.0 & DILIst 官方肝损伤风险分级库",
            crc_tier="L1-CRC-Adjacent",
            pillar="pharmacology-and-omics",
            domain="metabolism-tox",
            data_type="Pharmacology-Omics-Relational",
            method="web_portal_manual",
            primary_url="https://www.fda.gov/science-research/liver-toxicity-knowledge-base-ltkb/drug-induced-liver-injury-rank-dilirank-2-dataset",
            license_str="Public Domain (US FDA)",
            size_tier="small(<50MB)",
            scale_summary="FDA DILIrank v2（1,336 药）+ DILIst（1,279 药）官方肝毒性分级（14 项 CRC 药物切片已物化入仓）",
            modality="XLSX / CSV",
            ai_tasks=["RAG-KG", "Agent-EHR"],
            tracks=["crc_chemo_toxicity_management"],
            schema_ref="schemas/oncology_drug_safety.schema.json",
            join_keys=["CompoundName", "LTKBID"],
            notes="✅ 已全量归档至 Google Drive 03_/fda_dilirank_dilist_official",
            total_records=1336,
            crc_records=14,
        ),
        _tier_b_entry(
            eid="openfda-faers-crc-tcm",
            name="OpenFDA FAERS 结直肠癌化疗方案与联用草药真实世界不良事件信号集",
            crc_tier="L0-CRC-Core",
            pillar="clinical-datasets",
            domain="metabolism-tox",
            data_type="Structured-Clinical-EHR-Cohort",
            method="rest_api",
            primary_url="https://open.fda.gov/apis/drug/event/",
            license_str="Public Domain (US FDA)",
            size_tier="small(<50MB)",
            scale_summary="16 种结直肠癌核心药物与常用补益/活血草药 FAERS 真实世界不良事件聚合信号",
            modality="JSON / CSV",
            ai_tasks=["RAG-KG", "Agent-EHR"],
            tracks=["crc_chemo_toxicity_management"],
            schema_ref="schemas/oncology_drug_safety.schema.json",
            join_keys=["drug_name", "meddra_pt"],
            notes="✅ 已归档至 Google Drive 03_/openfda_faers_crc_tcm，支撑真实世界药物警戒验证",
        ),
        _tier_b_entry(
            eid="openfda-crc-drug-labels-atc",
            name="OpenFDA 结直肠癌 16 核心药物官方 SPL 说明书与 RxNav WHO ATC 映射",
            crc_tier="L0-CRC-Core",
            pillar="guidelines-and-standards",
            domain="guidelines-standards",
            data_type="Clinical-Guideline-Standard",
            method="rest_api",
            primary_url="https://open.fda.gov/apis/drug/label/",
            license_str="Public Domain (US FDA / NLM RxNav)",
            size_tier="small(<50MB)",
            scale_summary="16 种结直肠癌化疗/靶向/免疫药物官方黑框警告、DDI、不良反应及 WHO ATC 编码（摘要已物化入仓）",
            modality="JSON / CSV",
            ai_tasks=["Guideline-Anchor", "Agent-EHR"],
            tracks=["crc_chemo_toxicity_management"],
            schema_ref="schemas/oncology_drug_safety.schema.json",
            join_keys=["drug_name", "who_atc_classes"],
            notes="✅ 16 药全量 JSON 标签归档于 Google Drive 03_/openfda_crc_drug_labels_and_atc",
            total_records=16,
            crc_records=16,
        ),
        _tier_b_entry(
            eid="sider4-onsides-ade",
            name="SIDER 4.1 & OnSIDES FDA 说明书不良反应结构化关系库",
            crc_tier="L1-CRC-Adjacent",
            pillar="pharmacology-and-omics",
            domain="metabolism-tox",
            data_type="Pharmacology-Omics-Relational",
            method="web_portal_manual",
            primary_url="http://sideeffects.embl.de/",
            license_str="CC BY-NC-SA 4.0 (SIDER) / MIT (OnSIDES)",
            size_tier="medium(50MB-2GB)",
            scale_summary="SIDER 4.1 全 5 张不良反应/适应症/频次表 + OnSIDES FDA 说明书 MedDRA 提取工具与表",
            modality="TSV.GZ / Git Repo",
            ai_tasks=["RAG-KG"],
            tracks=["crc_chemo_toxicity_management", "crc_pharmacology_microbiome_mechanism"],
            schema_ref="schemas/kg_triple.schema.json",
            join_keys=["STITCH_CID", "MedDRA_PT", "WHO_ATC"],
            notes="✅ 已全量归档至 Google Drive 03_/sider4_and_onsides_ade，用于 NAR 西药不良反应对照",
        ),
        _tier_b_entry(
            eid="clinpgx-pharmgkb-s3",
            name="ClinPGx (PharmGKB) 官方药物基因组学全量临床注释与药物标签库",
            crc_tier="L1-CRC-Adjacent",
            pillar="pharmacology-and-omics",
            domain="metabolism-tox",
            data_type="Pharmacology-Omics-Relational",
            method="rest_api",
            primary_url="https://www.clinpgx.org/downloads",
            license_str="CC BY-SA 4.0",
            size_tier="medium(50MB-2GB)",
            scale_summary="6 套官方全量 ZIP（5,186 临床注释、药物/基因/标签/通路；733 条 CRC+CYP450 注释已物化入仓）",
            modality="TSV / ZIP",
            ai_tasks=["RAG-KG", "Agent-EHR"],
            tracks=["crc_chemo_toxicity_management", "crc_pharmacology_microbiome_mechanism"],
            schema_ref="schemas/oncology_drug_safety.schema.json",
            join_keys=["Gene", "Drug(s)", "Variant/Haplotypes"],
            notes="✅ 已全量归档至 Google Drive 03_/pharmgkb_clinpgx_official，733 条核心注释已编译入 SQLite",
            total_records=5186,
            crc_records=733,
        ),
        _tier_b_entry(
            eid="cpic-pgx-guidelines",
            name="CPIC 官方药物基因组学临床实施指南（DPYD/UGT1A1/CYP450）",
            crc_tier="L0-CRC-Core",
            pillar="guidelines-and-standards",
            domain="guidelines-standards",
            data_type="Clinical-Guideline-Standard",
            method="git_clone",
            primary_url="https://github.com/cpicpgx/cpic-data",
            license_str="CC0-1.0",
            size_tier="small(<50MB)",
            scale_summary="CPIC 官方药物–基因对与氟尿嘧啶(DPYD)/伊立替康(UGT1A1)/CYP2C19 剂量调整指南表",
            modality="CSV / JSON",
            ai_tasks=["Guideline-Anchor", "Agent-EHR"],
            tracks=["crc_chemo_toxicity_management"],
            schema_ref="schemas/oncology_drug_safety.schema.json",
            join_keys=["Gene", "Drug", "CPIC_Level"],
            notes="✅ CC0 公共领域，已归档至 Google Drive 03_/cpic_pgx_guidelines",
        ),
        _tier_b_entry(
            eid="lotus-natural-products-2026",
            name="LOTUS 天然产物化学结构与生物物种关系库（2026-04-13 CC0 冻结版）",
            crc_tier="L2-TCM-Foundation",
            pillar="pharmacology-and-omics",
            domain="herb-targets",
            data_type="Pharmacology-Omics-Relational",
            method="zenodo_doi",
            primary_url="https://zenodo.org/records/19360665",
            license_str="CC0-1.0",
            size_tier="medium(50MB-2GB)",
            scale_summary="276,000+ 天然产物结构–物种关系（含精确 InChIKey、SMILES 与 NCBI TaxID，105.8 MB 压缩归档）",
            modality="CSV.GZ",
            ai_tasks=["RAG-KG"],
            tracks=["crc_pharmacology_microbiome_mechanism"],
            schema_ref="schemas/molecular_mechanism.schema.json",
            join_keys=["InChIKey", "NCBI_TaxID", "SMILES"],
            notes="✅ Zenodo 19360665 CC0 冻结版已归档至 Google Drive 03_/lotus_natural_products_2026，支撑 NAR 六码外键 InChIKey+TaxID",
            medical_system="tcm",
            total_records=276000,
        ),
        _tier_b_entry(
            eid="ctd-chem-pathways",
            name="CTD 比较毒理基因组学数据库（化合物词表、基因通路与疾病通路）",
            crc_tier="L1-CRC-Adjacent",
            pillar="pharmacology-and-omics",
            domain="herb-targets",
            data_type="Pharmacology-Omics-Relational",
            method="web_portal_manual",
            primary_url="https://ctdbase.org/downloads/",
            license_str="Academic-Open (CTD)",
            size_tier="medium(50MB-2GB)",
            scale_summary="CTD_chemicals、CTD_genes_pathways、CTD_diseases_pathways 官方全量 TSV.GZ（MeSH/CAS/KEGG/Reactome 桥接）",
            modality="TSV.GZ",
            ai_tasks=["RAG-KG"],
            tracks=["crc_pharmacology_microbiome_mechanism"],
            schema_ref="schemas/kg_triple.schema.json",
            join_keys=["MeSH_ID", "CAS_RN", "GeneSymbol", "PathwayID"],
            notes="✅ 已归档至 Google Drive 03_/ctd_chem_vocab_and_pathways，用于 NAR 毒理通路富集与分子机制溯源",
        ),
        _tier_b_entry(
            eid="cbioportal-crc-clinical-cohorts",
            name="cBioPortal 多中心结直肠癌临床与分子分型队列（5 队列共 9,350 例，含中山大学/中科院中国队列）",
            crc_tier="L0-CRC-Core",
            pillar="clinical-datasets",
            domain="crc-oncology",
            data_type="Structured-Clinical-EHR-Cohort",
            method="rest_api",
            primary_url="https://www.cbioportal.org/",
            license_str="Academic-Open (cBioPortal / MSK / SYSUCC)",
            size_tier="small(<50MB)",
            scale_summary="5 大公开结直肠癌队列 9,350 名患者临床分期/生存/KRAS-BRAF-MSI 分子特征（含中山肿瘤 1,015 例、上海 146 例）",
            modality="TSV / JSON",
            ai_tasks=["Agent-EHR", "RAG-KG"],
            tracks=["crc_syndrome_ehr_agent", "crc_pharmacology_microbiome_mechanism"],
            schema_ref="schemas/clinical_case.schema.json",
            join_keys=["PATIENT_ID", "TNM_STAGE", "MSI_STATUS", "KRAS"],
            notes="✅ 已全量归档至 Google Drive 01_/cbioportal_crc_clinical_cohorts，为结直肠癌临床分期与分子标志物先验分布提供 9,350 例真实对照",
            total_records=9350,
            crc_records=9350,
        ),
        _tier_b_entry(
            eid="tcga-coad-read-gdc",
            name="TCGA-COAD & TCGA-READ (NCI GDC) 结直肠癌临床随访与生存队列",
            crc_tier="L0-CRC-Core",
            pillar="clinical-datasets",
            domain="crc-oncology",
            data_type="Structured-Clinical-EHR-Cohort",
            method="rest_api",
            primary_url="https://portal.gdc.cancer.gov/",
            license_str="Public Domain (NCI GDC Open Access)",
            size_tier="small(<50MB)",
            scale_summary="633 例 TCGA 结肠癌与直肠癌临床分期、治疗方案与长期生存随访数据",
            modality="JSON / CSV",
            ai_tasks=["Agent-EHR", "RAG-KG"],
            tracks=["crc_syndrome_ehr_agent", "crc_pharmacology_microbiome_mechanism"],
            schema_ref="schemas/clinical_case.schema.json",
            join_keys=["case_id", "submitter_id", "ajcc_pathologic_stage"],
            notes="✅ 已通过 GDC API 拉取归档至 Google Drive 01_/tcga_coad_read_gdc_clinical",
            total_records=633,
            crc_records=633,
        ),
        _tier_b_entry(
            eid="ddinter2-western-ddi",
            name="DDInter 2.0 西药药物相互作用数据库（全量 ATC 切片与 CRC 3,300 条 DDI）",
            crc_tier="L1-CRC-Adjacent",
            pillar="pharmacology-and-omics",
            domain="metabolism-tox",
            data_type="Pharmacology-Omics-Relational",
            method="web_portal_manual",
            primary_url="https://ddinter2.scbdd.com/",
            license_str="CC BY-NC 4.0 / Academic Open",
            size_tier="small(<50MB)",
            scale_summary="全量 ATC 分类 DDI 开源表 + 3,300 条结直肠癌核心药物 DDI（其中 493 条 Major DDI 已物化入仓）",
            modality="CSV",
            ai_tasks=["Agent-EHR", "RAG-KG"],
            tracks=["crc_chemo_toxicity_management"],
            schema_ref="schemas/oncology_drug_safety.schema.json",
            join_keys=["DDInterID_A", "Drug_A", "Drug_B", "Level"],
            notes="✅ 已全量归档至 Google Drive 03_/ddinter2_western_ddi，493 条 Major 冲突已编译入 SQLite",
            total_records=3300,
            crc_records=3300,
        ),
        _tier_b_entry(
            eid="clinicaltrials-crc-tcm-82",
            name="ClinicalTrials.gov 结直肠癌中医药与针灸临床试验全量注册库（82 项）",
            crc_tier="L0-CRC-Core",
            pillar="clinical-datasets",
            domain="crc-oncology",
            data_type="Structured-Clinical-EHR-Cohort",
            method="rest_api",
            primary_url="https://clinicaltrials.gov/",
            license_str="Public Domain (US NLM ClinicalTrials.gov)",
            size_tier="small(<50MB)",
            scale_summary="82 项结直肠癌中医药/针灸/艾灸/草药注册临床试验完整 JSON 与结构化摘要表（已物化入仓）",
            modality="JSON / CSV",
            ai_tasks=["RAG-KG", "Guideline-Anchor"],
            tracks=["crc_evidence_meta_analysis", "crc_chemo_toxicity_management"],
            schema_ref="schemas/clinical_evidence_anchor.schema.json",
            join_keys=["nct_id", "interventions"],
            notes="✅ 原始完整研究 JSON 归档于 Google Drive 01_/clinicaltrials_crc_tcm，结构化锚点已物化入 crc_clinical_evidence_anchors",
            total_records=82,
            crc_records=82,
        ),
        _tier_b_entry(
            eid="pmc-oa-crc-tcm-evidence-248",
            name="PMC Open Access 结直肠癌中医药循证全文与 PubTator3 生物实体库（248 篇）",
            crc_tier="L0-CRC-Core",
            pillar="clinical-datasets",
            domain="crc-oncology",
            data_type="Unstructured-Text-Corpus",
            method="rest_api",
            primary_url="https://pmc.ncbi.nlm.nih.gov/tools/openftlist/",
            license_str="CC BY 4.0 (PMC Open Access Subset)",
            size_tier="small(<50MB)",
            scale_summary="218 篇 CRC+TCM 临床试验/队列研究 + 30 篇完整病例报告（18 篇 Dev70 锚点已入仓，12 篇 Eval30 物理隔离在 04_ 评测区）",
            modality="CSV / JSONL",
            ai_tasks=["RAG-KG", "Agent-EHR", "Eval"],
            tracks=["crc_syndrome_ehr_agent", "crc_evidence_meta_analysis"],
            schema_ref="schemas/clinical_evidence_anchor.schema.json",
            join_keys=["pmcid", "pmid", "doi"],
            notes="✅ 已归档至 Google Drive 01_/pmc_oa_crc_tcm_evidence_pubtator3，并严格切分 Dev70 / Eval30 防泄漏",
            total_records=248,
            crc_records=248,
        ),
        _tier_b_entry(
            eid="tcm-mkg-multidim-kg",
            name="TCM-MKG 多维中医药知识图谱（古籍–方剂–药材–证候）",
            crc_tier="L2-TCM-Foundation",
            pillar="classics-and-knowledge",
            domain="nlp-llm-kg",
            data_type="Knowledge-Graph-Triples",
            method="git_clone",
            primary_url="https://github.com/ZJU-BDI/TCM-MKG",
            license_str="Academic-Open",
            size_tier="small(<50MB)",
            scale_summary="多维中医药实体关系知识图谱，含中药、方剂、症状、证候与文献出处三元组",
            modality="JSON / CSV",
            ai_tasks=["RAG-KG"],
            tracks=["crc_classics_rag_knowledge"],
            schema_ref="schemas/kg_triple.schema.json",
            join_keys=["head", "relation", "tail"],
            notes="✅ 已归档至 Google Drive 03_/tcm_mkg_multidim_kg，用于泛中医知识图谱补全",
            medical_system="tcm",
        ),
        _tier_b_entry(
            eid="zenodo-2026-cipn-neuropathy",
            name="Zenodo 2026 化疗诱导周围神经病变（CIPN/OIPN）开放临床与患者报告数据集",
            crc_tier="L0-CRC-Core",
            pillar="clinical-datasets",
            domain="crc-oncology",
            data_type="Structured-Clinical-EHR-Cohort",
            method="zenodo_doi",
            primary_url="https://zenodo.org/records/24953582",
            license_str="CC BY 4.0",
            size_tier="small(<50MB)",
            scale_summary="化疗相关周围神经毒性（CIPN/OIPN）临床评估与随访表型开源数据集",
            modality="CSV / XLSX",
            ai_tasks=["Agent-EHR", "Eval"],
            tracks=["crc_chemo_toxicity_management"],
            schema_ref="schemas/followup_event.schema.json",
            join_keys=["toxicity_key", "ctcae_grade"],
            notes="✅ 已归档至 Google Drive 03_/zenodo_2026_cipn_neuropathy，直接服务奥沙利铂 OIPN 随访研究",
        ),
        _tier_b_entry(
            eid="baai-industryinstruction-health",
            name="BAAI IndustryInstruction Health-Medicine 医疗指令微调与评测隔离集",
            crc_tier="L2-TCM-Foundation",
            pillar="training-and-models",
            domain="nlp-llm-kg",
            data_type="Instruction-Dialogue-SFT",
            method="hf_hub",
            primary_url="https://huggingface.co/datasets/BAAI/IndustryInstruction_Health-Medicine",
            license_str="Apache-2.0",
            size_tier="medium(50MB-2GB)",
            scale_summary="710 MB 中文医疗高质量 SFT 训练语料（02_）+ 1 MB 物理隔离评测集（04_），已零泄漏分仓",
            modality="Parquet",
            ai_tasks=["SFT", "Eval"],
            tracks=["crc_llm_training_and_eval"],
            schema_ref="schemas/sft_messages.schema.json",
            join_keys=["conversation_id"],
            notes="✅ 已完成 Train/Eval 物理分仓归档至 Google Drive 02_ 与 04_",
            medical_system="tcm-integrative",
        ),
        _tier_b_entry(
            eid="crc-chemo-toxicity-narratives-1394",
            name="结直肠癌围手术期与化疗毒性真实医患随访语料切片（1,394 条精准主诉挖掘）",
            crc_tier="L0-CRC-Core",
            pillar="training-and-models",
            domain="crc-oncology",
            data_type="Instruction-Dialogue-SFT",
            method="web_portal_manual",
            primary_url=GDRIVE_MIRROR,
            license_str="Layered Open (Apache-2.0 / Academic-Open per source)",
            size_tier="small(<50MB)",
            scale_summary="1,394 条患者主诉精准筛选的肠癌术后造口(915)、消化道黏膜炎(598)、化疗腹泻(539)、OIPN(147)、骨髓抑制(138)、DILI(34)、HFS(7) 真实问诊叙事",
            modality="JSONL",
            ai_tasks=["SFT", "Agent-EHR"],
            tracks=["crc_chemo_toxicity_management", "crc_syndrome_ehr_agent"],
            schema_ref="schemas/sft_messages.schema.json",
            join_keys=["toxicity_tags", "source_dataset"],
            notes="✅ 仅从 02_ 开源问诊训练集主诉字段精准挖掘（与 04_ 评测集零重叠），已归档至 Google Drive 01_/crc_mined_subsets/crc_chemo_toxicity_followup_narratives.jsonl",
            total_records=1394,
            crc_records=1394,
        ),
    ]

    for entry in upserts:
        if entry["id"] in by_id:
            lines[by_id[entry["id"]]] = entry
        else:
            by_id[entry["id"]] = len(lines)
            lines.append(entry)

    CATALOG_PATH.write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in lines) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    return len(lines)


def rebuild_pack_manifest() -> int:
    entries: List[str] = []
    for p in sorted(PACK_DIR.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(PACK_DIR).as_posix()
        if rel in ("MANIFEST.sha256", "LICENSE_DATA.md", "README.md"):
            continue
        entries.append(f"{_sha256(p)}  {rel}")
    (PACK_DIR / "MANIFEST.sha256").write_text("\n".join(entries) + "\n", encoding="utf-8", newline="\n")
    return len(entries)


def main() -> None:
    ap = argparse.ArgumentParser(description="Build v3.4.0 Data Lake materialized packs & SSOT dictionaries")
    ap.add_argument(
        "--lake-dir",
        default=os.environ.get("TCM_DATA_LAKE_DIR", "./data_lake/TCM_CRC_Agent_Data_Lake"),
        help="Path to local TCM_CRC_Agent_Data_Lake root directory",
    )
    args = ap.parse_args()
    lake = Path(args.lake_dir).resolve()
    if not lake.exists():
        raise SystemExit(f"Data lake directory not found: {lake}")

    counts: Dict[str, int] = {}

    # 1. NCI PRO-CTCAE zh-CN
    counts["nci_pro_ctcae_zh_cn"] = _write_jsonl_and_dict(
        build_pro_ctcae(lake),
        STD_DIR / "nci_pro_ctcae_zh_cn.jsonl",
        DICT_DIR / "nci_pro_ctcae_zh_cn.json",
        {
            "dictionary_id": "nci_pro_ctcae_zh_cn",
            "dataset_id": "nci-pro-ctcae-zh-cn-v1",
            "title": "NCI PRO-CTCAE v1.0 官方简体中文肿瘤患者自报告随访量表字典",
            "file_path": "db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl",
            "sqlite_table": "nci_pro_ctcae_zh_cn",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Public Domain (US NCI)",
            "primary_key": "pro_item_id",
            "join_keys": {
                "symptom_term_en": "nci_ctcae_v5_v6_full.ctcae_term",
                "symptom_term_zh": "symptom_mappings.standard_tcm_symptom",
            },
            "fields": [
                {"name": "schema", "type": "const(pro_ctcae_item.v1)", "nullable": False, "desc": "遵循 schemas/pro_ctcae_item.schema.json"},
                {"name": "pro_item_id", "type": "string", "nullable": False, "desc": "PRO-CTCAE 简体中文条目唯一主键"},
                {"name": "item_number", "type": "integer", "nullable": False, "desc": "NCI 官方症状组编号（1-80）"},
                {"name": "symptom_term_en", "type": "string", "nullable": False, "desc": "官方英文症状术语"},
                {"name": "symptom_term_zh", "type": "string", "nullable": False, "desc": "官方简体中文症状名称"},
                {"name": "sub_id", "type": "string", "nullable": False, "desc": "子问题编号（a/b/c）"},
                {"name": "attribute_type", "type": "enum(frequency|severity|interference|amount|presence|other)", "nullable": False, "desc": "评估维度（频次/严重度/生活干扰/有无）"},
                {"name": "question_zh", "type": "string", "nullable": False, "desc": "标准简体中文 7 天回顾随访问句"},
                {"name": "options_zh", "type": "array<string>", "nullable": False, "desc": "5 级或二分类官方中文选项列表"},
                {"name": "is_crc_core", "type": "boolean", "nullable": False, "desc": "是否为结直肠癌 30 项核心化疗随访症状组"},
                {"name": "source_version", "type": "string", "nullable": False, "desc": "官方发布版本"},
                {"name": "license", "type": "string", "nullable": False, "desc": "开源/公共领域协议"},
            ],
            "known_trap_ids": [],
            "schema_ref": "schemas/pro_ctcae_item.schema.json",
            "sqlite_columns": [
                "pro_item_id", "item_number", "symptom_term_en", "symptom_term_zh",
                "sub_id", "attribute_type", "question_zh", "options_zh_json",
                "is_crc_core", "source_version", "license",
            ],
        },
    )

    # 2. NCI CTCAE v5.0 & v6.0 Full
    counts["nci_ctcae_v5_v6_full"] = _write_jsonl_and_dict(
        build_ctcae_v5_v6(lake),
        STD_DIR / "nci_ctcae_v5_v6_full.jsonl",
        DICT_DIR / "nci_ctcae_v5_v6_full.json",
        {
            "dictionary_id": "nci_ctcae_v5_v6_full",
            "dataset_id": "nci-ctcae-v5-v6-full",
            "title": "NCI CTCAE v5.0 & v6.0 全量肿瘤不良事件分级与 MedDRA 编码字典",
            "file_path": "db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl",
            "sqlite_table": "nci_ctcae_v5_v6_full",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Public Domain (US NCI)",
            "primary_key": "term_id",
            "join_keys": {
                "ctcae_term": "ctcae_grades.ctcae_term / nci_pro_ctcae_zh_cn.symptom_term_en",
                "meddra_v5_code": "MedDRA v20.1 LLT",
                "meddra_v6_code": "MedDRA v28.0 LLT",
            },
            "fields": [
                {"name": "schema", "type": "const(ctcae_full_term.v1)", "nullable": False, "desc": "遵循 schemas/ctcae_full_term.schema.json"},
                {"name": "term_id", "type": "string", "nullable": False, "desc": "CTCAE 合并术语唯一主键"},
                {"name": "ctcae_term", "type": "string", "nullable": False, "desc": "CTCAE 标准英文不良事件名称"},
                {"name": "meddra_v5_code", "type": "string", "nullable": False, "desc": "CTCAE v5.0 对应 MedDRA v20.1 编码"},
                {"name": "meddra_v6_code", "type": "string", "nullable": False, "desc": "CTCAE v6.0 对应 MedDRA v28.0 编码"},
                {"name": "soc", "type": "string", "nullable": False, "desc": "系统器官分类 (MedDRA SOC)"},
                {"name": "grade_1", "type": "string", "nullable": False, "desc": "1 级轻度标准"},
                {"name": "grade_2", "type": "string", "nullable": False, "desc": "2 级中度标准"},
                {"name": "grade_3", "type": "string", "nullable": False, "desc": "3 级重度标准"},
                {"name": "grade_4", "type": "string", "nullable": False, "desc": "4 级危及生命标准"},
                {"name": "grade_5", "type": "string", "nullable": False, "desc": "5 级死亡标准"},
                {"name": "definition", "type": "string", "nullable": False, "desc": "官方临床定义"},
                {"name": "in_v5", "type": "boolean", "nullable": False, "desc": "是否收录于 CTCAE v5.0"},
                {"name": "in_v6", "type": "boolean", "nullable": False, "desc": "是否收录于 CTCAE v6.0"},
                {"name": "is_crc_core", "type": "boolean", "nullable": False, "desc": "是否为结直肠癌 28 项高频核心毒副反应"},
                {"name": "license", "type": "string", "nullable": False, "desc": "公共领域协议"},
            ],
            "known_trap_ids": [],
            "schema_ref": "schemas/ctcae_full_term.schema.json",
            "sqlite_columns": [
                "term_id", "ctcae_term", "meddra_v5_code", "meddra_v6_code", "soc",
                "grade_1", "grade_2", "grade_3", "grade_4", "grade_5", "definition",
                "in_v5", "in_v6", "is_crc_core", "license",
            ],
        },
    )

    # 3. Zenodo 2026 Pan-TCM Safety Rules & Rx Repair
    counts["tcm_rx_safety_repair_rules"] = _write_jsonl_and_dict(
        build_tcm_rx_safety_repair(lake),
        STD_DIR / "tcm_rx_safety_repair_rules.jsonl",
        DICT_DIR / "tcm_rx_safety_repair_rules.json",
        {
            "dictionary_id": "tcm_rx_safety_repair_rules",
            "dataset_id": "zenodo-2026-tcm-rx-safety-repair",
            "title": "中国药典 115 条中药审方规则、毒性极量、155 炮制别名与 42 替代修复组字典",
            "file_path": "db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl",
            "sqlite_table": "tcm_rx_safety_repair_rules",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "CC BY 4.0",
            "primary_key": "record_id",
            "join_keys": {
                "subject_herb": "tcm_safety_interactions.tcm_canonical / classical_formulas_174.herb_standard_name",
                "object_or_canonical": "tcm_safety_interactions.partner_entity",
            },
            "fields": [
                {"name": "schema", "type": "const(tcm_rx_safety_repair.v1)", "nullable": False, "desc": "遵循 schemas/tcm_rx_safety_repair.schema.json"},
                {"name": "record_id", "type": "string", "nullable": False, "desc": "药典审方与修复记录唯一主键"},
                {"name": "record_kind", "type": "enum(safety_rule|dose_verification|herb_alias|substitution_group)", "nullable": False, "desc": "记录子类型（安全规则/剂量核验/炮制别名/功效替代组）"},
                {"name": "rule_type", "type": "string", "nullable": False, "desc": "细分规则类别"},
                {"name": "subject_herb", "type": "string", "nullable": False, "desc": "主体中药、别名或功效组名"},
                {"name": "object_or_canonical", "type": "string", "nullable": False, "desc": "配伍药、药典标准名或替代成员列表"},
                {"name": "trigger_or_processing", "type": "string", "nullable": False, "desc": "触发条件、药典剂量范围或炮制方式"},
                {"name": "dose_max_g", "type": "string", "nullable": False, "desc": "最大日剂量上限（克）"},
                {"name": "action_or_strength", "type": "string", "nullable": False, "desc": "审方处置动作、核验结论或替代强度"},
                {"name": "risk_or_toxicity", "type": "string", "nullable": False, "desc": "风险档位、毒性等级或炮制毒性增减标记"},
                {"name": "evidence_text", "type": "string", "nullable": False, "desc": "药典依据原文或替代机理说明"},
                {"name": "source_ref", "type": "string", "nullable": False, "desc": "中国药典页码与 Zenodo DOI 溯源"},
                {"name": "license", "type": "string", "nullable": False, "desc": "开源许可"},
            ],
            "known_trap_ids": ["TRAP-013"],
            "schema_ref": "schemas/tcm_rx_safety_repair.schema.json",
            "sqlite_columns": [
                "record_id", "record_kind", "rule_type", "subject_herb",
                "object_or_canonical", "trigger_or_processing", "dose_max_g",
                "action_or_strength", "risk_or_toxicity", "evidence_text",
                "source_ref", "license",
            ],
        },
    )

    # 4. 174 Classical Formulas
    counts["classical_formulas_174"] = _write_jsonl_and_dict(
        build_classical_formulas_174(lake),
        CLASSICS_DIR / "classical_formulas_174.jsonl",
        DICT_DIR / "classical_formulas_174.json",
        {
            "dictionary_id": "classical_formulas_174",
            "dataset_id": "174",
            "title": "174 首经典名方规范化药味、药典核对剂量与君臣佐使配伍字典",
            "file_path": "db/packs/crc-tcm/classics_rag/classical_formulas_174.jsonl",
            "sqlite_table": "classical_formulas_174",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "CC BY 4.0",
            "primary_key": "row_id",
            "join_keys": {
                "formula_name": "crc_guideline_anchors.classical_formulas_csv / crc_master_rule_cards.then_formula",
                "herb_standard_name": "tcm_rx_safety_repair_rules.subject_herb / crc_pharmacology_kg.head",
            },
            "fields": [
                {"name": "schema", "type": "const(classical_formula_item.v1)", "nullable": False, "desc": "遵循 schemas/classical_formula_item.schema.json"},
                {"name": "row_id", "type": "string", "nullable": False, "desc": "名方药味行唯一主键"},
                {"name": "formula_name", "type": "string", "nullable": False, "desc": "经典名方标准名称"},
                {"name": "herb_standard_name", "type": "string", "nullable": False, "desc": "规范化中药标准名"},
                {"name": "verified_dose", "type": "string", "nullable": False, "desc": "核对后的中药剂量数值"},
                {"name": "dose_unit", "type": "string", "nullable": False, "desc": "核对后的剂量单位（克/枚/毫升等）"},
                {"name": "jun_chen_zuo_shi", "type": "string", "nullable": False, "desc": "方剂配伍地位（君/臣/佐/使）"},
                {"name": "source_doi", "type": "string", "nullable": False, "desc": "ScienceDB DOI (10.57760/sciencedb.25857)"},
                {"name": "license", "type": "string", "nullable": False, "desc": "开源许可"},
            ],
            "known_trap_ids": [],
            "schema_ref": "schemas/classical_formula_item.schema.json",
            "sqlite_columns": [
                "row_id", "formula_name", "herb_standard_name", "verified_dose",
                "dose_unit", "jun_chen_zuo_shi", "source_doi", "license",
            ],
        },
    )

    # 5. WHO ICD-11 TM1 & CRC Oncology Codes
    counts["who_icd11_tm1_oncology"] = _write_jsonl_and_dict(
        build_who_icd11(lake),
        STD_DIR / "who_icd11_tm1_oncology.jsonl",
        DICT_DIR / "who_icd11_tm1_oncology.json",
        {
            "dictionary_id": "who_icd11_tm1_oncology",
            "dataset_id": "who-icd-11-26-tm1-tm2",
            "title": "WHO ICD-11 第 26 章传统医学病证（TM1 478 码）与结直肠癌 2B90–2B93 编码字典",
            "file_path": "db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl",
            "sqlite_table": "who_icd11_tm1_oncology",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "CC BY-ND 3.0 IGO (WHO ICD-11 Reference)",
            "primary_key": "icd11_code",
            "join_keys": {
                "icd11_code": "ontology_alignment.disease_anchors.icd11_western / WHO ICD-11 TM1",
            },
            "fields": [
                {"name": "schema", "type": "const(icd11_code.v1)", "nullable": False, "desc": "遵循 schemas/icd11_code.schema.json"},
                {"name": "icd11_code", "type": "string", "nullable": False, "desc": "WHO ICD-11 MMS 标准编码"},
                {"name": "description_en", "type": "string", "nullable": False, "desc": "官方英文编码描述"},
                {"name": "chapter_group", "type": "enum(TM1_DISORDER_OR_PATTERN|TM1_HERBAL_HARM_PL01|CRC_NEOPLASM_2B90)", "nullable": False, "desc": "编码章节归属（TM1 病证 / PL01 传统药物损伤 / 2B90 结直肠肿瘤）"},
                {"name": "is_tm1", "type": "boolean", "nullable": False, "desc": "是否属于第 26 章传统医学 TM1"},
                {"name": "is_crc", "type": "boolean", "nullable": False, "desc": "是否属于结直肠癌肿瘤编码"},
                {"name": "source_ref", "type": "string", "nullable": False, "desc": "WHO ICD-11 章节出处"},
                {"name": "license", "type": "string", "nullable": False, "desc": "WHO 协议声明"},
            ],
            "known_trap_ids": [],
            "schema_ref": "schemas/icd11_code.schema.json",
            "sqlite_columns": [
                "icd11_code", "description_en", "chapter_group", "is_tm1",
                "is_crc", "source_ref", "license",
            ],
        },
    )

    # 6. Unified Oncology Drug Safety, DILI, PGx & Major DDI
    counts["oncology_drug_safety_pgx"] = _write_jsonl_and_dict(
        build_oncology_drug_safety(lake),
        STD_DIR / "oncology_drug_safety_pgx.jsonl",
        DICT_DIR / "oncology_drug_safety_pgx.json",
        {
            "dictionary_id": "oncology_drug_safety_pgx",
            "dataset_id": "oncology-drug-safety-pgx-v1",
            "title": "肿瘤药物安全（OpenFDA/ATC）、肝毒性（LiverTox/DILIrank）、药物基因组学（ClinPGx）与 Major DDI 融合字典",
            "file_path": "db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl",
            "sqlite_table": "oncology_drug_safety_pgx",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Layered Open (US Public Domain / CC BY-SA 4.0 / CC BY-NC 4.0)",
            "primary_key": "safety_record_id",
            "join_keys": {
                "drug_or_herb": "tcm_safety_interactions.partner_entity / tcm_safety_interactions.tcm_canonical",
                "who_atc_codes": "WHO ATC",
                "partner_or_gene": "UniProt / HGNC Gene Symbol",
            },
            "fields": [
                {"name": "schema", "type": "const(oncology_drug_safety.v1)", "nullable": False, "desc": "遵循 schemas/oncology_drug_safety.schema.json"},
                {"name": "safety_record_id", "type": "string", "nullable": False, "desc": "肿瘤药物安全记录唯一主键"},
                {"name": "source_domain", "type": "enum(openfda_label_atc|nih_livertox_dili|fda_dilirank_dilist|clinpgx_pgx|ddinter2_major_ddi)", "nullable": False, "desc": "来源子域"},
                {"name": "drug_or_herb", "type": "string", "nullable": False, "desc": "主体西药或草药/补充剂名称"},
                {"name": "partner_or_gene", "type": "string", "nullable": False, "desc": "相互作用药物、PGx 代谢酶基因位点或类别标签"},
                {"name": "who_atc_codes", "type": "string", "nullable": False, "desc": "WHO ATC 解剖治疗化学分类码"},
                {"name": "severity_or_grade", "type": "string", "nullable": False, "desc": "黑框警告、LiverTox A-E、DILIrank 或 Major DDI 分级"},
                {"name": "evidence_tier", "type": "enum(L1_REGULATORY|L2_CLINICAL_PGX|L2_CURATED_DDI)", "nullable": False, "desc": "统一循证分级"},
                {"name": "summary", "type": "string", "nullable": False, "desc": "结构化安全摘要与机制要点"},
                {"name": "source_dataset", "type": "string", "nullable": False, "desc": "上游数据湖模块名"},
                {"name": "source_url", "type": "string", "nullable": False, "desc": "官方溯源 URL"},
                {"name": "license", "type": "string", "nullable": False, "desc": "记录级上游开源协议"},
            ],
            "known_trap_ids": [],
            "schema_ref": "schemas/oncology_drug_safety.schema.json",
            "sqlite_columns": [
                "safety_record_id", "source_domain", "drug_or_herb", "partner_or_gene",
                "who_atc_codes", "severity_or_grade", "evidence_tier", "summary",
                "source_dataset", "source_url", "license",
            ],
        },
    )

    # 7. CRC + TCM Clinical Trials, PMC-OA Studies & Dev70 Case Reports (0 eval30 leakage)
    counts["crc_clinical_evidence_anchors"] = _write_jsonl_and_dict(
        build_crc_clinical_evidence_anchors(lake),
        CASES_DIR / "crc_clinical_evidence_anchors.jsonl",
        DICT_DIR / "crc_clinical_evidence_anchors.json",
        {
            "dictionary_id": "crc_clinical_evidence_anchors",
            "dataset_id": "crc-clinical-evidence-anchors-v1",
            "title": "结直肠癌中医药注册临床试验(82)、PMC-OA 循证研究(203)与 Dev70 病例报告锚点字典（零 Eval30 泄漏）",
            "file_path": "db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl",
            "sqlite_table": "crc_clinical_evidence_anchors",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Public Domain / CC BY 4.0",
            "primary_key": "evidence_id",
            "join_keys": {
                "registry_or_pmcid": "ClinicalTrials NCT / PMC Open Access PMCID",
                "pmid_or_status": "crc_literature.pmid",
            },
            "fields": [
                {"name": "schema", "type": "const(clinical_evidence_anchor.v1)", "nullable": False, "desc": "遵循 schemas/clinical_evidence_anchor.schema.json"},
                {"name": "evidence_id", "type": "string", "nullable": False, "desc": "循证锚点唯一主键"},
                {"name": "evidence_type", "type": "enum(clinicaltrials_nct|pmc_oa_study|pmc_oa_case_dev70)", "nullable": False, "desc": "循证条目类型"},
                {"name": "registry_or_pmcid", "type": "string", "nullable": False, "desc": "ClinicalTrials NCT 编号或 PMC PMCID"},
                {"name": "pmid_or_status", "type": "string", "nullable": False, "desc": "PMID 或试验状态/分期/入组例数"},
                {"name": "year_or_start", "type": "string", "nullable": False, "desc": "发表年份或试验启动日期"},
                {"name": "title", "type": "string", "nullable": False, "desc": "临床试验或论文标题"},
                {"name": "interventions", "type": "string", "nullable": False, "desc": "涉及的中医药/针灸/化疗干预方案"},
                {"name": "outcomes_or_toxicities", "type": "string", "nullable": False, "desc": "主要终点指标、毒性标签或基因实体"},
                {"name": "split_guard", "type": "enum(open_registry|open_evidence|dev70_disjoint_from_eval30)", "nullable": False, "desc": "防数据泄漏分区标记（已硬校验与 Eval30 零重叠）"},
                {"name": "source_url", "type": "string", "nullable": False, "desc": "官方公开访问链接"},
                {"name": "license", "type": "string", "nullable": False, "desc": "上游许可声明"},
            ],
            "known_trap_ids": [],
            "schema_ref": "schemas/clinical_evidence_anchor.schema.json",
            "sqlite_columns": [
                "evidence_id", "evidence_type", "registry_or_pmcid", "pmid_or_status",
                "year_or_start", "title", "interventions", "outcomes_or_toxicities",
                "split_guard", "source_url", "license",
            ],
        },
    )

    total_cat = upsert_catalog(counts)
    manifest_n = rebuild_pack_manifest()
    print(json.dumps({
        "materialized_v34_tables": counts,
        "catalog_total_entries": total_cat,
        "manifest_files_verified": manifest_n,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
