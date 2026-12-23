# 数据全景说明书：有什么数据、怎么分类、AI 用途与数据类型矩阵

> 本文件由 `etl/compile_db.py` 实时统计生成，完整回答 **“仓库里有什么数据？怎么分类？给 AI 做什么用途？有哪些数据类型？”** 四大核心问题。当前数据库共收录 **478** 项去重核验数据源（中医 **176** 项 + 西医配对基线 **302** 项）及 **1 个编译就绪的本地 SQLite 全文检索库（`db/tcm_ai_hub.sqlite`）**。

## 一、数据有什么？（两层资产：本地内置直查库 + 全网注册路由库）

1. **仓内直接内置、零外网秒查的结构化数据本体（`db/ontology/` + `db/packs/crc-tcm/` + `db/tcm_ai_hub.sqlite`）**：
   - **中医公共本体与临床安全表（`db/ontology/`）**：1,027 条标准证候病机定义与典型四诊表现、148 项核心证候闭合词表、68 条患者口语主诉→`GB/T 16751` 标准四诊术语映射表、美国 NCI `CTCAE v5.0` 肿瘤化疗毒副反应 1–5 级客观判定表（含 NCIt/MedDRA 编码）、22 类中医肿瘤标准临床结局终点。
   - **结直肠癌中西医结合首发专病基准包（`db/packs/crc-tcm/`）**：292 例真实脱敏结直肠癌住院病历（JSONL+TSV）、3,642 篇 PubMed 中医结直肠癌分类循证题录、727 条高影响因子（IF≥10）机制/临床问题集、6 大药理与肠道菌群数据库结直肠癌检索锚点。
2. **全网实测核验数据源主注册表（`db/catalog_tcm.jsonl` 176 项 + `db/catalog_western.jsonl` 302 项）**：
   - 覆盖古籍典籍、中药成分靶点、转录组/代谢组/毒理、肠道菌群、真实世界住院/门诊病历、名医处方、舌诊/药材/针灸三维视觉、大模型预训练与指令集、权威评测基准（含真实执业中医师基线）以及西医 MIMIC/TCGA/cBioPortal/OMOP 等配对基线。

## 二、数据类型是什么？（9 大物理与语义类型分布统计）

| 数据类型编码 (`data_type`) | 类型定义与包含模态 | 中医数 | 西医数 | 合计 | 对应标准 Schema |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `Structured-Clinical-EHR-Cohort` | 结构化临床病历与人群队列（住院/门诊病案、方剂处方记录、ICU EHR、肿瘤随访登记） | 18 | 51 | **69** | `clinical_case.schema.json` |
| `Pharmacology-Omics-Relational` | 中药系统药理与多组学关系库（草药–成分–靶点、药效转录谱、入血代谢物、肠道菌群互作） | 29 | 45 | **74** | `kg_triple.schema.json` |
| `Evaluation-Benchmark-QA` | 评测基准与医学考试集（执业医考真题、辨证/审方盲评集、多任务排行榜） | 16 | 5 | **21** | `sft_messages.schema.json` |
| `Instruction-Dialogue-SFT` | 指令微调与医患对话流（多轮在线问诊、结构化问答对、思维链指令数据） | 19 | 7 | **26** | `sft_messages.schema.json` |
| `Multimodal-Vision-Signal` | 四诊视觉、医学影像与生理信号（舌象/药材图像、针灸三维经穴与视频、病理/放射/ECG/EEG） | 23 | 100 | **123** | `catalog_entry.schema.json` |
| `Unstructured-Text-Corpus` | 非结构化典籍与文献长文本（古籍全文、医学教材、PubMed 循证题录语料） | 17 | 24 | **41** | `pretrain_corpus.schema.json` |
| `Ontology-Terminology-Standard` | 临床术语、编码标准与安全分级（GB/T 16751、WHO ICD-11 TM1/TM2、SNOMED-TCM、OMOP/FHIR、CTCAE v5.0） | 13 | 19 | **32** | `kg_triple.schema.json` |
| `Knowledge-Graph-Triples` | 实体关系知识图谱（症状/方药/疾病大规模三元组与 RDF 图谱） | 13 | 0 | **13** | `kg_triple.schema.json` |
| `Portal-Index-Meta` | 综合数据库注册中心与文献平台（NGDC、ScienceDB、国家健康数据中心等元入口） | 28 | 51 | **79** | `catalog_entry.schema.json` |

## 三、怎么分类与分级托管？（四维正交检索体系）

每条数据记录在 `db/catalog_*.jsonl` 和 `db/tcm_ai_hub.sqlite` 中均按 4 个正交轴同时打标，AI 可按任意组合过滤：
- **轴 1 — 医学体系与专科域（`medical_system` × `domain`）**：`tcm`（细分结直肠癌与肿瘤 `crc-oncology`、网络药理 `herb-targets`、临床病案 `clinical-ehr`、方剂 `formulas`、证候本体 `syndrome-ontology`、四诊视觉 `tongue-pulse-vlm` 等 15 个子域）与 `western`（细分重症 EHR、人群队列、肿瘤登记、多组学、影像、生理信号等 19 个子域）。
- **轴 2 — AI 生命周期用途（`ai_tasks`）**：`CPT`（继续预训练）、`SFT`（指令与问诊微调）、`RAG-KG`（知识图谱与循证检索）、`Agent-EHR`（临床辨证处方智能体）、`VLM`（多模态视觉与信号）、`Eval`（评测基准）。
- **轴 3 — 数据物理类型（`data_type`）**：如上表所示的 9 类结构化/非结构化/多模态类型。
- **轴 4 — 托管层级与质检徽章（`hosting_tier` × `quality_badge`）**：
  - `Tier-A-InRepo`（`🟢 AI-Ready`）：仓内 `db/` 直接托管干净的 UTF-8 JSONL/TSV/SQLite，零网络依赖即读。
  - `Tier-B-OpenDownload`（`🟢 AI-Ready` / `🟡 Raw-Open`）：GitHub / HuggingFace / Zenodo / ScienceDB / Dryad 公开直下，存在编码或错位问题的库由 `etl/pull_and_clean.py` 一键修复。
  - `Tier-C-WebOrDUA`（`🔵 Web/API/DUA`）：在线药理查询平台、REST API 或需签署数据使用协议（PhysioNet DUA / 天池承诺书）的受控临床队列。
  - `Tier-D-BrokenOrDemo`（`🔴 Demo/Offline`）：实测仅放空壳代码/样例或原站下线资源，保留记录用于排雷避坑并指引 Zenodo/镜像平替。
