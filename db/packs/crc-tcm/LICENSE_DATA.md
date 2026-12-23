# Data Licenses & Attribution (`packs/tcm-crc/`)

本专病开源数据包采用**分层许可证管理**（仓库外层代码与索引脚本为 `MIT`，数据包内各子集严格继承其上游开源协议，禁止混同）：

## 1. 临床辨证病案与证候知识（`clinical_cases/`）— `CC BY-NC-SA 4.0`

- **涵盖文件**：
  - `clinical_cases/tcm_sd_crc_292.jsonl` 及 `tcm_sd_crc_292.tsv`（292 例真实脱敏结直肠癌住院病历）
  - `clinical_cases/syndrome_vocab_148.txt`（148 个标准中医证候词表）
  - `clinical_cases/syndrome_knowledge_1027.jsonl`（1,027 条中医证候定义与典型表现）
- **上游来源**：筛选并规范化自公开基准 **TCM-SD**（`https://github.com/Borororo/ZY-BERT` / 阿里天池 `dataId=139034`）。
- **许可条款**：遵循 **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/)**。仅限学术研究与非商业用途；衍生分发须保留相同协议与以下论文引用：
  > Mucheng Ren, Heyan Huang, Yuxiang Zhou, Qianwen Cao, Yuan Bu, Yang Gao. *TCM-SD: A Benchmark for Probing Syndrome Differentiation via Natural Language Processing.* In Proceedings of CCL 2022 (`arXiv:2203.10839`).

## 2. 化疗不良反应分级基准（`clinical_standards/ctcae_v5_crc_core.*`）— `Public Domain (US NCI)`

- **上游来源**：美国国家癌症研究所（NCI Enterprise Vocabulary Services）官方发布的 `NCIt_CTCAE_5.0` 标准术语集。
- **许可条款**：美国联邦政府公共领域作品（Public Domain），学术与工程均可自由使用，建议保留 NCIt 与 MedDRA 原始编码溯源。

## 3. 文献分类语料、四诊术语映射与药理锚点（其余文件）— `CC BY 4.0`

- **涵盖文件**：
  - `literature_corpus/pubmed_tcm_crc_3642.tsv`（仅含 PubMed 公开题录 PMID/DOI/标题/MeSH 及本仓库研究类型、干预模态与临床问题标签，**不含版权全文与作者私人邮箱**）
  - `literature_corpus/tcm_crc_if10_questions_727.jsonl`
  - `clinical_standards/tcm_oncology_endpoints_22.json`
  - `clinical_standards/tcm_colloquial_symptom_mapping.json` 及 `.tsv`
  - `pharmacology_links/crc_pharmacology_query_anchors.json`
  - `clinical_standards/crc_guideline_anchors.jsonl`（非版权结直肠癌分期–证型–经方/中成药–分子标志物结构化元数据锚点，零版权指南全文）
- **许可条款**：遵循 **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**，欢迎在大模型微调、RAG 检索、多智能体评测及综述研究中引用本仓库。

## 4. 结直肠癌多轮医患问诊与古籍条文（`dialogues_sft/` & `classics_rag/`）— `Apache-2.0`

- **涵盖文件**：
  - `dialogues_sft/crc_dialogues_sft.jsonl`（抽取并脱敏清洗自 `Zhongjing / CMtMedQA`，严格遵循 `Apache-2.0` 开源协议，并与评测集物理隔离）
  - `classics_rag/crc_classics_rag.jsonl`（抽取自 `MCM` 81 部中医古医籍，仓库协议 `Apache-2.0`，古医籍原文属公共领域 Public Domain）

## 5. 名家结构化肠癌医案与专病评测集（`crc_master_cases.jsonl` & `exam_bench/`）— 逐记录分层授权

- **涵盖文件**：
  - `clinical_cases/crc_master_cases.jsonl`：修复 `#` 伪 JSON 与舌脉颠倒自 `TCM-Symptom-NER`（`Academic-Open`，仅限非商业学术研究并保留上游署名）。
  - `exam_bench/crc_exam_bench.jsonl`：每条题目在 `source_license` 字段精确携带上游许可证：
    - `MTCMB`、`TCM-BEST4SDT`、`TCM-Ladder`、`TCM-QA-datasets` 子集：`Apache-2.0`；
    - `TCMEval-PA`（肿瘤/有毒中药处方安全审核子集）与 `TCMEval-SDT` 子集：`CC BY 4.0`；
    - `TechTCM/TCMQA`（含 102 名执业中医师作答正确率基线子集）与 `taiwan-tcm-exam-data`（台湾中医师国考公开试题子集）：`Academic-Open`。

## 6. 结直肠癌中药系统药理与肠道菌群知识图谱（`crc_pharmacology_kg.tsv` & `crc_microbiome_kg.tsv`）

- **`pharmacology_links/crc_pharmacology_kg.tsv`**：整合自公开学术数据库 **SymMap 2.0**（`SMDE07348` `MeSH:D015179` & `SMDE07339` `MeSH:D003110`）、**CancerHSP v1.3**（肠癌细胞系实测 `IC50/ED50` 活性）与 **TCMIO**（肿瘤免疫靶点与中国药典复方关联），遵循上游开放学术研究协议（`Academic-Open`，须引用各自原始数据库文献）。
- **`pharmacology_links/crc_microbiome_kg.tsv`**：基于本包 3,642 篇 PubMed 公开题录与 727 条 `IF>=10` 机制问题，对齐 `MeSH:D015179`（`GMrepo v3` 表型锚点）与 `gutMGene v2.0` 肠道菌–代谢物–宿主通路轴构建，每条边绑定精确 `PMID/DOI`，遵循 **`CC BY 4.0`**。
