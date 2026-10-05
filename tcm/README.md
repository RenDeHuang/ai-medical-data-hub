# 中医（TCM）公开数据资源

> 中医**没有成体系的公开 EHR**。能拿到的主要是：古籍/方剂/文献库 + 中药成分-靶点库 + 少量证候/舌脉小样本数据集。
> 全部 URL 于 2026-10-05 实测。

## 分册
- [`herb_targets.md`](herb_targets.md) — 中药成分–靶点–疾病库（网络药理学核心）
- [`formulas.md`](formulas.md) — 方剂 / 处方库
- [`classics.md`](classics.md) — 古籍数字化 / 经典全文
- [`syndrome.md`](syndrome.md) — 证候 / 辨证库
- [`metabolism_tox.md`](metabolism_tox.md) — 代谢组 / 毒性 / 药代
- [`acupuncture.md`](acupuncture.md) — 针灸 / 腧穴
- [`ehr_cases.md`](ehr_cases.md) — 中西医结合临床数据 / EHR / 病案
- [`pharmacopoeia.md`](pharmacopoeia.md) — 中成药 / 药典 / 监管
- [`tongue_pulse.md`](tongue_pulse.md) — 舌诊 / 脉诊 / 面诊 图像与多模态
- [`nlp.md`](nlp.md) — NLP 语料 / 指令 / 知识图谱
- [`masters_cases.md`](masters_cases.md) — 名老中医医案 / 传承库
- [`benchmarks.md`](benchmarks.md) — 中医评测基准 / 考试集
- [`east_asia.md`](east_asia.md) — 东亚传统医学对照（韩医 / 汉方）
- [`offline.md`](offline.md) — 已下线 / 不可达资源（避坑）
- [`index.md`](index.md) — 综合索引（含权威线索源）

## 一句话选型
- 网络药理学：TCMSP 2.3 + HERB 2.0 + SymMap 2.0 + ETCM 2.0 + BATMAN-TCM 2.0 + TCMBank
- 成分/代谢/毒性：DCABM-TCM + TCMToxDB + GPGD
- 方剂推荐：PTM/TCM-PD、TCMPR、PresRecST
- 四诊图像：TMC-Tongue（舌）、TCM-Vision-Benchmark、TCM-Ladder；脉/面诊缺公开库
- NLP/LLM：Huatuo-26M-Lite + Baize V3 + TCM-Ancient-Books + classical-tcm-canon + CMtMedQA
- 辨证/证候：TCM-SD（54k 病历）+ TCMEval-SDT
- 知识图谱：灵枢 tcmkg.com + OpenTCM + ChatMed KG
- 持续跟踪：Awesome-TCM-LLM（自带维护状态）+ NGDC Database Commons API
