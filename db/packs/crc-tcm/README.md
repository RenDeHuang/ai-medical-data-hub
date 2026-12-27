# `db/packs/crc-tcm` & `db/ontology` — 结直肠癌中西医结合开源 AI 核心数据包 (TCM-CRC Open AI Core Pack)

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

> 全网首个面向 **临床辨证智能体（Clinical Agent）、检索增强生成（RAG）、指令微调（SFT）、药理菌群图谱与中西医双向安全审方评测** 的结直肠癌（Colorectal Cancer, CRC）开源中医基准数据包。全部 25 份已物化 L0 数据表均统一为无乱码 `UTF-8`（LF 换行），逐行通过 JSON Schema、数据字典列集合与 SHA-256 确定性校验。

## 一、已物化 L0 数据表与机器契约总表（25 份数据字典 / 24 张 SQLite 实表）

| 字典 ID (`dictionary_id`) | 磁盘文件 (`file_path`) | SQLite 表名 | 记录数 | 字段数 | JSON Schema 契约 | 许可证 |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| `ctcae_v5_oncology` | `db/ontology/ctcae_v5_oncology.tsv` | `ctcae_grades` | **24** | 8 | *(字典列契约)* | `Public Domain (US NCI)` |
| `symptom_mapping_gbt` | `db/ontology/symptom_mapping_gbt.tsv` | `symptom_mappings` | **198** | 2 | *(字典列契约)* | `CC BY 4.0` |
| `syndrome_vocab_148` | `db/ontology/syndrome_vocab_148.txt` | *(词表文件)* | **148** | 1 | *(字典列契约)* | `CC BY-NC-SA 4.0` |
| `syndromes_1027` | `db/ontology/syndromes_1027.jsonl` | `syndromes` | **1027** | 5 | *(字典列契约)* | `CC BY-NC-SA 4.0` |
| `tcm_oncology_endpoints_22` | `db/ontology/tcm_oncology_endpoints_22.json` | `tcm_oncology_endpoints` | **22** | 2 | *(字典列契约)* | `CC BY 4.0` |
| `classical_formulas_174` | `db/packs/crc-tcm/classics_rag/classical_formulas_174.jsonl` | `classical_formulas_174` | **1249** | 9 | `schemas/classical_formula_item.schema.json` | `CC BY 4.0` |
| `crc_classics_rag` | `db/packs/crc-tcm/classics_rag/crc_classics_rag.jsonl` | `crc_classics_rag` | **41** | 19 | `schemas/classical_passage.schema.json` | `Apache-2.0 (Classical Text Public Domain)` |
| `crc_clinical_evidence_anchors` | `db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl` | `crc_clinical_evidence_anchors` | **303** | 12 | `schemas/clinical_evidence_anchor.schema.json` | `Public Domain / CC BY 4.0` |
| `crc_master_cases` | `db/packs/crc-tcm/clinical_cases/crc_master_cases.jsonl` | `crc_master_cases` | **5** | 24 | `schemas/clinical_case.schema.json` | `Academic-Open (TCM-Symptom-NER)` |
| `tcm_sd_crc_292` | `db/packs/crc-tcm/clinical_cases/tcm_sd_crc_292.jsonl` | `crc_clinical_cases` | **292** | 9 | *(字典列契约)* | `CC BY-NC-SA 4.0` |
| `crc_guideline_anchors` | `db/packs/crc-tcm/clinical_standards/crc_guideline_anchors.jsonl` | `crc_guideline_anchors` | **12** | 12 | `schemas/guideline_anchor.schema.json` | `CC BY 4.0 (Strictly non-copyrighted structured clinical ontology & metadata; zero guideline PDF/prose)` |
| `crc_master_rule_cards` | `db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl` | `crc_master_rule_cards` | **28** | 21 | `schemas/master_rule_card.schema.json` | `CC BY 4.0` |
| `nci_ctcae_v5_v6_full` | `db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl` | `nci_ctcae_v5_v6_full` | **897** | 16 | `schemas/ctcae_full_term.schema.json` | `Public Domain (US NCI)` |
| `nci_pro_ctcae_zh_cn` | `db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl` | `nci_pro_ctcae_zh_cn` | **124** | 12 | `schemas/pro_ctcae_item.schema.json` | `Public Domain (US NCI)` |
| `oncology_drug_safety_pgx` | `db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl` | `oncology_drug_safety_pgx` | **1310** | 12 | `schemas/oncology_drug_safety.schema.json` | `Layered Open (US Public Domain / CC BY-SA 4.0 / CC BY-NC 4.0)` |
| `tcm_rx_safety_repair_rules` | `db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl` | `tcm_rx_safety_repair_rules` | **342** | 13 | `schemas/tcm_rx_safety_repair.schema.json` | `CC BY 4.0` |
| `tcm_safety_interactions` | `db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl` | `tcm_safety_interactions` | **65** | 19 | `schemas/safety_interaction.schema.json` | `CC BY 4.0` |
| `who_icd11_tm1_oncology` | `db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl` | `who_icd11_tm1_oncology` | **510** | 8 | `schemas/icd11_code.schema.json` | `CC BY-ND 3.0 IGO (WHO ICD-11 Reference)` |
| `crc_dialogues_sft` | `db/packs/crc-tcm/dialogues_sft/crc_dialogues_sft.jsonl` | `crc_dialogues_sft` | **345** | 17 | `schemas/sft_messages.schema.json` | `Apache-2.0` |
| `crc_exam_bench` | `db/packs/crc-tcm/exam_bench/crc_exam_bench.jsonl` | `crc_exam_bench` | **150** | 18 | `schemas/exam_bench.schema.json` | `Mixed Open Academic/Permissive (Apache-2.0 / CC BY 4.0 / Academic-Open per source_license)` |
| `pubmed_tcm_crc_3642` | `db/packs/crc-tcm/literature_corpus/pubmed_tcm_crc_3642.tsv` | `crc_literature` | **3642** | 11 | *(字典列契约)* | `CC BY 4.0` |
| `tcm_crc_if10_questions_727` | `db/packs/crc-tcm/literature_corpus/tcm_crc_if10_questions_727.jsonl` | `crc_if10_questions` | **727** | 4 | *(字典列契约)* | `CC BY 4.0` |
| `crc_microbiome_kg` | `db/packs/crc-tcm/pharmacology_links/crc_microbiome_kg.tsv` | `crc_microbiome_kg` | **114** | 11 | `schemas/kg_triple.schema.json` | `CC BY 4.0 (PMID/DOI-anchored to GMrepo v3 D015179 & gutMGene v2.0)` |
| `crc_pharmacology_kg` | `db/packs/crc-tcm/pharmacology_links/crc_pharmacology_kg.tsv` | `crc_pharmacology_kg` | **19651** | 11 | `schemas/kg_triple.schema.json` | `Academic-Open (SymMap 2.0 / CancerHSP v1.3 / TCMIO attribution)` |
| `crc_pharmacology_query_anchors` | `db/packs/crc-tcm/pharmacology_links/crc_pharmacology_query_anchors.json` | `crc_pharmacology_bridges` | **6** | 4 | *(字典列契约)* | `CC BY 4.0` |

## 二、5 行 Python 快速加载与 SQLite 零网络查询示例

```python
import json, sqlite3

conn = sqlite3.connect('db/tcm_ai_hub.sqlite')
print(conn.execute('SELECT norm_syndrome, COUNT(*) FROM crc_clinical_cases GROUP BY 1 ORDER BY 2 DESC LIMIT 5').fetchall())
print(conn.execute('SELECT head, relation, tail FROM crc_pharmacology_kg LIMIT 5').fetchall())
```

## 三、确定性完整性与字段契约校验

在仓库根目录运行 `bash scripts/verify.sh`（或 `python3 interfaces/cli.py verify`）即可一键验证 SHA-256、逐行字段一致性、JSON Schema 与 SQLite 列对齐。上游引用与许可证隔离条款详见同目录 [`LICENSE_DATA.md`](LICENSE_DATA.md)。
