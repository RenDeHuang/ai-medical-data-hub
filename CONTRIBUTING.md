# 贡献指南 (Contributing to AI-Native TCM Data Hub)

本仓库专注于收集**所有服务于 AI 的中医药公开数据集与数据库**（训练语料、临床 EHR、医考评测、古籍全文、方药靶点、四诊多模态），并以**结直肠癌（CRC）中医专病数据**作为标杆专病包。

## 1. 新增中医数据源（`db/catalog_tcm.jsonl`）

1. **必须实测 URL 可达**：可运行 `bash etl/check_urls.sh` 或使用 `python3 etl/harvest_radar.py --use-hf-mirror` 自动发现候选库。
2. 在 `db/catalog_tcm.jsonl` 追加一行符合 [`schemas/catalog_entry.schema.json`](schemas/catalog_entry.schema.json) 的记录，随后编译同步 SQLite 全文库与 `docs/` 视图：
   ```bash
   python3 etl/compile_db.py
   python3 interfaces/cli.py verify
   ```

## 2. 专病开源数据包规范（`db/packs/<pack-name>/`）

1. 仓内直接托管的专病数据包须为无乱码 `UTF-8`（LF 换行）`.jsonl` / `.tsv` / `.json`，单包小于 20 MB。
2. 严禁上传未脱敏患者隐私、医院内部未公开队列或签署了保密协议（DUA）的受控数据；必须在包内附 `LICENSE_DATA.md` 与 `MANIFEST.sha256`。
