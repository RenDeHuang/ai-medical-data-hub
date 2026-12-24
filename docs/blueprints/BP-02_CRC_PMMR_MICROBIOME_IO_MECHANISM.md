# BP-02 · 实战课题数据蓝图：pMMR/MSS 型结直肠癌“健脾化湿清热”方药调控肠道菌群（具核梭杆菌 / 丁酸盐）增敏 PD-1 免疫微环境多组学机制

> **生成依据**：按 [`docs/sops/SOP-02_CRC_TOPIC_ANALYSIS.md`](../sops/SOP-02_CRC_TOPIC_ANALYSIS.md) 与 `interfaces/foundry_adapter.py --study-id crc-pmmr-microbiome-io` 实跑产出（基于仓库 `v3.2.1` 实测 SQLite 表）。

## 1. 课题拆解与可行性评级

- **科学背景**：约 85% 结直肠癌为 `pMMR/MSS` 冷肿瘤，单用 PD-1/PD-L1 抑制剂响应率低（见 `crc_guideline_anchors#crc_guide_biomarker_01`）。
- **核心检验假设**：健脾化湿清热代表经方（葛根芩连汤、参苓白术散、四君子汤）及核心单体（小檗碱、黄芩苷、姜黄素）通过抑制促癌具核梭杆菌（*Fusobacterium nucleatum*）、富集产丁酸盐有益菌并重塑 `PDCD1 / CD274 / STAT3 / CTNNB1` 通路，改善 `pMMR/MSS` 肿瘤免疫微环境。
- **可行性评级**：**高（仓内已直接物化 19,651 条药理图谱与 114 条多文献菌群图谱，无需手工爬网即可完成候选复方–单体–靶点–菌群四层网络构建）**。

## 2. 仓内已物化多组学图谱实测基线

- **免疫与肠癌驱动核心靶点边（`crc_pharmacology_kg`）**：针对 `PDCD1, CD274, CTLA4, STAT3, CTNNB1, PTGS2` 六大免疫/炎症核心靶点已物化 **3,191 条**化合物–靶点调控三元组，并包含 **641 条** `HCT116 / HT-29 / SW480 / LoVo / Caco-2 / CT26 / MC38` 等肠癌细胞系实测 `IC50` 活性记录。
- **具核梭杆菌与丁酸盐实证边（`crc_microbiome_kg`）**：针对 *Fusobacterium nucleatum* 与 `Butyrate` 已物化 **10 条**带精确 `PMID/DOI` 多研究聚合证据的三元组。
- **云端全量扩展网络（`Open-CRC-TCM` Parquet）**：`etl/export_hf_dataset.py` 导出的 `extended_omics_network` 子集额外提供 **68,599 条**全量 SymMap v2.0 `SMDE07348` 与 TCMIO 免疫矩阵关系供图神经网络（GNN）预训练。

## 3. 可复现跨表 SQL 与 Foundry 对接命令

```bash
# 一键导出供 med-autoscience 消费的多组学课题证据包（自动剔除 Tier-D 死链 npact）
python3 interfaces/foundry_adapter.py \
  --topic "pMMR MSS 结直肠癌 健脾化湿复方 肠道菌群 具核梭杆菌 丁酸盐 PD-1 免疫微环境" \
  --study-id bp02-crc-pmmr-microbiome-io --json

# 跨表检索调控具核梭杆菌或丁酸盐的中药复方/单体及 PMID 实证
python3 interfaces/cli.py sql "SELECT head, relation, tail, evidence FROM crc_microbiome_kg WHERE head LIKE '%Gegen%' OR tail LIKE '%Fusobacterium%' OR tail LIKE '%Butyrate%' LIMIT 12"

# 跨表检索同时作用于 PDCD1/CD274/STAT3 免疫靶点的活性分子与来源中药
python3 interfaces/cli.py sql "SELECT p1.head AS herb, p1.tail AS compound, p2.tail AS io_target, p2.evidence FROM crc_pharmacology_kg p1 JOIN crc_pharmacology_kg p2 ON p1.tail = p2.head WHERE p1.head_type='Herb' AND p2.tail IN ('PDCD1','CD274','STAT3') LIMIT 15"
```

## 4. 实战反哺排雷与湿实验验证护栏

- **`TRAP-012`（自动隔离死链 `npact`）**：Phase 4 已升级 `match-topic` 与 `foundry_adapter.py` 自动过滤 `Tier-D-BrokenOrDemo` 失效库，改由仓内 `CancerHSP + SymMap 2.0 + TCMIO` 实测表直供。
- **`TRAP-014`（Phase 4 实战新增：16S vs 宏基因组 WGS 批次与抗生素混杂）**：外部验证队列（`GMrepo v3 D015179`）须按测序模态分层并剔除采样前 4 周抗生素暴露样本；网络药理候选分子必须叠加 `ITCM`（1,488 条中药 RNA-seq 扰动谱）与同源小鼠模型（`MC38` / `CT26` `pMMR`-like 荷瘤小鼠 + 抗 PD-1 联用）湿实验验证。
