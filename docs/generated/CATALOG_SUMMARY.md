# 中医结直肠癌专属 AI 数据库实时资产总览 (Generated Summary)

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

- **SSOT 总收录核验资源**：**223** 项（零重复，全部通过 `contracts/dataset_contract.schema.json` 四段式契约校验）
- **仓内已物化 L0/L1/L2 数据字典**：**25** 份（SHA-256 绑定）
- **结直肠癌科研课题 Playbooks**：**7** 套
- **已记录避坑与排雷条款**：**14** 条

## 一、按结直肠癌专病相关性三环分布 (`crc_tier`)

| 专病层级 (`crc_tier`) | 收录数量 | AI 使用边界 |
| :--- | ---: | :--- |
| `L0-CRC-Core`（结直肠癌专病核心） | **40** | 直接作为结直肠癌研究样本、专病循证、抗肠癌药理菌群与权威指南锚点 |
| `L1-CRC-Adjacent`（肿瘤/四诊/药理关联） | **69** | 跨瘤种肿瘤医案、四诊多模态、通用抗癌药理/毒理与临床 AI 报告规范 |
| `L2-TCM-Foundation`（泛中医通用底座） | **114** | 仅用于基座模型训练、古籍检索、通用医考基线与术语对齐，禁止误作肠癌临床样本 |

## 二、按六大资源支柱分布 (`resource_pillar`)

| 资源支柱 (`resource_pillar`) | 中文含义 | 收录数量 |
| :--- | :--- | ---: |
| `clinical-datasets` | 临床与专病数据集 | **63** |
| `training-and-models` | 模型训练语料与开源中医模型 | **22** |
| `classics-and-knowledge` | 中医古籍与方药知识图谱 | **45** |
| `guidelines-and-standards` | 诊疗指南、编码与报告标准 | **25** |
| `exams-and-benchmarks` | 考试题库与 AI 评测基准 | **22** |
| `pharmacology-and-omics` | 药理靶点、转录组与肠道菌群 | **46** |

## 三、按托管与获取门槛分布 (`hosting_tier`)

| 托管层级 | 收录数量 | 说明 |
| :--- | ---: | :--- |
| `Tier-A-InRepo` | **13** | 仓内直读（克隆即查，含 SHA-256 校验与精确数据字典） |
| `Tier-B-OpenDownload` | **135** | 开放可下载（附可执行命令、镜像与肠癌抽取规则） |
| `Tier-C-WebOrDUA` | **64** | 网页检索 / API / DUA 申请 / 版权指南官方元数据入口 |
| `Tier-D-BrokenOrDemo` | **11** | 已核验失效或仅含 Demo 的黑名单条目（防 AI 踩坑） |

## 四、仓内 SQLite (`db/tcm_ai_hub.sqlite`) 零网络直查核心表（24 张专病/泛中医/泛肿瘤实表 + 4 张治理元数据表 + 19 张 FTS5 索引表）

| SQLite 表名 | 记录数 | 说明 |
| :--- | ---: | :--- |
| `crc_clinical_cases` | **292** | 真实脱敏结直肠癌中医住院病历（290 唯一患者，含病理/免疫组化/四诊/标准证候） |
| `crc_master_cases` | **5** | 清洗修复后的结直肠癌名医临证医案（修复 `#` 伪 JSON 与舌脉反置） |
| `crc_dialogues_sft` | **345** | 结直肠癌真实多轮医患问诊指令集（`sft_messages.v1`，带 L3 毒性与证候标注） |
| `crc_classics_rag` | **41** | 81 部中医古籍结直肠癌与古病名（肠蕈/肠覃/锁肛痔/脏毒）条文集（`classical_passage.v1`） |
| `crc_exam_bench` | **150** | 结直肠癌执业考题与十八反/十九畏审方安全评测集（`eval_only` 物理隔离，含 102 名医师人类基线） |
| `crc_pharmacology_kg` | **19651** | 结直肠癌中药–成分–免疫肿瘤靶点–12 株肠癌细胞系 IC50 药理知识图谱（`kg_triple.v1`） |
| `crc_microbiome_kg` | **114** | 结直肠癌标志肠道菌群–微生物代谢物–宿主靶点–中药干预知识图谱（`kg_triple.v1`） |
| `crc_guideline_anchors` | **12** | 结直肠癌分期–常见证型–经方/中成药–分子标志物非版权结构化锚点（`guideline_anchor.v1`） |
| `tcm_safety_interactions` | **65** | 泛中医与结直肠癌双向安全/协同知识表（十八反十九畏炮制变体、途径解耦、中西药交互与六码分子锚点，`safety_interaction.v1`） |
| `crc_master_rule_cards` | **28** | 结直肠癌名医 IF-THEN 随证加减规则卡种子库（待临床专家勾选审定，`master_rule_card.v1`） |
| `nci_pro_ctcae_zh_cn` | **124** | NCI PRO-CTCAE v1.0 官方简体中文肿瘤患者自报告随访量表（80 症状组 / 30 肠癌核心组，`pro_ctcae_item.v1`） |
| `nci_ctcae_v5_v6_full` | **897** | NCI CTCAE v5.0 & v6.0 全瘤种不良事件 1–5 级标准与 MedDRA 跨版本映射（`ctcae_full_term.v1`） |
| `tcm_rx_safety_repair_rules` | **342** | 中国药典 115 审方安全规则、30 毒性极量核验、155 饮片炮制别名毒变与 42 替代修复组（`tcm_rx_safety_repair.v1`） |
| `classical_formulas_174` | **1249** | 174 首经典名方规范药味、药典核对剂量与君臣佐使角色标注（`classical_formula_item.v1`） |
| `who_icd11_tm1_oncology` | **510** | WHO ICD-11 第 26 章传统医学 TM1（478 码含 PL01 中药损伤码）与结直肠癌 2B90–2B93 编码（`icd11_code.v1`） |
| `oncology_drug_safety_pgx` | **1310** | OpenFDA 说明书/ATC + NIH LiverTox + FDA DILIrank/DILIst + ClinPGx PGx + DDInter2 Major DDI 融合安全库（`oncology_drug_safety.v1`） |
| `crc_clinical_evidence_anchors` | **303** | 结直肠癌中医药注册试验(82)、PMC-OA 循证文献(203)与 Dev70 病例锚点（硬隔离 0 Eval30 泄漏，`clinical_evidence_anchor.v1`） |
| `crc_literature` | **3642** | PubMed 中医药治疗结直肠癌分类循证文献题录 |
| `crc_if10_questions` | **727** | IF≥10 结直肠癌中医药精细机制与临床科学问题集 |
| `syndromes` | **1027** | 标准中医证候定义与典型四诊表现知识库 |
| `symptom_mappings` | **198** | 结直肠癌患者口语主诉 -> GB/T 16751 标准四诊术语映射 |
| `ctcae_grades` | **24** | NCI CTCAE v5.0 结直肠癌核心化疗毒副反应 1–5 级客观标准 |
| `tcm_oncology_endpoints` | **22** | PRISMA 12,799 篇中医肿瘤文献归类核心结局指标（COS） |
| `crc_pharmacology_bridges` | **6** | CancerHSP/TCMIO/ITCM/HERB/SymMap/GMrepo 肠癌跨库检索桥接表 |
