# 中医结直肠癌 AI 数据库全景分类说明书 (Auto-Generated Taxonomy)

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

> 当前 SSOT 共收录 **191 项**核验资源（`L0-CRC-Core`: 26，`L1-CRC-Adjacent`: 58，`L2-TCM-Foundation`: 107），预编译为单文件检索库 `db/tcm_ai_hub.sqlite`。

## 一、按数据类型分布 (`data_type`)

| 数据类型编码 (`data_type`) | 形态说明 | 收录数量 |
| :--- | :--- | ---: |
| `Pharmacology-Omics-Relational` | 中药系统药理、组学与肠道菌群关系库（草药–成分–靶点、抗癌细胞系活性、药效转录谱、菌群互作） | **29** |
| `Multimodal-Vision-Signal` | 四诊多模态图像与三维空间数据（标准化舌象、中药材图、针灸 3D 经穴坐标） | **23** |
| `Instruction-Dialogue-SFT` | 大模型指令微调与医患问诊对话流（真实多轮中医问诊、精校问答对、方药指令） | **19** |
| `Structured-Clinical-EHR-Cohort` | 中医临床电子病历（EHR）与处方队列（结直肠癌住院病案、专科门诊随访、脱敏处方病历） | **18** |
| `Unstructured-Text-Corpus` | 中医古籍典籍与循证文献语料（700+ 古医籍全文、教材预训练语料、肠癌 PubMed 循证题录） | **17** |
| `Evaluation-Benchmark-QA` | 中医执业考试与大模型评测集（国家/台湾医考、辨证思维评测、处方安全审核与人类医生基线） | **16** |
| `Ontology-Terminology-Standard` | 中医临床术语、病证编码与毒副反应标准（GB/T 16751、WHO ICD-11 TM1、SNOMED-TCM） | **13** |
| `Clinical-Guideline-Standard` | 结直肠癌中西医诊疗指南官方索引、CTCAE v5.0 分级与 TRIPOD+AI/CONSORT-AI 报告规范 | **8** |
| `Open-Model-Weights` | 开源中医及中文医疗大模型权重与微调框架（ShizhenGPT、Zhongjing、HuatuoGPT-II 等） | **7** |
| `Knowledge-Graph-Triples` | 中医药实体关系知识图谱（症状/证候/方药/古籍溯源三元组） | **13** |
| `Portal-Index-Meta` | 中医药权威数据中心与注册检索门户（中国中医科学院、NGDC、ScienceDB 等） | **28** |

## 二、按专科子域分布 (`domain`)

| 专科域编码 (`domain`) | 收录数量 |
| :--- | ---: |
| `herb-targets` | **26** |
| `nlp-llm-kg` | **22** |
| `clinical-ehr` | **21** |
| `crc-oncology` | **18** |
| `benchmarks-exam` | **18** |
| `formulas` | **10** |
| `meta-registry` | **10** |
| `classics` | **9** |
| `tongue-pulse-vlm` | **9** |
| `guidelines-standards` | **8** |
| `acupuncture` | **7** |
| `east-asia` | **7** |
| `open-models` | **7** |
| `syndrome-ontology` | **6** |
| `metabolism-tox` | **5** |
| `pharmacopoeia` | **5** |
| `masters-cases` | **3** |
