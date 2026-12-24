# 中医结直肠癌专属 AI 数据库白皮书（v2.0）

**TCM-CRC AI Data Hub: An AI-First Single-Source-of-Truth Infrastructure for Traditional Chinese Medicine in Colorectal Cancer**

- **版本**：v2.0（对应仓库版本 `v3.2.0`，英文版见 [`tcm-crc-ai-hub-whitepaper.en.md`](tcm-crc-ai-hub-whitepaper.en.md)）
- **定位**：面向科研人员与 AI Agent 的中医结直肠癌全要素数据、模型、古籍、指南、考题与课题路由基础设施
- **实时数据统计**：严禁在白皮书中手写静态计数，最新全量核验条目与仓内表统计请参阅自动编译视图 [`docs/generated/CATALOG_SUMMARY.md`](../generated/CATALOG_SUMMARY.md) 或执行 `python3 interfaces/cli.py stats --json`

---

## 第一章 · 背景与痛点：为什么中医结直肠癌需要一座“AI-First 专属数据库”？

结直肠癌（Colorectal Cancer, CRC）是中国与全球发病率、死亡率均居前列的消化道恶性肿瘤。在围手术期胃肠功能恢复、奥沙利铂致周围神经毒性（OIPN）、伊立替康致迟发性腹泻（CID）、卡培他滨致手足综合征（HFS）、化疗骨髓抑制、免疫微环境调节及术后防复发转移等关键临床环节，中医药与中西医结合积累了庞大的临床实践与基础研究证据。

然而，当研究者或人工智能代理（AI Agent）试图系统开展中医结直肠癌的定量研究、大模型微调、多智能体辨证系统构建或网络药理/肠道菌群机制挖掘时，长期面临四重结构性瓶颈：

1. **生态割裂，“找全难”**：真实世界中医病历、医患多轮问诊、历代古籍（肠蕈、锁肛痔、脏毒）、权威诊疗指南（中华中医药学会、CSCO、CACA、NCCN、CTCAE v5.0）、开源中医大模型权重、执业医考评测集，以及抗肠癌中药药理与肠道菌群数据库分散在 GitHub、HuggingFace、Zenodo、ScienceDB、阿里天池、PubMed 及各类高校网页门户中，科研人员往往耗费数周仍难以摸清全貌。
2. **“假开源”与脏数据泛滥，“用对难”**：大量学术项目在论文中宣称“开源数千例数据”，实测仓库却仅放数条 Demo（如 `TCMBench`）、仅含代码不含数据、原域名失效（如 `TCMSP` 原域名）或存在严重格式损坏与字段颠倒（如 `TCM-Symptom-NER` 伪 JSON 与舌脉错位）。更隐蔽的是患者级重复住院记录（如 292 例肠癌住院病历实属 290 名患者）和微调-评测数据污染，极易导致论文方法学失真。
3. **泛中医与专病混杂，“锚定难”**：现有 Awesome 列表大多面向泛中医全科，缺乏结直肠癌专病维度的中西医跨模态对齐锚点（`ICD-10 C18–C20` ↔ `MeSH D015179` ↔ `UMLS C0009402` ↔ `GB/T 16751` 标准证候 ↔ `CTCAE v5.0` 毒性分级 ↔ 12 株肠癌细胞系）。AI 若直接读取普通链接列表，极易把针灸/妇科/通用问诊样本误当作肠癌临床队列。
4. **面向人类写文档，AI“读不懂、干不了活”**：传统仓库用大段 Markdown 散文罗列链接，AI 无法在不盲目下载全量文件的前提下确定性回答四个最基本的问题——**“数据在哪里下载？有什么数据？这些数据有什么用？结构是什么？”**——更无法直接按规范完成课题可行性分析。

**TCM-CRC AI Data Hub** 正是为彻底解决这四重痛点而生：它不是另一份静态链接清单，而是一套**以单一事实源（SSOT）为内核、以标准作业规程（SOP）为护栏、以机器可读契约和 SQLite/CLI/MCP 为接口的中医结直肠癌专属 AI 科研基础设施**。

---

## 第二章 · 设计哲学与工程宪法

本仓库借鉴 One Person Lab、`med-autoscience` 与 `opl-flow` 的 Agent-First 科研工程范式，确立五项核心工程原则：

### 2.1 严格的权威层级（Authority Ordering）
当不同文档或记忆之间出现冲突时，仓库以 [`hub-manifest.json`](../../hub-manifest.json) 与 [`docs/README.md`](../README.md) 确立的权威链作为唯一裁决顺序：
1. 研究者当前提出的真实课题目标；
2. 机器可读 SSOT 真源（`contracts/*.json`、`registry/catalog_tcm_crc.jsonl`、`registry/data_dictionaries/*.json`、`registry/known_traps.json`）；
3. 实时编译回读结果（`db/tcm_ai_hub.sqlite` 经 `interfaces/cli.py --json` 或 `interfaces/mcp_server.py` 查询）；
4. 核心单职责治理文档（`project.md` / `architecture.md` / `invariants.md` / `decisions.md` / `status.md`）；
5. 操作规程与白皮书（`docs/sops/`、`docs/whitepapers/`）；
6. 自动生成的只读人类视图（`docs/generated/*.md`）。

### 2.2 一份文档，一个职责（Single-Owner & Zero-Duplication）
任何动态计数、资源表、下载命令表和排雷表均**禁止在手写 Markdown 中重复抄录**，全部由 [`etl/compile_db.py`](../../etl/compile_db.py) 从 SSOT 单向编译生成。手写文档只承载架构定义、规则与方法论，从根本上消灭“代码改了、文档过时”的信息漂移。

### 2.3 四段式机器契约（Four-Part AI Contract）
通过 [`contracts/dataset_contract.schema.json`](../../contracts/dataset_contract.schema.json) 强制规定：仓库内每一条资源记录都必须用结构化 JSON 回答 AI 的四个核心问题：
- **`acquisition`（在哪下）**：获取方式（`in_repo` / `hf_hub` / `git_clone` / `zenodo_doi` / `sciencedb_cstr` / `tianchi` / `rest_api` / `web_portal_manual` / `dua_required` / `unavailable_or_demo`）、官方 URL、国内镜像（`hf-mirror.com`）、可直接复制执行的下载命令、是否需授权、许可证以及从泛中医集抽提肠癌子集的规则。
- **`inventory`（有什么）**：规模摘要、模态、是否已在仓内物化、以及诚实声明的数据局限性（`limitations`，例如缺失 OS/DFS 随访、缺失方药克数剂量）。
- **`research_utility`（干嘛用）**：AI 任务标签、绑定的结直肠癌科研课题方向（`crc_research_tracks`）、推荐使用场景（`recommended_for`）及显式不适用场景（`not_suitable_for`）。
- **`structure`（长啥样）**：文件格式、目标规范 Schema、关联的精确字段数据字典（`dictionary_ref`）、主键、跨库连接键（`join_keys`）与排雷引用（`known_trap_ids`）。

### 2.4 零 Token 确定性审计门禁
通过 [`scripts/verify.sh`](../../scripts/verify.sh) 在本地提交前与 GitHub Actions CI 中自动执行六重确定性检查：SSOT 编译校验、Pack SHA-256 校验、L0 数据字典磁盘存在性/行数/哈希一致性校验、25 份必备治理文件完整性校验、隐私路径与版权 PDF 防泄漏扫描、以及 CLI 与 11 工具 MCP 端到端烟测。

---

## 第三章 · 专病本体与三环六柱数据体系

### 3.1 结直肠癌中西医专病边界与三环同心圆
为避免“全科混杂”与“底座缺失”两个极端，[`contracts/domain_descriptor.json`](../../contracts/domain_descriptor.json) 建立三环同心圆分层模型：

| 层级 | 定义 | 典型资产 | AI 使用红线 |
| :--- | :--- | :--- | :--- |
| **`L0-CRC-Core`**<br>结直肠癌专病核心 | 直接面向结直肠癌（`C18–C20` / `D015179` / `肠蕈·锁肛痔·脏毒`）的病历、循证文献、抗肠癌药理、肠癌菌群与权威指南 | `tcm-crc-ai` 仓内包、CTCAE v5.0、GB/T 16751 口语映射、CancerHSP、TCMIO、ITCM、HERB 2.0、SymMap 2.0、GMrepo v3 (D015179)、MicrobeTCM、CACM/CSCO/CACA/NCCN 指南索引 | 优先作为课题直接临床样本、直接循证证据、机制靶点来源与临床标准基线 |
| **`L1-CRC-Adjacent`**<br>肿瘤与四诊关联 | 跨瘤种肿瘤医案、通用抗肿瘤药理与入血毒理、四诊舌象视觉集、开源多模态中医基座模型与 AI 报告规范 | `ShizhenGPT`、`HuatuoGPT-II`、`TCM4NSCLC`、`TMC-Tongue`、`上中医多标签舌象 v4`、`NPASS 3.0`、`TCMEval-PA`、`EQUATOR (TRIPOD+AI)` | 使用时须显式声明肠癌过滤锚点或跨瘤种迁移验证假设 |
| **`L2-TCM-Foundation`**<br>泛中医通用底座 | 泛中医大模型预训练/微调语料、开源中医底座、历代古籍全文、国家/台湾执业中医师考题与方剂图谱 | `ShizhenGPT-Pretrain`、`BAAI IndustryCorpus2`、`Baize V3`、`CMtMedQA`、`115/700 部古籍`、`LingLanMedBench`、`TechTCM/TCMQA`、`Zhongjing` | **严禁将 L2 样本量计入肠癌临床队列**；仅用于基座模型训练、古籍条文抽提或通用医考基线评测 |

### 3.2 六大资源支柱（全要素一站检索）
仓库把中医结直肠癌 AI 科研所需的全部上游要素归口为六大支柱（`resource_pillar`）：
1. **`clinical-datasets`（临床与专病数据集）**：脱敏住院/门诊 EHR 病案、真实医患问诊、四诊多模态舌脉影像、PubMed 循证文献全景与 IF≥10 精细科学问题。
2. **`training-and-models`（模型训练语料与开源中医模型）**：CPT 预训练语料、SFT 多轮问诊与指令微调集，以及 `ShizhenGPT`、`Zhongjing`、`HuatuoGPT-II`、`Sunsimiao`、`BianQue`、`BenTsao`、`ShenNong-TCM` 等开源模型权重与训练管线。
3. **`classics-and-knowledge`（中医古籍与方药知识图谱）**：历代中医古籍全文与分块库、方剂知识库及实体关系三元组，支持以“肠蕈/肠覃/锁肛痔/脏毒/盘肛痈”进行古今异名溯源。
4. **`guidelines-and-standards`（诊疗指南、编码与报告标准）**：中华中医药学会/中西医结合学会、CSCO、CACA、NCCN、国家卫健委结直肠癌诊疗指南官方元数据索引（严守版权红线，绝不托管版权 PDF），辅以仓内直读的 `NCI CTCAE v5.0` 与 `GB/T 16751` 口语映射、`WHO ICD-11 TM1` 及 `TRIPOD+AI / CONSORT-AI / SPIRIT-AI / PROBAST` 方法学报告清单。
5. **`exams-and-benchmarks`（考试题库与 AI 评测基准）**：国家与台湾执业中医师考题、辨证思维多步评测（`Fu_TCM`、`TCM-DiagCommit`、`TCM-BEST4SDT`）、处方安全审核（`TCMEval-PA`）及含 102 名执业中医师人类基线（62.10%）的 `TechTCM/TCMQA`。
6. **`pharmacology-and-omics`（药理靶点、转录组与肠道菌群）**：覆盖抗癌中药成分-靶点-12 株结肠癌细胞系活性（`CancerHSP v1.3`）、肿瘤免疫微环境（`TCMIO`）、药效转录扰动谱（`ITCM`）、本草临床试验关联（`HERB 2.0`）、表型-分子桥接（`SymMap 2.0`）与结直肠癌肠道菌群轴（`GMrepo v3`、`MicrobeTCM`、`gutMGene v2.0`、`MASI`）。

### 3.3 跨模态中西医连接锚点
[`contracts/ontology_alignment.json`](../../contracts/ontology_alignment.json) 定义了 6 条标准跨库 Join 桥接路径：
- `crc_clinical_cases.norm_syndrome` ↔ `syndromes.name`（病历证型 → 1,027 证候病机定义与典型四诊）；
- `patient_free_text` ↔ `symptom_mappings`（口语主诉 → `GB/T 16751` 标准四诊术语）；
- `chemo_adverse_event` ↔ `ctcae_grades`（奥沙利铂神经毒性/伊立替康腹泻/手足综合征/骨髓抑制 → NCIt/MedDRA 1–5 级客观标准）；
- `MeSH:D015179 / UMLS:C0009402 / 12 CRC Cell Lines` ↔ `CancerHSP / TCMIO / ITCM / HERB 2.0 / SymMap 2.0`；
- `MeSH:D015179` ↔ `GMrepo v3` ↔ `MicrobeTCM / gutMGene v2.0`；
- `crc_literature.pmid` ↔ `crc_if10_questions.pmid`（3,642 篇循证全景 ↔ 727 条高影响因子科学问题）。

---

## 第四章 · 仓内物化核心资产与四级免费存储治理

### 4.1 仓内零网络直读核心包（`Tier-A-InRepo`）
克隆本仓库后，无需任何额外下载或外部依赖，即可直接通过 `db/tcm_ai_hub.sqlite` 与 [`registry/data_dictionaries/`](../../registry/data_dictionaries/) 精确查验 16 份 L0 数据字典与 15 张 SQLite 专病实体表覆盖的全部全模态核心数据（以及由 `etl/export_hf_dataset.py` 导出的 14 配置 94,697 行 HuggingFace Parquet 云端扩展包）：
- 结直肠癌真实脱敏住院病历（`tcm_sd_crc_292`，292 例 / 290 名唯一患者，`CC BY-NC-SA 4.0`）；
- PubMed 中医药治疗结直肠癌全景分类文献题录（`pubmed_tcm_crc_3642`，3,642 篇，`CC BY 4.0`）；
- 高影响因子（IF≥10）肠癌中医药科学问题集（`tcm_crc_if10_questions_727`，727 条，`CC BY 4.0`）；
- 标准中医证候知识库（`syndromes_1027`，1,027 条）与核心证候闭合词表（`syndrome_vocab_148`，148 项）；
- 结直肠癌口语→`GB/T 16751` 四诊术语映射（`symptom_mapping_gbt`，68 条）；
- `NCI CTCAE v5.0` 肠癌核心化疗毒副反应分级表（`ctcae_v5_oncology`，6 类 24 级，`Public Domain`）；
- 中医肿瘤标准化临床结局指标频次表（`tcm_oncology_endpoints_22`，22 类，源自 12,799 篇 PRISMA 语料）；
- 结直肠癌药理与菌群跨库查询锚点（`crc_pharmacology_query_anchors`）及已物化的 **抗肠癌系统药理图谱（`crc_pharmacology_kg`，整合 SymMap 2.0、CancerHSP 肠癌细胞系实测 IC50 与 TCMIO 12 核心免疫靶点）**、**肠癌肠道菌群多文献互作图谱（`crc_microbiome_kg`）**；
- **多模态肠癌临床文本与评测集**：真实多轮医患问诊（`crc_dialogues_sft`，`Apache-2.0`）、81 部古医籍肠癌/锁肛痔/肠蕈肠覃/脏毒鉴别条文（`crc_classics_rag`）、名家结构化肠癌医案（`crc_master_cases`）、物理防污染的肠癌医考与肿瘤处方安全评测集（`crc_exam_bench`，含 102 名执业中医师正确率基线与台湾国考繁体真题），以及非版权诊疗指南分期–证型–经方/中成药–分子标志物锚点（`crc_guideline_anchors`）。

### 4.2 四级免费存储与分层许可证治理
详见 [`docs/sops/SOP-03_STORAGE_AND_RELEASE.md`](../sops/SOP-03_STORAGE_AND_RELEASE.md) 与 [`docs/sops/SOP-04_COMPLIANCE_AND_PRIVACY.md`](../sops/SOP-04_COMPLIANCE_AND_PRIVACY.md)：
- **Node 1（本地/集群 `.gitignore`）**：保存 10–100 GB+ 原始下载全集与私有院内队列；
- **Node 2（GitHub 本仓）**：严控 `<35 MB` 轻量化核心包、契约、SQLite 与治理文档，**禁用 GitHub Git LFS**；
- **Node 3（HuggingFace Datasets + `hf-mirror.com`）**：托管 GB 级多模态图像 Parquet 与组学矩阵，保障国内直连下载体验；
- **Node 4（ScienceDB + Zenodo）**：对每个里程碑大版本生成不可变归档并获取永久 **DOI / CSTR**，支撑高水平期刊发表与课题验收。

许可证严格隔离：仓库代码为 `MIT`，数据子集按 `LICENSE_DATA.md` 逐项保留 `CC BY-NC-SA 4.0`、`CC BY 4.0` 与 `Public Domain`，严禁混同。

---

## 第五章 · AI 消费协议与三大典型课题端到端实战（SOP-02）

任何接入本仓库的 AI Agent 均应遵循 [`AGENTS.md`](../../AGENTS.md) 与 [`skills/tcm-crc-research/SKILL.md`](../../skills/tcm-crc-research/SKILL.md)，先调 CLI/MCP 获取机器事实，再执行课题推演。以下展示 3 个典型中医结直肠癌课题的端到端路由范例：

### 案例 A：结直肠癌奥沙利铂周围神经毒性（OIPN）中西医结合减毒增效随访 Agent
1. **课题路由**：运行 `cli.py match-topic "奥沙利铂 周围神经毒性 中药 减毒增效" --json`，命中 `crc_chemo_toxicity_management` Playbook。
2. **数据与标准组装**：
   - 仓内直读 `symptom_mappings`（如将“手脚麻木、扣不上纽扣、怕凉水”归一化为标准四诊词）→ 自动桥接 `ctcae_grades`（`toxicity_key='oipn'`，输出 NCIt `C143752` / MedDRA `10034620` 及 Grade 1–5 判定）；
   - 仓内 SQL 检索 `crc_literature` 与 `crc_if10_questions` 抽取化疗外周神经毒性相关临床与机制证据；
   - 拉取 `TCMEval-PA`（处方安全审核）与 `ShizhenGPT` / `HuatuoGPT-II` 作为对话推理基座，并按 `guide-csco-crc` / `guide-cacm-crc-tcm` 锚定临床分级红线。
3. **排雷与缺口声明**：明确提示公开数据缺乏纵向多周期 PROs 轨迹，如需训练毒性发生预测模型，需在医院伦理审批下补充前瞻性随访队列并按 `TRIPOD+AI` 报告。

### 案例 B：扶正祛邪复方经“肠道菌群–免疫微环境”轴抑制结直肠癌转移机制挖掘
1. **课题路由**：运行 `cli.py match-topic "中药 肠道菌群 免疫微环境 结直肠癌 机制" --json`，命中 `crc_pharmacology_microbiome_mechanism`。
2. **跨库锚定与下载计划**：执行 `cli.py download-plan crc_pharmacology_microbiome_mechanism --mirror cn --json`，通过 `MeSH:D015179`、`UMLS:C0009402` 与 12 株肠癌细胞系（`HCT116`/`HT-29`/`SW480` 等）联结 `CancerHSP v1.3`、`TCMIO`、`ITCM`（1,488 条中药转录谱）、`GMrepo v3 (D015179)`、`MicrobeTCM` 与 `gutMGene v2.0`，同时避开 `TRAP-007`（TCMSP 原域名失效）和 `TRAP-009`（死链旧库）。
3. **科学假说校验**：直接查询 `crc_if10_questions` 中涉及免疫/菌群的高分文献问题，验证机制切入点新颖性，并规范输出 `schemas/kg_triple.schema.json` 异构网络。

### 案例 C：中医结直肠癌专病大模型微调（SFT）与执业医考/辨证安全评测
1. **课题路由**：运行 `cli.py match-topic "结直肠癌 中医大模型 微调 考试 评测" --json`，命中 `crc_llm_training_and_eval`。
2. **三环数据配方与隔离**：
   - **基座模型**：`model-shizhengpt` 或 `model-huatuogpt-ii`；
   - **通用中医保底（L2）**：`BAAI IndustryCorpus2` + `Baize V3` + `SylvanL-SFT` + `115/700 部古籍`；
   - **肠癌专病精调（L0）**：`crc_clinical_cases`（严格按 `user_id` 分组切分 `train`，执行 `TRAP-001` 防泄漏）+ 从 `CMtMedQA` 与古籍按肠癌漏斗抽提的专病语料；
   - **只读评测集**：`TechTCM/TCMQA`（对照 62.10% 执业中医师人类基线）+ `LingLanMedBench` + `TCMEval-PA` + 留出的肠癌测试病案；严格剔除 `TCMBench` Demo 仓（`TRAP-002`）并防止训练-评测污染（`TRAP-010`）。

---

## 第六章 · 质量治理、学术伦理与演进路线图

1. **持续确定性治理**：任何对 `contracts/`、`registry/` 或 `db/packs/` 的变更都必须通过 `bash scripts/verify.sh` 全部 6 项门禁，并在 GitHub Actions 中自动运行月度新资源雷达（`etl/harvest_radar.py`）。
2. **从 v3.0 走向开放学术基础设施**：
   - **v3.0（已完成）**：SSOT 四段契约 + 三环六柱统一注册表 + 9 份 L0 数据字典 + 11 工具 MCP + 4 份 SOP + 课题分析 Skill + 白皮书 v1.0 + 零 Token 审计门禁；
   - **v3.1（下一步）**：本地 Raw Lake 跑通异构解析器与三层肠癌漏斗，将 `CMtMedQA` 肠癌多轮问诊、`MCM` 肠癌古籍、`TCM-Symptom-NER` 肠癌医案及肠癌药理菌群三元组物化进 `<35 MB` 仓内核心包；
   - **v3.2（学术发布）**：建立 HuggingFace `Open-CRC-TCM` 托管大体积多模态数据，冻结里程碑版本登陆 Zenodo 与 ScienceDB 获取永久 DOI/CSTR，服务高质量论文发表与国家级/省部级科研项目验收。
