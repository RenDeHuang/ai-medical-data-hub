# SOP-01: 数据、模型与指南入库及质检排雷规程 (Data Intake & QA)

> **适用角色**：仓库维护者、数据工程师、执行数据扩充任务的 AI Agent  
> **关联契约**：`contracts/domain_descriptor.json`、`contracts/dataset_contract.schema.json`、`registry/known_traps.json`

## 1. 准入原则（先过 3 条红线）

任何拟收录至 [`registry/catalog_tcm_crc.jsonl`](../../registry/catalog_tcm_crc.jsonl) 的资源，入库前必须通过以下核查：
1. **领域相关性**：必须归属 `L0-CRC-Core`（直接结直肠癌）、`L1-CRC-Adjacent`（肿瘤/四诊/药理菌群/临床 AI 规范）或 `L2-TCM-Foundation`（泛中医训练语料、开源模型、古籍、考试与本体）。无关泛西医全科库直接拒收。
2. **版权与隐私红线**：严禁入仓未脱敏病历、医院私有未发表队列、CSCO/NCCN/CACM 等受版权保护的 PDF 全文或付费微信导流空壳仓（详见 `SOP-04`）。
3. **来源可核验**：必须有真实可访问的官方 URL、DOI、CSTR、HuggingFace Repo ID 或 GitHub 仓地址；若经实测失效或仅含 Demo，须标为 `Tier-D-BrokenOrDemo` 并写入 `registry/known_traps.json`。

## 2. 标准入库 5 步流

### Step 1：资源定级与支柱归类
- 判定 `crc_tier`：`L0-CRC-Core` / `L1-CRC-Adjacent` / `L2-TCM-Foundation`。
- 判定 `resource_pillar`：`clinical-datasets` / `training-and-models` / `classics-and-knowledge` / `guidelines-and-standards` / `exams-and-benchmarks` / `pharmacology-and-omics`。
- 判定 `hosting_tier`：`<35 MB` 且许可证兼容的 L0 肠癌核心数据可物化至 `Tier-A-InRepo`；公开可拉取的大文件定为 `Tier-B-OpenDownload`；网页门户/API/DUA/版权指南索引定为 `Tier-C-WebOrDUA`；已失效或仅 Demo 定为 `Tier-D-BrokenOrDemo`。

### Step 2：补齐四段式机器契约（缺一不可）
在 `registry/catalog_tcm_crc.jsonl` 新增或更新记录时，必须完整填写：
1. **`acquisition`**：`method`、`primary_url`、`mirror_url`（HF 优先配 `hf-mirror.com`）、可直接复制执行的 `download_cmd`、`auth_required`、`license`、`crc_extraction_rule`（若是泛中医集，写明如何按 `ICD-10 C18–C20` / `MeSH D015179` / `肠蕈·锁肛痔·脏毒` 抽取肠癌子集）。
2. **`inventory`**：`scale_summary`、`modality`、`materialized_in_repo`、`limitations`（诚实写明缺失维度，如无随访 OS、无剂量）。
3. **`research_utility`**：`ai_tasks`、`crc_research_tracks`、`recommended_for`、`not_suitable_for`。
4. **`structure`**：`format`、`schema_ref`、`dictionary_ref`（仓内物化表必填）、`primary_key`、`join_keys`、`known_trap_ids`。

### Step 3：肠癌漏斗清洗与物化（仅限 Tier-A 仓内核心包）
- 原始大文件须留在本地 `.gitignore` 的 `data_lake/` 中清洗。
- 抽取规则遵循三层肠癌漏斗：
  - **L1 核心词**：结直肠癌/结肠癌/直肠癌/大肠癌/乙状结肠癌/肛管癌、`ICD C18–C20`、`MeSH D015179`、`UMLS C0009402`、中医古籍异名（`肠蕈`/`肠覃`/`锁肛痔`/`脏毒`/`盘肛痈`）及 12 株肠癌细胞系。
  - **L2 围治疗期语境**：奥沙利铂神经毒性、伊立替康腹泻、卡培他滨手足综合征、LARS 等须与肠癌/肿瘤上下文共现。
  - **L3 实体归一化**：证候对齐 `db/ontology/syndrome_vocab_148.txt` 与 `syndromes_1027.jsonl`，毒性对齐 `ctcae_v5_oncology.tsv`，口语对齐 `symptom_mapping_gbt.tsv`。
- 物化文件统一使用 UTF-8、LF 换行，写入 `db/packs/crc-tcm/`，同步更新 `MANIFEST.sha256`、`LICENSE_DATA.md` 并在 `registry/data_dictionaries/` 生成精确数据字典（含真实行数、字段说明、主键、连接键、SHA-256 与 1 条真实样例行）。

### Step 4：排雷登记（假开源 / 脏数据 / 防泄漏）
凡在实测中发现以下任一情况，必须登记至 [`registry/known_traps.json`](../../registry/known_traps.json) 并在对应条目的 `structure.known_trap_ids` 关联：
- 论文宣称大规模但公开仓仅含极少量 Demo（如 `TCMBench`）；
- 存在非标准 JSON/CSV 格式损坏或字段颠倒（如 `TCM-Symptom-NER`）；
- 同名仓库空壳混淆或 GitHub 仅代码数据在 Zenodo；
- 存在同患者多条记录需按 `user_id` 分组防数据泄漏（如 `TCM-SD-CRC-292`）。

### Step 5：编译与确定性门禁验收
```bash
bash scripts/verify.sh
```
严禁手改 `docs/generated/*.md`、`docs/AI_TASKS_INDEX.md`、`docs/DATA_TAXONOMY.md` 或 `db/tcm_ai_hub.sqlite`；必须全部由 `etl/compile_db.py` 单向编译产出并通过 `verify.sh` 全部 6 项门禁。
