# Project Status & Roadmap (`docs/status.md`)

> **文档职责**：唯一记录本仓库当前版本状态、已验收里程碑与持续演进状态。实时条目统计请查看 [`generated/CATALOG_SUMMARY.md`](generated/CATALOG_SUMMARY.md)。

## 当前版本：`v3.4.0`（数据湖 SSOT 全量物化与 1.4/NAR 双视图编译版 · 20 份严格 URN Schema / 25 份数据字典 / 24 张 SQLite 实表 / 19 张 FTS5 / 5 份 SOP）

### 已验收全量里程碑

- **Phase 1（立宪法 · `v3.0.0`，PR #1）**：建立 `hub-manifest.json`、五大 SSOT 契约、191 项三环六柱统一注册表、4 份 SOP、白皮书 v1.0、课题分析 Skill、11 工具 MCP + CLI 与零 Token 确定性审计门禁。
- **Phase 2（填血肉 · `v3.1.0`，PR #2 ~ PR #5）**：构建三层肠癌漏斗与异构解析器，物化全模态 `<35 MB` 仓内结直肠癌专病核心包，覆盖 292 例住院病案、5 例名家医案、345 条多轮问诊、41 条古籍条文、150 题防污染医考与处方安全评测集、19,651 条药理三元组、114 条菌群三元组及 12 项非版权指南/分子标志物锚点。
- **Phase 3（扩云与学术化 · `v3.2.0`，PR #6 ~ PR #7 + Release `v3.2.0`）**：落地 `etl/export_hf_dataset.py`（14 配置、94,697 行 `Open-CRC-TCM` zstd Parquet 云端包）并在 `cli.py pull-cloud` 实测打通 `hf-mirror.com` 国内镜像拉取；发布中英双语白皮书（v2.0）、双语 HTML/PDF 学术展示页及 `.zenodo.json` / ScienceDB 冻结归档包。
- **Phase 4（实战验货与生态联动 · `v3.2.1`–`v3.2.3`，PR #8 ~ PR #11）**：端到端实跑 `SOP-02`，落地 `contracts/med_autoscience_domain_pack.json` 与 `interfaces/foundry_adapter.py`，补齐 8 份严格 JSON Schema、逐行键集合 1:1 对齐与 SQLite `PRAGMA table_info` 门禁。
- **Phase 5（智能体直连与泛中医安全/NAR 演进底座 · `v3.3.0`）**：
  - 新增 **5 份严格 URN JSON Schema**（`longitudinal_case.v1` 22 字段纵向病例、`master_rule_card.v1` 17 字段名医 IF-THEN 规则卡、`safety_interaction.v1` 泛中医双向安全/协同交互、`followup_event.v1` 13 字段 CTCAE v5.0 随访事件、`molecular_mechanism.v1` NAR 六码分子/菌群桥接，总计 13 份严格 Schema）；
  - 扩充患者口语→GB/T 16751.2 标准症状映射表（**68 → 198 条**）；物化 `tcm_safety_interactions`（**65 条**）与 `crc_master_rule_cards`（**28 条**种子卡，`review_status=pending_clinician`）；
  - 新增 `scripts/export_clinician_review_templates.py`，一键生成 4 工作表医生审校与纵向病例采集 `.xlsx` 工作簿；
  - 完成全网 **103 个公开模块（14.36 GB / 37,509 文件 / 537,984 条零泄露评测基准）** 入湖并全量同步至 Google Drive（[`TCM_CRC_Agent_Data_Lake`](https://drive.google.com/drive/folders/1zuSNMdIaWo5xNjex_cgmKoZgIj--WJi_)），生成机器可读目录 [`docs/DATA_LAKE_FULL_CATALOG.md`](DATA_LAKE_FULL_CATALOG.md) 与 [`registry/data_lake_catalog_103.json`](../registry/data_lake_catalog_103.json)。
- **Phase 6（数据湖高价值表 SSOT 全量物化与双视图编译 · `v3.4.0`）**：
  - 新增 **7 份严格 URN JSON Schema**（总计 **20 份严格 Schema**）与确定性构建脚本 [`etl/build_v34_data_lake_packs.py`](../etl/build_v34_data_lake_packs.py)，将云端数据湖中 7 类高复用、协议清晰的标准数据（总计 **4,735 条新记录**）全量物化为仓内 `Tier-A-InRepo` 数据包、SSOT 数据字典（**18 → 25 份**）及 SQLite+FTS5 实表（**17 → 24 张实表 / 19 张 FTS5**），同时通过 `VACUUM` + `detail='column'` 严格保持 `db/ < 35 MB`（`INV-12`）：
    1. `nci_pro_ctcae_zh_cn`（**124 条**，官方 2025-02-24 简中 PRO-CTCAE，含 30 组 CRC 核心随访标记）；
    2. `nci_ctcae_v5_v6_full`（**897 条**，CTCAE v5.0 837 项与 v6.0 850 项全量合并及 MedDRA 跨版本映射）；
    3. `tcm_rx_safety_repair_rules`（**342 条**，Zenodo 2026 中国药典 115 安全规则 + 30 毒性极量核验 + 155 饮片炮制别名毒变 + 42 替代修复组）；
    4. `classical_formulas_174`（**1,249 条**，ScienceDB 2025 174 首经典名方规范药味、核对剂量与君臣佐使角色，原 `174` 升级为 `Tier-A-InRepo`）；
    5. `who_icd11_tm1_oncology`（**510 条**，WHO ICD-11 第 26 章 TM1 478 码含 `PL01` 传统药物损伤码 + 结直肠癌 `2B90–2B93` 32 码，原 `who-icd-11-26-tm1-tm2` 升级为 `Tier-A-InRepo`）；
    6. `oncology_drug_safety_pgx`（**1,310 条**，OpenFDA 16 药说明书/ATC + NIH LiverTox 54 条 + FDA DILIrank/DILIst 14 条 + ClinPGx 733 条 CRC/CYP450 注释 + DDInter 2.0 493 条 Major DDI）；
    7. `crc_clinical_evidence_anchors`（**303 条**，ClinicalTrials.gov 82 项试验 + PMC-OA 203 篇研究 + 18 篇 `dev70` 病例报告，脚本硬校验物理排除全部 12 篇 `eval30` 盲测病例，**0 泄漏**）；
  - 统一注册 **23 项新资源**（5 项新 `Tier-A-InRepo` + 18 项新 `Tier-B-OpenDownload` 云端数据湖入口，并原地升级 2 项至 `Tier-A`），`registry/catalog_tcm_crc.jsonl` 达 **216 项**核验资源；
  - 正式落地 [`docs/sops/SOP-05_DATA_CURATION_AND_DUAL_COMPILATION.md`](sops/SOP-05_DATA_CURATION_AND_DUAL_COMPILATION.md)，确立“单一数据工厂 → 视图 A（1.4 `crc-tcm-agent`）+ 视图 B（NAR 泛中医×泛肿瘤知识库）”双轨编译规程。

### 持续演进项（下游 Agent 消费与学术归档）

- 下游任务 1.4 工程仓 [`crc-tcm-agent`](https://github.com/RenDeHuang/crc-tcm-agent) 可直接按 `ai-medical-data-hub v3.4.0` 编译快照同步标准表（`PRO-CTCAE zh-CN`、`CTCAE v5/v6`、`Zenodo 115 审方修复`、`OpenFDA/DILI/PGx`、`WHO ICD-11 TM1`、`174 经典名方`、`198 口语映射`）并在 `04_` 只读区运行零泄漏消融实验；
- 如本地更新表后需同步刷新 HuggingFace 云端 Parquet，可在仓库根目录执行 `python3 etl/export_hf_dataset.py --push-to-hub --repo-id huangrende/Open-CRC-TCM`；
- 在 Zenodo 开启本仓 Webhook 或将 Release 冻结归档包上传至 ScienceDB 后，把生成的正式 `DOI` 与 `CSTR` 回填至 `hub-manifest.json#archival_identifiers` 与 `CITATION.cff`。
