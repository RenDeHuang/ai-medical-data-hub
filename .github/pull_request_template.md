## Summary / 变更摘要

- **阶段 / Milestone**: <!-- Phase 1 (SSOT/SOP/Whitepaper) | Phase 2 (Core Pack Materialization) | Phase 3 (Storage/DOI Release) | Maintenance -->
- **变更类型**: <!-- feat | fix | data | docs | chore -->
- **关联 SSOT / 契约 / SOP**: <!-- e.g. contracts/dataset_contract.schema.json, registry/catalog_tcm_crc.jsonl, docs/sops/SOP-01 -->

## What Changed / 具体改动

- [ ] SSOT 契约或注册表变更（`contracts/` / `registry/`）
- [ ] 仓内数据包或数据字典变更（`db/packs/` / `registry/data_dictionaries/`）
- [ ] 编译、CLI、MCP 或验证脚本变更（`etl/` / `interfaces/` / `scripts/`）
- [ ] 治理文档、SOP、Skill 或白皮书变更（`docs/` / `skills/` / `AGENTS.md`）

## Deterministic Verification Evidence / 确定性审计留痕

- [ ] 已运行 `bash scripts/verify.sh` 且 **6/6 门禁全绿通过**
- [ ] 未手动编辑 `docs/generated/*.md` 或 `db/tcm_ai_hub.sqlite`（全部由 `etl/compile_db.py` 编译生成）
- [ ] 已核验零患者 PII、零医院私有队列、零个人绝对路径、零受版权保护 PDF 全文
- [ ] 已核验代码（MIT）与数据上游许可证（`CC BY-NC-SA 4.0` / `CC BY 4.0` / `Public Domain`）严格隔离

```text
# 粘贴 bash scripts/verify.sh 实测输出摘要
```
