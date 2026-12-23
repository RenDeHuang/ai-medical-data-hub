#!/usr/bin/env python3
"""compile_db.py — Compiles db/*.jsonl + db/ontology/ + db/packs/crc-tcm/
into the single-file SQLite + FTS5 database (db/tcm_ai_hub.sqlite), validates
required schema fields, and renders docs/AI_TASKS_INDEX.md & docs/DATA_TAXONOMY.md.
"""
from __future__ import annotations

import csv
import json
import sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_DIR = ROOT / "db"
DOCS_DIR = ROOT / "docs"
SQLITE_PATH = DB_DIR / "tcm_ai_hub.sqlite"

REQUIRED_CATALOG_KEYS = {
    "id", "medical_system", "name", "primary_url", "domain",
    "data_type", "ai_tasks", "hosting_tier", "quality_badge",
    "scale", "modality", "access", "license",
}

TASK_META = [
    ("CPT", "1. 继续预训练语料 (Continual Pretraining / CPT)", "面向基座大模型领域知识注入：中医古籍典籍全文、教材百科、生物医学文献与图文交错预训练流"),
    ("SFT", "2. 指令微调与多轮问诊 (Instruction Tuning & Dialogue / SFT)", "面向临床追问与思维链对齐：单轮知识问答、真实医患多轮问诊、名老中医辨证推理链指令集"),
    ("RAG-KG", "3. 知识图谱与检索增强 (Knowledge Graph, Pharmacology & RAG)", "面向外部循证与靶点推理：草药–成分–靶点–疾病库、转录组/代谢组/肠道菌群库、药典与国际术语本体"),
    ("Agent-EHR", "4. 临床辨证处方智能体与真实病案 (Clinical Agent & EHR)", "面向诊疗闭环执行：真实脱敏住院/门诊病案、结直肠癌首发专病包、处方生成、化疗不良反应与临床队列"),
    ("VLM", "5. 四诊多模态视觉与生理信号 (Multimodal Vision & Biosignals / VLM)", "面向望闻问切感知建模：标准化舌象分割检测、药材识别、针灸三维经穴与动作视频、西医放射病理信号"),
    ("Eval", "6. 评测基准与人类医师对齐 (Evaluation Benchmarks & Human Baselines)", "面向模型能力客观量化：执业医师考题、分步辨证评测、处方安全审核及真实执业中医师对照基线"),
]

DATA_TYPE_DESC = {
    "Structured-Clinical-EHR-Cohort": "结构化临床病历与人群队列（住院/门诊病案、方剂处方记录、ICU EHR、肿瘤随访登记）",
    "Pharmacology-Omics-Relational": "中药系统药理与多组学关系库（草药–成分–靶点、药效转录谱、入血代谢物、肠道菌群互作）",
    "Evaluation-Benchmark-QA": "评测基准与医学考试集（执业医考真题、辨证/审方盲评集、多任务排行榜）",
    "Instruction-Dialogue-SFT": "指令微调与医患对话流（多轮在线问诊、结构化问答对、思维链指令数据）",
    "Multimodal-Vision-Signal": "四诊视觉、医学影像与生理信号（舌象/药材图像、针灸三维经穴与视频、病理/放射/ECG/EEG）",
    "Unstructured-Text-Corpus": "非结构化典籍与文献长文本（古籍全文、医学教材、PubMed 循证题录语料）",
    "Ontology-Terminology-Standard": "临床术语、编码标准与安全分级（GB/T 16751、WHO ICD-11 TM1/TM2、SNOMED-TCM、OMOP/FHIR、CTCAE v5.0）",
    "Knowledge-Graph-Triples": "实体关系知识图谱（症状/方药/疾病大规模三元组与 RDF 图谱）",
    "Portal-Index-Meta": "综合数据库注册中心与文献平台（NGDC、ScienceDB、国家健康数据中心等元入口）",
}


def load_jsonl(path: Path) -> list[dict]:
    items = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            items.append(json.loads(ln))
    return items


def build_sqlite(tcm_items: list[dict], west_items: list[dict]) -> dict[str, int]:
    if SQLITE_PATH.exists():
        SQLITE_PATH.unlink()
    conn = sqlite3.connect(SQLITE_PATH)
    cur = conn.cursor()

    cur.executescript("""
    PRAGMA journal_mode = DELETE;
    CREATE TABLE catalog (
        id TEXT PRIMARY KEY,
        medical_system TEXT NOT NULL,
        name TEXT NOT NULL,
        primary_url TEXT NOT NULL,
        domain TEXT NOT NULL,
        data_type TEXT NOT NULL,
        ai_tasks_csv TEXT NOT NULL,
        hosting_tier TEXT NOT NULL,
        quality_badge TEXT NOT NULL,
        scale TEXT,
        modality TEXT,
        access TEXT,
        license TEXT,
        notes TEXT
    );
    CREATE VIRTUAL TABLE catalog_fts USING fts5(
        id, medical_system, name, domain, data_type, ai_tasks_csv, scale, notes,
        content='catalog', content_rowid='rowid'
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
        content='crc_literature', content_rowid='rowid'
    );
    """)

    all_cat = tcm_items + west_items
    for it in all_cat:
        missing = REQUIRED_CATALOG_KEYS - set(it.keys())
        if missing:
            raise ValueError(f"Catalog entry {it.get('id')} missing keys: {missing}")
        cur.execute(
            "INSERT INTO catalog VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                it["id"],
                it["medical_system"],
                it["name"],
                it["primary_url"],
                it["domain"],
                it["data_type"],
                ",".join(it["ai_tasks"]),
                it["hosting_tier"],
                it["quality_badge"],
                it.get("scale", ""),
                it.get("modality", ""),
                it.get("access", ""),
                it.get("license", ""),
                it.get("notes", ""),
            ),
        )
    cur.execute("INSERT INTO catalog_fts(catalog_fts) VALUES('rebuild')")

    syn_rows = load_jsonl(DB_DIR / "ontology" / "syndromes_1027.jsonl")
    for s in syn_rows:
        cur.execute(
            "INSERT INTO syndromes(name, definition, typical_manifestations) VALUES (?,?,?)",
            (
                str(s.get("Name", "")),
                str(s.get("Definition", "")),
                str(s.get("Typical_performance", "")),
            ),
        )
    cur.execute("INSERT INTO syndromes_fts(syndromes_fts) VALUES('rebuild')")

    with (DB_DIR / "ontology" / "symptom_mapping_gbt.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute(
                "INSERT OR REPLACE INTO symptom_mappings VALUES (?,?)",
                (row["colloquial_expression"], row["standard_tcm_symptom"]),
            )

    with (DB_DIR / "ontology" / "ctcae_v5_oncology.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute(
                "INSERT INTO ctcae_grades VALUES (?,?,?,?,?,?,?,?)",
                (
                    row["toxicity_key"],
                    row["ctcae_term"],
                    row["zh_name"],
                    row["ncit_code"],
                    row["meddra_code"],
                    int(row["grade"]),
                    row["grade_ncit_code"],
                    row["criteria"],
                ),
            )

    crc_cases = load_jsonl(DB_DIR / "packs" / "crc-tcm" / "clinical_cases" / "tcm_sd_crc_292.jsonl")
    for c in crc_cases:
        cur.execute(
            "INSERT INTO crc_clinical_cases(user_id,lcd_id,lcd_name,syndrome,norm_syndrome,chief_complaint,description,detection,split) VALUES (?,?,?,?,?,?,?,?,?)",
            (
                c["user_id"],
                c["lcd_id"],
                c["lcd_name"],
                c["syndrome"],
                c["norm_syndrome"],
                c["chief_complaint"],
                c["description"],
                c["detection"],
                c["split"],
            ),
        )
    cur.execute("INSERT INTO crc_cases_fts(crc_cases_fts) VALUES('rebuild')")

    lit_cnt = 0
    with (DB_DIR / "packs" / "crc-tcm" / "literature_corpus" / "pubmed_tcm_crc_3642.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute(
                "INSERT OR REPLACE INTO crc_literature VALUES (?,?,?,?,?,?,?,?,?,?)",
                (
                    row["pmid"],
                    row["doi"],
                    row["year"],
                    row["journal"],
                    row["study_type"],
                    row["modalities"],
                    row["question"],
                    row["is_human_clinical"],
                    row["title"],
                    row["mesh"],
                ),
            )
            lit_cnt += 1
    cur.execute("INSERT INTO crc_lit_fts(crc_lit_fts) VALUES('rebuild')")

    conn.commit()
    conn.close()
    return {
        "catalog_total": len(all_cat),
        "catalog_tcm": len(tcm_items),
        "catalog_western": len(west_items),
        "syndromes": len(syn_rows),
        "crc_cases": len(crc_cases),
        "crc_literature": lit_cnt,
    }


def render_docs(tcm_items: list[dict], west_items: list[dict]) -> None:
    all_items = tcm_items + west_items
    lines = [
        "# 中医与中西医 AI 数据集任务选型总表 (AI-Task Dataset Router)",
        "",
        f"> 本视图由 `python3 etl/compile_db.py` 从 [`../db/catalog_tcm.jsonl`](../db/catalog_tcm.jsonl)（**{len(tcm_items)}** 项中医资源）与 [`../db/catalog_western.jsonl`](../db/catalog_western.jsonl)（**{len(west_items)}** 项西医配对资源）自动编译生成。",
        "",
        "| AI 服务任务 | 中医资源数 | 西医配对数 | 合计 | 中医首选开箱即用推荐 |",
        "| :--- | ---: | ---: | ---: | :--- |",
    ]
    recs = {
        "CPT": "`ShizhenGPT-Pretrain` (3256本书+5B网页图文)、`BAAI IndustryCorpus2 中医药`、`classical-tcm-canon` (115部)",
        "SFT": "`Baize-TCM V3` (15.7万QA)、`CMtMedQA` (7万多轮问诊)、`ShizhenGPT-SFT` (31万多模态)、`SylvanL-TCM-SFT`",
        "RAG-KG": "`HERB 2.0`、`SymMap 2.0`、`NPASS 3.0`、`CancerHSP v1.3`、`DCABM-TCM` (API)、`TCMM` (344万关系)、`db/ontology/`",
        "Agent-EHR": "[`db/packs/crc-tcm`](../db/packs/crc-tcm/) (结直肠癌292例病案+循证表)、`TCM-SD` (5.4万病历)、`TCM4NSCLC` (3790例肺癌)、`TCM-DiagCommit`",
        "VLM": "`TMC-Tongue` (6719张舌象)、`ScienceDB 上中医多标签舌象 v4`、`Acu361` (361穴位3D坐标)、`TCM-Ladder`",
        "Eval": "`LingLanMedBench` (2.56万题)、`TechTCM/TCMQA` (3.8万题+102名中医师62.1%基线)、`Fu_TCM`、`TCMEval-SDT/PA`、`TCM-BEST4SDT`",
    }
    for code, title, _ in TASK_META:
        c_tcm = sum(1 for x in tcm_items if code in x["ai_tasks"])
        c_west = sum(1 for x in west_items if code in x["ai_tasks"])
        lines.append(f"| **{title.split(' (')[0]}** (`{code}`) | {c_tcm} | {c_west} | **{c_tcm + c_west}** | {recs[code]} |")

    for code, title, desc in TASK_META:
        sub = [x for x in tcm_items if code in x["ai_tasks"]]
        sub.sort(key=lambda x: (x["hosting_tier"], x["name"]))
        lines.extend([
            "",
            f"## {title} — 中医与中西医结合资源（{len(sub)} 项）",
            "",
            f"> {desc}",
            "",
            "| 质检 | 数据集 / 数据库 | 数据类型 (`data_type`) | 规模与内容 | 门槛 / 协议 | 入口 |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        for it in sub:
            url = it["primary_url"]
            link = f"[直达](../{url})" if url.startswith("db/") else f"[入口]({url})"
            lines.append(
                f"| {it['quality_badge']} | **{it['name'].replace('|', '/')}** | `{it['data_type']}` | "
                f"{it['scale'].replace('|', '/')} | {it['access']} / {it['license']} | {link} |"
            )

    (DOCS_DIR / "AI_TASKS_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    dt_tcm = Counter(x["data_type"] for x in tcm_items)
    dt_west = Counter(x["data_type"] for x in west_items)
    tax_lines = [
        "# 数据全景说明书：有什么数据、怎么分类、AI 用途与数据类型矩阵",
        "",
        f"> 本文件由 `etl/compile_db.py` 实时统计生成，完整回答 **“仓库里有什么数据？怎么分类？给 AI 做什么用途？有哪些数据类型？”** 四大核心问题。当前数据库共收录 **{len(all_items)}** 项去重核验数据源（中医 **{len(tcm_items)}** 项 + 西医配对基线 **{len(west_items)}** 项）及 **1 个编译就绪的本地 SQLite 全文检索库（`db/tcm_ai_hub.sqlite`）**。",
        "",
        "## 一、数据有什么？（两层资产：本地内置直查库 + 全网注册路由库）",
        "",
        "1. **仓内直接内置、零外网秒查的结构化数据本体（`db/ontology/` + `db/packs/crc-tcm/` + `db/tcm_ai_hub.sqlite`）**：",
        "   - **中医公共本体与临床安全表（`db/ontology/`）**：1,027 条标准证候病机定义与典型四诊表现、148 项核心证候闭合词表、68 条患者口语主诉→`GB/T 16751` 标准四诊术语映射表、美国 NCI `CTCAE v5.0` 肿瘤化疗毒副反应 1–5 级客观判定表（含 NCIt/MedDRA 编码）、22 类中医肿瘤标准临床结局终点。",
        "   - **结直肠癌中西医结合首发专病基准包（`db/packs/crc-tcm/`）**：292 例真实脱敏结直肠癌住院病历（JSONL+TSV）、3,642 篇 PubMed 中医结直肠癌分类循证题录、727 条高影响因子（IF≥10）机制/临床问题集、6 大药理与肠道菌群数据库结直肠癌检索锚点。",
        f"2. **全网实测核验数据源主注册表（`db/catalog_tcm.jsonl` {len(tcm_items)} 项 + `db/catalog_western.jsonl` {len(west_items)} 项）**：",
        "   - 覆盖古籍典籍、中药成分靶点、转录组/代谢组/毒理、肠道菌群、真实世界住院/门诊病历、名医处方、舌诊/药材/针灸三维视觉、大模型预训练与指令集、权威评测基准（含真实执业中医师基线）以及西医 MIMIC/TCGA/cBioPortal/OMOP 等配对基线。",
        "",
        "## 二、数据类型是什么？（9 大物理与语义类型分布统计）",
        "",
        "| 数据类型编码 (`data_type`) | 类型定义与包含模态 | 中医数 | 西医数 | 合计 | 对应标准 Schema |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
    ]
    schema_map = {
        "Structured-Clinical-EHR-Cohort": "`clinical_case.schema.json`",
        "Pharmacology-Omics-Relational": "`kg_triple.schema.json`",
        "Evaluation-Benchmark-QA": "`sft_messages.schema.json`",
        "Instruction-Dialogue-SFT": "`sft_messages.schema.json`",
        "Multimodal-Vision-Signal": "`catalog_entry.schema.json`",
        "Unstructured-Text-Corpus": "`pretrain_corpus.schema.json`",
        "Ontology-Terminology-Standard": "`kg_triple.schema.json`",
        "Knowledge-Graph-Triples": "`kg_triple.schema.json`",
        "Portal-Index-Meta": "`catalog_entry.schema.json`",
    }
    for dt_code, dt_desc in DATA_TYPE_DESC.items():
        c1, c2 = dt_tcm.get(dt_code, 0), dt_west.get(dt_code, 0)
        tax_lines.append(f"| `{dt_code}` | {dt_desc} | {c1} | {c2} | **{c1 + c2}** | {schema_map[dt_code]} |")

    tax_lines.extend([
        "",
        "## 三、怎么分类与分级托管？（四维正交检索体系）",
        "",
        "每条数据记录在 `db/catalog_*.jsonl` 和 `db/tcm_ai_hub.sqlite` 中均按 4 个正交轴同时打标，AI 可按任意组合过滤：",
        "- **轴 1 — 医学体系与专科域（`medical_system` × `domain`）**：`tcm`（细分结直肠癌与肿瘤 `crc-oncology`、网络药理 `herb-targets`、临床病案 `clinical-ehr`、方剂 `formulas`、证候本体 `syndrome-ontology`、四诊视觉 `tongue-pulse-vlm` 等 15 个子域）与 `western`（细分重症 EHR、人群队列、肿瘤登记、多组学、影像、生理信号等 19 个子域）。",
        "- **轴 2 — AI 生命周期用途（`ai_tasks`）**：`CPT`（继续预训练）、`SFT`（指令与问诊微调）、`RAG-KG`（知识图谱与循证检索）、`Agent-EHR`（临床辨证处方智能体）、`VLM`（多模态视觉与信号）、`Eval`（评测基准）。",
        "- **轴 3 — 数据物理类型（`data_type`）**：如上表所示的 9 类结构化/非结构化/多模态类型。",
        "- **轴 4 — 托管层级与质检徽章（`hosting_tier` × `quality_badge`）**：",
        "  - `Tier-A-InRepo`（`🟢 AI-Ready`）：仓内 `db/` 直接托管干净的 UTF-8 JSONL/TSV/SQLite，零网络依赖即读。",
        "  - `Tier-B-OpenDownload`（`🟢 AI-Ready` / `🟡 Raw-Open`）：GitHub / HuggingFace / Zenodo / ScienceDB / Dryad 公开直下，存在编码或错位问题的库由 `etl/pull_and_clean.py` 一键修复。",
        "  - `Tier-C-WebOrDUA`（`🔵 Web/API/DUA`）：在线药理查询平台、REST API 或需签署数据使用协议（PhysioNet DUA / 天池承诺书）的受控临床队列。",
        "  - `Tier-D-BrokenOrDemo`（`🔴 Demo/Offline`）：实测仅放空壳代码/样例或原站下线资源，保留记录用于排雷避坑并指引 Zenodo/镜像平替。",
    ])
    (DOCS_DIR / "DATA_TAXONOMY.md").write_text("\n".join(tax_lines) + "\n", encoding="utf-8")


def main() -> None:
    tcm_items = load_jsonl(DB_DIR / "catalog_tcm.jsonl")
    west_items = load_jsonl(DB_DIR / "catalog_western.jsonl")
    counts = build_sqlite(tcm_items, west_items)
    render_docs(tcm_items, west_items)
    print(f"[OK] Compiled {SQLITE_PATH} and rendered docs/: {json.dumps(counts, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
