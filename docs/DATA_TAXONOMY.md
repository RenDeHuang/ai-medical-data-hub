# 中医 AI 数据库全景说明书：有什么数据、怎么分类、AI 用途与数据类型

> 本仓库**纯粹聚焦中医药 AI 全栈数据与结直肠癌（CRC）中医专病数据**（已剔除无关泛西医目录）。当前由 `etl/compile_db.py` 实时统计的唯一事实源共收录 **176 项**去重核验中医数据源，并预编译为单文件全文检索库 `db/tcm_ai_hub.sqlite`。

## 一、数据库里有什么？（全栈中医底座 + 结直肠癌首发专病包）

1. **结直肠癌（CRC）中医专病内置基准包（`db/packs/crc-tcm/`，克隆即查）**：
   - **住院病案**：292 例真实脱敏结直肠癌中医住院记录（涵盖 290 名患者，含手术病理、免疫组化、四诊舌脉与标准证型，`CC BY-NC-SA 4.0`）。
   - **循证文献与高分问题集**：3,642 篇 PubMed 中医药治疗结直肠癌分类循证表（研究类型/干预模态/临床问题）+ 727 条高影响因子（IF≥10）机制与临床问题抽取。
   - **肠癌药理与菌群跨库锚点**：对接 `CancerHSP v1.3`（12 种肠癌细胞系抗癌中药筛选）、`TCMIO`（肿瘤免疫靶点）、`ITCM`（中药转录组）、`MicrobeTCM` 与 `gutMGene v2.0` / `GMrepo v3 (D015179)` 的标准检索锚点，以及结直肠癌化疗毒副反应（奥沙利铂神经毒性、化疗腹泻、手足综合征等）客观分级映射表。
2. **跨病种中医公共本体库（`db/ontology/`，克隆即查）**：
   - 1,027 条标准证候病机定义与典型四诊表现、148 项核心证候闭合词表、68 条患者日常口语→`GB/T 16751` 标准中医四诊术语映射表、22 类中医肿瘤标准临床终点。
3. **全网全栈中医 AI 数据主目录（`db/catalog_tcm.jsonl`，176 项）**：
   - 完整覆盖 **大模型预训练与微调语料、中医真实世界 EHR 病案与处方、执业中医师考试与评测基准、中医古籍数字化全文、中药成分靶点与毒理代谢、舌脉面诊与三维针灸多模态、中医临床编码标准**。

## 二、数据类型是什么？（9 大数据类型统计与 JSON Schema 对照）

| 数据类型编码 (`data_type`) | 包含的中医数据形态 | 收录数量 | 标准契约 (`schemas/`) |
| :--- | :--- | ---: | :--- |
| `Pharmacology-Omics-Relational` | 中药系统药理、组学与肠道菌群关系库（草药–成分–靶点、抗癌细胞系活性、药效转录谱、入血代谢与菌群互作） | **29** | `kg_triple.schema.json` |
| `Multimodal-Vision-Signal` | 四诊多模态图像与三维空间数据（标准化舌象、中药材图、针灸 3D 经穴坐标与推拿针灸动作视频） | **23** | `catalog_entry.schema.json` |
| `Instruction-Dialogue-SFT` | 大模型指令微调与医患问诊对话流（真实多轮中医问诊、精校问答对、方药解释指令） | **19** | `sft_messages.schema.json` |
| `Structured-Clinical-EHR-Cohort` | 中医临床电子病历（EHR）与处方队列（结直肠癌住院病案、专科门诊纵向复诊记录、带处方脱敏病历、体质量表） | **18** | `clinical_case.schema.json` |
| `Unstructured-Text-Corpus` | 中医古籍典籍与循证文献语料（700+ 古医籍全文、中医教材预训练语料、结直肠癌中医 PubMed 循证题录） | **17** | `pretrain_corpus.schema.json` |
| `Evaluation-Benchmark-QA` | 中医执业考试与大模型评测集（国家医考/药师考题、辨证思维评测、处方审核题库、执业中医师对照基线） | **16** | `sft_messages.schema.json` |
| `Ontology-Terminology-Standard` | 中医临床术语、病证编码与毒副反应标准（GB/T 16751、WHO ICD-11 TM1、SNOMED-TCM、肿瘤化疗 CTCAE 分级） | **13** | `kg_triple.schema.json` |
| `Knowledge-Graph-Triples` | 中医药实体关系知识图谱（千万级症状/证候/方药三元组、妇科与古籍溯源知识图谱） | **13** | `kg_triple.schema.json` |
| `Portal-Index-Meta` | 中医药权威数据中心与注册检索门户（中国中医科学院平台、NGDC 中医库、ScienceDB、国家人口健康数据中心） | **28** | `catalog_entry.schema.json` |

## 三、怎么按中医学科与模态分类？（15 个专科子域分布）

| 专科域编码 (`domain`) | 收录数 | 对应人类查阅分册 |
| :--- | ---: | :--- |
| `herb-targets` | 26 | [`docs/tcm/herb_targets.md`](tcm/herb_targets.md) |
| `nlp-llm-kg` | 22 | [`docs/tcm/nlp.md`](tcm/nlp.md) |
| `clinical-ehr` | 21 | [`docs/tcm/ehr_cases.md`](tcm/ehr_cases.md) |
| `crc-oncology` | 18 | 🌟 [`docs/tcm/crc_oncology.md`](tcm/crc_oncology.md) |
| `benchmarks-exam` | 18 | [`docs/tcm/benchmarks.md`](tcm/benchmarks.md) |
| `formulas` | 10 | [`docs/tcm/formulas.md`](tcm/formulas.md) |
| `meta-registry` | 10 | [`docs/tcm/index.md`](tcm/index.md) |
| `classics` | 9 | [`docs/tcm/classics.md`](tcm/classics.md) |
| `tongue-pulse-vlm` | 9 | [`docs/tcm/tongue_pulse.md`](tcm/tongue_pulse.md) |
| `acupuncture` | 7 | [`docs/tcm/acupuncture.md`](tcm/acupuncture.md) |
| `east-asia` | 7 | [`docs/tcm/east_asia.md`](tcm/east_asia.md) |
| `syndrome-ontology` | 6 | [`docs/tcm/syndrome.md`](tcm/syndrome.md) |
| `metabolism-tox` | 5 | [`docs/tcm/metabolism_tox.md`](tcm/metabolism_tox.md) |
| `pharmacopoeia` | 5 | [`docs/tcm/pharmacopoeia.md`](tcm/pharmacopoeia.md) |
| `masters-cases` | 3 | [`docs/tcm/masters_cases.md`](tcm/masters_cases.md) |
