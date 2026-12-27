# Project Status & Roadmap (`docs/status.md`)

> **文档职责**：唯一记录本仓库当前版本状态、已验收里程碑与持续演进状态。实时条目统计请查看 [`generated/CATALOG_SUMMARY.md`](generated/CATALOG_SUMMARY.md)。

## 当前版本：`v3.3.0`（智能体直连与泛中医安全/NAR 演进底座版 · 13 份严格 Schema / 18 份数据字典 / 17 张 SQLite 实表）

### 已验收全量里程碑

- **Phase 1（立宪法 · `v3.0.0`，PR #1）**：建立 `hub-manifest.json`、五大 SSOT 契约、191 项三环六柱统一注册表、4 份 SOP、白皮书 v1.0、课题分析 Skill、11 工具 MCP + CLI 与零 Token 确定性审计门禁。
- **Phase 2（填血肉 · `v3.1.0`，PR #2 ~ PR #5）**：构建三层肠癌漏斗与异构解析器，物化全模态 `<35 MB` 仓内结直肠癌专病核心包，覆盖 292 例住院病案、5 例名家医案、345 条多轮问诊、41 条古籍条文、150 题防污染医考与处方安全评测集、19,651 条药理三元组、114 条菌群三元组及 12 项非版权指南/分子标志物锚点。
- **Phase 3（扩云与学术化 · `v3.2.0`，PR #6 ~ PR #7 + Release `v3.2.0`）**：落地 `etl/export_hf_dataset.py`（14 配置、94,697 行 `Open-CRC-TCM` zstd Parquet 云端包）并在 `cli.py pull-cloud` 实测打通 `hf-mirror.com` 国内镜像拉取；发布中英双语白皮书（v2.0）、双语 HTML/PDF 学术展示页及 `.zenodo.json` / ScienceDB 冻结归档包。
- **Phase 4（实战验货与生态联动 · `v3.2.1`–`v3.2.3`，PR #8 ~ PR #11）**：端到端实跑 `SOP-02`，落地 `contracts/med_autoscience_domain_pack.json` 与 `interfaces/foundry_adapter.py`，补齐 8 份严格 JSON Schema、逐行键集合 1:1 对齐与 SQLite `PRAGMA table_info` 门禁。
- **Phase 5（智能体直连与泛中医安全/NAR 演进底座 · `v3.3.0`）**：
  - 新增 **5 份严格 URN JSON Schema**（`longitudinal_case.v1` 22 字段纵向病例、`master_rule_card.v1` 17 字段名医 IF-THEN 规则卡、`safety_interaction.v1` 泛中医双向安全/协同交互、`followup_event.v1` 13 字段 CTCAE v5.0 随访事件、`molecular_mechanism.v1` NAR 六码分子/菌群桥接，总计 **13 份严格 Schema**）；
  - 扩充患者口语→GB/T 16751.2 标准症状映射表（**68 → 198 条**，结合 345 组肠癌真实多轮问诊高频口语）；
  - 物化 **2 张新 L0 核心表**：`tcm_safety_interactions`（**65 条**，涵盖药典十八反/十九畏炮制变体、毒性饮片内服/外洗途径解耦 `TRAP-013`、CTCAE 检验红线、伊立替康/瑞戈非尼/贝伐珠单抗/奥沙利铂/PD-1 双向禁忌与减毒增效，并预填 WHO ATC / UniProt / CTCAE NCIt 分子锚点）与 `crc_master_rule_cards`（**28 条**公开指南/文献种子 IF-THEN 规则卡，全部显式标记 `review_status=pending_clinician`）；
  - 新增 `scripts/export_clinician_review_templates.py`，一键生成含 4 个工作表的医生审校与 22 字段纵向病例采集 `.xlsx` 工作簿，直接服务 `crc-tcm-agent`（任务 1.4/1.5）并向泛中医 NAR 数据库底座演进；
  - **云端数据湖全量归档与实测字段目录（Wave 1–5）**：完成全网 **103 个公开模块（14.36 GB / 37,509 文件 / 537,984 条零泄露评测基准）** 的标准化入湖并同步至 Google Drive（[`TCM_CRC_Agent_Data_Lake`](https://drive.google.com/drive/folders/1zuSNMdIaWo5xNjex_cgmKoZgIj--WJi_)），覆盖 NCI PRO-CTCAE 简中随访（80 组 / 124 题）、NCI CTCAE v5.0 & v6.0 全量、FDA DILIrank/DILIst + NIH LiverTox + OpenFDA FAERS/16 药官方说明书与 ATC、SIDER 4.1、ClinPGx/PharmGKB + CPIC、WHO ICD-11 TM1（478 条）、NPASS 3.0 + CMAUP v2.0 + LOTUS 2026 + CTD、cBioPortal 9,350 例结直肠癌临床队列（含中山大学 SYSUCC 1,015 例 & 中科院上海 146 例中国 CRC）、Zenodo 2026 115 条审方修复规则、ScienceDB 174 首经典名方、IMCS-V2 / CBLUE / Huatuo26M-Lite / BAAI / CMB Full 以及 1,394 条精准筛选 CRC 化疗毒性随访口语切片。全量实测字段与网盘直达索引见 [`docs/DATA_LAKE_FULL_CATALOG.md`](DATA_LAKE_FULL_CATALOG.md) 与 [`registry/data_lake_catalog_103.json`](../registry/data_lake_catalog_103.json)。

### 持续演进项（学术归档与 Foundry 实战）

- 如本地更新 L0 表后需同步刷新 HuggingFace 云端 Parquet，可在仓库根目录执行 `python3 etl/export_hf_dataset.py --push-to-hub --repo-id huangrende/Open-CRC-TCM`；
- 在 Zenodo 开启本仓 Webhook 或将 Release 冻结归档包上传至 ScienceDB 后，把生成的正式 `DOI` 与 `CSTR` 回填至 `hub-manifest.json#archival_identifiers` 与 `CITATION.cff`。
