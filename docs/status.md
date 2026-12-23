# Project Status & Roadmap (`docs/status.md`)

> **文档职责**：唯一记录本仓库当前版本状态、已验收里程碑与后续演进阶段。实时条目统计请查看 [`generated/CATALOG_SUMMARY.md`](generated/CATALOG_SUMMARY.md)。

## 当前版本：`v3.0.0`（AI-First SSOT + SOP + Whitepaper 架构定型版）

### 已完成里程碑（Phase 1 · 立宪法）
- **SSOT 机器契约层**：落地 `hub-manifest.json` 与 `contracts/` 下 5 份核心契约（专病边界、四段数据集契约 Schema、跨模态中西医对齐锚点、7 套结直肠癌科研 Playbooks、四级存储与合规策略）。
- **全要素统一注册表**：完成 `registry/catalog_tcm_crc.jsonl` 全面升级（三环分层 + 六大资源支柱，补齐开源中医大模型与结直肠癌权威指南索引）、9 份实测 L0 数据字典（`registry/data_dictionaries/`）与 `registry/known_traps.json` 排雷库。
- **AI 原生运行时**：升级 `etl/compile_db.py`（12 张 SQLite 表 + 6 张 FTS5 索引 + `docs/generated/` 单向编译）、`interfaces/cli.py`（新增 `describe` / `schema` / `download-plan` / `match-topic` / `playbooks` / `traps`）与 11 工具零依赖 `interfaces/mcp_server.py`。
- **治理、SOP 与白皮书**：落地四段式 `AGENTS.md`、4 份 `docs/sops/`、可执行技能 `skills/tcm-crc-research/SKILL.md`、核心治理文档、`docs/whitepapers/tcm-crc-ai-hub-whitepaper.md`、双语 README 与 `scripts/verify.sh` 零 Token 审计门禁。

### 下一阶段演进计划

- **Phase 2（填血肉 · v3.1 结直肠癌全模态 Core Pack 扩展物化）**
  - 在本地 Raw Lake 运行异构解析器与三层肠癌漏斗（`etl/parsers/` + `etl/crc_funnel.py`），将已探明的多源肠癌子集（如 `CMtMedQA` 肠癌多轮问诊、`MCM` 肠癌古籍条文、`TCM-Symptom-NER` 清洗后肠癌医案、`MTCMB`/`TCM-BEST4SDT` 肠癌考题，以及 `CancerHSP`/`TCMIO`/`GMrepo` 肠癌药理与菌群三元组）清洗、去重、注入溯源元数据与数据字典，物化入 `<35 MB` 仓内核心包。
- **Phase 3（建生态 · v3.2 多端托管、学术 DOI 与真实课题闭环验证）**
  - 建立 `HuggingFace Datasets (Open-CRC-TCM)` 托管 GB 级多模态与组学衍生文件并验证国内 `hf-mirror.com` 一键拉取；
  - 冻结里程碑发布包上传 **Zenodo + ScienceDB**，回填永久 **DOI** 与 **CSTR**，支撑 *Scientific Data* 论文与科研项目验收；
  - 对接 `med-autoscience` 等科研 Agent 流水线，完成真实中医结直肠癌课题端到端实测与契约迭代。
