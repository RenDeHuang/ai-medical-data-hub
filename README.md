# AI-Native TCM & Integrative Medical Data Hub (面向 AI 的中医药与中西医结构化数据库)

![Figure 1: AI-Native TCM & Integrative Medical Data Hub Architecture](assets/fig1_architecture.jpg)

> **定位**：这是一个专为 **大模型训练流水线（CPT / SFT / VLM / Eval）** 与 **临床医疗多智能体（Clinical Agents / GraphRAG / MCP）** 设计的**结构化中医药与中西医配对数据库**，而非传统的静态书签网页。
> - **AI 智能体直连接口**：请直接读取根目录 [`AGENTS.md`](AGENTS.md)，或通过 [`db/tcm_ai_hub.sqlite`](db/tcm_ai_hub.sqlite)、[`interfaces/cli.py`](interfaces/cli.py) 与 [`interfaces/mcp_server.py`](interfaces/mcp_server.py) 毫秒级检索全库。
> - **人类可视化查阅入口**：按任务、类型与学科渲染的 Markdown 说明书已统一收纳于 [`docs/`](docs/)（参见 [`docs/DATA_TAXONOMY.md`](docs/DATA_TAXONOMY.md)、[`docs/AI_TASKS_INDEX.md`](docs/AI_TASKS_INDEX.md)、[`docs/tcm/`](docs/tcm/) 与 [`docs/western/`](docs/western/)）。

## 一、数据库里有什么数据？（两层核心资产）

本仓库在 [`db/`](db/) 下同时提供 **“克隆即查的本地内置知识/专病库”** 与 **“全网 478 项实测核验数据源路由库（中医 176 项 + 西医配对基线 302 项）”**：

| 资产层 | 数据库路径 | 数据规模与核心内容 | 访问方式 |
| :--- | :--- | :--- | :--- |
| **1. 单文件检索引擎** | [`db/tcm_ai_hub.sqlite`](db/tcm_ai_hub.sqlite) | 编译整合下方全部目录表、证候本体、术语映射、CTCAE 分级与结直肠癌病案/题录的 **SQLite + FTS5 全文检索数据库** | 本地零网络 SQL / CLI / MCP 秒查 |
| **2. 中医公共本体库** | [`db/ontology/`](db/ontology/) | **1,027 条**标准证候定义与四诊表现、**148 项**核心证候词表、**68 条**患者口语→`GB/T 16751` 标准四诊术语映射、美国 NCI **CTCAE v5.0** 化疗毒性分级表、**22 类**中医肿瘤标准临床终点 | 仓内 UTF-8 `JSONL` / `TSV` 直读 |
| **3. 结直肠癌专病包** | [`db/packs/crc-tcm/`](db/packs/crc-tcm/) | **全网首个结直肠癌（CRC）中医开源 AI 基准包**：**292 例**真实脱敏肠癌住院病历 + **3,642 篇** PubMed 肠癌中医分类循证题录 + **727 条** IF≥10 科学问题集 + **6 大药理/菌群库**肠癌靶点锚点（附 `MANIFEST.sha256`） | 仓内 UTF-8 `JSONL` / `TSV` 直读 |
| **4. 全网中医主目录** | [`db/catalog_tcm.jsonl`](db/catalog_tcm.jsonl) | **176 项**去重核验的中医药与东亚传统医学公开数据集、网络药理库、多模态舌脉库与评测集（含复活镜像与脏数据排雷标记） | 结构化 JSONL + `etl/` 拉取清洗 |
| **5. 西医配对基线库** | [`db/catalog_western.jsonl`](db/catalog_western.jsonl) | **302 项**去重核验的西医重症 EHR（MIMIC/eICU）、肿瘤组学队列（TCGA/cBioPortal/SEER）、放射病理影像、生理信号与互操作标准（OMOP/FHIR/UMLS） | 结构化 JSONL（供中西医多模态对齐） |

## 二、数据怎么分类？（四维正交检索矩阵）

为了满足 AI 训练选型与临床智能体精准路由，库内每条记录均按 **4 个正交维度**同时建立索引（详细分布统计见 [`docs/DATA_TAXONOMY.md`](docs/DATA_TAXONOMY.md)）：

1. **按医学体系与专科域（`medical_system` × `domain`）**：
   - `tcm`（15 个专科域）：结直肠癌与肿瘤中医（`crc-oncology`）、中药成分靶点与菌群（`herb-targets`）、临床病案（`clinical-ehr`）、方剂处方（`formulas`）、证候与国际本体（`syndrome-ontology`）、入血代谢与毒理（`metabolism-tox`）、四诊多模态视觉（`tongue-pulse-vlm`）、针灸三维经穴（`acupuncture`）、古籍典籍（`classics`）、大模型语料图谱（`nlp-llm-kg`）、评测考试（`benchmarks-exam`）、名医传承（`masters-cases`）、药典监管（`pharmacopoeia`）、韩医/汉方对照（`east-asia`）等。
   - `western`（19 个配对域）：重症与临床 EHR、大型生物样本队列、肿瘤登记、多组学、放射病理影像、生理信号、临床 NLP、药物靶点、标准术语与通用医学 Benchmark。
2. **按 AI 服务用途（`ai_tasks`）**：划分为 `CPT`、`SFT`、`RAG-KG`、`Agent-EHR`、`VLM`、`Eval` 六大生命周期场景（见下节）。
3. **按数据物理与语义类型（`data_type`）**：划分为 9 类标准数据形态（见第四节）。
4. **按托管层级与质检徽章（`hosting_tier` × `quality_badge`）**：
   - `Tier-A-InRepo`（`🟢 AI-Ready`）：本仓 `db/` 直接托管，克隆即读；
   - `Tier-B-OpenDownload`（`🟢 AI-Ready` / `🟡 Raw-Open`）：GitHub / HuggingFace / Zenodo / ScienceDB / Dryad 开放直下（带脏数据风险的 `🟡` 项配套 `etl/pull_and_clean.py` 修复脚本）；
   - `Tier-C-WebOrDUA`（`🔵 Web/API/DUA`）：在线药理平台、REST API 或需签署 DUA / 承诺书的受控临床数据；
   - `Tier-D-BrokenOrDemo`（`🔴 Demo/Offline`）：仅放空壳代码/Demo 或官网已下线条目，保留用于排雷避坑并指向归档镜像。

## 三、用途是什么？（6 大 AI 场景选型路由）

完整逐项清单见自动生成的 [`docs/AI_TASKS_INDEX.md`](docs/AI_TASKS_INDEX.md)：

| AI 用途标签 | 解决的 AI 工程问题 | 代表性高优中医数据源 |
| :--- | :--- | :--- |
| **`CPT` 继续预训练** | 向基座模型注入古医籍文言、中医教材理论与图文交错知识 | `ShizhenGPT-Pretrain`（3,256 本书 + 5B 网页 + 135 万图，Apache-2.0）、`BAAI IndustryCorpus2 中医药`、`classical-tcm-canon`（115 部经典）、`TCM-Ancient-Books`（700 部） |
| **`SFT` 指令与问诊微调** | 训练多轮医患追问、名医辨证思维链（CoT）与规范问答 | `Baize-TCM V3`（15.7 万精校 QA）、`CMtMedQA`（7 万真实多轮问诊）、`ShizhenGPT-SFT`（31 万多模态指令）、`SylvanL-TCM-SFT`（1.28 万国标术语方药） |
| **`RAG-KG` 图谱与循证检索** | 构建草药–成分–靶点–肠道菌群–疾病网络与循证溯源工具库 | `HERB 2.0`、`SymMap 2.0`、`NPASS 3.0`（20.4 万天然产物全量可下）、救活的 `CancerHSP v1.3`（抗癌中药）、`TCMIO`、`DCABM-TCM`（REST API）、`MicrobeTCM`、`gutMGene v2.0`、`TCMM`（344 万关系） |
| **`Agent-EHR` 临床辨证智能体** | 驱动预问诊四诊标准化、循证分步拍板证型、处方推荐与不良反应拦截 | 本仓 [`db/packs/crc-tcm/`](db/packs/crc-tcm/)（结直肠癌 292 例住院病案+CTCAE+口语映射）、`TCM-SD`（5.4 万病历）、`TCM4NSCLC`（3,790 例肺癌纵向门诊）、`TCM-TBOSD / QLU-NLP`（1,500 例带处方病历）、`TCM-DiagCommit` |
| **`VLM` 四诊多模态与信号** | 训练舌象分割/病理识别、药材图像分类、三维穴位定位与视频评估 | `TMC-Tongue`（6,719 张病理标注舌象）、`ScienceDB 上中医多标签舌象 v4`、`Acu361`（361 经穴 3D 坐标）、`TCM-Ladder`（8,802 视觉题+药材图+视频）、`CME-AQA` |
| **`Eval` 评测基准与医师基线** | 客观评测模型医考、辨证与处方安全能力，对齐人类医生水平 | `LingLanMedBench`（2.56 万题，CC BY 4.0）、`TechTCM/TCMQA`（3.8 万题 + **102 名执业中医师 62.10% 基线**）、`Fu_TCM`、`TCMEval-SDT / TCMEval-PA`（*Scientific Data* 2025）、`TCM-BEST4SDT`、`MTCMB` |

## 四、数据类型与契约是什么？（9 类物理类型 → 5 套标准 JSON Schema）

全库覆盖 **9 种原始数据类型**（`Structured-Clinical-EHR-Cohort` 结构化病历队列、`Pharmacology-Omics-Relational` 药理组学关系表、`Evaluation-Benchmark-QA` 评测题集、`Instruction-Dialogue-SFT` 对话指令、`Multimodal-Vision-Signal` 视觉与生理信号、`Unstructured-Text-Corpus` 典籍文献文本、`Ontology-Terminology-Standard` 本体与编码标准、`Knowledge-Graph-Triples` 知识图谱三元组、`Portal-Index-Meta` 综合平台），并通过 [`schemas/`](schemas/) 与 [`etl/pull_and_clean.py`](etl/pull_and_clean.py) 统一约束为 **5 套 AI 标准契约**：

- [`schemas/catalog_entry.schema.json`](schemas/catalog_entry.schema.json) — 数据源注册卡片强类型契约
- [`schemas/pretrain_corpus.schema.json`](schemas/pretrain_corpus.schema.json) — `pretrain_corpus.v1` 继续预训练文档流格式
- [`schemas/sft_messages.schema.json`](schemas/sft_messages.schema.json) — `sft_messages.v1` 多轮对话微调格式（兼容 `LLaMA-Factory` / `verl`）
- [`schemas/clinical_case.schema.json`](schemas/clinical_case.schema.json) — `clinical_case.v1` 四诊–证候–治法–方药结构化病案格式
- [`schemas/kg_triple.schema.json`](schemas/kg_triple.schema.json) — `kg_triple.v1` 药理靶点与临床知识图谱三元组格式

## 五、仓库目录结构与 30 秒调用示例

```text
ai-medical-data-hub/
├── AGENTS.md                 # AI 智能体零摩擦挂载协议
├── assets/                   # Figure 1 架构总览图
├── schemas/                  # 5 套 JSON Schema 强类型数据契约
├── db/                       # AI 核心数据库层（catalog_*.jsonl + ontology/ + packs/crc-tcm/ + tcm_ai_hub.sqlite）
├── etl/                      # 10 线程并发搜集雷达（harvest_radar.py）、脏数据修复转换器（pull_and_clean.py）与编译脚本
├── interfaces/               # 命令行/JSON 查询器（cli.py）与零依赖标准 MCP 服务端（mcp_server.py）
└── docs/                     # 面向人类查阅的全部分类视图（DATA_TAXONOMY.md、AI_TASKS_INDEX.md、tcm/、western/）
```

```bash
# 1. 查看全库中西医数据源与内置知识表实时统计（加 --json 供程序解析）
python3 interfaces/cli.py stats

# 2. 多维检索：找结直肠癌临床智能体相关中医数据，或找全部药理组学类数据
python3 interfaces/cli.py search --system tcm --task Agent-EHR --keyword 结直肠
python3 interfaces/cli.py search --system all --type Pharmacology-Omics-Relational --limit 10 --json

# 3. 直接对内置 SQLite + FTS5 全文库执行 SQL 查询（查证候 / 查肠癌住院病案 / 查循证文献）
python3 interfaces/cli.py sql "SELECT user_id, chief_complaint, norm_syndrome FROM crc_clinical_cases WHERE norm_syndrome='脾虚湿毒证' OR norm_syndrome='气虚血瘀证' LIMIT 3"

# 4. 启动标准 MCP 服务端供 Claude Code / Codex / 临床多智能体挂载调用
python3 interfaces/mcp_server.py

# 5. 运行跨平台并发搜集雷达发现新开源数据集，或校验全库 SHA-256 完整性
python3 etl/harvest_radar.py --use-hf-mirror --limit 15
python3 interfaces/cli.py verify
```

## 六、分层许可证与合规红线

1. **仓库架构、ETL 脚本与检索接口**：遵循 [`LICENSE`](LICENSE)（`MIT License`）。
2. **仓内内置本体与专病数据包（`db/ontology/` 与 `db/packs/crc-tcm/`）**：严格遵循上游原始协议（详见 [`db/packs/crc-tcm/LICENSE_DATA.md`](db/packs/crc-tcm/LICENSE_DATA.md)：`TCM-SD` 衍生住院病案与证候定义遵循 `CC BY-NC-SA 4.0` 仅限非商业学术研究；`CTCAE v5.0` 为美国 NCI 公共领域数据；PubMed 分类题录与四诊术语映射遵循 `CC BY 4.0`）。
3. **受控临床数据边界**：所有需签署 DUA（如 PhysioNet MIMIC/eICU、天池承诺书数据集）或伦理受控队列，本库仅收录结构化元数据与官方申请通道，绝不托管受控原始记录。
