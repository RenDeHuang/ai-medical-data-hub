# SOP-05: 泛中医与肿瘤数据工程、零泄漏治理与双视图编译规程 (`SOP-05_DATA_CURATION_AND_DUAL_COMPILATION.md`)

> **文档定位**：本 SOP 是 **数据资产本身的生产与编译工艺规程**（区别于课题路由 `SOP-02` 与仓库发布 `SOP-03`），规范所有原始开放数据源如何经由 **103 模块云端数据湖（`TCM_CRC_Agent_Data_Lake`）** 进入单一事实源仓库 **`ai-medical-data-hub`（v3.4.0+）**，并同一套底表确定性编译出 **双轨产出**：
> - **视图 A（1.4 专病执行视图）**：`L0-CRC-Core` 结直肠癌全周期多智能体标准表，供 [`crc-tcm-agent`](https://github.com/RenDeHuang/crc-tcm-agent) 直接消费；
> - **视图 B（NAR 泛中医×泛肿瘤知识库视图）**：`L2-TCM-Foundation × L1-CRC-Adjacent × L0-CRC-Core` 三环对齐的双向安全、协同减毒与多组学桥接知识库（面向 *Nucleic Acids Research* Database Issue）。

---

## 第一步：多源入湖与物理级防泄漏分仓（Data Lake Ingestion & Zero-Leakage Isolation）

所有外部公开资源进入 Google Drive 数据湖（[`TCM_CRC_Agent_Data_Lake`](https://drive.google.com/drive/folders/1zuSNMdIaWo5xNjex_cgmKoZgIj--WJi_)）时，必须先按职能与训练/评测边界物理隔离到四大主仓：

| 湖内分区 | 职责与准入内容 | 绝对红线 |
| :--- | :--- | :--- |
| `01_clinical_cases_and_prescriptions/` | 公开临床病例、注册试验（ClinicalTrials.gov）、PMC-OA 循证与 `dev70` 病例、cBioPortal/TCGA 肿瘤队列、174 首经典名方、1,394 条肠癌化疗毒性叙事 | 严禁混入 `04_` 任何评测样本；严禁提交未脱敏医院 PII |
| `02_previsit_dialogues_and_tcm_qa/` | 多轮医患问诊与通用指令微调语料（仅限 `train` 切分，如 `IMCS-V2 train`、`BAAI train`、`Huatuo26M-Lite`） | 仅作训练/检索来源，必须与 `04_` 做 ID/题干去重校验 |
| `03_safety_pharmacopoeia_and_molecular/` | 权威临床标准、监管安全库、药物基因组学与天然产物分子库（NCI PRO-CTCAE/CTCAE v5&v6、FDA DILIrank/OpenFDA、NIH LiverTox、ClinPGx/CPIC、DDInter2、WHO ICD-11 TM1、Zenodo 2026 药典审方修复、NPASS 3.0、CMAUP v2.0、LOTUS 2026、CTD） | 严禁混同不同上游许可证；保持原版官方文件与清晰解析表并存 |
| `04_public_validation_benchmarks_eval_only/` | **只读评测隔离区**（5 大盲测轨道：IMCS-V2 dev/test、PMC-OA `eval30`、CMB Full、TCM-Ladder、TCMEval-PA 等） | **永久物理只读**：严禁被任何 `etl/build_*.py` 写入知识库、RAG 表或 SFT 训练集 |

**硬性门禁检查**：每次从数据湖抽取临床循证或病例表（如 `crc_clinical_evidence_anchors.jsonl`）时，ETL 脚本必须读取 `04_` 中的 `eval30` ID 集合并执行 `assert not (emitted_ids & eval30_ids)` 硬断言，确保 `overlap = 0`。

---

## 第二步：七码国际标准与中医本体对齐（7-Code Cross-Modal Normalization）

任何要同时服务 **1.4 临床智能体** 与 **NAR 国际数据库发表** 的记录，必须在 Schema 层完成中西医双向标准化映射，至少锚定以下 **七类国际/国家标准码**：

1. **中医饮片与炮制标准码**：《中国药典》（ChP 2020/2025 一部）规范饮片名 + 155 条炮制别名毒变穿透映射（`tcm_rx_safety_repair_rules`）。
2. **化合物结构唯一码**：`InChIKey` / `SMILES`（经由 `LOTUS 2026`、`NPASS 3.0`、`CMAUP v2.0` 与 `SymMap` 对齐）。
3. **现代药物分类码**：`WHO ATC`（经由 `OpenFDA + NLM RxNav` 与 `DDInter 2.0` 对齐）。
4. **宿主靶点与代谢酶码**：`UniProt / HGNC Gene Symbol`（重点覆盖 `CYP3A4`、`CYP2C9`、`CYP2D6`、`DPYD`、`UGT1A1`、`ABCB1` 及肿瘤免疫靶点，对接 `ClinPGx` / `CPIC` / `CTD`）。
5. **植物物种与肠道菌群码**：`NCBI TaxID`（经由 `LOTUS 2026`、`GMrepo v3`、`gutMGene v2.0` 对齐）。
6. **疾病与中医证候双编码**：`WHO ICD-11 MMS`（肿瘤码 `2B90–2B93` + 第 26 章传统医学 `TM1 SA00–SJ1Z` + 传统药物损伤码 `PL01`）与 `GB/T 16751.2 / 16751.3`（`who_icd11_tm1_oncology` + `syndromes` + `symptom_mappings`）。
7. **肿瘤不良事件与患者随访双码**：`NCI CTCAE v5.0 / v6.0`（`MedDRA v20.1 / v28.0`）+ `NCI PRO-CTCAE v1.0 简体中文`（`nci_ctcae_v5_v6_full` + `nci_pro_ctcae_zh_cn` + `ctcae_grades`）。

---

## 第三步：四级循证分级与审核状态标记（4-Tier Evidence Grading & Review Provenance）

所有安全交互、药物基因组学与名医辨证加减规则入仓时必须显式携带**证据级别**与**人工审定状态**，绝不允许将文献种子伪装为医院已审定规范：

- **`L1_REGULATORY` / `A` 级**：中国药典法定禁忌/极量、US FDA 黑框警告与 DILIrank、NIH LiverTox A/B 级、NCI CTCAE/PRO-CTCAE、WHO ICD-11、随机对照试验（RCT）。
- **`L2_CLINICAL_PGX` / `L2_CURATED_DDI` / `B` 级**：ClinPGx / CPIC 临床药物基因组注释、DDInter 2.0 Major DDI、指南推荐与真实世界多中心队列。
- **`C` 级（专家共识/名医种子）**：公开文献或指南提炼的 IF-THEN 随证加减规则，初始 `review_status` 必须为 `pending_clinician`，仅在临床专家通过 `scripts/export_clinician_review_templates.py` 工作簿勾选审签后升级为 `clinician_approved` 或 `clinician_revised`。
- **`D` 级（机制假设）**：仅限细胞系（如 12 株肠癌细胞系 IC50）或网络药理/菌群预测边，严禁单独触发临床阻断或替代医生处方。

---

## 第四步：单一事实源双视图编译（Dual-View Deterministic Compilation）

所有清洗与入仓脚本（`etl/build_v33_agent_packs.py`、`etl/build_v34_data_lake_packs.py`、`etl/compile_db.py`）严格执行 **SSOT 单向编译**：

```text
103-Module Data Lake (Google Drive / Local Mirror)
        │  [etl/build_v34_data_lake_packs.py --lake-dir ...]
        ▼
ai-medical-data-hub SSOT (schemas/ + registry/ + db/packs/ + db/ontology/)
        │  [python3 etl/compile_db.py]
        ▼
db/tcm_ai_hub.sqlite (24 实表 + 19 FTS5, <35 MB) + docs/generated/*.md
        ├──────────────────────────────┐
        ▼                              ▼
[View A: 1.4 专病智能体]         [View B: NAR 泛中医×泛肿瘤数据库]
crc-tcm-agent 消费 L0/标准表      TCM-OnCoSafeDB 跨癌种/跨草药安全协同网
(PRO-CTCAE/审方修复/规则卡/198映射) (CTCAE v5&v6 + ICD-11 TM1 + DILI/PGx/LOTUS)
```

**体积与分层托管原则（`INV-12`）**：
- 仅将高复用、结构化、许可证清晰的标准表与核心锚点物化进 `ai-medical-data-hub` 的 `db/`（全量 `db/` 严格控制在 `< 35 MB`）；
- GB 级原始语料（NPASS、LOTUS、Huatuo26M、BAAI、TCM-Ladder 多模态、IMCS-V2 等）保留在 Google Drive 数据湖与 HuggingFace/Zenodo，在 `registry/catalog_tcm_crc.jsonl` 中统一注册为 `Tier-B-OpenDownload` 并绑定官方入口与云盘镜像链接。

---

## 第五步：零 Token 确定性审计与跨仓消费验收（Deterministic Audit & Downstream Handover）

任何数据入仓提交前必须通过 `bash scripts/verify.sh` 全部 7 道自动化门禁：
1. `etl/compile_db.py` 确定性编译无报错且 `du -sm db/ < 35 MB`；
2. `MANIFEST.sha256` 逐文件 SHA-256 100% 匹配；
3. 全部数据字典逐行键集合、严格 URN JSON Schema 与 SQLite `PRAGMA table_info` 1:1 零漂移；
4. 全部治理文档与 SOP（含本 `SOP-05`）存在性检查通过；
5. 隐私、本机绝对路径（`/home/...`、`/Users/...`）与版权 PDF 零泄漏扫描通过；
6. `unittest` 单元测试全部通过；
7. CLI（`stats` / `describe` / `schema` / `download-plan` / `match-topic`）与 11 工具 MCP Server 烟测全部通过。

只有 `ai-medical-data-hub` 通过全部 7 道门禁并推送后，下游工程仓 [`crc-tcm-agent`](https://github.com/RenDeHuang/crc-tcm-agent) 方可通过版本化快照同步其编译产物，进行智能体规则接入与 `04_` 零泄漏消融评测。
