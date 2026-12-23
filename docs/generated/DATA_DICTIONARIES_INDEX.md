# 仓内已物化 L0 数据字典总览（共 9 张核心表）

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

| 字典 ID | 标题 | 文件路径 | SQLite 表 | 行数 | 许可证 | 主键 |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `crc_pharmacology_query_anchors` | 结直肠癌中药药理与肠道菌群跨库查询锚点字典 | `db/packs/crc-tcm/pharmacology_links/crc_pharmacology_query_anchors.json` | `crc_pharmacology_bridges` | **6** | CC BY 4.0 | `slug` |
| `ctcae_v5_oncology` | NCI CTCAE v5.0 结直肠癌核心化疗毒副反应分级字典 | `db/ontology/ctcae_v5_oncology.tsv` | `ctcae_grades` | **24** | Public Domain (US NCI) | `(toxicity_key, grade)` |
| `pubmed_tcm_crc_3642` | PubMed 中医药治疗结直肠癌 3,642 篇分类文献全景数据字典 | `db/packs/crc-tcm/literature_corpus/pubmed_tcm_crc_3642.tsv` | `crc_literature` | **3642** | CC BY 4.0 | `pmid` |
| `symptom_mapping_gbt` | 患者口语表达 -> GB/T 16751 标准中医四诊症状映射字典 | `db/ontology/symptom_mapping_gbt.tsv` | `symptom_mappings` | **68** | CC BY 4.0 | `colloquial_expression` |
| `syndrome_vocab_148` | 148 项核心标准中医证候闭合词表 | `db/ontology/syndrome_vocab_148.txt` | `—` | **148** | CC BY-NC-SA 4.0 | `line_term` |
| `syndromes_1027` | 1,027 条标准中医证候知识库数据字典 | `db/ontology/syndromes_1027.jsonl` | `syndromes` | **1027** | CC BY-NC-SA 4.0 | `id` |
| `tcm_crc_if10_questions_727` | 高影响因子（IF>=10）结直肠癌中医药科学问题集数据字典 | `db/packs/crc-tcm/literature_corpus/tcm_crc_if10_questions_727.jsonl` | `crc_if10_questions` | **727** | CC BY 4.0 | `question_id (SQLite autoincrement)` |
| `tcm_oncology_endpoints_22` | 22 类中医肿瘤标准临床结局指标（COS）频次词典 | `db/ontology/tcm_oncology_endpoints_22.json` | `tcm_oncology_endpoints` | **22** | CC BY 4.0 | `endpoint_zh` |
| `tcm_sd_crc_292` | TCM-SD 结直肠癌脱敏住院病历数据字典 | `db/packs/crc-tcm/clinical_cases/tcm_sd_crc_292.jsonl` | `crc_clinical_cases` | **292** | CC BY-NC-SA 4.0 | `record_id (SQLite autoincrement) / (user_id, chief_complaint)` |

> AI 可通过 `python3 interfaces/cli.py schema <dictionary_id> --json` 获取完整字段列表、类型、连接键与真实样例行。
