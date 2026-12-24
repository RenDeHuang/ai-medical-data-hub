# Project Status & Roadmap (`docs/status.md`)

> **文档职责**：唯一记录本仓库当前版本状态、已验收里程碑与后续演进阶段。实时条目统计请查看 [`generated/CATALOG_SUMMARY.md`](generated/CATALOG_SUMMARY.md)。

## 当前版本：`v3.2.0`（Phase 3 云端扩展包、双语白皮书 HTML/PDF 与 Zenodo/ScienceDB 冻结归档就绪版）

### 已完成里程碑

- **Phase 1（立宪法 · `v3.0.0`，PR #1）**
  - 建立 `hub-manifest.json`、五大 SSOT 机器契约（`contracts/*.json`）、191 项三环六柱统一注册表（`registry/catalog_tcm_crc.jsonl`）、4 份 SOP、白皮书 v1.0、课题分析 Skill、11 工具 MCP + CLI 与零 Token 审计门禁 `scripts/verify.sh`。
- **Phase 2（填血肉 · `v3.1.0`，PR #2 ~ PR #5）**
  - **PR #2（异构解析器与三层肠癌漏斗）**：落地 `etl/parsers/`（JSON/JSONL、CSV/TSV、零依赖 `.xlsx`、Parquet、`#` 伪 JSON 与舌脉颠倒自动修复、古籍章节切分、KG 三元组校验去重）与 `etl/crc_funnel.py`（繁简双语 + `十二指肠癌/脾脏毒热/单纯良性痔痢` 排雷 + L3 溯源注入）及单元测试门禁。
  - **PR #3（多模态肠癌文本子集物化）**：物化 `crc_dialogues_sft.jsonl`（**345 条**多轮肠癌医患问诊，`Apache-2.0`）、`crc_classics_rag.jsonl`（**41 条** 81 部古医籍肠癌/锁肛痔/肠蕈肠覃/脏毒鉴别条文）、`crc_master_cases.jsonl`（**5 例**修复版名家结构化肠癌医案）与 `crc_exam_bench.jsonl`（**150 题**含 102 名执业中医师基线、台湾国考繁体真题及肿瘤处方安全评测集，与训练集物理 0 重叠）。
  - **PR #4（肠癌中药–靶点–细胞系–菌群知识图谱物化）**：物化 `crc_pharmacology_kg.tsv`（**19,651 条**整合 SymMap 2.0 `D015179/D003110`、CancerHSP v1.3 641 条肠癌细胞系实测 `IC50` 及 TCMIO 12 核心肿瘤免疫靶点与药典复方三元组）与 `crc_microbiome_kg.tsv`（**114 条**多文献 `PMID/DOI` 聚合肠癌菌群–代谢物–宿主通路–中药互作三元组）。
  - **PR #5（191 条目录深度质检与非版权指南结构化锚点）**：跑通 191 项全量并发存活探测（`etl/audit_catalog_urls.py`），隔离死链至 `Tier-D` 并登记 `TRAP-011`/`TRAP-012`（总计 **12 条**排雷规则），补齐实测体积与一键拉取命令，并物化 `crc_guideline_anchors.jsonl`（**12 项**非版权结直肠癌分期/围治疗期–标准证型–经方/中成药–分子标志物锚点，L0 数据字典增至 **16 份**，`db/` 总体积 `31 MB < 35 MB`）。

- **Phase 3（扩云与学术化 · `v3.2.0`，PR #6 ~ PR #7 已完成）**
  - **PR #6**：落地 `etl/export_hf_dataset.py`（导出 14 配置 94,697 行 `Open-CRC-TCM` zstd Parquet 云端包与 Dataset Card）并在 `interfaces/cli.py pull-cloud` 实测打通 `hf-mirror.com` 国内镜像拉取；
  - **PR #7**：发布英文版白皮书（`docs/whitepapers/tcm-crc-ai-hub-whitepaper.en.md`）、升级中文版白皮书 v2.0、构建双语 HTML 学术门户与排版级 PDF（`docs/whitepapers/build/` + GitHub Pages 工作流），并落地 `.zenodo.json` 与 `scripts/build_whitepaper_and_release.py` 冻结归档打包器。

### 下一阶段演进计划

- **Phase 3 外部账号一键挂载提示（可选）**：当配置好 `$HF_TOKEN` 或开启 Zenodo-GitHub 开关 / 上传 ScienceDB 归档包后，将回填的正式 DOI/CSTR 写入 `hub-manifest.json`。
- **Phase 3 历史规划存档**
  - 在 HuggingFace 建立 `RenDeHuang/Open-CRC-TCM` 托管 GB 级多模态扩展包（标准化舌象 Parquet、中药转录组扰动矩阵、全量扩展集），并在 `interfaces/cli.py` 实测国内镜像一键拉取；
  - 输出白皮书英文版与可阅读 HTML/PDF 展示页；
  - 冻结里程碑发布包上传 **Zenodo + ScienceDB**，回填永久 **DOI + CSTR** 至 `CITATION.cff` 与 `hub-manifest.json`。
- **Phase 4（实战与生态 · 持续演进）**
  - 选取 1–2 个真实中医结直肠癌课题（如围化疗期 OIPN/CID 管理 Agent、肠癌菌群-免疫微环境机制或专病大模型微调）端到端实跑 `SOP-02` + `skills/tcm-crc-research/SKILL.md` 并联动 `med-autoscience`。
