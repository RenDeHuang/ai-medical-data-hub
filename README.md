# 中医结直肠癌专属 AI 数据库 (`TCM-CRC AI Data Hub` · v3.4.0)

[中文](README.md) | [English](README.en.md)

> **让任何 AI 读取本仓库后，都能零幻觉地回答 5 个核心问题：**
> 1. **数据在哪里下载？**（官方入口 + 国内 `hf-mirror` 镜像 + Google Drive 数据湖镜像 + 可执行命令 + 肠癌抽提规则）
> 2. **有什么数据？**（按 `L0 结直肠癌核心` / `L1 肿瘤与四诊关联` / `L2 中医通用底座` 三环清晰分层）
> 3. **这些数据有什么用？**（一站覆盖 **临床数据集、训练语料与开源中医模型、古籍、诊疗指南与标准、考试题库、药理与菌群** 六大支柱，绑定 7 套结直肠癌科研 Playbooks）
> 4. **数据结构是什么？**（仓内核心表全部配备字段级 JSON 数据字典、主键、跨库 Join 键、SHA-256 与真实样例行）
> 5. **如何基于这些数据分析课题？**（内置 `SOP-02` / `SOP-05`、`skills/tcm-crc-research/SKILL.md`、零依赖 CLI 与 11 工具 MCP Server）

![TCM-CRC AI Data Hub Architecture](assets/fig1_architecture.jpg)

---

## 核心导航（单职责、零重复文档体系）

实时资产计数与动态目录表均由 `python3 etl/compile_db.py` 从单一事实源（SSOT）自动编译生成，**本 README 不手写易过时的静态统计数字**：

| 入口 | 定位 | 适合读者 |
| :--- | :--- | :--- |
| [**`AGENTS.md`**](AGENTS.md) | 极简 AI 接入协议（边界、红线、权威层级与标准 CLI/MCP 命令） | AI Agent（Antigravity / Claude / Codex / Cursor） |
| [**`docs/DATA_LAKE_FULL_CATALOG.md`**](docs/DATA_LAKE_FULL_CATALOG.md) | **全量 103 模块公开数据湖总手册（14.36 GB · 含 Google Drive 直达链接 / 结构 / 用途 / 实测字段 / 38 套零泄露验证集 / 2 项院内临床缺口）** | 任务 1.4 智能体研发 & NAR 数据库构建 |
| [**`registry/data_lake_catalog_103.json`**](registry/data_lake_catalog_103.json) | 机器可读 103 模块 + 38 验证子集 + 16 肠癌挖掘切片全字段清单（另附 [`CSV`](registry/data_lake_catalog_103.csv)） | AI Agent / ETL 自动化消费 |
| [**`docs/whitepapers/tcm-crc-ai-hub-whitepaper.md`**](docs/whitepapers/tcm-crc-ai-hub-whitepaper.md) | **《中医结直肠癌专属 AI 数据库白皮书 v1.0》**（顶层设计 + 3 大课题实战推演） | 科研负责人、合作团队、审稿人 |
| [**`docs/generated/CATALOG_SUMMARY.md`**](docs/generated/CATALOG_SUMMARY.md) | **实时全景统计**（按三环、六大支柱、托管门槛与仓内 SQLite 表实时汇总） | 人类研究者 & 快速核验 |
| [**`docs/generated/CRC_CORE_DATASETS.md`**](docs/generated/CRC_CORE_DATASETS.md) | **L0 结直肠癌专病核心全表**（病历、循证、药理、菌群、指南锚点、安全交互与名医规则卡） | 肠癌专病研究 |
| [**`docs/generated/OPEN_MODELS_AND_GUIDELINES.md`**](docs/generated/OPEN_MODELS_AND_GUIDELINES.md) | **开源中医大模型底座 & 结直肠癌诊疗指南索引** | 模型微调 & 临床规范对照 |
| [**`docs/generated/DATA_DICTIONARIES_INDEX.md`**](docs/generated/DATA_DICTIONARIES_INDEX.md) | **仓内已物化数据字典总览**（列定义、连接键、许可证与 SHA-256） | 数据工程 & 建模分析 |
| [**`docs/generated/KNOWN_TRAPS_BLACKLIST.md`**](docs/generated/KNOWN_TRAPS_BLACKLIST.md) | **假开源、脏数据、患者防泄漏与版权排雷黑名单** | 全员必读（防踩坑） |
| [**`docs/sops/`**](docs/sops/) | **5 份标准作业规程**：入库质检 (`SOP-01`)、课题分析 (`SOP-02`)、四级存储发布 (`SOP-03`)、隐私合规 (`SOP-04`)、**数据治理与双视图编译 (`SOP-05`)** | 维护者 & AI Agent |
| [**`skills/tcm-crc-research/SKILL.md`**](skills/tcm-crc-research/SKILL.md) | **AI 课题分析可执行技能**（实现 SOP-02 六步闭环） | AI Agent |
| [**`docs/README.md`**](docs/README.md) | 文档权威层级地图（`project` / `architecture` / `invariants` / `decisions` / `status`） | 架构治理 |

---

## 30 秒上手（零外部依赖，仅需 Python 3 标准库）

```bash
git clone https://github.com/RenDeHuang/ai-medical-data-hub.git
cd ai-medical-data-hub

# 1. 查看实时资产全景（三环分层、六大支柱、仓内直查表）
python3 interfaces/cli.py stats --json

# 2. 输入任意中医结直肠癌课题，自动路由 Playbook + 数据集 + 开源模型 + 指南 + 排雷提示
python3 interfaces/cli.py match-topic "奥沙利铂周围神经毒性 中药 减毒增效 机制" --json

# 3. 回答单个资源的“在哪下 / 有什么 / 干嘛用 / 长啥样”
python3 interfaces/cli.py describe tcm-crc-ai --json
python3 interfaces/cli.py schema nci_pro_ctcae_zh_cn --json
python3 interfaces/cli.py download-plan crc_pharmacology_microbiome_mechanism --mirror cn --json

# 4. 零网络 SQL 直查仓内 24 张核心表（病历 / 安全交互 / PRO-CTCAE / CTCAE v5-v6 / 药典修复 / 经典名方 / ICD-11 TM1 / FDA-LiverTox-PGx-DDI / 循证锚点）
python3 interfaces/cli.py sql "SELECT source_domain, COUNT(*) AS n FROM oncology_drug_safety_pgx GROUP BY 1"

# 5. 一键导出医生审校与纵向病例采集 Excel 工作簿（22字段纵向病例 + 28条名医规则卡勾选 + P0-P3冲突确认 + 13字段随访）
python3 scripts/export_clinician_review_templates.py --output /tmp/CRC_TCM_Clinician_Review_v1.xlsx

# 6. 挂载零依赖 Stdio MCP Server（暴露 11 个专病检索、Schema、下载计划与本体工具）
python3 interfaces/mcp_server.py

# 7. 运行零 Token 确定性审计门禁（Schema + SHA-256 + 隐私/版权扫描 + CLI/MCP 烟测）
bash scripts/verify.sh
```

---

## 仓库分层架构

- **`contracts/`**：5 份机器可读宪法（专病边界、四段式数据集契约 Schema、跨模态中西医对齐锚点、7 套结直肠癌课题 Playbooks、四级存储与合规红线）。
- **`schemas/`**：20 份严格 URN JSON Schema（覆盖病历/随访/规则卡/双向安全/分子机制 + v3.4 新增 PRO-CTCAE 简中、CTCAE v5&v6 全量、药典审方修复、174 经典名方、WHO ICD-11 TM1、肿瘤药物安全 PGx/DDI 与零泄漏临床循证锚点）。
- **`registry/`**：单一事实源注册表（`catalog_tcm_crc.jsonl`）、全部已物化数据字典（`data_dictionaries/`）、103 模块数据湖全字段清单（`data_lake_catalog_103.json`）与排雷库（`known_traps.json`）。
- **`db/`**：`<35 MB` 轻量化仓内核心包（`packs/crc-tcm/`）、中医肿瘤共核本体（`ontology/`）与编译版全文检索库（`tcm_ai_hub.sqlite`）。
- **`etl/` & `scripts/verify.sh`**：单向编译器（`build_v33` / `build_v34` / `compile_db`）与零 Token 确定性门禁。
- **`interfaces/` & `skills/`**：AI 原生 CLI、11 工具 MCP Server 与 SOP-02 课题分析技能。

---

## 许可证与合规红线

- **代码与契约**：[`MIT License`](LICENSE)（详见 [`NOTICE`](NOTICE)）。
- **数据包分层协议**：`db/packs/crc-tcm/` 严格保留上游原始许可证（`TCM-SD` 衍生病历与证候知识为 **`CC BY-NC-SA 4.0`** 仅限非商业学术研究，`NCI CTCAE v5.0` 为 **`Public Domain`**，文献分类与术语映射为 **`CC BY 4.0`**），详见 [`db/packs/crc-tcm/LICENSE_DATA.md`](db/packs/crc-tcm/LICENSE_DATA.md)。
- **安全与隐私红线**：严禁提交任何未脱敏患者数据、医院私有队列、个人本机路径或受版权保护的指南/教材/论文 PDF 全文，详见 [`SECURITY.md`](SECURITY.md) 与 [`SOP-04`](docs/sops/SOP-04_COMPLIANCE_AND_PRIVACY.md)。
