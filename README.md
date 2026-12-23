# AI-Native TCM Data Hub (面向 AI 的全栈中医药数据库 · 结直肠癌专病增强版)

![Figure 1: AI-Native TCM Data Hub Architecture (Core & Colorectal Cancer Pack)](assets/fig1_architecture.jpg)

> **定位**：纯粹聚焦**中医药 AI 全生命周期**的结构化开源数据库——收齐全网所有与中医 AI 相关的**训练语料（预训练/指令问诊）、临床 EHR 病案、执业考试与评测基准、古籍经典全文、中药药理与肠道菌群靶点、四诊多模态视觉及中医标准本体**，并以**结直肠癌（Colorectal Cancer, CRC）**作为首发开箱即用专病数据包。
> - **AI 智能体直连接口**：直接读取 [`AGENTS.md`](AGENTS.md)，或通过内置 [`db/tcm_ai_hub.sqlite`](db/tcm_ai_hub.sqlite)、[`interfaces/cli.py`](interfaces/cli.py) 与 [`interfaces/mcp_server.py`](interfaces/mcp_server.py) 毫秒级查库。
> - **人类查阅分册目录**：按用途与学科自动生成的说明书位于 [`docs/DATA_TAXONOMY.md`](docs/DATA_TAXONOMY.md)、[`docs/AI_TASKS_INDEX.md`](docs/AI_TASKS_INDEX.md)、[`docs/TCM_ACCESS_AND_EHR_INDEX.md`](docs/TCM_ACCESS_AND_EHR_INDEX.md) 及 [`docs/tcm/`](docs/tcm/)。

## 一、数据库里有什么数据？（全栈中医底座 + 结直肠癌专病包）

仓库已清理全部无关泛西医目录，所有核心资产集中在 [`db/`](db/) 下（总计约 **11 MB**，克隆即读）：

| 资产模块 | 数据库路径 | 数据规模与核心内容 | 访问方式 |
| :--- | :--- | :--- | :--- |
| **1. 结直肠癌中医专病包** | [`db/packs/crc-tcm/`](db/packs/crc-tcm/) | **292 例**真实脱敏结直肠癌中医住院病历（JSONL/TSV）+ **3,642 篇** PubMed 肠癌中医分类循证题录 + **727 条** IF≥10 科学问题集 + **6 大抗肠癌药理/菌群库**检索锚点 + 肠癌化疗不良反应分级与口语映射表（`14/14` SHA-256 校验通过） | 仓内直读 + SQLite 秒查 |
| **2. 中医公共本体底座** | [`db/ontology/`](db/ontology/) | **1,027 条**标准中医证候病机定义与四诊表现、**148 项**核心证候闭合词表、**68 条**患者日常口语→`GB/T 16751` 标准四诊术语映射、**24 级**肠癌常用化疗毒副反应客观分级表、**22 类**中医肿瘤标准临床终点 | 仓内直读 + SQLite 秒查 |
| **3. 全栈中医数据源主表** | [`db/catalog_tcm.jsonl`](db/catalog_tcm.jsonl) | **176 项**去重实测核验的全网中医数据集与数据库：覆盖**大模型训练、临床 EHR、执业医考、古籍经典、方剂处方、成分靶点、肠道菌群、舌脉针灸多模态与国际编码本体**（含复活镜像与脏数据排雷标记） | 结构化 JSONL + `etl/` 拉取清洗 |
| **4. 单文件全文检索库** | [`db/tcm_ai_hub.sqlite`](db/tcm_ai_hub.sqlite) | 将上方 176 项中医数据源卡片、1,027 条证候本体、68 条口语映射、292 例结直肠癌住院病案与 3,642 篇循证题录全部编译入库的 **SQLite + FTS5 全文数据库** | 零外网 SQL / CLI / MCP 调用 |

## 二、数据怎么分类？（四维正交检索体系）

每条中医数据在 `db/catalog_tcm.jsonl` 与 `db/tcm_ai_hub.sqlite` 中同时按 **4 个维度**打标（详见 [`docs/DATA_TAXONOMY.md`](docs/DATA_TAXONOMY.md)）：

1. **按中医专题与专病域（`domain`，15 个子域）**：
   - 🌟 **专病核心**：[`docs/tcm/crc_oncology.md`](docs/tcm/crc_oncology.md)（`crc-oncology` 结直肠癌中医病案、抗肠癌中药药理与肠道菌群专册）
   - **临床与方证**：[`ehr_cases.md`](docs/tcm/ehr_cases.md)（中医临床 EHR 病案）、[`syndrome.md`](docs/tcm/syndrome.md)（证候辨证与 ICD-11 TM1 本体）、[`formulas.md`](docs/tcm/formulas.md)（方剂与真实门诊处方）、[`masters_cases.md`](docs/tcm/masters_cases.md)（名老中医传承）
   - **训练、考试与古籍**：[`nlp.md`](docs/tcm/nlp.md)（大模型预训练、指令微调与知识图谱）、[`benchmarks.md`](docs/tcm/benchmarks.md)（执业医考与评测基准）、[`classics.md`](docs/tcm/classics.md)（古籍数字化与经典全文）
   - **药理、四诊与针灸**：[`herb_targets.md`](docs/tcm/herb_targets.md)（中药成分–靶点–菌群库）、[`metabolism_tox.md`](docs/tcm/metabolism_tox.md)（入血代谢与毒性）、[`pharmacopoeia.md`](docs/tcm/pharmacopoeia.md)（药典与中成药）、[`tongue_pulse.md`](docs/tcm/tongue_pulse.md)（舌脉面诊与药材多模态）、[`acupuncture.md`](docs/tcm/acupuncture.md)（针灸与 3D 腧穴）、[`east_asia.md`](docs/tcm/east_asia.md)（汉方/韩医同源对照）、[`offline.md`](docs/tcm/offline.md)（死链避坑与救活镜像）
2. **按 AI 服务用途（`ai_tasks`，6 大用途）**：`CPT` / `SFT` / `RAG-KG` / `Agent-EHR` / `VLM` / `Eval`。
3. **按数据物理与语义类型（`data_type`，9 类形态）**：见第四节统计表。
4. **按托管层级与质检等级（`hosting_tier` × `quality_badge`）**：`Tier-A-InRepo`（仓内直读 `🟢`）、`Tier-B-OpenDownload`（公网开放直下 `🟢/🟡`，共 **105 项**）、`Tier-C-WebOrDUA`（在线查询/API/签承诺书申请 `🔵`，共 **61 项**）、`Tier-D-BrokenOrDemo`（空壳代码或已下线避坑 `🔴`，共 **9 项**）。

## 三、用途是什么？（6 大中医 AI 场景精准选型）

全量分任务清单见自动生成的 [`docs/AI_TASKS_INDEX.md`](docs/AI_TASKS_INDEX.md)：

| AI 用途标签 | 覆盖数 | 具体训练或推理用途 | 代表性高优中医数据源 |
| :--- | ---: | :--- | :--- |
| **`CPT` 预训练与古籍** | 19 | 基座大模型古医籍文言、中医教材与图文知识注入 | `ShizhenGPT-Pretrain`（3,256 本书+5B 网页+135 万图，Apache-2.0）、`BAAI IndustryCorpus2 中医药`、`classical-tcm-canon`（115 部经典）、`TCM-Ancient-Books`（700 部古籍） |
| **`SFT` 微调与问诊** | 31 | 监督微调多轮医患问诊追问、名医思维链与方药解释 | `Baize-TCM V3`（15.7 万精校 QA）、`CMtMedQA`（7 万真实多轮问诊）、`ShizhenGPT-SFT`（31 万多模态指令）、`SylvanL-TCM-SFT`（1.28 万国标术语方药） |
| **`RAG-KG` 药理与图谱** | 91 | 构建草药–成分–靶点–肠道菌群图谱与循证检索增强 | `HERB 2.0`、`SymMap 2.0`、`NPASS 3.0`（20.4 万天然产物全量可下）、救活的 `CancerHSP v1.3`（抗癌中药）、`TCMIO`、`gutMGene v2.0`、`MicrobeTCM`、`DCABM-TCM`（REST API）、`TCMM`（344 万关系） |
| **`Agent-EHR` 病案与智能体** | 53 | 训练辨证论治临床 Agent、处方推荐与结直肠癌全流程管理 | 本仓 [`db/packs/crc-tcm/`](db/packs/crc-tcm/)（结直肠癌 292 例住院病案）、`TCM-SD`（5.4 万病历）、`TCM4NSCLC`（3,790 例纵向门诊）、`QLU-NLP`（1,500 例带处方住院病历）、`TCM-DiagCommit`（循证追问拍板）、赵汉青门诊处方集 |
| **`VLM` 四诊多模态视觉** | 21 | 训练舌象分割与病理识别、药材视觉分类、三维穴位定位 | `TMC-Tongue`（6,719 张病理舌象）、`ScienceDB 上中医多标签舌象 v4`、`Acu361`（361 经穴 3D 坐标）、`TCM-Ladder`（8,802 视觉题+药材图+视频）、`TCM-Vision-Benchmark` |
| **`Eval` 医考与评测基准** | 35 | 评测模型执业医考、辨证与审方安全能力，对标人类中医师 | `LingLanMedBench`（2.56 万题，CC BY 4.0）、`TechTCM/TCMQA`（3.8 万题 + **102 名执业中医师 62.10% 基线**）、`Fu_TCM`、`TCMEval-SDT / TCMEval-PA`（*Scientific Data* 2025）、`TCM-BEST4SDT`、台湾中医国考（1.44 万题） |

## 四、数据类型是什么？（9 类数据形态 → 5 套标准 AI JSON Schema）

| 数据类型编码 (`data_type`) | 中医具体数据形态 | 收录数 | 标准化契约 (`schemas/`) |
| :--- | :--- | ---: | :--- |
| `Pharmacology-Omics-Relational` | 草药–成分–靶点表、抗肠癌细胞系活性、药效转录谱、入血毒理、肠道菌群互作 | 29 | [`kg_triple.schema.json`](schemas/kg_triple.schema.json) |
| `Multimodal-Vision-Signal` | 舌象/面诊图像、中药材图片、361 经穴 3D 坐标、针灸推拿动作视频 | 23 | [`catalog_entry.schema.json`](schemas/catalog_entry.schema.json) |
| `Instruction-Dialogue-SFT` | 真实多轮中医问诊对话、指令微调集、名医辨证思维链问答 | 19 | [`sft_messages.schema.json`](schemas/sft_messages.schema.json) |
| `Structured-Clinical-EHR-Cohort` | 结直肠癌等脱敏住院/门诊 EHR 病案、真实门诊处方表、中医体质量表队列 | 18 | [`clinical_case.schema.json`](schemas/clinical_case.schema.json) |
| `Unstructured-Text-Corpus` | 700+ 古医籍经典全文、中医教材预训练语料、结直肠癌中医 PubMed 循证题录 | 17 | [`pretrain_corpus.schema.json`](schemas/pretrain_corpus.schema.json) |
| `Evaluation-Benchmark-QA` | 国家与台湾执业中医师考题、辨证思维评测集、中药审方安全题库 | 16 | [`sft_messages.schema.json`](schemas/sft_messages.schema.json) |
| `Ontology-Terminology-Standard` | `GB/T 16751` 中医术语、`WHO ICD-11 TM1`、`SNOMED-TCM`、化疗毒副反应分级 | 13 | [`kg_triple.schema.json`](schemas/kg_triple.schema.json) |
| `Knowledge-Graph-Triples` | 灵枢千万级症状图谱、妇科古籍知识图谱、中医药 RDF 三元组 | 13 | [`kg_triple.schema.json`](schemas/kg_triple.schema.json) |
| `Portal-Index-Meta` | 中国中医科学院知识门户、NGDC 中医库、ScienceDB、国家人口健康数据中心 | 28 | [`catalog_entry.schema.json`](schemas/catalog_entry.schema.json) |

## 五、仓库结构与 30 秒调用示例

```text
ai-medical-data-hub/
├── AGENTS.md                 # AI 智能体秒读挂载协议
├── assets/                   # Figure 1 架构总览图
├── schemas/                  # 5 套 JSON Schema 强类型数据契约（CPT / SFT / 临床病案 / KG 三元组 / 目录卡）
├── db/                       # AI 核心数据库层（catalog_tcm.jsonl + ontology/ + packs/crc-tcm/ + tcm_ai_hub.sqlite）
├── etl/                      # 10 线程并发搜集雷达（harvest_radar.py）、脏数据清洗器（pull_and_clean.py）与编译脚本
├── interfaces/               # 命令行 JSON 查询器（cli.py）与零依赖标准 MCP 服务端（mcp_server.py）
└── docs/                     # 自动渲染的人类查阅视图（DATA_TAXONOMY.md、AI_TASKS_INDEX.md、TCM_ACCESS_AND_EHR_INDEX.md、tcm/）
```

```bash
# 1. 查看全库中医数据源与结直肠癌内置表实时统计（加 --json 供程序解析）
python3 interfaces/cli.py stats

# 2. 按场景检索：查结直肠癌专病资源 / 查中医考试评测集 / 查古籍预训练语料
python3 interfaces/cli.py search --domain crc-oncology
python3 interfaces/cli.py search --task Eval --type Evaluation-Benchmark-QA --json
python3 interfaces/cli.py search --domain classics

# 3. 直接对内置 SQLite + FTS5 全文库跑 SQL（查结直肠癌住院病案 / 查 1,027 条证候定义）
python3 interfaces/cli.py sql "SELECT user_id, chief_complaint, norm_syndrome FROM crc_clinical_cases WHERE norm_syndrome='气虚血瘀证' LIMIT 3"

# 4. 一键修复开源脏数据（例如修复 TCM-Symptom-NER 的 '#' 伪 JSON 与第 102 号舌脉反置记录）
python3 etl/pull_and_clean.py --dataset tcm-symptom-ner --input case_summary.csv --output clean_cases.jsonl

# 5. 启动标准 MCP 服务端供 Claude Code / Codex / 结直肠癌中医多智能体直接挂载
python3 interfaces/mcp_server.py
```

## 六、许可证与合规红线

1. **仓库架构、ETL 脚本与检索接口**：遵循 [`LICENSE`](LICENSE)（`MIT License`）。
2. **仓内内置本体与结直肠癌专病包（`db/ontology/` 与 `db/packs/crc-tcm/`）**：严格继承上游原始协议（详见 [`db/packs/crc-tcm/LICENSE_DATA.md`](db/packs/crc-tcm/LICENSE_DATA.md)：`TCM-SD` 筛出的 292 例结直肠癌住院病案与证候知识遵循 `CC BY-NC-SA 4.0` 仅限非商业学术研究；`CTCAE v5.0` 为美国 NCI 公共领域数据；PubMed 分类题录与四诊口语映射遵循 `CC BY 4.0`）。
3. **受控临床数据边界**：需签署承诺书（如天池 `QLU-NLP`）或联系作者申请的受控队列，本库仅收录结构化元数据与官方申请通道，绝不二次分发受控原始记录。
