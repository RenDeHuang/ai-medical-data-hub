#!/usr/bin/env python3
"""compile_db.py — v3.4.0 SSOT Compiler for TCM-CRC AI Data Hub.

Reads SSOT strictly from:
  - hub-manifest.json
  - contracts/*.json
  - registry/catalog_tcm_crc.jsonl
  - registry/data_dictionaries/*.json
  - registry/known_traps.json
  - db/ontology/*
  - db/packs/crc-tcm/*

Outputs (deterministic, compiled, read-only):
  - db/tcm_ai_hub.sqlite (24 materialized core tables + 4 governance tables + 19 FTS5 virtual tables)
  - db/packs/crc-tcm/README.md (compiled L0/L1/L2 table & schema manifest)
  - db/catalog_tcm.jsonl (backwards-compatible flat view)
  - docs/generated/*.md
  - docs/AI_TASKS_INDEX.md, docs/DATA_TAXONOMY.md, docs/TCM_ACCESS_AND_EHR_INDEX.md
"""
from __future__ import annotations

import csv
import json
import sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTRACTS_DIR = ROOT / "contracts"
REGISTRY_DIR = ROOT / "registry"
DICT_DIR = REGISTRY_DIR / "data_dictionaries"
DB_DIR = ROOT / "db"
DOCS_DIR = ROOT / "docs"
GEN_DOCS_DIR = DOCS_DIR / "generated"
SQLITE_PATH = DB_DIR / "tcm_ai_hub.sqlite"

REQUIRED_TOP_KEYS = {
    "id", "medical_system", "name", "crc_tier", "resource_pillar",
    "domain", "data_type", "hosting_tier", "quality_badge",
    "acquisition", "inventory", "research_utility", "structure",
}

TASK_META = [
    ("CPT", "1. 继续预训练与古籍语料 (CPT & Classics)", "古籍经典全文、中医教材、行业清洗预训练语料与多模态图文交错语料"),
    ("SFT", "2. 指令微调与多轮问诊训练 (SFT & Dialogue)", "中医单轮知识问答、真实医患多轮问诊对话、国标术语解释与辨证思维链微调集"),
    ("Model-Backbone", "3. 开源中医与中文医疗模型权重 (Open TCM/Medical Models)", "可直接用于结直肠癌专病 LoRA/SFT 微调或零样本对比基线的开源模型家族"),
    ("RAG-KG", "4. 中药药理、菌群与知识图谱 (Pharmacology, Microbiome & RAG-KG)", "抗肠癌中药药理库、免疫肿瘤靶点、药效转录谱、肠道菌群互作、药典与证候本体"),
    ("Agent-EHR", "5. 结直肠癌及中医临床 EHR 与智能体 (Clinical EHR & CRC Agent)", "结直肠癌 292 例脱敏住院病案、真实世界脱敏门诊/住院病历、名医处方与分步辨证决策集"),
    ("Guideline-Anchor", "6. 诊疗指南、临床标准与 AI 报告规范 (Guidelines & Standards)", "结直肠癌中医/中西医结合/CSCO/CACA/NCCN 权威指南官方索引、CTCAE v5.0、GB/T 16751 与 TRIPOD+AI"),
    ("VLM", "7. 四诊多模态视觉与针灸空间 (Tongue / Herb / Acupoint VLM)", "标准化病理多标签舌象图像、中药材视觉集、361 穴位三维坐标与操作视频"),
    ("Eval", "8. 中医执业考试与能力评测基准 (Exams & Benchmarks / Eval)", "国家与台湾执业中医师考题、辨证论治评测、处方安全审核基准与执业中医师人类基线"),
]

PILLAR_LABELS = {
    "clinical-datasets": "临床与专病数据集",
    "training-and-models": "模型训练语料与开源中医模型",
    "classics-and-knowledge": "中医古籍与方药知识图谱",
    "guidelines-and-standards": "诊疗指南、编码与报告标准",
    "exams-and-benchmarks": "考试题库与 AI 评测基准",
    "pharmacology-and-omics": "药理靶点、转录组与肠道菌群",
}

TIER_ORDER = {"L0-CRC-Core": 0, "L1-CRC-Adjacent": 1, "L2-TCM-Foundation": 2}
HOSTING_ORDER = {
    "Tier-A-InRepo": 0,
    "Tier-B-OpenDownload": 1,
    "Tier-C-WebOrDUA": 2,
    "Tier-D-BrokenOrDemo": 3,
}

DATA_TYPE_DESC = {
    "Pharmacology-Omics-Relational": "中药系统药理、组学与肠道菌群关系库（草药–成分–靶点、抗癌细胞系活性、药效转录谱、菌群互作）",
    "Multimodal-Vision-Signal": "四诊多模态图像与三维空间数据（标准化舌象、中药材图、针灸 3D 经穴坐标）",
    "Instruction-Dialogue-SFT": "大模型指令微调与医患问诊对话流（真实多轮中医问诊、精校问答对、方药指令）",
    "Structured-Clinical-EHR-Cohort": "中医临床电子病历（EHR）与处方队列（结直肠癌住院病案、专科门诊随访、脱敏处方病历）",
    "Unstructured-Text-Corpus": "中医古籍典籍与循证文献语料（700+ 古医籍全文、教材预训练语料、肠癌 PubMed 循证题录）",
    "Evaluation-Benchmark-QA": "中医执业考试与大模型评测集（国家/台湾医考、辨证思维评测、处方安全审核与人类医生基线）",
    "Ontology-Terminology-Standard": "中医临床术语、病证编码与毒副反应标准（GB/T 16751、WHO ICD-11 TM1、SNOMED-TCM）",
    "Clinical-Guideline-Standard": "结直肠癌中西医诊疗指南官方索引、CTCAE v5.0 分级与 TRIPOD+AI/CONSORT-AI 报告规范",
    "Open-Model-Weights": "开源中医及中文医疗大模型权重与微调框架（ShizhenGPT、Zhongjing、HuatuoGPT-II 等）",
    "Knowledge-Graph-Triples": "中医药实体关系知识图谱（症状/证候/方药/古籍溯源三元组）",
    "Portal-Index-Meta": "中医药权威数据中心与注册检索门户（中国中医科学院、NGDC、ScienceDB 等）",
}


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_contracts(
    items: list[dict],
    dicts: list[dict],
    playbooks: list[dict],
    traps: list[dict],
) -> None:
    schema = load_json(CONTRACTS_DIR / "dataset_contract.schema.json")
    props = schema["properties"]
    valid_tiers = set(props["crc_tier"]["enum"])
    valid_pillars = set(props["resource_pillar"]["enum"])
    valid_domains = set(props["domain"]["enum"])
    valid_dtypes = set(props["data_type"]["enum"])
    valid_hosting = set(props["hosting_tier"]["enum"])
    valid_methods = set(props["acquisition"]["properties"]["method"]["enum"])

    ids: set[str] = set()
    for it in items:
        missing = REQUIRED_TOP_KEYS - set(it.keys())
        if missing:
            raise ValueError(f"Entry {it.get('id')} missing top keys: {missing}")
        if it["id"] in ids:
            raise ValueError(f"Duplicate entry id: {it['id']}")
        ids.add(it["id"])
        if it["crc_tier"] not in valid_tiers:
            raise ValueError(f"{it['id']} invalid crc_tier: {it['crc_tier']}")
        if it["resource_pillar"] not in valid_pillars:
            raise ValueError(f"{it['id']} invalid resource_pillar: {it['resource_pillar']}")
        if it["domain"] not in valid_domains:
            raise ValueError(f"{it['id']} invalid domain: {it['domain']}")
        if it["data_type"] not in valid_dtypes:
            raise ValueError(f"{it['id']} invalid data_type: {it['data_type']}")
        if it["hosting_tier"] not in valid_hosting:
            raise ValueError(f"{it['id']} invalid hosting_tier: {it['hosting_tier']}")
        if it["acquisition"]["method"] not in valid_methods:
            raise ValueError(f"{it['id']} invalid acquisition.method: {it['acquisition']['method']}")
        dref = it["structure"].get("dictionary_ref")
        if dref and not (ROOT / dref).exists():
            raise ValueError(f"{it['id']} references missing dictionary: {dref}")

    for d in dicts:
        if d["dataset_id"] not in ids:
            raise ValueError(f"Dictionary {d['dictionary_id']} references unknown dataset_id: {d['dataset_id']}")
        if not (ROOT / d["file_path"]).exists():
            raise ValueError(f"Dictionary {d['dictionary_id']} file_path missing on disk: {d['file_path']}")

    for pb in playbooks:
        for field in ("primary_datasets_l0", "supporting_datasets_l1_l2", "recommended_models", "recommended_guidelines"):
            for ref in pb.get(field, []):
                if ref not in ids:
                    raise ValueError(f"Playbook {pb['id']}.{field} references unknown id: {ref}")

    for tr in traps:
        for ref in tr.get("dataset_ids", []):
            if ref not in ids:
                raise ValueError(f"Trap {tr['trap_id']} references unknown dataset_id: {ref}")


def sync_legacy_catalog(items: list[dict]) -> None:
    flat_lines = []
    for it in items:
        flat = {
            "id": it["id"],
            "medical_system": it["medical_system"],
            "name": it["name"],
            "crc_tier": it["crc_tier"],
            "resource_pillar": it["resource_pillar"],
            "primary_url": it["acquisition"]["primary_url"],
            "all_urls": it["acquisition"].get("all_urls", [it["acquisition"]["primary_url"]]),
            "domain": it["domain"],
            "data_type": it["data_type"],
            "ai_tasks": it["research_utility"]["ai_tasks"],
            "hosting_tier": it["hosting_tier"],
            "quality_badge": it["quality_badge"],
            "scale": it["inventory"]["scale_summary"],
            "modality": it["inventory"]["modality"],
            "access": it["acquisition"]["access"],
            "license": it["acquisition"]["license"],
            "notes": it.get("notes", ""),
            "doc_views": it.get("doc_views", []),
        }
        flat_lines.append(json.dumps(flat, ensure_ascii=False))
    (DB_DIR / "catalog_tcm.jsonl").write_text("\n".join(flat_lines) + "\n", encoding="utf-8")


def build_sqlite(
    items: list[dict],
    dicts: list[dict],
    playbooks: list[dict],
    traps: list[dict],
) -> dict[str, int]:
    if SQLITE_PATH.exists():
        SQLITE_PATH.unlink()
    conn = sqlite3.connect(SQLITE_PATH)
    cur = conn.cursor()

    cur.executescript("""
    PRAGMA journal_mode = DELETE;

    CREATE TABLE catalog (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        crc_tier TEXT NOT NULL,
        resource_pillar TEXT NOT NULL,
        primary_url TEXT NOT NULL,
        acquisition_method TEXT NOT NULL,
        download_cmd TEXT NOT NULL,
        domain TEXT NOT NULL,
        data_type TEXT NOT NULL,
        ai_tasks_csv TEXT NOT NULL,
        research_tracks_csv TEXT NOT NULL,
        hosting_tier TEXT NOT NULL,
        quality_badge TEXT NOT NULL,
        materialized_in_repo INTEGER NOT NULL,
        scale TEXT,
        modality TEXT,
        access TEXT,
        license TEXT,
        dictionary_ref TEXT,
        notes TEXT,
        contract_json TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE catalog_fts USING fts5(
        id, name, crc_tier, resource_pillar, domain, data_type, ai_tasks_csv, research_tracks_csv, scale, notes,
        content='catalog', content_rowid='rowid'
    );

    CREATE TABLE data_dictionaries (
        dictionary_id TEXT PRIMARY KEY,
        dataset_id TEXT NOT NULL,
        title TEXT NOT NULL,
        file_path TEXT NOT NULL,
        sqlite_table TEXT,
        format TEXT NOT NULL,
        license TEXT NOT NULL,
        row_count INTEGER NOT NULL,
        sha256 TEXT NOT NULL,
        dictionary_json TEXT NOT NULL
    );

    CREATE TABLE research_playbooks (
        id TEXT PRIMARY KEY,
        title_zh TEXT NOT NULL,
        title_en TEXT NOT NULL,
        keywords_csv TEXT NOT NULL,
        playbook_json TEXT NOT NULL
    );

    CREATE TABLE known_traps (
        trap_id TEXT PRIMARY KEY,
        severity TEXT NOT NULL,
        category TEXT NOT NULL,
        dataset_ids_csv TEXT NOT NULL,
        title TEXT NOT NULL,
        detail TEXT NOT NULL,
        mitigation TEXT NOT NULL,
        trap_json TEXT NOT NULL
    );

    CREATE TABLE syndromes (
        syndrome_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        definition TEXT,
        typical_manifestations TEXT
    );
    CREATE VIRTUAL TABLE syndromes_fts USING fts5(
        name, definition, typical_manifestations,
        content='syndromes', content_rowid='syndrome_id'
    );

    CREATE TABLE symptom_mappings (
        colloquial_term TEXT PRIMARY KEY,
        standard_tcm_symptom TEXT NOT NULL
    );

    CREATE TABLE ctcae_grades (
        toxicity_key TEXT NOT NULL,
        ctcae_term TEXT NOT NULL,
        zh_name TEXT NOT NULL,
        ncit_code TEXT,
        meddra_code TEXT,
        grade INTEGER NOT NULL,
        grade_ncit_code TEXT,
        criteria TEXT NOT NULL,
        PRIMARY KEY (toxicity_key, grade)
    );

    CREATE TABLE tcm_oncology_endpoints (
        endpoint_zh TEXT PRIMARY KEY,
        pubmed_corpus_mentions INTEGER NOT NULL
    );

    CREATE TABLE crc_pharmacology_bridges (
        slug TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        url TEXT NOT NULL,
        filter_strategy TEXT NOT NULL
    );

    CREATE TABLE crc_clinical_cases (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT NOT NULL,
        lcd_id TEXT,
        lcd_name TEXT,
        syndrome TEXT,
        norm_syndrome TEXT,
        chief_complaint TEXT,
        description TEXT,
        detection TEXT,
        split TEXT
    );
    CREATE VIRTUAL TABLE crc_cases_fts USING fts5(
        user_id, norm_syndrome, chief_complaint, description, detection,
        content='crc_clinical_cases', content_rowid='record_id'
    );

    CREATE TABLE crc_literature (
        pmid TEXT PRIMARY KEY,
        doi TEXT,
        year TEXT,
        journal TEXT,
        study_type TEXT,
        modalities TEXT,
        question TEXT,
        is_human_clinical TEXT,
        title TEXT,
        mesh TEXT
    );
    CREATE VIRTUAL TABLE crc_lit_fts USING fts5(
        pmid, study_type, modalities, question, title, mesh,
        content='crc_literature', content_rowid='rowid', detail='column'
    );

    CREATE TABLE crc_if10_questions (
        question_id INTEGER PRIMARY KEY AUTOINCREMENT,
        pmid TEXT NOT NULL,
        topics_csv TEXT NOT NULL,
        question TEXT NOT NULL,
        confidence REAL NOT NULL
    );
    CREATE VIRTUAL TABLE crc_if10_fts USING fts5(
        pmid, topics_csv, question,
        content='crc_if10_questions', content_rowid='question_id'
    );

    CREATE TABLE crc_dialogues_sft (
        id TEXT PRIMARY KEY,
        dataset TEXT NOT NULL,
        task_type TEXT NOT NULL,
        department TEXT,
        split TEXT NOT NULL,
        turn_count INTEGER NOT NULL,
        messages_json TEXT NOT NULL,
        source_dataset TEXT NOT NULL,
        source_id TEXT NOT NULL,
        source_license TEXT NOT NULL,
        funnel_tier TEXT NOT NULL,
        matched_anchors_csv TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE crc_dialogues_fts USING fts5(
        id, department, messages_json, matched_anchors_csv,
        content='crc_dialogues_sft', content_rowid='rowid'
    );

    CREATE TABLE crc_classics_rag (
        passage_id TEXT PRIMARY KEY,
        book_code TEXT NOT NULL,
        book_title TEXT NOT NULL,
        author TEXT,
        dynasty TEXT,
        year TEXT,
        chapter TEXT,
        section TEXT,
        classical_category TEXT NOT NULL,
        content TEXT NOT NULL,
        source_dataset TEXT NOT NULL,
        source_id TEXT NOT NULL,
        source_license TEXT NOT NULL,
        matched_anchors_csv TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE crc_classics_fts USING fts5(
        passage_id, book_title, dynasty, chapter, section, classical_category, content,
        content='crc_classics_rag', content_rowid='rowid'
    );

    CREATE TABLE crc_master_cases (
        case_id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        disease_tcm TEXT,
        disease_western TEXT,
        chief_complaint TEXT,
        present_illness TEXT,
        tongue TEXT,
        pulse TEXT,
        syndromes_csv TEXT,
        treatment_rule TEXT,
        prescription_herbs_csv TEXT,
        quality_flags_csv TEXT,
        source_dataset TEXT NOT NULL,
        source_id TEXT NOT NULL,
        source_license TEXT NOT NULL
    );

    CREATE TABLE crc_exam_bench (
        bench_id TEXT PRIMARY KEY,
        eval_track TEXT NOT NULL,
        question_type TEXT NOT NULL,
        question TEXT NOT NULL,
        options_json TEXT NOT NULL,
        answer TEXT NOT NULL,
        explanation TEXT,
        human_doctor_acc REAL,
        split TEXT NOT NULL,
        source_dataset TEXT NOT NULL,
        source_id TEXT NOT NULL,
        source_license TEXT NOT NULL,
        funnel_tier TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE crc_exam_fts USING fts5(
        bench_id, eval_track, question_type, question, options_json, explanation, source_dataset,
        content='crc_exam_bench', content_rowid='rowid'
    );

    CREATE TABLE crc_pharmacology_kg (
        triple_id TEXT PRIMARY KEY,
        head TEXT NOT NULL,
        head_type TEXT NOT NULL,
        relation TEXT NOT NULL,
        tail TEXT NOT NULL,
        tail_type TEXT NOT NULL,
        evidence TEXT,
        crc_anchor TEXT NOT NULL,
        source TEXT NOT NULL,
        source_id TEXT NOT NULL,
        source_license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE crc_pharmacology_kg_fts USING fts5(
        triple_id, head, head_type, relation, tail, tail_type, evidence, crc_anchor, source,
        content='crc_pharmacology_kg', content_rowid='rowid', detail='column'
    );

    CREATE TABLE crc_microbiome_kg (
        triple_id TEXT PRIMARY KEY,
        head TEXT NOT NULL,
        head_type TEXT NOT NULL,
        relation TEXT NOT NULL,
        tail TEXT NOT NULL,
        tail_type TEXT NOT NULL,
        evidence TEXT,
        crc_anchor TEXT NOT NULL,
        source TEXT NOT NULL,
        source_id TEXT NOT NULL,
        source_license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE crc_microbiome_kg_fts USING fts5(
        triple_id, head, head_type, relation, tail, tail_type, evidence, crc_anchor, source,
        content='crc_microbiome_kg', content_rowid='rowid'
    );

    CREATE TABLE crc_guideline_anchors (
        anchor_id TEXT PRIMARY KEY,
        anchor_category TEXT NOT NULL,
        stage_or_phase TEXT NOT NULL,
        molecular_or_ctcae_tag TEXT NOT NULL,
        tcm_syndromes_csv TEXT NOT NULL,
        treatment_principle TEXT NOT NULL,
        classical_formulas_csv TEXT NOT NULL,
        patent_medicines_csv TEXT NOT NULL,
        guideline_sources_csv TEXT NOT NULL,
        evidence_note TEXT
    );

    CREATE TABLE tcm_safety_interactions (
        interaction_id TEXT PRIMARY KEY,
        interaction_category TEXT NOT NULL,
        tcm_entity TEXT NOT NULL,
        tcm_canonical TEXT NOT NULL,
        tcm_processing_variants_csv TEXT NOT NULL,
        partner_entity TEXT NOT NULL,
        partner_type TEXT NOT NULL,
        route TEXT NOT NULL,
        polarity TEXT NOT NULL,
        severity TEXT NOT NULL,
        action TEXT NOT NULL,
        mechanism_summary TEXT NOT NULL,
        clinical_management TEXT NOT NULL,
        evidence_level TEXT NOT NULL,
        source_ref TEXT NOT NULL,
        disease_scope TEXT NOT NULL,
        molecular_refs_json TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE tcm_safety_interactions_fts USING fts5(
        interaction_id, interaction_category, tcm_entity, tcm_canonical, tcm_processing_variants_csv,
        partner_entity, polarity, mechanism_summary, clinical_management, disease_scope,
        content='tcm_safety_interactions', content_rowid='rowid'
    );

    CREATE TABLE crc_master_rule_cards (
        rule_id TEXT PRIMARY KEY,
        physician TEXT NOT NULL,
        source_ref TEXT NOT NULL,
        disease_stage TEXT NOT NULL,
        treatment_phase TEXT NOT NULL,
        syndrome TEXT NOT NULL,
        if_symptoms_csv TEXT NOT NULL,
        if_tongue_csv TEXT NOT NULL,
        if_pulse_csv TEXT NOT NULL,
        if_labs TEXT NOT NULL,
        then_formula TEXT NOT NULL,
        add_herbs_csv TEXT NOT NULL,
        remove_herbs_csv TEXT NOT NULL,
        dose_change TEXT NOT NULL,
        contraindications TEXT NOT NULL,
        evidence_level TEXT NOT NULL,
        review_status TEXT NOT NULL,
        provenance TEXT NOT NULL,
        molecular_refs_json TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE crc_master_rule_cards_fts USING fts5(
        rule_id, physician, disease_stage, treatment_phase, syndrome,
        if_symptoms_csv, if_labs, then_formula, add_herbs_csv, contraindications,
        content='crc_master_rule_cards', content_rowid='rowid'
    );

    CREATE TABLE nci_pro_ctcae_zh_cn (
        pro_item_id TEXT PRIMARY KEY,
        item_number INTEGER NOT NULL,
        symptom_term_en TEXT NOT NULL,
        symptom_term_zh TEXT NOT NULL,
        sub_id TEXT NOT NULL,
        attribute_type TEXT NOT NULL,
        question_zh TEXT NOT NULL,
        options_zh_json TEXT NOT NULL,
        is_crc_core INTEGER NOT NULL,
        source_version TEXT NOT NULL,
        license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE nci_pro_ctcae_fts USING fts5(
        pro_item_id, symptom_term_en, symptom_term_zh, question_zh,
        content='nci_pro_ctcae_zh_cn', content_rowid='rowid'
    );

    CREATE TABLE nci_ctcae_v5_v6_full (
        term_id TEXT PRIMARY KEY,
        ctcae_term TEXT NOT NULL,
        meddra_v5_code TEXT NOT NULL,
        meddra_v6_code TEXT NOT NULL,
        soc TEXT NOT NULL,
        grade_1 TEXT NOT NULL,
        grade_2 TEXT NOT NULL,
        grade_3 TEXT NOT NULL,
        grade_4 TEXT NOT NULL,
        grade_5 TEXT NOT NULL,
        definition TEXT NOT NULL,
        in_v5 INTEGER NOT NULL,
        in_v6 INTEGER NOT NULL,
        is_crc_core INTEGER NOT NULL,
        license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE nci_ctcae_full_fts USING fts5(
        term_id, ctcae_term, soc, definition,
        content='nci_ctcae_v5_v6_full', content_rowid='rowid'
    );

    CREATE TABLE tcm_rx_safety_repair_rules (
        record_id TEXT PRIMARY KEY,
        record_kind TEXT NOT NULL,
        rule_type TEXT NOT NULL,
        subject_herb TEXT NOT NULL,
        object_or_canonical TEXT NOT NULL,
        trigger_or_processing TEXT NOT NULL,
        dose_max_g TEXT NOT NULL,
        action_or_strength TEXT NOT NULL,
        risk_or_toxicity TEXT NOT NULL,
        evidence_text TEXT NOT NULL,
        source_ref TEXT NOT NULL,
        license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE tcm_rx_safety_repair_fts USING fts5(
        record_id, record_kind, rule_type, subject_herb, object_or_canonical, evidence_text,
        content='tcm_rx_safety_repair_rules', content_rowid='rowid'
    );

    CREATE TABLE classical_formulas_174 (
        row_id TEXT PRIMARY KEY,
        formula_name TEXT NOT NULL,
        herb_standard_name TEXT NOT NULL,
        verified_dose TEXT NOT NULL,
        dose_unit TEXT NOT NULL,
        jun_chen_zuo_shi TEXT NOT NULL,
        source_doi TEXT NOT NULL,
        license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE classical_formulas_174_fts USING fts5(
        row_id, formula_name, herb_standard_name, jun_chen_zuo_shi,
        content='classical_formulas_174', content_rowid='rowid'
    );

    CREATE TABLE who_icd11_tm1_oncology (
        icd11_code TEXT PRIMARY KEY,
        description_en TEXT NOT NULL,
        chapter_group TEXT NOT NULL,
        is_tm1 INTEGER NOT NULL,
        is_crc INTEGER NOT NULL,
        source_ref TEXT NOT NULL,
        license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE who_icd11_fts USING fts5(
        icd11_code, description_en, chapter_group,
        content='who_icd11_tm1_oncology', content_rowid='rowid'
    );

    CREATE TABLE oncology_drug_safety_pgx (
        safety_record_id TEXT PRIMARY KEY,
        source_domain TEXT NOT NULL,
        drug_or_herb TEXT NOT NULL,
        partner_or_gene TEXT NOT NULL,
        who_atc_codes TEXT NOT NULL,
        severity_or_grade TEXT NOT NULL,
        evidence_tier TEXT NOT NULL,
        summary TEXT NOT NULL,
        source_dataset TEXT NOT NULL,
        source_url TEXT NOT NULL,
        license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE oncology_drug_safety_fts USING fts5(
        safety_record_id, source_domain, drug_or_herb, partner_or_gene, who_atc_codes, severity_or_grade, summary,
        content='oncology_drug_safety_pgx', content_rowid='rowid'
    );

    CREATE TABLE crc_clinical_evidence_anchors (
        evidence_id TEXT PRIMARY KEY,
        evidence_type TEXT NOT NULL,
        registry_or_pmcid TEXT NOT NULL,
        pmid_or_status TEXT NOT NULL,
        year_or_start TEXT NOT NULL,
        title TEXT NOT NULL,
        interventions TEXT NOT NULL,
        outcomes_or_toxicities TEXT NOT NULL,
        split_guard TEXT NOT NULL,
        source_url TEXT NOT NULL,
        license TEXT NOT NULL
    );
    CREATE VIRTUAL TABLE crc_clinical_evidence_fts USING fts5(
        evidence_id, evidence_type, registry_or_pmcid, title, interventions, outcomes_or_toxicities,
        content='crc_clinical_evidence_anchors', content_rowid='rowid'
    );
    """)

    for it in items:
        acq = it["acquisition"]
        inv = it["inventory"]
        util = it["research_utility"]
        st = it["structure"]
        cur.execute(
            "INSERT INTO catalog VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                it["id"],
                it["name"],
                it["crc_tier"],
                it["resource_pillar"],
                acq["primary_url"],
                acq["method"],
                acq["download_cmd"],
                it["domain"],
                it["data_type"],
                ",".join(util["ai_tasks"]),
                ",".join(util["crc_research_tracks"]),
                it["hosting_tier"],
                it["quality_badge"],
                1 if inv.get("materialized_in_repo") else 0,
                inv.get("scale_summary", ""),
                inv.get("modality", ""),
                acq.get("access", ""),
                acq.get("license", ""),
                st.get("dictionary_ref"),
                it.get("notes", ""),
                json.dumps(it, ensure_ascii=False),
            ),
        )
    cur.execute("INSERT INTO catalog_fts(catalog_fts) VALUES('rebuild')")

    for d in dicts:
        cur.execute(
            "INSERT INTO data_dictionaries VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                d["dictionary_id"],
                d["dataset_id"],
                d["title"],
                d["file_path"],
                d.get("sqlite_table"),
                d["format"],
                d["license"],
                int(d["row_count"]),
                d["sha256"],
                json.dumps(d, ensure_ascii=False),
            ),
        )

    for pb in playbooks:
        cur.execute(
            "INSERT INTO research_playbooks VALUES (?,?,?,?,?)",
            (
                pb["id"],
                pb["title_zh"],
                pb["title_en"],
                ",".join(pb.get("keywords", [])),
                json.dumps(pb, ensure_ascii=False),
            ),
        )

    for tr in traps:
        cur.execute(
            "INSERT INTO known_traps VALUES (?,?,?,?,?,?,?,?)",
            (
                tr["trap_id"],
                tr["severity"],
                tr["category"],
                ",".join(tr.get("dataset_ids", [])),
                tr["title"],
                tr["detail"],
                tr["mitigation"],
                json.dumps(tr, ensure_ascii=False),
            ),
        )

    syn_rows = load_jsonl(DB_DIR / "ontology" / "syndromes_1027.jsonl")
    for s in syn_rows:
        cur.execute(
            "INSERT INTO syndromes(name, definition, typical_manifestations) VALUES (?,?,?)",
            (str(s.get("Name", "")), str(s.get("Definition", "")), str(s.get("Typical_performance", ""))),
        )
    cur.execute("INSERT INTO syndromes_fts(syndromes_fts) VALUES('rebuild')")

    sym_map_cnt = 0
    with (DB_DIR / "ontology" / "symptom_mapping_gbt.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute(
                "INSERT OR REPLACE INTO symptom_mappings VALUES (?,?)",
                (row["colloquial_expression"], row["standard_tcm_symptom"]),
            )
            sym_map_cnt += 1

    with (DB_DIR / "ontology" / "ctcae_v5_oncology.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute(
                "INSERT INTO ctcae_grades VALUES (?,?,?,?,?,?,?,?)",
                (
                    row["toxicity_key"], row["ctcae_term"], row["zh_name"],
                    row["ncit_code"], row["meddra_code"], int(row["grade"]),
                    row["grade_ncit_code"], row["criteria"],
                ),
            )

    ep_obj = load_json(DB_DIR / "ontology" / "tcm_oncology_endpoints_22.json")
    for ep in ep_obj["endpoints"]:
        cur.execute(
            "INSERT OR REPLACE INTO tcm_oncology_endpoints VALUES (?,?)",
            (ep["endpoint_zh"], int(ep["pubmed_corpus_mentions"])),
        )

    anc_obj = load_json(DB_DIR / "packs" / "crc-tcm" / "pharmacology_links" / "crc_pharmacology_query_anchors.json")
    for b in anc_obj["external_database_bridges"]:
        cur.execute(
            "INSERT OR REPLACE INTO crc_pharmacology_bridges VALUES (?,?,?,?)",
            (b["slug"], b["name"], b["url"], b["filter_strategy"]),
        )

    crc_cases = load_jsonl(DB_DIR / "packs" / "crc-tcm" / "clinical_cases" / "tcm_sd_crc_292.jsonl")
    for c in crc_cases:
        cur.execute(
            "INSERT INTO crc_clinical_cases(user_id,lcd_id,lcd_name,syndrome,norm_syndrome,chief_complaint,description,detection,split) VALUES (?,?,?,?,?,?,?,?,?)",
            (c["user_id"], c["lcd_id"], c["lcd_name"], c["syndrome"], c["norm_syndrome"], c["chief_complaint"], c["description"], c["detection"], c["split"]),
        )
    cur.execute("INSERT INTO crc_cases_fts(crc_cases_fts) VALUES('rebuild')")

    lit_cnt = 0
    with (DB_DIR / "packs" / "crc-tcm" / "literature_corpus" / "pubmed_tcm_crc_3642.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute(
                "INSERT OR REPLACE INTO crc_literature VALUES (?,?,?,?,?,?,?,?,?,?)",
                (row["pmid"], row["doi"], row["year"], row["journal"], row["study_type"], row["modalities"], row["question"], row["is_human_clinical"], row["title"], row["mesh"]),
            )
            lit_cnt += 1
    cur.execute("INSERT INTO crc_lit_fts(crc_lit_fts) VALUES('rebuild')")

    if10_rows = load_jsonl(DB_DIR / "packs" / "crc-tcm" / "literature_corpus" / "tcm_crc_if10_questions_727.jsonl")
    for q in if10_rows:
        cur.execute(
            "INSERT INTO crc_if10_questions(pmid, topics_csv, question, confidence) VALUES (?,?,?,?)",
            (str(q["pmid"]), ",".join(q.get("topics") or []), q["question"], float(q["confidence"]) if q.get("confidence") is not None else 0.0),
        )
    cur.execute("INSERT INTO crc_if10_fts(crc_if10_fts) VALUES('rebuild')")

    dlg_path = DB_DIR / "packs" / "crc-tcm" / "dialogues_sft" / "crc_dialogues_sft.jsonl"
    dlg_rows = load_jsonl(dlg_path) if dlg_path.exists() else []
    for r in dlg_rows:
        cur.execute(
            "INSERT INTO crc_dialogues_sft VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["id"], r["dataset"], r["task_type"], r.get("department", ""),
                r.get("split", "train"), int(r.get("turn_count", 1)),
                json.dumps(r["messages"], ensure_ascii=False),
                r["source_dataset"], r["source_id"], r["source_license"],
                r["funnel_tier"], ",".join(r.get("matched_anchors", [])),
            ),
        )
    if dlg_rows:
        cur.execute("INSERT INTO crc_dialogues_fts(crc_dialogues_fts) VALUES('rebuild')")

    cls_path = DB_DIR / "packs" / "crc-tcm" / "classics_rag" / "crc_classics_rag.jsonl"
    cls_rows = load_jsonl(cls_path) if cls_path.exists() else []
    for r in cls_rows:
        cur.execute(
            "INSERT INTO crc_classics_rag VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["passage_id"], r["book_code"], r["book_title"], r.get("author", ""),
                r.get("dynasty", ""), r.get("year", ""), r.get("chapter", ""),
                r.get("section", ""), r["classical_category"], r["content"],
                r["source_dataset"], r["source_id"], r["source_license"],
                ",".join(r.get("matched_anchors", [])),
            ),
        )
    if cls_rows:
        cur.execute("INSERT INTO crc_classics_fts(crc_classics_fts) VALUES('rebuild')")

    mc_path = DB_DIR / "packs" / "crc-tcm" / "clinical_cases" / "crc_master_cases.jsonl"
    mc_rows = load_jsonl(mc_path) if mc_path.exists() else []
    for r in mc_rows:
        fe = r.get("four_exams") or {}
        cur.execute(
            "INSERT INTO crc_master_cases VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["case_id"], r.get("title", ""), r.get("disease_tcm", ""),
                r.get("disease_western", ""), r.get("chief_complaint", ""),
                r.get("present_illness", ""), fe.get("tongue", ""), fe.get("pulse", ""),
                ",".join(r.get("syndromes", [])), r.get("treatment_rule", ""),
                ",".join(r.get("prescription_herbs", [])), ",".join(r.get("quality_flags", [])),
                r["source_dataset"], r["source_id"], r["source_license"],
            ),
        )

    ex_path = DB_DIR / "packs" / "crc-tcm" / "exam_bench" / "crc_exam_bench.jsonl"
    ex_rows = load_jsonl(ex_path) if ex_path.exists() else []
    for r in ex_rows:
        cur.execute(
            "INSERT INTO crc_exam_bench VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["bench_id"], r["eval_track"], r["question_type"], r["question"],
                json.dumps(r.get("options") or {}, ensure_ascii=False),
                r["answer"], r.get("explanation", ""), r.get("human_doctor_acc"),
                r["split"], r["source_dataset"], r["source_id"], r["source_license"],
                r["funnel_tier"],
            ),
        )
    if ex_rows:
        cur.execute("INSERT INTO crc_exam_fts(crc_exam_fts) VALUES('rebuild')")

    pharm_kg_cnt = 0
    pharm_tsv = DB_DIR / "packs" / "crc-tcm" / "pharmacology_links" / "crc_pharmacology_kg.tsv"
    if pharm_tsv.exists():
        with pharm_tsv.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                cur.execute(
                    "INSERT INTO crc_pharmacology_kg VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    (
                        row["triple_id"], row["head"], row["head_type"], row["relation"],
                        row["tail"], row["tail_type"], row["evidence"], row["crc_anchor"],
                        row["source"], row["source_id"], row["source_license"],
                    ),
                )
                pharm_kg_cnt += 1
        if pharm_kg_cnt:
            cur.execute("INSERT INTO crc_pharmacology_kg_fts(crc_pharmacology_kg_fts) VALUES('rebuild')")

    micro_kg_cnt = 0
    micro_tsv = DB_DIR / "packs" / "crc-tcm" / "pharmacology_links" / "crc_microbiome_kg.tsv"
    if micro_tsv.exists():
        with micro_tsv.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                cur.execute(
                    "INSERT INTO crc_microbiome_kg VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    (
                        row["triple_id"], row["head"], row["head_type"], row["relation"],
                        row["tail"], row["tail_type"], row["evidence"], row["crc_anchor"],
                        row["source"], row["source_id"], row["source_license"],
                    ),
                )
                micro_kg_cnt += 1
        if micro_kg_cnt:
            cur.execute("INSERT INTO crc_microbiome_kg_fts(crc_microbiome_kg_fts) VALUES('rebuild')")

    ga_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "crc_guideline_anchors.jsonl"
    ga_rows = load_jsonl(ga_file) if ga_file.exists() else []
    for r in ga_rows:
        cur.execute(
            "INSERT INTO crc_guideline_anchors VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                r["anchor_id"], r["anchor_category"], r["stage_or_phase"],
                r["molecular_or_ctcae_tag"], ",".join(r.get("tcm_syndromes", [])),
                r["treatment_principle"], ",".join(r.get("classical_formulas", [])),
                ",".join(r.get("pharmacopoeia_patent_medicines", [])),
                ",".join(r.get("guideline_sources", [])), r.get("evidence_note", ""),
            ),
        )

    si_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "tcm_safety_interactions.jsonl"
    si_rows = load_jsonl(si_file) if si_file.exists() else []
    for r in si_rows:
        cur.execute(
            "INSERT INTO tcm_safety_interactions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["interaction_id"], r["interaction_category"], r["tcm_entity"],
                r["tcm_canonical"], ",".join(r.get("tcm_processing_variants", [])),
                r["partner_entity"], r["partner_type"], r["route"], r["polarity"],
                r["severity"], r["action"], r["mechanism_summary"], r["clinical_management"],
                r["evidence_level"], r["source_ref"], r["disease_scope"],
                json.dumps(r.get("molecular_refs") or {}, ensure_ascii=False),
            ),
        )
    if si_rows:
        cur.execute("INSERT INTO tcm_safety_interactions_fts(tcm_safety_interactions_fts) VALUES('rebuild')")

    rc_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "crc_master_rule_cards.jsonl"
    rc_rows = load_jsonl(rc_file) if rc_file.exists() else []
    for r in rc_rows:
        cur.execute(
            "INSERT INTO crc_master_rule_cards VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["rule_id"], r["physician"], r["source_ref"], r["disease_stage"],
                r["treatment_phase"], r["syndrome"], ",".join(r.get("if_symptoms", [])),
                ",".join(r.get("if_tongue", [])), ",".join(r.get("if_pulse", [])),
                r["if_labs"], r["then_formula"], ",".join(r.get("add_herbs", [])),
                ",".join(r.get("remove_herbs", [])), r["dose_change"], r["contraindications"],
                r["evidence_level"], r["review_status"], r["provenance"],
                json.dumps(r.get("molecular_refs") or {}, ensure_ascii=False),
            ),
        )
    if rc_rows:
        cur.execute("INSERT INTO crc_master_rule_cards_fts(crc_master_rule_cards_fts) VALUES('rebuild')")

    pro_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "nci_pro_ctcae_zh_cn.jsonl"
    pro_rows = load_jsonl(pro_file) if pro_file.exists() else []
    for r in pro_rows:
        cur.execute(
            "INSERT INTO nci_pro_ctcae_zh_cn VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["pro_item_id"], int(r["item_number"]), r["symptom_term_en"], r["symptom_term_zh"],
                r["sub_id"], r["attribute_type"], r["question_zh"],
                json.dumps(r.get("options_zh") or [], ensure_ascii=False),
                1 if r.get("is_crc_core") else 0, r["source_version"], r["license"],
            ),
        )
    if pro_rows:
        cur.execute("INSERT INTO nci_pro_ctcae_fts(nci_pro_ctcae_fts) VALUES('rebuild')")

    ct_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "nci_ctcae_v5_v6_full.jsonl"
    ct_rows = load_jsonl(ct_file) if ct_file.exists() else []
    for r in ct_rows:
        cur.execute(
            "INSERT INTO nci_ctcae_v5_v6_full VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["term_id"], r["ctcae_term"], r["meddra_v5_code"], r["meddra_v6_code"],
                r["soc"], r["grade_1"], r["grade_2"], r["grade_3"], r["grade_4"], r["grade_5"],
                r["definition"], 1 if r.get("in_v5") else 0, 1 if r.get("in_v6") else 0,
                1 if r.get("is_crc_core") else 0, r["license"],
            ),
        )
    if ct_rows:
        cur.execute("INSERT INTO nci_ctcae_full_fts(nci_ctcae_full_fts) VALUES('rebuild')")

    zsr_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "tcm_rx_safety_repair_rules.jsonl"
    zsr_rows = load_jsonl(zsr_file) if zsr_file.exists() else []
    for r in zsr_rows:
        cur.execute(
            "INSERT INTO tcm_rx_safety_repair_rules VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["record_id"], r["record_kind"], r["rule_type"], r["subject_herb"],
                r["object_or_canonical"], r["trigger_or_processing"], r["dose_max_g"],
                r["action_or_strength"], r["risk_or_toxicity"], r["evidence_text"],
                r["source_ref"], r["license"],
            ),
        )
    if zsr_rows:
        cur.execute("INSERT INTO tcm_rx_safety_repair_fts(tcm_rx_safety_repair_fts) VALUES('rebuild')")

    cf_file = DB_DIR / "packs" / "crc-tcm" / "classics_rag" / "classical_formulas_174.jsonl"
    cf_rows = load_jsonl(cf_file) if cf_file.exists() else []
    for r in cf_rows:
        cur.execute(
            "INSERT INTO classical_formulas_174 VALUES (?,?,?,?,?,?,?,?)",
            (
                r["row_id"], r["formula_name"], r["herb_standard_name"], r["verified_dose"],
                r["dose_unit"], r["jun_chen_zuo_shi"], r["source_doi"], r["license"],
            ),
        )
    if cf_rows:
        cur.execute("INSERT INTO classical_formulas_174_fts(classical_formulas_174_fts) VALUES('rebuild')")

    icd_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "who_icd11_tm1_oncology.jsonl"
    icd_rows = load_jsonl(icd_file) if icd_file.exists() else []
    for r in icd_rows:
        cur.execute(
            "INSERT INTO who_icd11_tm1_oncology VALUES (?,?,?,?,?,?,?)",
            (
                r["icd11_code"], r["description_en"], r["chapter_group"],
                1 if r.get("is_tm1") else 0, 1 if r.get("is_crc") else 0,
                r["source_ref"], r["license"],
            ),
        )
    if icd_rows:
        cur.execute("INSERT INTO who_icd11_fts(who_icd11_fts) VALUES('rebuild')")

    ods_file = DB_DIR / "packs" / "crc-tcm" / "clinical_standards" / "oncology_drug_safety_pgx.jsonl"
    ods_rows = load_jsonl(ods_file) if ods_file.exists() else []
    for r in ods_rows:
        cur.execute(
            "INSERT INTO oncology_drug_safety_pgx VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["safety_record_id"], r["source_domain"], r["drug_or_herb"], r["partner_or_gene"],
                r["who_atc_codes"], r["severity_or_grade"], r["evidence_tier"], r["summary"],
                r["source_dataset"], r["source_url"], r["license"],
            ),
        )
    if ods_rows:
        cur.execute("INSERT INTO oncology_drug_safety_fts(oncology_drug_safety_fts) VALUES('rebuild')")

    cea_file = DB_DIR / "packs" / "crc-tcm" / "clinical_cases" / "crc_clinical_evidence_anchors.jsonl"
    cea_rows = load_jsonl(cea_file) if cea_file.exists() else []
    for r in cea_rows:
        cur.execute(
            "INSERT INTO crc_clinical_evidence_anchors VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (
                r["evidence_id"], r["evidence_type"], r["registry_or_pmcid"], r["pmid_or_status"],
                r["year_or_start"], r["title"], r["interventions"], r["outcomes_or_toxicities"],
                r["split_guard"], r["source_url"], r["license"],
            ),
        )
    if cea_rows:
        cur.execute("INSERT INTO crc_clinical_evidence_fts(crc_clinical_evidence_fts) VALUES('rebuild')")

    conn.commit()
    conn.execute("VACUUM")
    conn.close()
    return {
        "catalog_total": len(items),
        "data_dictionaries": len(dicts),
        "research_playbooks": len(playbooks),
        "known_traps": len(traps),
        "syndromes": len(syn_rows),
        "symptom_mappings": sym_map_cnt,
        "crc_cases": len(crc_cases),
        "crc_literature": lit_cnt,
        "crc_if10_questions": len(if10_rows),
        "tcm_oncology_endpoints": len(ep_obj["endpoints"]),
        "crc_pharmacology_bridges": len(anc_obj["external_database_bridges"]),
        "crc_dialogues_sft": len(dlg_rows),
        "crc_classics_rag": len(cls_rows),
        "crc_master_cases": len(mc_rows),
        "crc_exam_bench": len(ex_rows),
        "crc_pharmacology_kg": pharm_kg_cnt,
        "crc_microbiome_kg": micro_kg_cnt,
        "crc_guideline_anchors": len(ga_rows),
        "tcm_safety_interactions": len(si_rows),
        "crc_master_rule_cards": len(rc_rows),
        "nci_pro_ctcae_zh_cn": len(pro_rows),
        "nci_ctcae_v5_v6_full": len(ct_rows),
        "tcm_rx_safety_repair_rules": len(zsr_rows),
        "classical_formulas_174": len(cf_rows),
        "who_icd11_tm1_oncology": len(icd_rows),
        "oncology_drug_safety_pgx": len(ods_rows),
        "crc_clinical_evidence_anchors": len(cea_rows),
    }


def render_docs(
    items: list[dict],
    dicts: list[dict],
    playbooks: list[dict],
    traps: list[dict],
    counts: dict[str, int],
) -> None:
    GEN_DOCS_DIR.mkdir(parents=True, exist_ok=True)
    header_banner = "> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`)."

    # --- 1. docs/generated/CATALOG_SUMMARY.md ---
    by_tier = Counter(x["crc_tier"] for x in items)
    by_pillar = Counter(x["resource_pillar"] for x in items)
    by_host = Counter(x["hosting_tier"] for x in items)
    sum_lines = [
        "# 中医结直肠癌专属 AI 数据库实时资产总览 (Generated Summary)",
        "",
        header_banner,
        "",
        f"- **SSOT 总收录核验资源**：**{len(items)}** 项（零重复，全部通过 `contracts/dataset_contract.schema.json` 四段式契约校验）",
        f"- **仓内已物化 L0/L1/L2 数据字典**：**{counts['data_dictionaries']}** 份（SHA-256 绑定）",
        f"- **结直肠癌科研课题 Playbooks**：**{counts['research_playbooks']}** 套",
        f"- **已记录避坑与排雷条款**：**{counts['known_traps']}** 条",
        "",
        "## 一、按结直肠癌专病相关性三环分布 (`crc_tier`)",
        "",
        "| 专病层级 (`crc_tier`) | 收录数量 | AI 使用边界 |",
        "| :--- | ---: | :--- |",
        f"| `L0-CRC-Core`（结直肠癌专病核心） | **{by_tier['L0-CRC-Core']}** | 直接作为结直肠癌研究样本、专病循证、抗肠癌药理菌群与权威指南锚点 |",
        f"| `L1-CRC-Adjacent`（肿瘤/四诊/药理关联） | **{by_tier['L1-CRC-Adjacent']}** | 跨瘤种肿瘤医案、四诊多模态、通用抗癌药理/毒理与临床 AI 报告规范 |",
        f"| `L2-TCM-Foundation`（泛中医通用底座） | **{by_tier['L2-TCM-Foundation']}** | 仅用于基座模型训练、古籍检索、通用医考基线与术语对齐，禁止误作肠癌临床样本 |",
        "",
        "## 二、按六大资源支柱分布 (`resource_pillar`)",
        "",
        "| 资源支柱 (`resource_pillar`) | 中文含义 | 收录数量 |",
        "| :--- | :--- | ---: |",
    ]
    for code, zh in PILLAR_LABELS.items():
        sum_lines.append(f"| `{code}` | {zh} | **{by_pillar.get(code, 0)}** |")

    sum_lines.extend([
        "",
        "## 三、按托管与获取门槛分布 (`hosting_tier`)",
        "",
        "| 托管层级 | 收录数量 | 说明 |",
        "| :--- | ---: | :--- |",
        f"| `Tier-A-InRepo` | **{by_host.get('Tier-A-InRepo', 0)}** | 仓内直读（克隆即查，含 SHA-256 校验与精确数据字典） |",
        f"| `Tier-B-OpenDownload` | **{by_host.get('Tier-B-OpenDownload', 0)}** | 开放可下载（附可执行命令、镜像与肠癌抽取规则） |",
        f"| `Tier-C-WebOrDUA` | **{by_host.get('Tier-C-WebOrDUA', 0)}** | 网页检索 / API / DUA 申请 / 版权指南官方元数据入口 |",
        f"| `Tier-D-BrokenOrDemo` | **{by_host.get('Tier-D-BrokenOrDemo', 0)}** | 已核验失效或仅含 Demo 的黑名单条目（防 AI 踩坑） |",
        "",
        "## 四、仓内 SQLite (`db/tcm_ai_hub.sqlite`) 零网络直查核心表（24 张专病/泛中医/泛肿瘤实表 + 4 张治理元数据表 + 19 张 FTS5 索引表）",
        "",
        "| SQLite 表名 | 记录数 | 说明 |",
        "| :--- | ---: | :--- |",
        f"| `crc_clinical_cases` | **{counts['crc_cases']}** | 真实脱敏结直肠癌中医住院病历（290 唯一患者，含病理/免疫组化/四诊/标准证候） |",
        f"| `crc_master_cases` | **{counts['crc_master_cases']}** | 清洗修复后的结直肠癌名医临证医案（修复 `#` 伪 JSON 与舌脉反置） |",
        f"| `crc_dialogues_sft` | **{counts['crc_dialogues_sft']}** | 结直肠癌真实多轮医患问诊指令集（`sft_messages.v1`，带 L3 毒性与证候标注） |",
        f"| `crc_classics_rag` | **{counts['crc_classics_rag']}** | 81 部中医古籍结直肠癌与古病名（肠蕈/肠覃/锁肛痔/脏毒）条文集（`classical_passage.v1`） |",
        f"| `crc_exam_bench` | **{counts['crc_exam_bench']}** | 结直肠癌执业考题与十八反/十九畏审方安全评测集（`eval_only` 物理隔离，含 102 名医师人类基线） |",
        f"| `crc_pharmacology_kg` | **{counts['crc_pharmacology_kg']}** | 结直肠癌中药–成分–免疫肿瘤靶点–12 株肠癌细胞系 IC50 药理知识图谱（`kg_triple.v1`） |",
        f"| `crc_microbiome_kg` | **{counts['crc_microbiome_kg']}** | 结直肠癌标志肠道菌群–微生物代谢物–宿主靶点–中药干预知识图谱（`kg_triple.v1`） |",
        f"| `crc_guideline_anchors` | **{counts['crc_guideline_anchors']}** | 结直肠癌分期–常见证型–经方/中成药–分子标志物非版权结构化锚点（`guideline_anchor.v1`） |",
        f"| `tcm_safety_interactions` | **{counts['tcm_safety_interactions']}** | 泛中医与结直肠癌双向安全/协同知识表（十八反十九畏炮制变体、途径解耦、中西药交互与六码分子锚点，`safety_interaction.v1`） |",
        f"| `crc_master_rule_cards` | **{counts['crc_master_rule_cards']}** | 结直肠癌名医 IF-THEN 随证加减规则卡种子库（待临床专家勾选审定，`master_rule_card.v1`） |",
        f"| `nci_pro_ctcae_zh_cn` | **{counts['nci_pro_ctcae_zh_cn']}** | NCI PRO-CTCAE v1.0 官方简体中文肿瘤患者自报告随访量表（80 症状组 / 30 肠癌核心组，`pro_ctcae_item.v1`） |",
        f"| `nci_ctcae_v5_v6_full` | **{counts['nci_ctcae_v5_v6_full']}** | NCI CTCAE v5.0 & v6.0 全瘤种不良事件 1–5 级标准与 MedDRA 跨版本映射（`ctcae_full_term.v1`） |",
        f"| `tcm_rx_safety_repair_rules` | **{counts['tcm_rx_safety_repair_rules']}** | 中国药典 115 审方安全规则、30 毒性极量核验、155 饮片炮制别名毒变与 42 替代修复组（`tcm_rx_safety_repair.v1`） |",
        f"| `classical_formulas_174` | **{counts['classical_formulas_174']}** | 174 首经典名方规范药味、药典核对剂量与君臣佐使角色标注（`classical_formula_item.v1`） |",
        f"| `who_icd11_tm1_oncology` | **{counts['who_icd11_tm1_oncology']}** | WHO ICD-11 第 26 章传统医学 TM1（478 码含 PL01 中药损伤码）与结直肠癌 2B90–2B93 编码（`icd11_code.v1`） |",
        f"| `oncology_drug_safety_pgx` | **{counts['oncology_drug_safety_pgx']}** | OpenFDA 说明书/ATC + NIH LiverTox + FDA DILIrank/DILIst + ClinPGx PGx + DDInter2 Major DDI 融合安全库（`oncology_drug_safety.v1`） |",
        f"| `crc_clinical_evidence_anchors` | **{counts['crc_clinical_evidence_anchors']}** | 结直肠癌中医药注册试验(82)、PMC-OA 循证文献(203)与 Dev70 病例锚点（硬隔离 0 Eval30 泄漏，`clinical_evidence_anchor.v1`） |",
        f"| `crc_literature` | **{counts['crc_literature']}** | PubMed 中医药治疗结直肠癌分类循证文献题录 |",
        f"| `crc_if10_questions` | **{counts['crc_if10_questions']}** | IF≥10 结直肠癌中医药精细机制与临床科学问题集 |",
        f"| `syndromes` | **{counts['syndromes']}** | 标准中医证候定义与典型四诊表现知识库 |",
        f"| `symptom_mappings` | **{counts['symptom_mappings']}** | 结直肠癌患者口语主诉 -> GB/T 16751 标准四诊术语映射 |",
        "| `ctcae_grades` | **24** | NCI CTCAE v5.0 结直肠癌核心化疗毒副反应 1–5 级客观标准 |",
        f"| `tcm_oncology_endpoints` | **{counts['tcm_oncology_endpoints']}** | PRISMA 12,799 篇中医肿瘤文献归类核心结局指标（COS） |",
        f"| `crc_pharmacology_bridges` | **{counts['crc_pharmacology_bridges']}** | CancerHSP/TCMIO/ITCM/HERB/SymMap/GMrepo 肠癌跨库检索桥接表 |",
    ])
    (GEN_DOCS_DIR / "CATALOG_SUMMARY.md").write_text("\n".join(sum_lines) + "\n", encoding="utf-8")

    # --- 2. docs/generated/CRC_CORE_DATASETS.md ---
    l0 = sorted([x for x in items if x["crc_tier"] == "L0-CRC-Core"], key=lambda x: (HOSTING_ORDER[x["hosting_tier"]], x["resource_pillar"], x["name"]))
    l0_lines = [
        f"# L0 结直肠癌专病核心资产全表（共 {len(l0)} 项）",
        "",
        header_banner,
        "",
        "| 质检 | ID | 名称 | 支柱 | 获取方式 | 规模与内容 | 协议 | 入口 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for it in l0:
        url = it["acquisition"]["primary_url"]
        link = f"[仓内直达](../../{url})" if url.startswith("db/") else f"[官方入口]({url})"
        l0_lines.append(
            f"| {it['quality_badge']} | `{it['id']}` | **{it['name'].replace('|', '/')}** | `{it['resource_pillar']}` | "
            f"`{it['acquisition']['method']}` | {it['inventory']['scale_summary'].replace('|', '/')} | "
            f"{it['acquisition']['license'].replace('|', '/')} | {link} |"
        )
    (GEN_DOCS_DIR / "CRC_CORE_DATASETS.md").write_text("\n".join(l0_lines) + "\n", encoding="utf-8")

    # --- 3. docs/generated/OPEN_MODELS_AND_GUIDELINES.md ---
    models = [x for x in items if x["domain"] == "open-models"]
    guides = [x for x in items if x["domain"] == "guidelines-standards"]
    mg_lines = [
        "# 开源中医/医疗模型底座与结直肠癌诊疗指南索引",
        "",
        header_banner,
        "",
        f"## 一、开源中医与中文医疗大模型底座（{len(models)} 项）",
        "",
        "| ID | 模型家族 | 层级 | 规模与定位 | 获取入口 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for it in models:
        mg_lines.append(
            f"| `{it['id']}` | **{it['name'].replace('|', '/')}** | `{it['crc_tier']}` | "
            f"{it['inventory']['scale_summary'].replace('|', '/')} | [官方入口]({it['acquisition']['primary_url']}) |"
        )
    mg_lines.extend([
        "",
        f"## 二、结直肠癌中西医诊疗指南、临床标准与 AI 报告规范（{len(guides)} 项）",
        "",
        "> **合规红线**：本仓严格遵守版权法规，仅仓内直读公共领域/CC-BY 标准表（CTCAE v5.0、GB/T 16751 口语映射），对商业/学会版权指南（CSCO/NCCN/CACM/CACA）仅保留官方检索索引与合规获取指引，绝不托管版权 PDF 全文。",
        "",
        "| 质检 | ID | 指南 / 标准名称 | 获取门槛 | 协议 | 入口 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    for it in guides:
        url = it["acquisition"]["primary_url"]
        link = f"[仓内直达](../../{url})" if url.startswith("db/") else f"[官方入口]({url})"
        mg_lines.append(
            f"| {it['quality_badge']} | `{it['id']}` | **{it['name'].replace('|', '/')}** | "
            f"{it['acquisition']['access'].replace('|', '/')} | {it['acquisition']['license'].replace('|', '/')} | {link} |"
        )
    (GEN_DOCS_DIR / "OPEN_MODELS_AND_GUIDELINES.md").write_text("\n".join(mg_lines) + "\n", encoding="utf-8")

    # --- 4. docs/generated/DATA_DICTIONARIES_INDEX.md ---
    dd_lines = [
        f"# 仓内已物化 L0 数据字典总览（共 {len(dicts)} 张核心表）",
        "",
        header_banner,
        "",
        "| 字典 ID | 标题 | 文件路径 | SQLite 表 | 行数 | 许可证 | 主键 |",
        "| :--- | :--- | :--- | :--- | ---: | :--- | :--- |",
    ]
    for d in sorted(dicts, key=lambda x: x["dictionary_id"]):
        dd_lines.append(
            f"| `{d['dictionary_id']}` | {d['title']} | `{d['file_path']}` | `{d.get('sqlite_table') or '—'}` | "
            f"**{d['row_count']}** | {d['license']} | `{d['primary_key']}` |"
        )
    dd_lines.append("\n> AI 可通过 `python3 interfaces/cli.py schema <dictionary_id> --json` 获取完整字段列表、类型、连接键与真实样例行。")
    (GEN_DOCS_DIR / "DATA_DICTIONARIES_INDEX.md").write_text("\n".join(dd_lines) + "\n", encoding="utf-8")

    # --- 5. docs/generated/KNOWN_TRAPS_BLACKLIST.md ---
    tr_lines = [
        f"# 已知假开源、脏数据、防泄漏与合规排雷清单（共 {len(traps)} 条）",
        "",
        header_banner,
        "",
        "| 编号 | 级别 | 类别 | 关联资源 ID | 问题说明 | 规避与修复方案 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for t in traps:
        tr_lines.append(
            f"| `{t['trap_id']}` | `{t['severity']}` | `{t['category']}` | `{', '.join(t['dataset_ids'])}` | "
            f"{t['title'].replace('|', '/')} | {t['mitigation'].replace('|', '/')} |"
        )
    (GEN_DOCS_DIR / "KNOWN_TRAPS_BLACKLIST.md").write_text("\n".join(tr_lines) + "\n", encoding="utf-8")

    # --- 6. Legacy compatible generated views in docs/ ---
    # docs/AI_TASKS_INDEX.md
    lines = [
        "# 中医结直肠癌 AI 资源全栈任务选型总表 (Task Router)",
        "",
        header_banner,
        "",
        f"> 当前 SSOT（[`registry/catalog_tcm_crc.jsonl`](../registry/catalog_tcm_crc.jsonl)）共收录 **{len(items)}** 项核验资源，涵盖**临床数据集、训练语料与开源模型、古籍、诊疗指南与标准、考试评测、药理菌群**。",
        "",
        "| AI 任务与研究支柱 | 收录资源数 |",
        "| :--- | ---: |",
    ]
    for code, title, _ in TASK_META:
        cnt = sum(1 for x in items if code in x["research_utility"]["ai_tasks"])
        lines.append(f"| **{title}** (`{code}`) | **{cnt}** |")

    for code, title, desc in TASK_META:
        sub = [x for x in items if code in x["research_utility"]["ai_tasks"]]
        sub.sort(key=lambda x: (TIER_ORDER[x["crc_tier"]], HOSTING_ORDER[x["hosting_tier"]], x["name"]))
        lines.extend([
            "",
            f"## {title}（{len(sub)} 项）",
            "",
            f"> {desc}",
            "",
            "| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        for it in sub:
            url = it["acquisition"]["primary_url"]
            link = f"[直达](../{url})" if url.startswith("db/") else f"[入口]({url})"
            lines.append(
                f"| `{it['crc_tier']}` | {it['quality_badge']} | **{it['name'].replace('|', '/')}** | `{it['data_type']}` | "
                f"{it['inventory']['scale_summary'].replace('|', '/')} | {it['acquisition']['license'].replace('|', '/')} | {link} |"
            )
    (DOCS_DIR / "AI_TASKS_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # docs/DATA_TAXONOMY.md
    dt_cnt = Counter(x["data_type"] for x in items)
    dom_cnt = Counter(x["domain"] for x in items)
    tax_lines = [
        "# 中医结直肠癌 AI 数据库全景分类说明书 (Auto-Generated Taxonomy)",
        "",
        header_banner,
        "",
        f"> 当前 SSOT 共收录 **{len(items)} 项**核验资源（`L0-CRC-Core`: {by_tier['L0-CRC-Core']}，`L1-CRC-Adjacent`: {by_tier['L1-CRC-Adjacent']}，`L2-TCM-Foundation`: {by_tier['L2-TCM-Foundation']}），预编译为单文件检索库 `db/tcm_ai_hub.sqlite`。",
        "",
        "## 一、按数据类型分布 (`data_type`)",
        "",
        "| 数据类型编码 (`data_type`) | 形态说明 | 收录数量 |",
        "| :--- | :--- | ---: |",
    ]
    for dt_code, dt_desc in DATA_TYPE_DESC.items():
        tax_lines.append(f"| `{dt_code}` | {dt_desc} | **{dt_cnt.get(dt_code, 0)}** |")
    tax_lines.extend([
        "",
        "## 二、按专科子域分布 (`domain`)",
        "",
        "| 专科域编码 (`domain`) | 收录数量 |",
        "| :--- | ---: |",
    ])
    for dom, cnt in dom_cnt.most_common():
        tax_lines.append(f"| `{dom}` | **{cnt}** |")
    (DOCS_DIR / "DATA_TAXONOMY.md").write_text("\n".join(tax_lines) + "\n", encoding="utf-8")

    # docs/TCM_ACCESS_AND_EHR_INDEX.md
    ehr_items = [
        x for x in items
        if x["data_type"] == "Structured-Clinical-EHR-Cohort"
        or x["domain"] in ("clinical-ehr", "crc-oncology", "masters-cases", "guidelines-standards")
    ]
    ehr_items.sort(key=lambda x: (TIER_ORDER[x["crc_tier"]], HOSTING_ORDER[x["hosting_tier"]], x["name"]))
    acc_lines = [
        "# 结直肠癌及中医临床 EHR、指南与访问门槛分级总表",
        "",
        header_banner,
        "",
        "| 专病层级 | 质检 | ID | 名称 | 域 | 规模与内容 | 门槛 | 协议 | 入口 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for it in ehr_items:
        url = it["acquisition"]["primary_url"]
        link = f"[直达](../{url})" if url.startswith("db/") else f"[入口]({url})"
        acc_lines.append(
            f"| `{it['crc_tier']}` | {it['quality_badge']} | `{it['id']}` | **{it['name'].replace('|', '/')}** | `{it['domain']}` | "
            f"{it['inventory']['scale_summary'].replace('|', '/')} | {it['acquisition']['access'].replace('|', '/')} | "
            f"{it['acquisition']['license'].replace('|', '/')} | {link} |"
        )
    (DOCS_DIR / "TCM_ACCESS_AND_EHR_INDEX.md").write_text("\n".join(acc_lines) + "\n", encoding="utf-8")

    # Auto-compile db/packs/crc-tcm/README.md from registry/data_dictionaries/*.json (zero drift)
    sq_tbl_cnt = sum(1 for d in dicts if d.get("sqlite_table"))
    pack_lines = [
        "# `db/packs/crc-tcm` & `db/ontology` — 结直肠癌中西医结合开源 AI 核心数据包 (TCM-CRC Open AI Core Pack)",
        "",
        header_banner,
        "",
        f"> 全网首个面向 **临床辨证智能体（Clinical Agent）、检索增强生成（RAG）、指令微调（SFT）、药理菌群图谱与中西医双向安全审方评测** 的结直肠癌（Colorectal Cancer, CRC）开源中医基准数据包。全部 {len(dicts)} 份已物化 L0 数据表均统一为无乱码 `UTF-8`（LF 换行），逐行通过 JSON Schema、数据字典列集合与 SHA-256 确定性校验。",
        "",
        f"## 一、已物化 L0 数据表与机器契约总表（{len(dicts)} 份数据字典 / {sq_tbl_cnt} 张 SQLite 实表）",
        "",
        "| 字典 ID (`dictionary_id`) | 磁盘文件 (`file_path`) | SQLite 表名 | 记录数 | 字段数 | JSON Schema 契约 | 许可证 |",
        "| :--- | :--- | :--- | ---: | ---: | :--- | :--- |",
    ]
    for d in sorted(dicts, key=lambda x: x["file_path"]):
        sq_t = f"`{d['sqlite_table']}`" if d.get("sqlite_table") else "*(词表文件)*"
        s_ref = f"`{d['schema_ref']}`" if d.get("schema_ref") else "*(字典列契约)*"
        pack_lines.append(
            f"| `{d['dictionary_id']}` | `{d['file_path']}` | {sq_t} | **{d['row_count']}** | {len(d.get('fields', []))} | {s_ref} | `{d['license']}` |"
        )
    pack_lines.extend([
        "",
        "## 二、5 行 Python 快速加载与 SQLite 零网络查询示例",
        "",
        "```python",
        "import json, sqlite3",
        "",
        "conn = sqlite3.connect('db/tcm_ai_hub.sqlite')",
        "print(conn.execute('SELECT norm_syndrome, COUNT(*) FROM crc_clinical_cases GROUP BY 1 ORDER BY 2 DESC LIMIT 5').fetchall())",
        "print(conn.execute('SELECT head, relation, tail FROM crc_pharmacology_kg LIMIT 5').fetchall())",
        "```",
        "",
        "## 三、确定性完整性与字段契约校验",
        "",
        "在仓库根目录运行 `bash scripts/verify.sh`（或 `python3 interfaces/cli.py verify`）即可一键验证 SHA-256、逐行字段一致性、JSON Schema 与 SQLite 列对齐。上游引用与许可证隔离条款详见同目录 [`LICENSE_DATA.md`](LICENSE_DATA.md)。",
    ])
    (DB_DIR / "packs" / "crc-tcm" / "README.md").write_text("\n".join(pack_lines) + "\n", encoding="utf-8")


def main() -> None:
    items = load_jsonl(REGISTRY_DIR / "catalog_tcm_crc.jsonl")
    dicts = [load_json(p) for p in sorted(DICT_DIR.glob("*.json"))]
    playbooks = load_json(CONTRACTS_DIR / "research_playbooks.json")["playbooks"]
    traps = load_json(REGISTRY_DIR / "known_traps.json")["traps"]

    validate_contracts(items, dicts, playbooks, traps)
    sync_legacy_catalog(items)
    counts = build_sqlite(items, dicts, playbooks, traps)
    render_docs(items, dicts, playbooks, traps, counts)
    print(f"[OK] Compiled v3.4.0 TCM-CRC AI Hub SQLite & generated docs: {json.dumps(counts, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
