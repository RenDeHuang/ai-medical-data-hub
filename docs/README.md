# Documentation Map & Authority Ordering (`docs/README.md`)

本仓库采用**单一职责、零重复文档治理规范**（借鉴 One Person Lab / `med-autoscience` 文档生命周期原则）：每一类事实只有一个权威主文件；动态数量、目录表与下载清单全部由 [`etl/compile_db.py`](../etl/compile_db.py) 从 SSOT 自动编译至 `docs/generated/`，严禁在手写文档中重复维护动态数字。

## 权威层级（发生冲突时以此顺序裁决）

1. **当前研究课题目标**（用户提出的真实科研或临床问题）
2. **机器可读 SSOT 真源**：[`hub-manifest.json`](../hub-manifest.json)、[`contracts/*.json`](../contracts/)、[`registry/catalog_tcm_crc.jsonl`](../registry/catalog_tcm_crc.jsonl)、[`registry/data_dictionaries/*.json`](../registry/data_dictionaries/)、[`registry/known_traps.json`](../registry/known_traps.json)
3. **实时编译回读**：通过 `python3 interfaces/cli.py --json` 或 `interfaces/mcp_server.py` 查询 [`db/tcm_ai_hub.sqlite`](../db/tcm_ai_hub.sqlite)
4. **核心治理文档**（每份文档唯一职责）：
   - [`project.md`](project.md) — 项目使命、结直肠癌专病边界、六大资源支柱与非目标
   - [`architecture.md`](architecture.md) — 七层 AI 原生仓库架构、编译流、CLI/MCP 与四级存储拓扑
   - [`invariants.md`](invariants.md) — 不可违背的工程、防泄漏、隐私与版权硬不变量
   - [`decisions.md`](decisions.md) — 关键架构决策记录（ADR）
   - [`status.md`](status.md) — 当前版本状态与演进路线图
5. **操作规程与顶层白皮书**：
   - [`sops/SOP-01_DATA_INTAKE_AND_QA.md`](sops/SOP-01_DATA_INTAKE_AND_QA.md) — 数据、模型与指南入库及质检排雷规程
   - [`sops/SOP-02_CRC_TOPIC_ANALYSIS.md`](sops/SOP-02_CRC_TOPIC_ANALYSIS.md) — AI 驱动的中医结直肠癌课题可行性与数据分析规程
   - [`sops/SOP-03_STORAGE_AND_RELEASE.md`](sops/SOP-03_STORAGE_AND_RELEASE.md) — 四级免费存储路由与版本发布规程
   - [`sops/SOP-04_COMPLIANCE_AND_PRIVACY.md`](sops/SOP-04_COMPLIANCE_AND_PRIVACY.md) — 隐私脱敏、版权隔离与学术合规红线规程
   - [`sops/SOP-05_DATA_CURATION_AND_DUAL_COMPILATION.md`](sops/SOP-05_DATA_CURATION_AND_DUAL_COMPILATION.md) — 泛中医与肿瘤数据工程、零泄漏分仓、七码对齐与双视图（1.4 智能体 + NAR 数据库）编译规程
   - [`whitepapers/tcm-crc-ai-hub-whitepaper.md`](whitepapers/tcm-crc-ai-hub-whitepaper.md) — 中医结直肠癌专属 AI 数据库中英双语白皮书（v2.0）
   - [`DATA_PROVENANCE_AND_PAPERS.md`](DATA_PROVENANCE_AND_PAPERS.md) — 全量数据资产、用途、字段结构、来源与原始发表文献（DOI/PMID/arXiv）总表
   - [`DATA_LAKE_FULL_CATALOG.md`](DATA_LAKE_FULL_CATALOG.md) — 103 模块云端数据湖（14.36 GB）实测字段结构、用途与 Google Drive 直达目录
6. **自动生成只读视图（严禁手改）**：
   - [`generated/CATALOG_SUMMARY.md`](generated/CATALOG_SUMMARY.md) — 实时资产全景统计
   - [`generated/CRC_CORE_DATASETS.md`](generated/CRC_CORE_DATASETS.md) — L0 结直肠癌专病核心全表
   - [`generated/OPEN_MODELS_AND_GUIDELINES.md`](generated/OPEN_MODELS_AND_GUIDELINES.md) — 开源中医模型与结直肠癌诊疗指南索引
   - [`generated/DATA_DICTIONARIES_INDEX.md`](generated/DATA_DICTIONARIES_INDEX.md) — 仓内 L0 数据字典总览
   - [`generated/KNOWN_TRAPS_BLACKLIST.md`](generated/KNOWN_TRAPS_BLACKLIST.md) — 假开源、脏数据与防泄漏排雷清单
   - 兼容总表：[`AI_TASKS_INDEX.md`](AI_TASKS_INDEX.md)、[`DATA_TAXONOMY.md`](DATA_TAXONOMY.md)、[`TCM_ACCESS_AND_EHR_INDEX.md`](TCM_ACCESS_AND_EHR_INDEX.md)
7. **历史/专科参考分册（非 SSOT）**：[`tcm/`](tcm/) 与 [`compliance/`](compliance/) 供人类按传统目录浏览。

> **生命周期规则**：临时任务计划与缺陷清单完成后直接清理（Git 提交记录即历史），不设 `docs/history/` 墓碑目录。
