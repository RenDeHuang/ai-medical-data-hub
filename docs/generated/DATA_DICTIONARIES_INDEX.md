# 仓内已物化 L0 数据字典总览（共 18 张核心表）

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

| 字典 ID | 标题 | 文件路径 | SQLite 表 | 行数 | 许可证 | 主键 |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `crc_classics_rag` | 中医古籍肠癌病证与鉴别条文 RAG 语料数据字典（81 部古医籍精洗） | `db/packs/crc-tcm/classics_rag/crc_classics_rag.jsonl` | `crc_classics_rag` | **41** | Apache-2.0 (Classical Text Public Domain) | `passage_id` |
| `crc_dialogues_sft` | 结直肠癌多轮真实中医/中西医问诊微调集数据字典 (CMtMedQA/Zhongjing 抽取) | `db/packs/crc-tcm/dialogues_sft/crc_dialogues_sft.jsonl` | `crc_dialogues_sft` | **345** | Apache-2.0 | `id` |
| `crc_exam_bench` | 结直肠癌中医专病考题与肿瘤处方安全评测基准数据字典（与训练集物理隔离） | `db/packs/crc-tcm/exam_bench/crc_exam_bench.jsonl` | `crc_exam_bench` | **150** | Mixed Open Academic/Permissive (Apache-2.0 / CC BY 4.0 / Academic-Open per source_license) | `bench_id` |
| `crc_guideline_anchors` | 结直肠癌中西医诊疗指南非版权结构化元数据锚点字典（分期–证候–经方/中成药–分子标志物） | `db/packs/crc-tcm/clinical_standards/crc_guideline_anchors.jsonl` | `crc_guideline_anchors` | **12** | CC BY 4.0 (Strictly non-copyrighted structured clinical ontology & metadata; zero guideline PDF/prose) | `anchor_id` |
| `crc_master_cases` | 中医名家结直肠癌结构化医案数据字典（TCM-Symptom-NER 伪 JSON 修复版） | `db/packs/crc-tcm/clinical_cases/crc_master_cases.jsonl` | `crc_master_cases` | **5** | Academic-Open (TCM-Symptom-NER) | `case_id` |
| `crc_master_rule_cards` | 结直肠癌名老中医辨证与随证加减 IF-THEN 规则卡种子字典 | `db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl` | `crc_master_rule_cards` | **28** | CC BY 4.0 | `rule_id` |
| `crc_microbiome_kg` | 结直肠癌“中药/复方–肠道菌群–微生物代谢物–宿主通路”知识图谱数据字典 | `db/packs/crc-tcm/pharmacology_links/crc_microbiome_kg.tsv` | `crc_microbiome_kg` | **114** | CC BY 4.0 (PMID/DOI-anchored to GMrepo v3 D015179 & gutMGene v2.0) | `triple_id` |
| `crc_pharmacology_kg` | 结直肠癌“方剂–中药–成分–靶点–细胞系”系统药理知识图谱数据字典 | `db/packs/crc-tcm/pharmacology_links/crc_pharmacology_kg.tsv` | `crc_pharmacology_kg` | **19651** | Academic-Open (SymMap 2.0 / CancerHSP v1.3 / TCMIO attribution) | `triple_id` |
| `crc_pharmacology_query_anchors` | 结直肠癌中药药理与肠道菌群跨库查询锚点字典 | `db/packs/crc-tcm/pharmacology_links/crc_pharmacology_query_anchors.json` | `crc_pharmacology_bridges` | **6** | CC BY 4.0 | `slug` |
| `ctcae_v5_oncology` | NCI CTCAE v5.0 结直肠癌核心化疗毒副反应分级字典 | `db/ontology/ctcae_v5_oncology.tsv` | `ctcae_grades` | **24** | Public Domain (US NCI) | `(toxicity_key, grade)` |
| `pubmed_tcm_crc_3642` | PubMed 中医药治疗结直肠癌 3,642 篇分类文献全景数据字典 | `db/packs/crc-tcm/literature_corpus/pubmed_tcm_crc_3642.tsv` | `crc_literature` | **3642** | CC BY 4.0 | `pmid` |
| `symptom_mapping_gbt` | 患者口语表达 -> GB/T 16751 标准中医四诊症状映射字典 | `db/ontology/symptom_mapping_gbt.tsv` | `symptom_mappings` | **198** | CC BY 4.0 | `colloquial_expression` |
| `syndrome_vocab_148` | 148 项核心标准中医证候闭合词表 | `db/ontology/syndrome_vocab_148.txt` | `—` | **148** | CC BY-NC-SA 4.0 | `line_term` |
| `syndromes_1027` | 1,027 条标准中医证候知识库数据字典 | `db/ontology/syndromes_1027.jsonl` | `syndromes` | **1027** | CC BY-NC-SA 4.0 | `id` |
| `tcm_crc_if10_questions_727` | 高影响因子（IF>=10）结直肠癌中医药科学问题集数据字典 | `db/packs/crc-tcm/literature_corpus/tcm_crc_if10_questions_727.jsonl` | `crc_if10_questions` | **727** | CC BY 4.0 | `question_id (SQLite autoincrement)` |
| `tcm_oncology_endpoints_22` | 22 类中医肿瘤标准临床结局指标（COS）频次词典 | `db/ontology/tcm_oncology_endpoints_22.json` | `tcm_oncology_endpoints` | **22** | CC BY 4.0 | `endpoint_zh` |
| `tcm_safety_interactions` | 泛中医与结直肠癌双向安全及协同交互知识表（含炮制变体、给药途径与分子锚点） | `db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl` | `tcm_safety_interactions` | **65** | CC BY 4.0 | `interaction_id` |
| `tcm_sd_crc_292` | TCM-SD 结直肠癌脱敏住院病历数据字典 | `db/packs/crc-tcm/clinical_cases/tcm_sd_crc_292.jsonl` | `crc_clinical_cases` | **292** | CC BY-NC-SA 4.0 | `record_id (SQLite autoincrement) / (user_id, chief_complaint)` |

> AI 可通过 `python3 interfaces/cli.py schema <dictionary_id> --json` 获取完整字段列表、类型、连接键与真实样例行。
