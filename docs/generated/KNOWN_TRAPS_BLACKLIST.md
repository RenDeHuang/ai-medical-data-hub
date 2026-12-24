# 已知假开源、脏数据、防泄漏与合规排雷清单（共 14 条）

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

| 编号 | 级别 | 类别 | 关联资源 ID | 问题说明 | 规避与修复方案 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TRAP-001` | `high` | `data_leakage_and_missing_outcomes` | `tcm-crc-ai` | TCM-SD-CRC-292 存在 292 条记录对应 290 名患者，且不含处方剂量与生存随访 | 划分训练/验证/测试集必须按 user_id 分组（GroupKFold / GroupShuffleSplit）防止跨折信息泄漏；涉及处方剂量或生存分析须明确声明缺口并引入合规扩展队列。 |
| `TRAP-002` | `critical` | `demo_only_fake_open` | `tcmbench` | TCMBench 公开仓库仅释放极少量 Demo 样本，非完整评测集 | 切勿将 TCMBench 公开仓作为正式评测基线；改用 LingLanMedBench (25,620 题 CC BY 4.0)、TechTCM/TCMQA (3.8 万题+执业中医师 62.1% 人类基线) 或 MTCMB。 |
| `TRAP-003` | `high` | `dirty_schema_and_field_swap` | `tcm-symptom-ner` | TCM-Symptom-NER 存在伪 JSON 分隔符与舌脉字段反置错误 | 严禁直接解析原始 CSV；先通过 etl/pull_and_clean.py 清洗并检查输出的 quality_flags 字段。 |
| `TRAP-004` | `high` | `repo_name_collision_empty_shell` | `opentcm-kg, opentcm` | 同名 OpenTCM 仓库混淆陷阱（空壳代码仓 vs 真实知识图谱仓） | 检索古籍知识图谱数据时固定使用 id='opentcm' (OpenTCM01/OpenTCM)，不要拉取 XY1123-TCM/OpenTCM。 |
| `TRAP-005` | `medium` | `github_code_only_data_on_zenodo` | `2025-2026` | 赵汉青门诊中医处方数据集 GitHub 仅含代码，数据本体在 Zenodo | 直接按 acquisition.primary_url 指向的 Zenodo DOI 下载原始 CSV 数据包。 |
| `TRAP-006` | `medium` | `hf_viewer_shard_schema_mismatch` | `tcmchat-dataset-600k` | TCMChat-600k 存在 HuggingFace Viewer 分片 Schema 冲突 | 使用 huggingface-cli download 拉取原始文件后逐分片统一映射至 schemas/sft_messages.schema.json。 |
| `TRAP-007` | `high` | `domain_outage_and_mirror_routing` | `tcmsp-tcmsp-2-3, cancerhsp-v1-3, herb-2-0` | 传统中药药理平台存在主域名失效或访问波动（TCMSP / HERB） | CancerHSP 固定走 https://old.tcmsp-e.com/CancerHSP.php；HERB 2.0 可备选官方 IP 入口 http://47.92.70.12 或优先与 NPASS 3.0 / SymMap 2.0 交叉验证。 |
| `TRAP-008` | `critical` | `copyright_and_license_red_line` | `guide-cacm-crc-tcm, guide-csco-crc, guide-caca-crc, guide-nccn-crc, guide-nhc-crc` | 权威临床诊疗指南 PDF 全文受版权保护，严禁提交至公开 Git 仓库 | 研究团队需通过官方平台合法获取原文并在本地 .gitignore 私有知识库构建向量索引，严禁将 PDF/教材切片推送至 GitHub。 |
| `TRAP-009` | `medium` | `offline_or_degraded_portals` | `etm-db, tm-mc, hit-2-0, him, p450r, cemtdd, unihan-com-cn` | 已实测失效或空壳的传统中医药网页库（Tier-D 黑名单） | 制定课题数据方案时自动跳过 Tier-D-BrokenOrDemo 条目，优先选用 CancerHSP v1.3、TCMIO、ITCM、HERB 2.0、SymMap 2.0、NPASS 3.0 等核验可达替代库。 |
| `TRAP-010` | `high` | `benchmark_contamination_guard` | `tcm-crc-ai, techtcm-tcmqa, linglanmedbench, mtcmb, fu-tcm-fu-tcm` | 大模型微调与评测混用污染风险 | 遵循 SOP-02 与 research_playbooks.json，训练语料仅从 CPT/SFT 目录与 train 分片抽取，评测集严格只读隔离。 |
| `TRAP-011` | `medium` | `dead_link_404` | `github-com-renhuai123-nihai-renji-corpus` | nihai-renji-corpus 原始代码仓已返回 HTTP 404（删除或转私有） | 已降级隔离至 Tier-D-BrokenOrDemo；古籍与中医临证语料请改用仓内已物化的 crc_classics_rag.jsonl（MCM 81 部古医籍精洗）或 ShizhenGPT 开源预训练语料。 |
| `TRAP-012` | `medium` | `dead_server_timeout` | `npact` | NPACT 早期植物抗癌化合物库旧服务器长期 HTTP 502 / 连接超时 | 已降级隔离至 Tier-D-BrokenOrDemo；结直肠癌抗癌植化素与细胞系 IC50 活性请直接查询仓内已物化的 crc_pharmacology_kg.tsv（整合 CancerHSP v1.3 641 条肠癌细胞系实测活性 + SymMap 2.0 + TCMIO）或 NPASS 3.0。 |
| `TRAP-013` | `high` | `clinical_dosage_and_route_safety` | `tcm-crc-ai, tcmeval-pa, guide-cacm-crc-tcm` | OIPN 外洗熏洗方与内服汤剂的乌附/细辛给药途径混淆及先煎安全红线 | 构建围化疗随访或处方推荐 Agent 时，必须将 route（oral 内服 vs topical_wash 外洗）设为强类型分离字段，并接入 crc_exam_bench 中 eval_track='crc_prescription_safety_pa'（47 条肿瘤/有毒中药安全规则）做输出前硬拦截。 |
| `TRAP-014` | `medium` | `microbiome_batch_and_confounding` | `gmrepo-v3, gutmgene-v2-0, microbetcm, tcm-crc-ai` | 结直肠癌肠道菌群跨库整合时 16S 扩增子与宏基因组 WGS 测序深度及围术期抗生素混杂 | 跨队列建模须分层标注测序模态（16S vs WGS），剔除采样前 4 周内抗生素暴露样本，在机制图谱（crc_microbiome_kg）中优先采用具备 ≥2 篇独立 PMID 及代谢物（丁酸盐/次级胆汁酸）功能验证的互作边。 |
