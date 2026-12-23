#!/usr/bin/env python3
"""compile_db.py — Compiles pure-TCM db/catalog_tcm.jsonl + db/ontology/ +
db/packs/crc-tcm/ into db/tcm_ai_hub.sqlite (FTS5), validates schemas, and
auto-renders docs/AI_TASKS_INDEX.md, docs/DATA_TAXONOMY.md, and
docs/TCM_ACCESS_AND_EHR_INDEX.md.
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
    ("CPT", "1. 继续预训练与古籍语料 (Continual Pretraining & Classics / CPT)", "古籍经典全文（内经/伤寒/金匮/温病等）、中医高校教材、行业清洗语料与多模态图文交错预训练流"),
    ("SFT", "2. 指令微调与多轮问诊训练 (Instruction Tuning & Dialogue / SFT)", "中医单轮知识问答、真实医患多轮问诊对话、国标术语解释与名医辨证思维链（CoT）微调集"),
    ("RAG-KG", "3. 中药药理、菌群与知识图谱 (Pharmacology, Microbiome & RAG-KG)", "草药–成分–靶点–疾病库、抗肠癌药理库、药效转录谱、入血毒理、肠道菌群互作、药典与证候本体"),
    ("Agent-EHR", "4. 中医临床 EHR、方剂处方与结直肠癌智能体 (Clinical EHR & CRC Agent)", "结直肠癌首发住院病案包（292例）、真实世界脱敏中医住院/门诊病历、名医处方与分步辨证决策集"),
    ("VLM", "5. 四诊多模态视觉与针灸空间 (Tongue / Face / Herb / Acupoint VLM)", "标准化舌象分割与病理多标签图像、中药材视觉图、针灸 361 穴位三维坐标与操作视频"),
    ("Eval", "6. 中医考试与能力评测基准 (TCM Licensing Exams & Benchmarks / Eval)", "国家与台湾执业中医师考题、考研真题、辨证论治评测、处方安全审核基准及执业中医师人类基线"),
]

DATA_TYPE_DESC = {
    "Pharmacology-Omics-Relational": "中药系统药理、组学与肠道菌群关系库（草药–成分–靶点、抗癌细胞系活性、药效转录谱、入血代谢与菌群互作）",
    "Multimodal-Vision-Signal": "四诊多模态图像与三维空间数据（标准化舌象、中药材图、针灸 3D 经穴坐标与推拿针灸动作视频）",
    "Instruction-Dialogue-SFT": "大模型指令微调与医患问诊对话流（真实多轮中医问诊、精校问答对、方药解释指令）",
    "Structured-Clinical-EHR-Cohort": "中医临床电子病历（EHR）与处方队列（结直肠癌住院病案、专科门诊纵向复诊记录、带处方脱敏病历、体质量表）",
    "Unstructured-Text-Corpus": "中医古籍典籍与循证文献语料（700+ 古医籍全文、中医教材预训练语料、结直肠癌中医 PubMed 循证题录）",
    "Evaluation-Benchmark-QA": "中医执业考试与大模型评测集（国家医考/药师考题、辨证思维评测、处方审核题库、执业中医师对照基线）",
    "Ontology-Terminology-Standard": "中医临床术语、病证编码与毒副反应标准（GB/T 16751、WHO ICD-11 TM1、SNOMED-TCM、肿瘤化疗 CTCAE 分级）",
    "Knowledge-Graph-Triples": "中医药实体关系知识图谱（千万级症状/证候/方药三元组、妇科与古籍溯源知识图谱）",
    "Portal-Index-Meta": "中医药权威数据中心与注册检索门户（中国中医科学院平台、NGDC 中医库、ScienceDB、国家人口健康数据中心）",
}


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def build_sqlite(tcm_items: list[dict]) -> dict[str, int]:
    if SQLITE_PATH.exists():
        SQLITE_PATH.unlink()
    conn = sqlite3.connect(SQLITE_PATH)
    cur = conn.cursor()

    cur.executescript("""
    PRAGMA journal_mode = DELETE;
    CREATE TABLE catalog (
        id TEXT PRIMARY KEY,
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
        id, name, domain, data_type, ai_tasks_csv, scale, notes,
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

    for it in tcm_items:
        missing = REQUIRED_CATALOG_KEYS - set(it.keys())
        if missing:
            raise ValueError(f"Catalog entry {it.get('id')} missing keys: {missing}")
        cur.execute(
            "INSERT INTO catalog VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                it["id"],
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
            (str(s.get("Name", "")), str(s.get("Definition", "")), str(s.get("Typical_performance", ""))),
        )
    cur.execute("INSERT INTO syndromes_fts(syndromes_fts) VALUES('rebuild')")

    with (DB_DIR / "ontology" / "symptom_mapping_gbt.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute("INSERT OR REPLACE INTO symptom_mappings VALUES (?,?)", (row["colloquial_expression"], row["standard_tcm_symptom"]))

    with (DB_DIR / "ontology" / "ctcae_v5_oncology.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cur.execute(
                "INSERT INTO ctcae_grades VALUES (?,?,?,?,?,?,?,?)",
                (row["toxicity_key"], row["ctcae_term"], row["zh_name"], row["ncit_code"], row["meddra_code"], int(row["grade"]), row["grade_ncit_code"], row["criteria"]),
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

    conn.commit()
    conn.close()
    return {
        "catalog_tcm": len(tcm_items),
        "syndromes": len(syn_rows),
        "crc_cases": len(crc_cases),
        "crc_literature": lit_cnt,
    }


def render_docs(tcm_items: list[dict]) -> None:
    # 1. docs/AI_TASKS_INDEX.md
    lines = [
        "# 中医药 AI 数据集全栈任务选型总表 (TCM-for-AI Task Router)",
        "",
        f"> 本视图由 `python3 etl/compile_db.py` 从唯一事实源 [`../db/catalog_tcm.jsonl`](../db/catalog_tcm.jsonl)（共 **{len(tcm_items)}** 项纯中医及结直肠癌专病资源）自动编译生成，全面覆盖**大模型训练（预训练/指令问诊）、中医 EHR 病案、执业考试评测、古籍全文、中药药理菌群与四诊多模态**。",
        "",
        "| AI 服务任务 | 收录资源数 | 首选开箱即用标杆 |",
        "| :--- | ---: | :--- |",
    ]
    recs = {
        "CPT": "`ShizhenGPT-Pretrain` (3256本书+5B网页+135万图)、`BAAI IndustryCorpus2 中医药`、`classical-tcm-canon` (115部经典)、`TCM-Ancient-Books` (700部)",
        "SFT": "`Baize-TCM V3` (15.7万精校QA)、`CMtMedQA` (7万多轮问诊)、`ShizhenGPT-SFT` (31万多模态)、`SylvanL-TCM-SFT` (1.28万国标术语方药)",
        "RAG-KG": "`HERB 2.0`、`SymMap 2.0`、`NPASS 3.0`、`CancerHSP v1.3` (抗肠癌药理)、`TCMIO`、`gutMGene v2.0`、`DCABM-TCM` (API)、`db/ontology/`",
        "Agent-EHR": "[`db/packs/crc-tcm`](../db/packs/crc-tcm/) (结直肠癌292例住院病案+循证表)、`TCM-SD` (5.4万病历)、`TCM4NSCLC` (3790例门诊随访)、`QLU-NLP` (1500例处方病历)、`TCM-DiagCommit`",
        "VLM": "`TMC-Tongue` (6719张病理舌象)、`ScienceDB 上中医多标签舌象 v4`、`Acu361` (361穴位3D坐标)、`TCM-Ladder` (8802视觉题+药材图+视频)",
        "Eval": "`LingLanMedBench` (2.56万题 CC-BY)、`TechTCM/TCMQA` (3.8万题+102名中医师62.1%基线)、`Fu_TCM`、`TCMEval-SDT/PA`、`TCM-BEST4SDT`、台湾中医国考",
    }
    for code, title, _ in TASK_META:
        cnt = sum(1 for x in tcm_items if code in x["ai_tasks"])
        lines.append(f"| **{title.split(' (')[0]}** (`{code}`) | **{cnt}** | {recs[code]} |")

    for code, title, desc in TASK_META:
        sub = [x for x in tcm_items if code in x["ai_tasks"]]
        sub.sort(key=lambda x: (x["hosting_tier"], x["name"]))
        lines.extend([
            "",
            f"## {title}（{len(sub)} 项）",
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

    # 2. docs/DATA_TAXONOMY.md
    dt_tcm = Counter(x["data_type"] for x in tcm_items)
    dom_tcm = Counter(x["domain"] for x in tcm_items)
    tax_lines = [
        "# 中医 AI 数据库全景说明书：有什么数据、怎么分类、AI 用途与数据类型",
        "",
        f"> 本仓库**纯粹聚焦中医药 AI 全栈数据与结直肠癌（CRC）中医专病数据**（已剔除无关泛西医目录）。当前由 `etl/compile_db.py` 实时统计的唯一事实源共收录 **{len(tcm_items)} 项**去重核验中医数据源，并预编译为单文件全文检索库 `db/tcm_ai_hub.sqlite`。",
        "",
        "## 一、数据库里有什么？（全栈中医底座 + 结直肠癌首发专病包）",
        "",
        "1. **结直肠癌（CRC）中医专病内置基准包（`db/packs/crc-tcm/`，克隆即查）**：",
        "   - **住院病案**：292 例真实脱敏结直肠癌中医住院记录（涵盖 290 名患者，含手术病理、免疫组化、四诊舌脉与标准证型，`CC BY-NC-SA 4.0`）。",
        "   - **循证文献与高分问题集**：3,642 篇 PubMed 中医药治疗结直肠癌分类循证表（研究类型/干预模态/临床问题）+ 727 条高影响因子（IF≥10）机制与临床问题抽取。",
        "   - **肠癌药理与菌群跨库锚点**：对接 `CancerHSP v1.3`（12 种肠癌细胞系抗癌中药筛选）、`TCMIO`（肿瘤免疫靶点）、`ITCM`（中药转录组）、`MicrobeTCM` 与 `gutMGene v2.0` / `GMrepo v3 (D015179)` 的标准检索锚点，以及结直肠癌化疗毒副反应（奥沙利铂神经毒性、化疗腹泻、手足综合征等）客观分级映射表。",
        "2. **跨病种中医公共本体库（`db/ontology/`，克隆即查）**：",
        "   - 1,027 条标准证候病机定义与典型四诊表现、148 项核心证候闭合词表、68 条患者日常口语→`GB/T 16751` 标准中医四诊术语映射表、22 类中医肿瘤标准临床终点。",
        f"3. **全网全栈中医 AI 数据主目录（`db/catalog_tcm.jsonl`，{len(tcm_items)} 项）**：",
        "   - 完整覆盖 **大模型预训练与微调语料、中医真实世界 EHR 病案与处方、执业中医师考试与评测基准、中医古籍数字化全文、中药成分靶点与毒理代谢、舌脉面诊与三维针灸多模态、中医临床编码标准**。",
        "",
        "## 二、数据类型是什么？（9 大数据类型统计与 JSON Schema 对照）",
        "",
        "| 数据类型编码 (`data_type`) | 包含的中医数据形态 | 收录数量 | 标准契约 (`schemas/`) |",
        "| :--- | :--- | ---: | :--- |",
    ]
    schema_map = {
        "Pharmacology-Omics-Relational": "`kg_triple.schema.json`",
        "Multimodal-Vision-Signal": "`catalog_entry.schema.json`",
        "Instruction-Dialogue-SFT": "`sft_messages.schema.json`",
        "Structured-Clinical-EHR-Cohort": "`clinical_case.schema.json`",
        "Unstructured-Text-Corpus": "`pretrain_corpus.schema.json`",
        "Evaluation-Benchmark-QA": "`sft_messages.schema.json`",
        "Ontology-Terminology-Standard": "`kg_triple.schema.json`",
        "Knowledge-Graph-Triples": "`kg_triple.schema.json`",
        "Portal-Index-Meta": "`catalog_entry.schema.json`",
    }
    for dt_code, dt_desc in DATA_TYPE_DESC.items():
        tax_lines.append(f"| `{dt_code}` | {dt_desc} | **{dt_tcm.get(dt_code, 0)}** | {schema_map[dt_code]} |")

    tax_lines.extend([
        "",
        "## 三、怎么按中医学科与模态分类？（15 个专科子域分布）",
        "",
        "| 专科域编码 (`domain`) | 收录数 | 对应人类查阅分册 |",
        "| :--- | ---: | :--- |",
    ])
    doc_map = {
        "herb-targets": "[`docs/tcm/herb_targets.md`](tcm/herb_targets.md)",
        "nlp-llm-kg": "[`docs/tcm/nlp.md`](tcm/nlp.md)",
        "clinical-ehr": "[`docs/tcm/ehr_cases.md`](tcm/ehr_cases.md)",
        "crc-oncology": "🌟 [`docs/tcm/crc_oncology.md`](tcm/crc_oncology.md)",
        "benchmarks-exam": "[`docs/tcm/benchmarks.md`](tcm/benchmarks.md)",
        "formulas": "[`docs/tcm/formulas.md`](tcm/formulas.md)",
        "meta-registry": "[`docs/tcm/index.md`](tcm/index.md)",
        "classics": "[`docs/tcm/classics.md`](tcm/classics.md)",
        "tongue-pulse-vlm": "[`docs/tcm/tongue_pulse.md`](tcm/tongue_pulse.md)",
        "acupuncture": "[`docs/tcm/acupuncture.md`](tcm/acupuncture.md)",
        "east-asia": "[`docs/tcm/east_asia.md`](tcm/east_asia.md)",
        "syndrome-ontology": "[`docs/tcm/syndrome.md`](tcm/syndrome.md)",
        "metabolism-tox": "[`docs/tcm/metabolism_tox.md`](tcm/metabolism_tox.md)",
        "pharmacopoeia": "[`docs/tcm/pharmacopoeia.md`](tcm/pharmacopoeia.md)",
        "masters-cases": "[`docs/tcm/masters_cases.md`](tcm/masters_cases.md)",
    }
    for dom, cnt in dom_tcm.most_common():
        tax_lines.append(f"| `{dom}` | {cnt} | {doc_map.get(dom, '—')} |")

    (DOCS_DIR / "DATA_TAXONOMY.md").write_text("\n".join(tax_lines) + "\n", encoding="utf-8")

    # 3. docs/TCM_ACCESS_AND_EHR_INDEX.md (Pure-TCM replacement for old Western ACCESS_INDEX & EHR_INDEX!)
    ehr_items = [x for x in tcm_items if x["data_type"] == "Structured-Clinical-EHR-Cohort" or x["domain"] in ("clinical-ehr", "crc-oncology", "masters-cases")]
    acc_lines = [
        "# 中医临床 EHR 病案与访问门槛分级总表",
        "",
        "> 纯中医及结直肠癌专病临床病历、真实处方与分档获取速查表（由 `etl/compile_db.py` 自动生成）。",
        "",
        "## 一、中医临床 EHR / 真实世界医案与处方专表",
        "",
        "| 质检 | 数据集名称 | 专科域 | 真实规模与字段内容 | 获取门槛 | 协议 | 入口 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for it in sorted(ehr_items, key=lambda x: (x["hosting_tier"], x["name"])):
        url = it["primary_url"]
        link = f"[直达](../{url})" if url.startswith("db/") else f"[入口]({url})"
        acc_lines.append(
            f"| {it['quality_badge']} | **{it['name'].replace('|', '/')}** | `{it['domain']}` | "
            f"{it['scale'].replace('|', '/')} | {it['access']} | {it['license']} | {link} |"
        )
    (DOCS_DIR / "TCM_ACCESS_AND_EHR_INDEX.md").write_text("\n".join(acc_lines) + "\n", encoding="utf-8")


def main() -> None:
    tcm_items = load_jsonl(DB_DIR / "catalog_tcm.jsonl")
    counts = build_sqlite(tcm_items)
    render_docs(tcm_items)
    print(f"[OK] Compiled pure-TCM SQLite DB & docs: {json.dumps(counts, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
