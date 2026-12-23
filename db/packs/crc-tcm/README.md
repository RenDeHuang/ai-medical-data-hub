# `db/packs/crc-tcm` — 结直肠癌中西医结合开源 AI 数据包 (TCM-CRC Open AI Pack)

> 全网首个面向 **临床辨证智能体（Clinical Agent）、检索增强生成（RAG）、指令微调（SFT）与中西医安全审方评测** 的结直肠癌（Colorectal Cancer, CRC）开源中医基准数据包。全部文件已统一清洗为无乱码 `UTF-8`（LF 换行）的 `.jsonl` / `.tsv` / `.json` 格式，克隆即用。

## 数据包组成与精确规模

| 子目录 / 文件 | 记录规模 | AI 适用任务 | 许可证 | 字段与用途说明 |
| :--- | :--- | :--- | :--- | :--- |
| `clinical_cases/tcm_sd_crc_292.jsonl` (及 `.tsv`) | **292 例**真实脱敏住院病历 | `Agent-EHR`, `SFT`, `Eval` | `CC BY-NC-SA 4.0` | 从 `TCM-SD` 54,152 例病历精准筛出的结直肠癌患者记录，含 `chief_complaint`（主诉）、`description`（手术病理/免疫组化/现病史）、`detection`（中医望闻问切与舌脉）、`norm_syndrome`（标准证型） |
| `clinical_cases/syndrome_vocab_148.txt` | **148 项**标准证候 | `Agent-EHR`, `Eval` | `CC BY-NC-SA 4.0` | 分类器与多智能体辨证空间闭合词表 |
| `clinical_cases/syndrome_knowledge_1027.jsonl` | **1027 条**证候定义 | `RAG-KG`, `SFT` | `CC BY-NC-SA 4.0` | 标准证候名称、病机定义与典型四诊表现（直接喂入 RAG 向量库） |
| `literature_corpus/pubmed_tcm_crc_3642.tsv` | **3642 篇** PubMed 文献标签 | `RAG-KG`, `CPT`, `Eval` | `CC BY 4.0` | 中医药治疗结直肠癌全景文献题录（PMID/DOI/MeSH）+ 结构化标注（`study_type`、`modalities`、`question`、`is_human_clinical`），已剥离隐私邮箱与全文 |
| `literature_corpus/tcm_crc_if10_questions_727.jsonl` | **727 条**高水平科学问题 | `RAG-KG`, `SFT` | `CC BY 4.0` | 高影响因子（IF≥10）中医药×结直肠癌研究的核心机制/临床问题结构化抽取 |
| `clinical_standards/ctcae_v5_crc_core.tsv` (及 `.json`) | **6 类 / 24 级**核心化疗毒性 | `Agent-EHR`, `RAG-KG` | `Public Domain` | 结直肠癌常见化疗毒副反应（奥沙利铂神经毒性 OIPN、腹泻 CID、手足综合征 HFS、白细胞/血小板减少、ALT 升高）NCI CTCAE v5.0 1–5 级客观判定标准（带 NCIt / MedDRA 编码） |
| `clinical_standards/tcm_colloquial_symptom_mapping.tsv` | **68 条**口语→标准术语 | `Agent-EHR`, `SFT` | `CC BY 4.0` | 患者口语自述（如“拉水”“扣不上纽扣”“大便黏马桶”）到 `GB/T 16751` 标准中医四诊症状术语的确定性映射 |
| `clinical_standards/tcm_oncology_endpoints_22.json` | **22 类**中医肿瘤临床终点 | `Eval`, `RAG-KG` | `CC BY 4.0` | 基于 12,799 篇中医药肿瘤研究 PRISMA 语料归纳的标准临床结局终点与频次分布 |
| `pharmacology_links/crc_pharmacology_query_anchors.json` | **6 大库**标准检索锚点 | `RAG-KG` | `CC BY 4.0` | 结直肠癌 `MeSH`/`UMLS`/`ICD-11`/12 种常用肠癌细胞系锚点，对接 `CancerHSP v1.3`、`TCMIO`、`ITCM`、`HERB 2.0`、`SymMap 2.0` 与 `GMrepo v3` |

## 5 行 Python 快速加载示例

```python
import json, pandas as pd

# 1. 读取 292 例结直肠癌中医真实脱敏住院病案
crc_cases = pd.read_csv("db/packs/crc-tcm/clinical_cases/tcm_sd_crc_292.tsv", sep="\t")
print(crc_cases[["user_id", "chief_complaint", "norm_syndrome"]].head(3))

# 2. 读取 3,642 篇 PubMed 中医结直肠癌分类证据表
lit_df = pd.read_csv("db/packs/crc-tcm/literature_corpus/pubmed_tcm_crc_3642.tsv", sep="\t")
print(lit_df["question"].value_counts().head(5))
```

## 完整性校验

在仓库根目录运行以下命令即可校验全部文件 SHA-256 与记录完整性：

```bash
python3 interfaces/cli.py verify
```

许可证与上游引用要求请务必查阅同目录下的 [`LICENSE_DATA.md`](LICENSE_DATA.md)。
