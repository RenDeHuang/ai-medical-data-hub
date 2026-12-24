# Project Status & Roadmap (`docs/status.md`)

> **文档职责**：唯一记录本仓库当前版本状态、已验收里程碑与持续演进状态。实时条目统计请查看 [`generated/CATALOG_SUMMARY.md`](generated/CATALOG_SUMMARY.md)。

## 当前版本：`v3.2.2`（四阶段全量收官 · 逐行 Schema/数据字典 100% 确定性对齐与云端上云版）

### 已验收全量四阶段里程碑

- **Phase 1（立宪法 · `v3.0.0`，PR #1）**：建立 `hub-manifest.json`、五大 SSOT 契约、191 项三环六柱统一注册表、4 份 SOP、白皮书 v1.0、课题分析 Skill、11 工具 MCP + CLI 与零 Token 确定性审计门禁。
- **Phase 2（填血肉 · `v3.1.0`，PR #2 ~ PR #5）**：构建三层肠癌漏斗与异构解析器，物化全模态 `<35 MB` 仓内结直肠癌专病核心包（共 **15 张** SQLite/FTS5 表、**16 份** SHA-256 数据字典、**19/19** 校验文件，覆盖 292 例住院病案、5 例名家医案、345 条多轮问诊、41 条古籍条文、150 题防污染医考与处方安全评测集、19,651 条药理三元组、114 条菌群三元组及 12 项非版权指南/分子标志物锚点），并完成全量 191 项并发存活质检。
- **Phase 3（扩云与学术化 · `v3.2.0`，PR #6 ~ PR #7 + Release `v3.2.0`）**：落地 `etl/export_hf_dataset.py`（14 配置、94,697 行 `Open-CRC-TCM` zstd Parquet 云端包）并在 `cli.py pull-cloud` 实测打通 `hf-mirror.com` 国内镜像拉取；发布中英双语白皮书（v2.0）、双语 HTML/PDF 学术展示页（GitHub Pages 自动部署）及 `.zenodo.json` / ScienceDB 冻结归档包。
- **Phase 4（实战验货与生态联动 · `v3.2.1`，PR #8）**：针对两大真实中医结直肠癌课题（围化疗期 OIPN/CID 智能体 `BP-01`、pMMR/MSS 肠道菌群–PD-1 免疫增敏机制 `BP-02`）端到端实跑 `SOP-02`，反哺自动剔除 `Tier-D` 死链推荐、扩充分子/菌群路由词表、在 `match-topic` 实时返回 15 张 L0 表基线证据计数、新增 `TRAP-013`（外洗 vs 内服乌附/细辛剂量安全红线）与 `TRAP-014`（菌群 16S vs WGS 批次与抗生素混杂），并落地 OPL `med-autoscience` 专病底座契约 `contracts/med_autoscience_domain_pack.json` 与 `interfaces/foundry_adapter.py`。

- **严格 Schema 与云端实测强化（`v3.2.2`，PR #9 ~ PR #10）**：完成 `huangrende/Open-CRC-TCM`（14 个 zstd Parquet 配置、94,697 行）云端实推与 `hf-mirror.com` 国内镜像实测拉取；补齐 8 份严格 JSON Schema（`schemas/*.schema.json`），消除 L3 条件可选列异构，将逐行键集合 1:1 对齐、JSON Schema 校验与 SQLite `PRAGMA table_info` 列对齐固化入 `scripts/verify.sh` 门禁，并由编译器自动生成 `db/packs/crc-tcm/README.md`。

### 持续演进项（学术归档与 Foundry 实战）

- 如本地更新 L0 表后需同步刷新 HuggingFace 云端 Parquet，可在仓库根目录执行 `python3 etl/export_hf_dataset.py --push-to-hub --repo-id huangrende/Open-CRC-TCM`；
- 在 Zenodo 开启本仓 Webhook 或将 Release `v3.2.0`/`v3.2.1` 冻结归档包上传至 ScienceDB 后，把生成的正式 `DOI` 与 `CSTR` 回填至 `hub-manifest.json#archival_identifiers` 与 `CITATION.cff`。
