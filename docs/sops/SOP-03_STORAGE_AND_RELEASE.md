# SOP-03: 四级免费存储路由与学术版本发布规程 (Storage & Release)

> **关联契约**：`contracts/storage_compliance_policy.json`、`hub-manifest.json`、`CITATION.cff`

## 1. 四级存储分工原则

严禁将大体积原始语料或 GB 级影像推入 GitHub，**严禁启用 GitHub Git LFS**（免费账户仅 1 GB/月流量额度，极易导致克隆报错）。所有资产按体积与隐私属性路由至 4 个免费节点：

| 节点 | 载体 | 容量上限 | 存放内容 | 约束规则 |
| :--- | :--- | :--- | :--- | :--- |
| **Node 1** | 本地工作站 / 实验室集群（`.gitignore`） | 10–100 GB+ | 上游全量 Raw Lake（`data_lake/`）、模型权重缓存（`models/`）、受 IRB/DUA 约束的院内私有队列 | 永不提交至 Git；仓内代码禁止硬编码个人绝对路径 |
| **Node 2** | GitHub 本仓库 | `< 35 MB`（`db/` 总计） | `contracts/`、`registry/`、`docs/`、`etl/`、`interfaces/`、`skills/`、`scripts/`、编译版 `tcm_ai_hub.sqlite` 与轻量化 L0 肠癌核心包 | 每次发版前必须通过 `bash scripts/verify.sh` 全量校验 |
| **Node 3** | HuggingFace Datasets（如 `RenDeHuang/Open-CRC-TCM`） | 300 GB+ 免费不限流 | 扩展版全模态肠癌 Parquet（舌象图像、转录组/菌群矩阵、大体积 SFT 肠癌子集） | 注册表 `acquisition.mirror_url` 必须同时给出 `hf-mirror.com` 国内镜像命令 |
| **Node 4** | ScienceDB + Zenodo | 单版本 ≤ 50 GB 免费 | 冻结发布包（`.tar.zst`/`.zip`），用于期刊同行评审（*Scientific Data*）与课题结题验收 | 自动获取永久 **DOI** 与 **CSTR**，回填至 `hub-manifest.json` 与 `CITATION.cff` |

## 2. 标准发版流程（SemVer）

1. **SSOT 变更与数据校验**：更新 `registry/`、`contracts/` 或 `db/packs/` 后，重新生成 `MANIFEST.sha256` 及 `registry/data_dictionaries/*.json`。
2. **全量编译与确定性门禁**：运行 `bash scripts/verify.sh`，确保编译产物 `db/tcm_ai_hub.sqlite`、`db/catalog_tcm.jsonl` 与 `docs/generated/*.md` 零漂移、零路径泄漏、CLI & MCP 烟测全绿。
3. **版本对齐**：同步升级 `hub-manifest.json`、`CITATION.cff` 与 `docs/status.md` 中的版本号及发布里程碑。
4. **Git Tag 与多端同步**：
   - 推送 GitHub Tag（如 `v3.0.0`）并撰写 Release Notes（列明新增数据集、修复陷阱与 SHA-256 摘要）；
   - 如涉及大体积多模态子集，同步推送至 HuggingFace Datasets 并验证 `HF_ENDPOINT=https://hf-mirror.com` 可拉取；
   - 里程碑版本打包上传 Zenodo 与 ScienceDB，锁定 DOI/CSTR 并归档记录。
