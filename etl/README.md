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
