# 贡献与 Git/PR 留痕指南 (`CONTRIBUTING.md`)

本仓库为**中医结直肠癌专属 AI 数据库（TCM-CRC AI Data Hub v3.0）**。**所有变更必须留痕**：严禁绕过审计门禁直接向 `main` 强推未经校验的改动，必须遵循 **分支开发 → 确定性门禁 → 原子提交 → Pull Request 留痕合并** 的完整流程。

## 1. 标准 Git & PR 留痕流程

1. **新建语义分支**（禁止在 `main` 上裸改推送）：
   ```bash
   git checkout -b feat/<phase-or-topic>   # 或 data/<dataset-id>, fix/<issue>, docs/<topic>
   ```
2. **仅修改上游 SSOT**：
   - 修改 `contracts/*.json`、`registry/catalog_tcm_crc.jsonl`、`registry/data_dictionaries/*.json`、`registry/known_traps.json`、`db/packs/`、`etl/`、`interfaces/`、`skills/` 或 `docs/` 非生成文档；
   - **严禁手改** `db/tcm_ai_hub.sqlite`、`db/catalog_tcm.jsonl`、`docs/generated/*.md`、`docs/AI_TASKS_INDEX.md`、`docs/DATA_TAXONOMY.md`。
3. **运行零 Token 确定性审计门禁（必过）**：
   ```bash
   bash scripts/verify.sh
   ```
   确认 6/6 门禁全部通过（编译、SHA-256、字典行数哈希、治理文件完整性、隐私与版权 PDF 防泄漏扫描、CLI & 11 工具 MCP 烟测）。
4. **原子提交并推送分支，提交 Pull Request**：
   - 提交信息遵循 Conventional Commits（如 `feat(v3.0): ...` / `data(crc-core): ...` / `docs(sop): ...`）；
   - 按 [`.github/pull_request_template.md`](.github/pull_request_template.md) 填写变更摘要并贴上 `bash scripts/verify.sh` 实测输出，等待 GitHub Actions `deterministic-audit` 全绿后再合入 `main`。

## 2. 新增数据源、开源模型或指南（遵循 `SOP-01` & `SOP-04`）

1. 在 [`registry/catalog_tcm_crc.jsonl`](registry/catalog_tcm_crc.jsonl) 中添加符合 [`contracts/dataset_contract.schema.json`](contracts/dataset_contract.schema.json) 的四段式契约（`acquisition`、`inventory`、`research_utility`、`structure`）。
2. 如属仓内物化 L0 数据包（`db/packs/crc-tcm/`，总预算 `<35 MB`，UTF-8 LF），必须同步更新 `MANIFEST.sha256`、`LICENSE_DATA.md` 并在 `registry/data_dictionaries/` 新增精确字段字典。
3. 严禁提交未脱敏病历、医院私有队列、本机绝对路径或受版权保护的指南/教材/论文 PDF 全文；详见 [`SECURITY.md`](SECURITY.md) 与 [`docs/sops/SOP-04_COMPLIANCE_AND_PRIVACY.md`](docs/sops/SOP-04_COMPLIANCE_AND_PRIVACY.md)。
