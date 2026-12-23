# 中医（TCM）开源 AI 数据与知识库总览

> 面向 **大模型预训练（CPT）、指令与问诊微调（SFT）、知识图谱与网络药理检索（RAG-KG）、四诊多模态（VLM）、临床辨证处方智能体（Agent-EHR）与基准评测（Eval）** 的全网中医药公开数据目录。
> - **按 AI 任务选型视图**：直接查阅根目录自动生成的 [`../AI_TASKS_INDEX.md`](../AI_TASKS_INDEX.md) 或使用 `python3 interfaces/cli.py search --task <TASK>`。
> - **首发开箱即用专病包**：结直肠癌中西医结合开源 AI 数据包已直接托管于 [`../packs/tcm-crc/`](../../db/packs/crc-tcm/)（克隆即读，含 292 例脱敏住院病案、148 证候词表、1,027 证候定义、3,642 篇 PubMed 分类证据表与 CTCAE v5.0 映射）。

## 分册导航（按中医学科与模态）

- 🌟 [`crc_oncology.md`](crc_oncology.md) — **结直肠癌（CRC）与肿瘤中医专题数据及多模态对齐专册（新增）**
- [`herb_targets.md`](herb_targets.md) — 中药成分–靶点–疾病与肠道菌群互作库（网络药理学核心）
- [`formulas.md`](formulas.md) — 方剂 / 门诊真实处方 / 君臣佐使配伍库
- [`classics.md`](classics.md) — 古籍数字化 / 经典全文语料
- [`syndrome.md`](syndrome.md) — 证候 / 辨证论治库 / ICD-11 TM1 国际本体
- [`metabolism_tox.md`](metabolism_tox.md) — 入血成分 / 代谢组 / 毒性 / 药代库
- [`acupuncture.md`](acupuncture.md) — 针灸适应症 / 腧穴问答 / 动作视频库
- [`ehr_cases.md`](ehr_cases.md) — 中西医结合临床电子病历（EHR）与专科医案集
- [`pharmacopoeia.md`](pharmacopoeia.md) — 中成药 / 药典 / 监管标准库
- [`tongue_pulse.md`](tongue_pulse.md) — 舌诊 / 脉诊 / 面诊 / 药材多模态图像与视频集
- [`nlp.md`](nlp.md) — 大模型预训练语料 / 指令微调 / NER / 知识图谱
- [`masters_cases.md`](masters_cases.md) — 名老中医医案 / 国医大师师承语料
- [`benchmarks.md`](benchmarks.md) — 中医大模型综合评测基准 / 执业医考题库（含人类中医师基线）
- [`east_asia.md`](east_asia.md) — 东亚传统医学对照库（日本汉方 Kampo / 韩国韩医）
- [`offline.md`](offline.md) — 已下线 / 仅空壳避坑清单与找回镜像说明
- [`index.md`](index.md) — 综合数据库注册中心与持续追踪线索源

## 一句话工程选型（2026-12 最新实测）

- **继续预训练（CPT）**：`ShizhenGPT-Pretrain`（3,256 本书 + 5B 网页图文，Apache-2.0）+ `classical-tcm-canon`（115 部经典）+ `TCM-Ancient-Books`（700 项）
- **指令与多轮问诊（SFT）**：`Baize V3`（15.7 万精校 QA）+ `CMtMedQA`（7 万多轮问诊）+ `ShizhenGPT-SFT`（31 万多模态）+ `SylvanL-TCM-SFT`（1.28 万国标术语方药）
- **网络药理与菌群靶点（RAG-KG）**：`HERB 2.0` + `SymMap 2.0` + `NPASS 3.0`（20.4 万天然产物全量可下）+ `BATMAN-TCM 2.0` + `DCABM-TCM`（带 REST API）+ `CancerHSP v1.3`（抗癌中药）+ `TCMIO` + `MicrobeTCM` + `gutMGene v2.0`
- **真实病案与临床 Agent（Agent-EHR）**：[`db/packs/crc-tcm`](../../db/packs/crc-tcm/)（结直肠癌 292 例住院病案+CTCAE+四诊映射）+ `TCM-SD`（5.4 万病历）+ `TCM4NSCLC`（3,790 例肺癌纵向门诊）+ `TCM-TBOSD / QLU-NLP`（1,500 例带处方住院病历）+ `TCM-DiagCommit`（循证追问决策）
- **四诊多模态视觉（VLM）**：`TMC-Tongue`（6,719 张病理标注舌象）+ `ScienceDB 上中医多标签舌象 v4` + `TCM-Ladder`（2.92 万题+药材图+视频）+ `TCM-Vision-Benchmark`（7,204 题）
- **论文对比评测（Eval）**：`LingLanMedBench`（2.56 万题，CC BY 4.0）+ `TechTCM/TCMQA`（3.8 万题，带 102 名执业中医师 62.10% 基线）+ `TCM-BEST4SDT`（600 题）+ `TCMEval-SDT / TCMEval-PA`（*Scientific Data* 2025 双基准）+ `MTCMB`（7,100 条）
