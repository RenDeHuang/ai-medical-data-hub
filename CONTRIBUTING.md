# 贡献指南 (Contributing to AI Medical & TCM Data Hub)

欢迎补充新的中医药与中西医公开数据集、数据库或清洗转换脚本。本仓库是以 `db/` 为单一事实源（SSOT）的 **AI 原生数据库**，请遵循以下提交流程：

## 1. 新增数据源（`db/catalog_tcm.jsonl` 或 `db/catalog_western.jsonl`）

1. **必须实测 URL 可达**（切勿凭记忆填写）：可运行 `bash etl/check_urls.sh` 或利用 `python3 etl/harvest_radar.py` 辅助核验。
2. 在 `db/catalog_tcm.jsonl`（中医/中西医结合）或 `db/catalog_western.jsonl`（西医/通用基准）追加一行符合 [`schemas/catalog_entry.schema.json`](schemas/catalog_entry.schema.json) 的 JSON 记录，必须包含：
   - `id`、`medical_system`、`name`、`primary_url`
   - `domain`（专科域）、`data_type`（9 类标准物理类型之一）、`ai_tasks`（`CPT` / `SFT` / `RAG-KG` / `Agent-EHR` / `VLM` / `Eval`）
   - `hosting_tier`（`Tier-A-InRepo` .. `Tier-D-BrokenOrDemo`）、`quality_badge`、`scale`、`modality`、`access`、`license`
3. 若同步更新了 `docs/tcm/*.md` 或 `docs/western/*.md` 分册说明，请运行编译与校验命令同步 `db/tcm_ai_hub.sqlite` 及派生总表：
   ```bash
   python3 etl/compile_db.py
   python3 interfaces/cli.py verify
   ```

## 2. 新增专病开源数据包（`db/packs/<pack-name>/`）

1. 仓内直接托管的专病包体量应控制在 **20 MB 以内**，统一采用无 BOM `UTF-8`（LF 换行）的 `.jsonl` / `.tsv` / `.json` 格式。
2. **严禁包含未脱敏患者隐私或受控 DUA 数据**；必须提供独立的 `LICENSE_DATA.md` 标明各子表上游开源协议与原论文引用，并生成 `MANIFEST.sha256`。
