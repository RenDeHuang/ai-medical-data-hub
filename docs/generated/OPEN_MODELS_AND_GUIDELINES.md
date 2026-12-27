# 开源中医/医疗模型底座与结直肠癌诊疗指南索引

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

## 一、开源中医与中文医疗大模型底座（7 项）

| ID | 模型家族 | 层级 | 规模与定位 | 获取入口 |
| :--- | :--- | :--- | :--- | :--- |
| `model-shizhengpt` | **ShizhenGPT 李时珍开源多模态中医大模型家族（7B-Omni / 7B-VL / 32B-LLM）** | `L1-CRC-Adjacent` | 7B-Omni / 7B-VL / 32B-LLM 开源权重，覆盖文本与望闻问切多模态中医理解 | [官方入口](https://github.com/FreedomIntelligence/ShizhenGPT) |
| `model-zhongjing` | **Zhongjing / CMLM-ZhongJing 仲景开源中医多轮问诊大模型** | `L2-TCM-Foundation` | 完整 CPT+SFT+RLHF 流程的中医大模型系列（含轻量级 ZhongJing-2-1.8B） | [官方入口](https://github.com/pariskang/CMLM-ZhongJing) |
| `model-huatuogpt-ii` | **HuatuoGPT-II 华佗二代中文中西医与执业医考大模型** | `L1-CRC-Adjacent` | 7B / 13B / 34B 开源中文医疗大模型系列，采用单阶段领域适配方法 | [官方入口](https://github.com/FreedomIntelligence/HuatuoGPT-II) |
| `model-sunsimiao` | **Sunsimiao 孙思邈开源中文医疗与中医大模型** | `L2-TCM-Foundation` | 基于 Baichuan/ChatGLM/Qwen 等底座微调的开源中文医疗与中医大模型系列 | [官方入口](https://github.com/thomas-yanxin/Sunsimiao) |
| `model-bianque` | **BianQue 扁鹊多轮主动追问医疗对话大模型** | `L2-TCM-Foundation` | 基于 ChatGLM 与 BianQueCorpus 构建的主动追问式中文医疗对话模型 | [官方入口](https://github.com/scutcyr/BianQue) |
| `model-bentsao` | **BenTsao / BenCao 本草（原华驼）知识图谱增强医疗大模型** | `L2-TCM-Foundation` | 哈工大 SCIR 实验室开源医学知识图谱指令微调框架与 LoRA 权重 | [官方入口](https://github.com/SCIR-HI/Huatuo-Llama-Med-Chinese) |
| `model-shennong-tcm` | **ShenNong-TCM-LLM 神农开源中医药大模型** | `L2-TCM-Foundation` | 面向中医药传承、方剂与辨证问答的 LoRA 开源中医大模型 | [官方入口](https://github.com/michael-wzhu/ShenNong-TCM-LLM) |

## 二、结直肠癌中西医诊疗指南、临床标准与 AI 报告规范（13 项）

> **合规红线**：本仓严格遵守版权法规，仅仓内直读公共领域/CC-BY 标准表（CTCAE v5.0、GB/T 16751 口语映射），对商业/学会版权指南（CSCO/NCCN/CACM/CACA）仅保留官方检索索引与合规获取指引，绝不托管版权 PDF 全文。

| 质检 | ID | 指南 / 标准名称 | 获取门槛 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | `guide-ctcae-v5-crc` | **NCI CTCAE v5.0 结直肠癌核心化疗毒副反应分级标准（仓内已物化）** | 开放（仓内直读 / US NCI 公共领域） | Public Domain (US NCI) | [仓内直达](../../db/ontology/ctcae_v5_oncology.tsv) |
| 🟢 AI-Ready | `guide-gbt-16751` | **GB/T 16751 中医临床诊疗术语国家标准（病/证/治法 + 仓内肠癌口语映射）** | 标准目录开放查验；仓内映射表 CC BY 4.0 直读 | CC BY 4.0（仓内映射表）；国标原文见国家标准全文公开系统 | [仓内直达](../../db/ontology/symptom_mapping_gbt.tsv) |
| ✅ 仓内已物化非版权结构化指南锚点 | `guide-cacm-crc-tcm` | **中华中医药学会 / 中国中西医结合学会 结直肠癌诊疗指南与专家共识（官方元数据索引）** | 学会官方发布 / 期刊数据库合规获取（不托管版权全文） | Copyrighted — Metadata & Official Index Only | [官方入口](https://www.cacm.org.cn/) |
| 🔵 Web/API/DUA | `guide-csco-crc` | **CSCO《结直肠癌诊疗指南》官方索引与分子分型锚点** | 官方出版物（不托管版权 PDF） | Copyrighted — Official Metadata Index Only | [官方入口](https://www.csco.org.cn/) |
| 🔵 Web/API/DUA | `guide-caca-crc` | **CACA《中国肿瘤整合诊治指南（结直肠癌 / 中西医整合）》官方索引** | 学会官方门户（不托管版权全文） | Copyrighted — Official Metadata Index Only | [官方入口](http://www.caca.org.cn/) |
| 🔵 Web/API/DUA | `guide-nccn-crc` | **NCCN Colorectal Cancer Clinical Practice Guidelines 官方索引** | 免费注册账号官方下载（禁止再分发） | NCCN Proprietary — Official Portal Index Only | [官方入口](https://www.nccn.org/guidelines/category_1) |
| 🔵 Web/API/DUA | `guide-nhc-crc` | **国家卫生健康委员会《中国结直肠癌诊疗规范》官方与 PubMed 索引** | 国家卫健委公开发布 / PubMed 检索 | Official Government Protocol — Metadata Index Only | [官方入口](https://pubmed.ncbi.nlm.nih.gov/?term=Chinese+Protocol+of+Diagnosis+and+Treatment+of+Colorectal+Cancer) |
| 🟢 AI-Ready | `guide-equator-ai` | **EQUATOR 医学 AI 研究报告与偏倚评估规范套件（TRIPOD+AI / CONSORT-AI / SPIRIT-AI / PROBAST）** | 完全开放（Checklist 免费下载） | Open Access Reporting Checklists | [官方入口](https://www.equator-network.org/) |
| ✅ 仓内已物化双向安全与协同知识表（含炮制与途径解耦） | `tcm-safety-interactions-v1` | **泛中医与结直肠癌双向用药安全及协同交互知识库（十八反十九畏/极量/途径解耦/中西药交互）** | 完全公开直读（零版权 PDF） | CC BY 4.0 | [仓内直达](../../db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl) |
| 🟢 AI-Ready | `nci-pro-ctcae-zh-cn-v1` | **NCI PRO-CTCAE v1.0 简体中文官方肿瘤患者自报告随访量表（仓内已物化）** | 完全开放（仓内直读） | Public Domain (US NCI) | [仓内直达](../../db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl) |
| 🟢 AI-Ready | `nci-ctcae-v5-v6-full` | **NCI CTCAE v5.0 & v6.0 全量肿瘤不良事件分级与 MedDRA 跨版本映射表（仓内已物化）** | 完全开放（仓内直读） | Public Domain (US NCI) | [仓内直达](../../db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl) |
| 🟢 AI-Ready | `openfda-crc-drug-labels-atc` | **OpenFDA 结直肠癌 16 核心药物官方 SPL 说明书与 RxNav WHO ATC 映射** | 开放（已全量镜像至 Google Drive 数据湖） | Public Domain (US FDA / NLM RxNav) | [官方入口](https://open.fda.gov/apis/drug/label/) |
| 🟢 AI-Ready | `cpic-pgx-guidelines` | **CPIC 官方药物基因组学临床实施指南（DPYD/UGT1A1/CYP450）** | 开放（已全量镜像至 Google Drive 数据湖） | CC0-1.0 | [官方入口](https://github.com/cpicpgx/cpic-data) |
