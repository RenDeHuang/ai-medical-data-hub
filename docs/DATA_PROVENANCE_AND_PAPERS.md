# 全量数据资产、用途、数据结构、来源与原始发表文献总表 (`docs/DATA_PROVENANCE_AND_PAPERS.md`)

> **文档职责**：唯一完整记载本仓库（GitHub `Node-2` 仓内已物化 16 份 L0 数据表 + HuggingFace `huangrende/Open-CRC-TCM` `Node-3` 云端扩展表 + 三环六柱代表性底座）的**数据内容、AI/临床科研用途、精确字段结构、上游来源与对应同行评审发表论文（DOI / PMID / arXiv）**。实时行数与 SHA-256 校验值以 `registry/data_dictionaries/*.json` 及 `python3 interfaces/cli.py schema --json` 为唯一真源。

## 一、仓内已物化 16 份 L0 核心表 + 云端扩展表全景（用途 · 结构 · 来源 · 发表论文）

### 1. 临床电子病历与名医临证医案（`clinical-datasets`）

| 数据表 / SQLite 表 | 规模与格式 | 核心用途（AI & 临床） | 精确数据结构（Schema 与字段） | 上游来源与协议 | 上游原始发表论文 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`tcm_sd_crc_292`** (`crc_clinical_cases`) | **292 条**住院记录（290 名独立肠癌患者），`.jsonl` / `.tsv` | 结直肠癌临床辨证智能体（Agent-EHR）端到端测试、四诊->标准证型分类微调（SFT）与真实世界证型基线统计 | 9 列：`user_id`, `lcd_id`, `lcd_name`, `syndrome`, `norm_syndrome`（对齐 148 证候词表）, `chief_complaint`, `description`（含手术病理/免疫组化/现病史）, `detection`（望闻问切舌脉）, `split` | 从公开基准 **TCM-SD**（54,152 例真实临床电子病历）按结直肠癌诊断精准筛出；`CC BY-NC-SA 4.0` | Ren M, Huang H, Zhou Y, et al. *TCM-SD: A Benchmark for Probing Syndrome Differentiation via Natural Language Processing.* **CCL 2022** (pp. 908–920; `arXiv:2203.10839`). |
| **`crc_master_cases`** (`crc_master_cases`) | **5 例**深度结构化名医肠癌医案，`.jsonl` | 长病程/多发癌（如直肠癌合并卵巢癌、肠覃）名老中医复方加减推理、脏数据修复范例测试 | `clinical_case.v1`（24 列）：`schema`, `dataset`, `case_id`, `record_index`, `title`, `disease_tcm`, `disease_western`, `chief_complaint`, `present_illness`, `secondary_symptoms`, `four_exams`（`{tongue, pulse}`）, `syndromes`, `treatment_rule`, `prescription_herbs`, `quality_flags` + L3 溯源八元组 | 清洗修复自 **TCM-Symptom-NER**（修复原生 `#` 伪 JSON 分隔符与舌脉错位）；`Academic-Open` | `alexislintw/TCM-Symptom-NER` 开源中医临床症状实体识别与结构化医案摘要集（文档级中医医案 NER 基准参考 Xu et al., 2024）。 |

### 2. 多轮医患问诊微调与古籍检索增强（`training-and-models` & `classics-and-knowledge`）

| 数据表 / SQLite 表 | 规模与格式 | 核心用途（AI & 临床） | 精确数据结构（Schema 与字段） | 上游来源与协议 | 上游原始发表论文 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`crc_dialogues_sft`** (`crc_dialogues_sft`) | **345 组**多轮真实医患问诊，`.jsonl` | 结直肠癌随访问诊大模型 SFT 指令微调、医生主动追问（Proactive Inquiry）策略学习、围化疗毒性（OIPN/CID）居家问答 | `sft_messages.v1`（17 列）：`schema`, `id`, `dataset`, `task_type`, `department`, `split`, `turn_count`, `messages`（`[{role, content}]`）, `license` + L3 溯源八元组（`source_dataset`, `source_id`, `source_license`, `funnel_tier`, `matched_anchors`, `norm_syndromes`, `ctcae_keys`, `record_sha256`） | 定向抽取并脱敏自 **Zhongjing / CMtMedQA**（70,000 例 14 科室真实多轮医患对话）；`Apache-2.0`（与评测集题干重叠度 `0`） | Yang S, Zhao H, Zhu S, et al. *Zhongjing: Enhancing the Chinese Medical Capabilities of Large Language Model through Expert Feedback and Real-World Multi-Turn Dialogue.* **AAAI 2024**, 38(17): 19368–19376 (`arXiv:2308.03549`). |
| **`crc_classics_rag`** (`crc_classics_rag`) | **41 条**古医籍专病鉴别条文，`.jsonl` | 古籍循证 RAG 检索、结直肠癌中医古病名（锁肛痔/盘肛痈/肠蕈/肠覃/脏毒）病因病机溯源与经方论证 | `classical_passage.v1`（19 列）：`schema`, `passage_id`, `book_code`, `book_title`, `author`, `dynasty`, `year`, `chapter`, `section`, `classical_category`, `content` + L3 溯源八元组 | 从 **MCM 81 部中医古医籍语料库**经三层语义漏斗抽提（自动剔除“脾脏毒热”、眼科及单纯内痔假阳性）；`Apache-2.0 / Public Domain` | 源自《灵枢·水胀》《外科正宗》《圣济总录》《医宗金鉴》等公共领域权威中医典籍数字化开源语料。 |

### 3. 防污染执业医考与十八反/十九畏审方安全评测集（`exams-and-benchmarks`）

| 数据表 / SQLite 表 | 规模与格式 | 核心用途（AI & 临床） | 精确数据结构（Schema 与字段） | 上游来源与精确构成 | 上游原始发表论文 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`crc_exam_bench`** (`crc_exam_bench`) | **150 题**（强制 `split="eval_only"`），`.jsonl` | 结直肠癌专病辨证准确率评测、肿瘤有毒中药/十八反十九畏处方安全红线审计、AI vs 101–102 名真实执业中医师人类基线对比 | `exam_bench.v1`（18 列）：`schema`, `bench_id`, `eval_track`, `question_type`, `question`, `options`（选项字典）, `answer`, `explanation`, `human_doctor_acc`（真实医师正确率）, `split`（恒为 `eval_only`）+ L3 溯源八元组 | 7 大公开评测集肠癌与肿瘤审方子集去重聚合（与训练集 `overlap = 0`）：`tcmeval-pa` (71)、`techtcm-tcmqa` (26)、`tcm-ladder-2` (25)、`mtcmb` (14)、`taiwan-tcm-exam-data` (12)、`tcmeval-sdt` (1)、`tcm-qa-datasets` (1)；逐题携带 `CC BY 4.0` / `Apache-2.0` / `Academic-Open` | 1. **TCMEval-PA**: Wang B, Lu Y, Wang Z, et al. **Scientific Data** 2025/2026 (`DOI: 10.1038/s41597-025-06387-6`, `PMID: 41436487`).<br>2. **TechTCM/TCMQA**: Huang T-H, Lin J, Lin E. *TCMQA: A 38K-Question TCM Benchmark with a Licensed-Practitioner Reference.* **arXiv 2026** (`arXiv:2609.33014`).<br>3. **TCM-Ladder**: Xie J, et al. **arXiv 2025** (`arXiv:2505.24063`).<br>4. **MTCMB**: Kong S, Yang X, Wei Y, et al. **arXiv 2025** (`arXiv:2506.01252`).<br>5. **TCMEval-SDT**: Wang Z, Hao M, et al., Zhu Y. **Scientific Data** 2025, 12(1):437 (`DOI: 10.1038/s41597-025-04772-9`, `PMID: 40082443`).<br>6. **TCM-BEST4SDT**: Li K, et al. **arXiv 2025** (`arXiv:2512.02816`). |

### 4. 抗肠癌中药系统药理、肿瘤免疫与肠道菌群知识图谱（`pharmacology-and-omics`）

| 数据表 / SQLite 表 / 云端片 | 规模与格式 | 核心用途（AI & 临床） | 精确数据结构（Schema 与字段） | 上游来源与精确构成 | 上游原始发表论文 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`crc_pharmacology_kg`** (`crc_pharmacology_kg`) | **19,651 条**三元组，`.tsv` | 免爬虫本地 SQL 直查“复方/单味药 -> 活性分子 -> 12 个免疫肿瘤靶点（PDCD1/CD274/STAT3/CTNNB1/PTGS2 等）-> 12 株肠癌细胞系实测 IC50” | `kg_triple.v1`（11 列）：`triple_id`, `head`, `head_type`, `relation`, `tail`, `tail_type`, `evidence`, `crc_anchor`, `source`, `source_id`, `source_license` | 三库精准交集（已剪除孤立分子节点）：**SymMap 2.0** `SMDE07348/SMDE07339` (13,494) + **TCMIO** (5,516) + **CancerHSP v1.3** 肠癌细胞系 IC50 (641)；`Academic-Open` | 1. **SymMap**: Wu Y, Zhang F, Yang K, et al. **Nucleic Acids Research** 2019, 47(D1):D1110–D1117 (`DOI: 10.1093/nar/gky1021`, `PMID: 30380087`).<br>2. **CancerHSP**: Tao W, Li B, Gao S, et al. **Scientific Reports** 2015, 5:11481 (`DOI: 10.1038/srep11481`).<br>3. **TCMIO**: Liu Z, Cai C, Du J, et al. **Frontiers in Pharmacology** 2020, 11:439 (`DOI: 10.3389/fphar.2020.00439`, `PMID: 32351388`). |
| **`crc_microbiome_kg`** (`crc_microbiome_kg`) | **114 条**循证菌群三元组，`.tsv` | 结直肠癌“中药/多糖/皂苷 -> 具核梭杆菌/AKK 菌/产丁酸菌 -> 短链脂肪酸/胆汁酸 -> 宿主屏障与免疫靶点”机制假设生成 | `kg_triple.v1`（11 列）：同上，`evidence` 字段聚合多篇 PubMed `PMID` 与效应方向 | 基于本仓 3,642 篇肠癌文献与 727 条高分问题，对齐 **GMrepo v3**（`MeSH:D015179`）与 **gutMGene v2.0** 代谢物靶基因轴；`CC BY 4.0` | 1. **GMrepo v3**: Liu C, Wang X, et al. **Nucleic Acids Research** 2026, 54(D1):D734–D742 (`DOI: 10.1093/nar/gkaf1190`).<br>2. **gutMGene v2.0**: Cheng L, et al. **Nucleic Acids Research** 2025, 53(D1):D783–D788 (`DOI: 10.1093/nar/gkae1002`). |
| **`extended_omics_network`** *(HuggingFace `Open-CRC-TCM` 云端专属)* | **68,599 条**全量网络边，`zstd Parquet` | 大规模图神经网络（GNN）药理重定位与全量免疫肿瘤配体–成分矩阵计算（超出 GitHub 35 MB 红线故托管于 Node-3 云端） | 统一关系边列：`edge_id`, `head`, `head_type`, `relation`, `tail`, `tail_type`, `crc_anchor`, `source`, `license` | **SymMap 2.0** `SMDE07348` 全量 27,072 条网络边 + **TCMIO** 全量 41,527 条中药成分–免疫靶点关联；`cli.py pull-cloud open-crc-tcm --mirror cn` 一键拉取 | 同上 SymMap (`DOI: 10.1093/nar/gky1021`) 与 TCMIO (`DOI: 10.3389/fphar.2020.00439`)。 |
| **`crc_pharmacology_query_anchors`** (`crc_pharmacology_bridges`) | **6 条**跨库检索锚点，`.json` | 指导 Agent 按标准 `MeSH`/`UMLS`/12 株肠癌细胞系精确检索外部大库（含 HERB 2.0 与 ITCM 转录组） | 4 列：`slug`, `name`, `url`, `filter_strategy`（`json_records_key="external_database_bridges"`） | 本仓标准化整理，桥接 SymMap 2.0、CancerHSP、TCMIO、GMrepo v3、**HERB 2.0** 与 **ITCM**；`CC BY 4.0` | 补充关联：**HERB 2.0**: Gao K, et al. **Nucleic Acids Research** 2025, 53(D1):D1404–D1414 (`DOI: 10.1093/nar/gkae1037`, `PMID: 39558177`); **ITCM**: Tian S, et al. **Briefings in Bioinformatics** 2023, 24(2):bbad027 (`DOI: 10.1093/bib/bbad027`, `PMID: 36719094`). |

### 5. 循证文献题录、高分科学问题与临床标准本体（`clinical-datasets` & `guidelines-and-standards`）

| 数据表 / SQLite 表 | 规模与格式 | 核心用途（AI & 临床） | 精确数据结构（Schema 与字段） | 上游来源与协议 | 原始依据与发表出处 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`pubmed_tcm_crc_3642`** (`crc_literature`) | **3,642 篇**分类文献题录，`.tsv` | 中医药治疗结直肠癌全景循证文献计量、按研究类型（RCT/队列/机制）与干预模态精准 RAG 路由 | 11 列：`pmid`, `doi`, `year`, `journal`, `lang`, `study_type`, `modalities`, `question`, `is_human_clinical`, `title`, `mesh`（已剥离全文与私人邮箱） | NCBI PubMed 公开题录 + 本仓多维结构化研究设计标注；`CC BY 4.0` | 覆盖 PubMed 中医药 × 结直肠癌（`MeSH:D015179`）历年同行评审文献题录。 |
| **`tcm_crc_if10_questions_727`** (`crc_if10_questions`) | **727 条**高分研究问题，`.jsonl` | 课题立项空白点发现、国自然/高水平机制假说生成（与 `crc_literature.pmid` 外键直连） | 4 列：`pmid`, `topics`（数组）, `question`, `confidence` | 从上述 PubMed 语料中 `IF >= 10` 代表性研究提炼的核心科学问题集；`CC BY 4.0` | 通过 `pmid` 1:1 溯源至对应高影响因子期刊原始论文。 |
| **`crc_guideline_anchors`** (`crc_guideline_anchors`) | **12 项**分期–证型–分子锚点，`.jsonl` | 为临床 Agent 提供从 Stage I–IV 分期、围手术/围化疗毒性到 pMMR/MSS、dMMR/MSI-H、RAS/BRAF/HER2 分子亚型的证治与经方/中成药结构化锚点 | `guideline_anchor.v1`（12 列）：`schema`, `anchor_id`, `anchor_category`, `stage_or_phase`, `molecular_or_ctcae_tag`, `tcm_syndromes`, `treatment_principle`, `classical_formulas`, `pharmacopoeia_patent_medicines`, `guideline_sources`, `evidence_note`, `license` | 本仓遵循版权红线（零指南 PDF 正文）提炼的非版权本体映射框架；`CC BY 4.0` | 对齐中华中医药学会 / 中国中西医结合学会 / CACA / CSCO 结直肠癌诊疗指南与《中国药典》公开目录。 |
| **`ctcae_v5_oncology`** (`ctcae_grades`) | **24 级**（6 类核心化疗毒性 × 1–4 级），`.tsv` | 将奥沙利铂神经毒性（OIPN）、伊立替康迟发性腹泻（CID）、卡培他滨手足综合征（HFS）、骨髓抑制与肝损客观量化分级 | 8 列：`toxicity_key`, `ctcae_term`, `zh_name`, `ncit_code`, `meddra_code`, `grade`, `grade_ncit_code`, `criteria` | 美国国家癌症研究所 **NCI EVS CTCAE v5.0** 官方术语表；`Public Domain` | US National Cancer Institute. *Common Terminology Criteria for Adverse Events (CTCAE) Version 5.0* (NCIt / MedDRA official release). |
| **`symptom_mapping_gbt`** (`symptom_mappings`) | **68 条**口语->国标四诊词，`.tsv` | 将患者日常口语（如“拉水”“扣不上纽扣”“大便黏马桶”）确定性归一化为标准四诊症状词 | 2 列：`colloquial_expression`, `standard_tcm_symptom` | 对齐国家标准 **GB/T 16751.2-2021 / GB/T 16751.3-2023** 与 WHO ICD-11 TM1；`CC BY 4.0` | 国家市场监督管理总局 / 国家标准化管理委员会《中医临床诊疗术语》（GB/T 16751）系列国家标准。 |
| **`syndromes_1027`** (`syndromes`) & **`syndrome_vocab_148`** | **1,027 条**证候定义 `.jsonl` + **148 项**闭合证候词表 `.txt` | RAG 证候病机解释（1,027 条定义+典型四诊表现）与分类智能体闭合输出空间约束（148 项） | `syndromes_1027` 5 列：`id`, `Name`, `Definition`, `Typical_performance`, `Common_isease`；`syndrome_vocab_148` 1 列：`syndrome_name` | 源自 **TCM-SD** 配套标准证候知识库与闭合标签集；`CC BY-NC-SA 4.0` | Ren M, et al. *TCM-SD*, **CCL 2022** (`arXiv:2203.10839`). |
| **`tcm_oncology_endpoints_22`** (`tcm_oncology_endpoints`) | **22 类**中医肿瘤结局终点，`.json` | 临床研究方案设计（SOP-02）中的核心结局指标集（COS）选择与文献频次基准 | 2 列：`endpoint_zh`, `pubmed_corpus_mentions`（`json_records_key="endpoints"`） | 基于 12,799 篇中医药肿瘤研究 PRISMA 语料归纳的标准结局终点频次表；`CC BY 4.0` | 本仓肿瘤循证结局指标标准化汇总表。 |

## 二、目录层（191 项契约索引）代表性多模态与开源大模型底座论文索引

除仓内直接物化的 16 份专病表外，`registry/catalog_tcm_crc.jsonl` 还收录了 **191 项**带一键拉取指令的外部多模态语料与开源中医大模型底座，核心代表作包括：

- **ShizhenGPT（李时珍多模态中医大模型与 100GB+ 文本 / 200GB+ 四诊图文声脉预训练及指令集）**：Chen J, Cai Z, Liu Z, et al. (FreedomIntelligence). *ShizhenGPT: Towards Multimodal LLMs for Traditional Chinese Medicine.* **arXiv 2025** (`arXiv:2508.14706`, `Apache-2.0`).
- **Zhongjing（仲景中医/中文医疗全流程预训练+SFT+RLHF 模型）**：Yang S, Zhao H, et al. **AAAI 2024** (`arXiv:2308.03549`, `Apache-2.0`).
- **ZY-BERT（中医辨证预训练语言模型）**：Ren M, Huang H, et al. **CCL 2022** (`arXiv:2203.10839`).
