# `etl/` — 中医原始数据集 AI 标准化与质检排雷脚本

公开中医数据集常存在**伪 JSON 分隔符、重复副本文件、初诊/复诊信息串行、舌脉字段反置、Parquet/XLS 异构编码**等问题。本目录沉淀了经过逐行实测审计的标准化转换器，统一输出可供 `LLaMA-Factory`、`verl`、RAG 向量库与临床多智能体直接读取的 UTF-8 `.jsonl` 格式：

| 转换目标 | 命令参数 `--dataset` | 自动修复的已知数据坑点 | 输出标准 Schema |
| :--- | :--- | :--- | :--- |
| **TCM-Symptom-NER**（2,107 例医案） | `tcm-symptom-ner` | 1. 修复 `summary` 字段用 `#` 代替 `,` 导致原生 `json.loads` 100% 失败的问题；2. 自动过滤子集文件第 40 行混入的表头；3. **自动纠正第 102 号记录 `tongue` 与 `pulse` 反置错误**；4. 对第 153 号（按语症状混入初诊）与第 194 号（二诊舌象混入摘要）自动打上 `quality_flags` 审计标记 | `clinical_case.v1` |
| **TCM-SD / ZY-BERT**（54,152 例辨证病历） | `tcm-sd` | 统一对齐主诉、现病史、四诊查体与 `norm_syndrome` 标准证候标签，附带 `CC BY-NC-SA 4.0` 溯源元数据 | `clinical_case.v1` |
| **TechTCM / TCMQA**（3.8 万题 + 102 名中医师基线） | `techtcm-tcmqa` | 将 HuggingFace Parquet 分片一键转为流式评测 `eval_bench.v1` JSONL | `eval_bench.v1` |

## 使用示例

```bash
python3 etl/pull_and_clean.py \
  --dataset tcm-symptom-ner \
  --input /path/to/TCM-Symptom-NER/dataset/case_summary.csv \
  --output ./out/tcm_symptom_ner_clean.jsonl
```


## 三层结直肠癌语义漏斗与通用异构解析器（v3.1 Core Pack 流水线）

- `etl/crc_funnel.py`（`CRCSemanticFunnel`）：
  - **L1 专病强锚点**：现代中西医结直肠癌病名（内置负向先行断言剔除`十二指肠癌/小肠癌/回肠癌`误召回）、`ICD-10 C18–C20`、`ICD-11 2B90–2B92`、`MeSH D015179`、`UMLS C0009402`、12 株肠癌细胞系，以及中医古病名（`锁肛痔/盘肛痈/肛门岩/肠蕈/肠覃/脏毒`，内置单纯良性内外痔、急性痢疾及纯妇科囊肿排雷门禁）。
  - **L2 围治疗期共现**：`FOLFOX/FOLFIRI/CAPEOX/XELOX`、奥沙利铂、伊立替康、卡培他滨、瑞戈非尼、呋喹替尼、西妥昔单抗及 `LARS` 与消化道肿瘤/CTCAE 核心毒性共现（自动剔除胃癌/乳腺癌/肺癌等其他明确原发瘤记录）。
  - **L3 实体归一化与溯源注入**：自动对齐 148/1,027 证候词表、`GB/T 16751` 四诊口语映射与 `CTCAE v5.0` 六大毒性键，强制注入 `source_dataset`、`source_id`、`source_license`、`funnel_tier`、`matched_anchors` 与 `record_sha256`。
- `etl/parsers/`：
  - `tabular_jsonl.py`：支持 JSON/JSONL、CSV/TSV（自动跳过重复混入表头）、零外部依赖标准库 `.xlsx` 解析、Parquet 多后端流式读取、`#` 伪 JSON 修复与 `TCM-Symptom-NER` 舌脉颠倒自动纠正，以及 `Zhongjing/CMtMedQA` 多轮问诊 `sft_messages.v1` 转换。
  - `classics.py`：支持 81 部中医古籍（`<目录>`/`<篇名>`/朝代作者元数据）章节级 RAG 条文切分。
  - `pharmacology.py`：支持中药–成分–靶点–细胞系–肠道菌群 `kg_triple.v1` 三元组校验、确定性去重与 TSV 导出。
