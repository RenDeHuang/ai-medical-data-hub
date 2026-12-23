# Repository Invariants (`docs/invariants.md`)

> **文档职责**：唯一定义本仓库必须永久成立的硬不变量（Invariants）。凡可机器判定的条款，均由 [`scripts/verify.sh`](../scripts/verify.sh) 在每次提交与 CI 中强制执行。

## 1. SSOT 与引用完整性不变量

- **INV-01（唯一真源）**：`registry/catalog_tcm_crc.jsonl`、`contracts/*.json`、`registry/data_dictionaries/*.json`、`registry/known_traps.json` 是唯一事实源；`db/tcm_ai_hub.sqlite` 与 `docs/generated/*.md` 永远是编译产物，严禁手改派生产物。
- **INV-02（四段契约完备性）**：每条目录记录必须同时具备 `acquisition`、`inventory`、`research_utility`、`structure` 四个结构块及合法枚举值（`crc_tier`、`resource_pillar`、`domain`、`data_type`、`hosting_tier`）。
- **INV-03（跨契约引用闭合）**：`research_playbooks.json`、`known_traps.json` 与 `data_dictionaries/*.json` 中引用的每一个资源 ID 必须在 `catalog_tcm_crc.jsonl` 中存在；每个字典指向的 `file_path` 必须在磁盘存在且行数与 SHA-256 一致。
- **INV-04（禁止在文档正文手写易漂移动态统计）**：手写文档（`README.md`、`AGENTS.md`、`docs/project.md`、`docs/whitepapers/`）不得把目录总数硬编码为真源，而应指向 `docs/generated/CATALOG_SUMMARY.md` 或 `cli.py stats --json`。

## 2. 科研方法学与防泄漏不变量

- **INV-05（三环不可混淆）**：`L2-TCM-Foundation` 通用中医底座样本严禁计入结直肠癌专病临床样本量；跨瘤种 `L1-CRC-Adjacent` 用于肠癌课题时必须显式声明过滤锚点或迁移假设。
- **INV-06（患者级防泄漏）**：使用 `crc_clinical_cases`（292 条记录 / 290 名唯一患者）建模或评测时，必须按 `user_id` 分组切分数据集，禁止同患者跨训练/测试集泄漏。
- **INV-07（评测集只读隔离）**：`Eval` 评测基准与临床病案 `test` 分片严禁混入 CPT/SFT 训练语料。
- **INV-08（排雷前置）**：任何 `Tier-D-BrokenOrDemo` 资源（如仅含 Demo 的 `tcmbench`、空壳 `opentcm-kg`）严禁被推荐为课题主数据来源。

## 3. 隐私、版权与存储合规不变量

- **INV-09（隐私零泄漏）**：严禁提交患者 PII、私人邮箱、医院私有未发表队列或个人机器绝对路径（`/Users/...`、`/home/...`、`C:\Users\...`）。
- **INV-10（版权零越界）**：严禁提交受版权保护的指南/教材/论文 PDF 全文（白皮书自编译输出目录除外）；指南目录仅保留官方索引与公共领域/开放标准映射。
- **INV-11（许可证隔离）**：代码为 `MIT`，数据子集必须严格保留各自上游协议（特别是 `CC BY-NC-SA 4.0` 非商业条款），严禁混同重许可。
- **INV-12（体积与存储约束）**：严禁启用 GitHub Git LFS；`db/` 总计受控于轻量核心包预算（`<35 MB`），GB 级多模态/组学数据走 HuggingFace / ScienceDB / Zenodo。
