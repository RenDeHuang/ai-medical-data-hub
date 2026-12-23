# Architecture Decision Records (`docs/decisions.md`)

> **文档职责**：唯一记录本仓库关键架构演进的决策背景、权衡取舍与不可逆红线。

## ADR-001：采用“结直肠癌三环同心圆”而非暴力删除所有通用中医底座
- **决策**：在全仓移除泛西医全科目录后，对中医生态实施 `L0-CRC-Core` / `L1-CRC-Adjacent` / `L2-TCM-Foundation` 三环分层，并将开源中医模型与结直肠癌诊疗指南纳入统一目录。
- **理由**：结直肠癌真实世界中医公开数据规模有限，大模型训练、古籍溯源与执业医考基线必须依赖 L2 中医通用底座；通过机器可读 `crc_tier` 隔离，既保留一站式找齐“训练模型/古籍/指南/数据集/考试题”的能力，又彻底杜绝 AI 将通用样本误判为肠癌临床样本。

## ADR-002：强制每条记录采用“四段式机器契约 + 独立 L0 数据字典”
- **决策**：将旧版扁平 `catalog_tcm.jsonl` 升级为 `registry/catalog_tcm_crc.jsonl`（`acquisition` / `inventory` / `research_utility` / `structure`），并为仓内全部物化表生成带 SHA-256、列定义、连接键与样例行的 `registry/data_dictionaries/*.json`。
- **理由**：仅有 URL 和散文描述时，AI 无法在不盲目下载的前提下判断“在哪下、有什么、干嘛用、长啥样”。四段契约配合 `cli.py describe/schema/download-plan/match-topic` 让 AI 在数秒内完成课题数据可行性审计。

## ADR-003：单向编译与只读生成视图（借鉴 One Person Lab / `med-autoscience`）
- **决策**：建立 `contracts/ + registry/ -> etl/compile_db.py -> db/tcm_ai_hub.sqlite + docs/generated/` 单向流水线，并用 `scripts/verify.sh` 实行零 Token 确定性审计。
- **理由**：彻底消除手写 Markdown 目录与底层数据计数长期漂移的顽疾，并确保隐私路径与版权 PDF 无法滑入主干分支。

## ADR-004：指南与模型采取“元数据+标准锚点+官方获取路径”策略
- **决策**：将开源中医大模型权重（`open-models`）与结直肠癌权威指南（`guidelines-standards`）一等公民化入库，但严格遵守不托管大模型权重文件、不托管受版权保护指南 PDF 的红线；公共领域（NCI CTCAE v5.0）与开放映射（GB/T 16751 口语映射）则在仓内直接物化。
- **理由**：满足研究者“在一个仓库找到全部资料”的真实需求，同时保证 100% 法律合规与仓库轻量可克隆。

## ADR-005：禁用 GitHub Git LFS，采用四级免费存储架构
- **决策**：核心轻量化数据（`<35 MB`）直存 GitHub；原始 Raw Lake 留本地 `.gitignore`；GB 级多模态/组学托管 HuggingFace Datasets（配 `hf-mirror.com` 国内镜像）；版本冻结发布至 ScienceDB 与 Zenodo 获取永久 DOI/CSTR。
- **理由**：GitHub Git LFS 免费流量仅 1 GB/月，公开数据仓极易触发配额熔断；四级路由零成本兼顾克隆速度、国内可达性与学术可引用性。

## ADR-006：零外部依赖 SQLite FTS5 + Stdio MCP Server
- **决策**：编译、CLI、MCP 服务与审计核心仅依赖 Python 3 标准库（`sqlite3`、`json`、`csv`、`hashlib`）。
- **理由**：任何研究者或 AI Agent 环境克隆仓库后无需 `pip install` 重型依赖即可立刻运行检索、SQL 探索、MCP 挂载与 `verify.sh` 门禁。
