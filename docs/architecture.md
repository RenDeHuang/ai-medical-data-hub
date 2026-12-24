# System Architecture (`docs/architecture.md`)

> **文档职责**：唯一定义本仓库的七层 AI-First 架构、单向编译流、接口契约与四级存储拓扑。

## 1. 七层 AI 原生架构

```mermaid
flowchart TD
    L1["Layer 1: Machine Contracts (contracts/*.json + hub-manifest.json)"]
    L2["Layer 2: SSOT Registry (registry/catalog_tcm_crc.jsonl + data_dictionaries/ + known_traps.json)"]
    L3["Layer 3: Materialized Core & Ontology (db/packs/crc-tcm/ + db/ontology/, <35MB)"]
    L4["Layer 4: Deterministic Compiler & Gate (etl/compile_db.py + scripts/verify.sh)"]
    L5["Layer 5: Compiled Runtime DB (db/tcm_ai_hub.sqlite with FTS5) & Read-Only Views (docs/generated/)"]
    L6["Layer 6: AI Interfaces (interfaces/cli.py --json + interfaces/mcp_server.py)"]
    L7["Layer 7: Operational Intelligence (AGENTS.md + docs/sops/ + skills/tcm-crc-research/ + Whitepaper)"]

    L1 --> L4
    L2 --> L4
    L3 --> L4
    L4 --> L5
    L5 --> L6
    L6 --> L7
```

## 2. 单向编译数据流（零漂移保障）

所有修改只能在**上游 SSOT** 发生（`contracts/`、`registry/`、`db/ontology/`、`db/packs/`），随后由 `etl/compile_db.py` 单向执行：
1. **契约与引用完整性校验**：校验全部条目符合 `contracts/dataset_contract.schema.json`，并验证 `research_playbooks.json`、`known_traps.json`、`data_dictionaries/*.json` 中所有 ID 100% 指向真实存在的资源与磁盘文件。
2. **SQLite FTS5 编译**：生成单文件零网络检索库 `db/tcm_ai_hub.sqlite`（含 19 张关系表——4 张治理元数据表与 15 张结直肠癌专病及本体实表，以及 10 张 FTS5 全文索引表；实时计数以 `python3 interfaces/cli.py stats --json` 为唯一权威）。
3. **只读人类视图生成**：覆盖刷新 `docs/generated/*.md` 与兼容总表（`docs/AI_TASKS_INDEX.md`、`docs/DATA_TAXONOMY.md`、`docs/TCM_ACCESS_AND_EHR_INDEX.md`），同时回写 `db/catalog_tcm.jsonl` 保持旧脚本兼容。

## 3. AI 消费接口（CLI + MCP 双通道）

- **CLI (`interfaces/cli.py`)**：面向命令行 Agent 与自动化脚本，全部命令支持 `--json` 输出：`stats`、`search`、`describe`、`schema`、`download-plan`、`match-topic`、`playbooks`、`traps`、`sql`、`pull-cloud`（支持 `hf-mirror.com` 国内镜像拉取多模态云端 Parquet）、`verify`。
- **MCP Server (`interfaces/mcp_server.py`)**：零外部依赖（仅 Python 标准库 `sqlite3` + `json`），通过 Stdio JSON-RPC 暴露 11 个工具，可直接挂载至 Antigravity、Claude Code、Codex 或 Cursor。
- **Agent Skill (`skills/tcm-crc-research/SKILL.md`) & Foundry Adapter (`interfaces/foundry_adapter.py`)**：将 `SOP-02` 与 `contracts/med_autoscience_domain_pack.json` 封装为标准化专病数据底座接口，无缝对接 OPL `med-autoscience` 科研流水线。

## 4. 四级存储拓扑

遵循 [`contracts/storage_compliance_policy.json`](../contracts/storage_compliance_policy.json) 与 [`SOP-03`](sops/SOP-03_STORAGE_AND_RELEASE.md)：
- **Node 1（本地/集群 `.gitignore`）**：10–100 GB+ Raw Lake、模型权重与私有院内队列；
- **Node 2（GitHub 本仓）**：代码、SSOT 契约、SQLite 与 `<35 MB` 肠癌核心包（禁用 Git LFS）；
- **Node 3（HuggingFace Datasets + `hf-mirror.com`）**：GB 级多模态 Parquet 与组学矩阵；
- **Node 4（ScienceDB + Zenodo）**：版本冻结归档包，获取学术引用永久 DOI 与 CSTR。
