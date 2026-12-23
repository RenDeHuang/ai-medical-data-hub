# 结直肠癌及中医临床 EHR、指南与访问门槛分级总表

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

| 专病层级 | 质检 | ID | 名称 | 域 | 规模与内容 | 门槛 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | `guide-gbt-16751` | **GB/T 16751 中医临床诊疗术语国家标准（病/证/治法 + 仓内肠癌口语映射）** | `guidelines-standards` | GB/T 16751.1/2/3 国家标准官方入口 + 仓内 68 条肠癌口语四诊标准映射表 | 标准目录开放查验；仓内映射表 CC BY 4.0 直读 | CC BY 4.0（仓内映射表）；国标原文见国家标准全文公开系统 | [直达](../db/ontology/symptom_mapping_gbt.tsv) |
| `L0-CRC-Core` | 🟢 AI-Ready | `guide-ctcae-v5-crc` | **NCI CTCAE v5.0 结直肠癌核心化疗毒副反应分级标准（仓内已物化）** | `guidelines-standards` | 6 类肠癌核心化疗毒副反应 × 24 条官方 CTCAE v5.0 分级判定标准 + NCIt/MedDRA 编码 | 开放（仓内直读 / US NCI 公共领域） | Public Domain (US NCI) | [直达](../db/ontology/ctcae_v5_oncology.tsv) |
| `L0-CRC-Core` | 🟢 AI-Ready | `tcm-crc-ai` | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `crc-oncology` | 292 例肠癌住院病案 + 5 例名家肠癌医案 + 345 条肠癌多轮问诊 + 41 条古籍病证条文 + 150 题肠癌医考与处方安全评测集 + 3,642 篇 PubMed 分类题录 + 727 条 IF>=10 问题 + CTCAE/证候/口语本体 | 开放（仓内直读） | 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| `L0-CRC-Core` | 🟢 AI-Ready | `dongyuan` | **DongYuan 东垣中西医结合脾胃病诊疗框架** | `crc-oncology` | 面向脾胃/消化系统疾病的中西医双模型知识推理数据与代码 | 开放 | 未标注 | [入口](https://github.com/DYJG-research/DongYuan) |
| `L0-CRC-Core` | 🟢 AI-Ready | `gmrepo-v3` | **GMrepo v3 人类肠道宏基因组结直肠癌专页** | `crc-oncology` | 全库 118,965 样本；提供 MeSH: D015179（结直肠肿瘤）专属菌群标志物页面与可编程 REST API | 开放 | CC BY-NC | [入口](https://gmrepo.humangut.info/phenotypes/D015179/909656) |
| `L0-CRC-Core` | 🟢 AI-Ready | `itcm` | **ITCM 整合中医药药效转录组平台** | `crc-oncology` | 25,857 方剂 + 496 个中药活性成分的 1,488 条统一 RNA-seq 扰动转录谱（支持 CMap/GSEA 逆向匹配肠癌差异基因） | 开放 | 学术使用 | [入口](http://itcm.biotcm.net/) |
| `L0-CRC-Core` | 🟢 AI-Ready | `sciencedb-v1` | **ScienceDB 中医证候指数评定量表 V1** | `crc-oncology` | 中医证候量化评定量表数据（元数据含结直肠肿瘤应用场景） | 开放 | 见 ScienceDB | [入口](https://www.scidb.cn/en/detail?dataSetId=e26b47dcf53242689e511de2a037544c) |
| `L0-CRC-Core` | 🟢 AI-Ready | `sciencedb` | **ScienceDB 中西医结合结直肠癌预后因果分析代码集** | `crc-oncology` | 吉林省中西医结合医院肛肠/肿瘤团队 COADREAD 遗传因果与预后分析配套数据代码 | 开放 | 见 ScienceDB | [入口](https://doi.org/10.57760/sciencedb.0140t) |
| `L0-CRC-Core` | 🟢 AI-Ready | `symmap-2-0-umls` | **SymMap 2.0（症状–UMLS 肠癌映射）** | `crc-oncology` | 1,717 中医症状 ↔ 961 西医 UMLS 症状（可锚定 UMLS: C0009402 结直肠肿瘤反查草药与靶点） | 开放 | 学术使用 | [入口](http://www.symmap.org/download/) |
| `L0-CRC-Core` | 🟢 AI-Ready | `tcmio` | **TCMIO 中医药免疫肿瘤学数据库** | `crc-oncology` | 400 个肿瘤免疫靶点（PD-1/PD-L1/VEGF/STAT3/EGFR 等）、1,493 首方剂、618 味中药、16,437 个成分、15.7 万配体–靶点互作 | 开放 | 学术使用 | [入口](http://tcmio.xielab.net/) |
| `L0-CRC-Core` | 🟢 AI-Ready | `gutmgene-v2-0` | **gutMGene v2.0 肠道菌群与代谢物靶基因库** | `crc-oncology` | 4,860 条文献因果/相关关联 + 2,476,040 条人类与小鼠代谢重构关联 | 开放 | CC BY-NC 4.0 | [入口](http://bio-computing.hrbmu.edu.cn/gutmgene) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `guide-caca-crc` | **CACA《中国肿瘤整合诊治指南（结直肠癌 / 中西医整合）》官方索引** | `guidelines-standards` | 中国抗癌协会结直肠癌整合诊治与中西医结合康复指南官方索引 | 学会官方门户（不托管版权全文） | Copyrighted — Official Metadata Index Only | [入口](http://www.caca.org.cn/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `guide-csco-crc` | **CSCO《结直肠癌诊疗指南》官方索引与分子分型锚点** | `guidelines-standards` | 中国临床肿瘤学会（CSCO）年度更新结直肠癌分级推荐诊疗指南索引 | 官方出版物（不托管版权 PDF） | Copyrighted — Official Metadata Index Only | [入口](https://www.csco.org.cn/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `cancerhsp-v1-3` | **CancerHSP v1.3 抗癌中药系统药理学库** | `crc-oncology` | 2,439 味抗癌中药、3,575 个抗癌成分（含 9 项 ADME 参数）、832 个靶蛋白、492 种肿瘤细胞系（含 HCT116/HT-29/SW480/LoVo 等结肠癌细胞系）活性数据 | 开放 | 学术使用 | [入口](https://old.tcmsp-e.com/CancerHSP.php) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `evi-bert-rct` | **Evi-BERT 中医临床 RCT 证据抽取语料** | `crc-oncology` | 覆盖结直肠癌、中风等 11 个国家中医药优势病种共 24,244 条中文 RCT 证据标注与 113 条抽取规则 | 附表开放 / 全量联系作者 | CC BY（论文） | [入口](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2024.1454945/full) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `herb-2-0` | **HERB 2.0 本草组鉴（肿瘤检索）** | `crc-oncology` | 6,892 中药、44,595 成分、6,743 方剂、8,558 临床试验（可按 Colorectal Neoplasms / DisGeNET 过滤） | 开放 | 学术使用 | [入口](http://herb.ac.cn/v2) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `masi` | **MASI 菌群–活性物质互作库** | `crc-oncology` | 806 种微生物、119 种草药活性物质、11,215 条物质↔菌群↔疾病互作记录 | 开放 | 学术使用 | [入口](https://www.aiddlab.com/MASI/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `microbetcm` | **MicrobeTCM 中医药微生物组数据库** | `crc-oncology` | 171 种疾病（含结直肠疾病）、725 种微生物、1,468 首方剂、1,032 味中药、35 组针灸处方对菌群调控记录 | 开放 | 学术使用 | [入口](https://www.microbetcm.com) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `guide-nccn-crc` | **NCCN Colorectal Cancer Clinical Practice Guidelines 官方索引** | `guidelines-standards` | NCCN 结肠癌与直肠癌临床实践指南（国际金标准）官方入口 | 免费注册账号官方下载（禁止再分发） | NCCN Proprietary — Official Portal Index Only | [入口](https://www.nccn.org/guidelines/category_1) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `npact` | **NPACT 植物源抗癌化合物活性靶点库** | `crc-oncology` | 1,574 个经实验验证的植物抗癌化合物（含结肠癌等细胞系 IC50/EC50/GI50 与体内外活性） | 开放 | 学术使用 | [入口](http://crdd.osdd.net/raghava/npact/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `cctcm` | **ccTCM 肿瘤相关中药定量成分库** | `crc-oncology` | 273 味抗肿瘤药材、1,449 个定量化学成分与癌症信号通路关联 | 开放 | 学术使用 | [入口](http://www.cctcm.org.cn) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `guide-cacm-crc-tcm` | **中华中医药学会 / 中国中西医结合学会 结直肠癌诊疗指南与专家共识（官方元数据索引）** | `guidelines-standards` | 中华中医药学会与中西医结合学会结直肠癌中医指南、团体标准与专家共识权威索引 | 学会官方发布 / 期刊数据库合规获取（不托管版权全文） | Copyrighted — Metadata & Official Index Only | [入口](https://www.cacm.org.cn/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `guide-nhc-crc` | **国家卫生健康委员会《中国结直肠癌诊疗规范》官方与 PubMed 索引** | `guidelines-standards` | 国家卫健委最新版《中国结直肠癌诊疗规范》官方与英文精简版 PubMed 索引 | 国家卫健委公开发布 / PubMed 检索 | Official Government Protocol — Metadata Index Only | [入口](https://pubmed.ncbi.nlm.nih.gov/?term=Chinese+Protocol+of+Diagnosis+and+Treatment+of+Colorectal+Cancer) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `sun-et-al` | **结直肠癌多中心前瞻性舌象诊断队列（Sun et al.）** | `crc-oncology` | 多中心前瞻性结直肠癌临床舌象机器学习队列（*IEEE JBHI* 2026） | 需联系作者 DUA | 受控申请 | [入口](https://pubmed.ncbi.nlm.nih.gov/40601462/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | `pmc-ncbi-nlm-nih-gov-articles-pmc10623286` | **结直肠癌术前中医证候–肠道菌群配对队列** | `crc-oncology` | 109 例排除手术/化疗干扰的初治结直肠癌患者中医证型与粪便菌群测序研究 | 需核查文末数据声明/申请 | 学术 | [入口](https://pmc.ncbi.nlm.nih.gov/articles/PMC10623286/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `guide-equator-ai` | **EQUATOR 医学 AI 研究报告与偏倚评估规范套件（TRIPOD+AI / CONSORT-AI / SPIRIT-AI / PROBAST）** | `guidelines-standards` | TRIPOD+AI（预测模型）、CONSORT-AI（AI 临床试验）、SPIRIT-AI（试验方案）、PROBAST（偏倚评估）权威核查表入口 | 完全开放（Checklist 免费下载） | Open Access Reporting Checklists | [入口](https://www.equator-network.org/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `tcm-diagcommit` | **TCM-DiagCommit 循证辨证决策智能体基准** | `benchmarks-exam` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | 开放 | CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `tcm-prescription-recommendation` | **TCM-Prescription-Recommendation** | `formulas` | 基于教材的「症状–疾病–处方」集 | 开放 | 未标注 | [入口](https://github.com/lin-haust/TCM-Prescription-Recommendation) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `tcm-sd` | **TCM-SD 辨证数据集** | `syndrome-ontology` | 54,152 条真实病历、148 证 | 开放 | CC BY-NC-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=139034) |
| `L1-CRC-Adjacent` | 🟡 Raw-Open | `tcm-symptom-ner` | **TCM-Symptom-NER 中医医案结构化摘要集** | `clinical-ehr` | 2,107 份医案全文与人工字段级摘要（TCM-Symptom-NER 仓，含 main/second/tongue/pulse/chinese/western） | 开放 | Academic-Open (GitHub alexislintw/TCM-Symptom-NER) | [入口](https://github.com/alexislintw) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `tcm4nsclc` | **TCM4NSCLC 非小细胞肺癌长程门诊医案集** | `clinical-ehr` | 3,790 例名医结构化纵向门诊肿瘤病案（含汤剂+中成药任务及 10 类 NER 标注） | 开放（Zenodo 直下） | 见 Zenodo（*Sci Data* 2026） | [入口](https://doi.org/10.5281/zenodo.18870277) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `tcmeval-pa` | **TCMEval-PA 中药处方审核评测集** | `benchmarks-exam` | 328 道处方安全与配伍禁忌审核题（单选 297 + 多选 31）+ 5 个评测 Notebook | 开放 | CC BY 4.0 | [入口](https://figshare.com/articles/dataset/TCMEval-PA/29651261) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `tcmnsclc` | **TCMNSCLC 肺癌真实世界辨证医案** | `clinical-ehr` | 全标注肺癌辨证/治法/汤药/中成药推理集 | 开放 | 未标注 | [入口](https://hf-mirror.com/datasets/zhangxinxin0428/TCMNSCLC) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | `tcm-emr-text-mining-lung` | **TCM_EMR_text_mining_lung** | `clinical-ehr` | 中医电子病历文本挖掘（肺） | 开放 | 未标注 | [入口](https://github.com/zihuitang/TCM_EMR_text_mining_lung) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | `tcm-lung` | **TCM-Lung 肺系病案编码集** | `clinical-ehr` | 一附院 14,948 条，公开 4,484 条编码 | 部分需邮件申请 | 研究使用 | [入口](https://github.com/2020MEAI/PresRecST) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | `tcm-tbosd-qlu-nlp` | **TCM-TBOSD / QLU-NLP 中医辨证辨病与处方生成病历集** | `clinical-ehr` | 1,500 条医院脱敏住院病历（四诊/病史/体查/10 证型/4 病种/381 味中药处方） | 签承诺书申请（天池） | CC BY 4.0（CCL 2025 评测论文） | [入口](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `cblue` | **CBLUE** | `clinical-ehr` | 中文生物医学 NLU 总榜 | 开放 | 未标注 | [入口](https://github.com/CBLUEbenchmark/CBLUE) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `cmb` | **CMB 中文综合医学评测** | `clinical-ehr` | CMB-Exam 约 28 万题 + CMB-Clin 病案 | 开放 | 未标注 | [入口](https://github.com/FreedomIntelligence/CMB) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `cmexam` | **CMExam** | `clinical-ehr` | 约 6.8 万执业医师考题 | 开放 | 未标注 | [入口](https://github.com/williamliujl/CMExam) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | `cmekg` | **CMeKG** | `clinical-ehr` | 中文医学知识图谱 | 开放 | 未标注 | [入口](https://github.com/king-yyf/CMeKG_tools) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `chimed-qilin-med` | **ChiMed 中文医疗多阶段语料（Qilin-Med）** | `clinical-ehr` | 约 3 GB 中文医疗 CPT / SFT / DPO 多阶段训练数据 | 开放 | 未标注 | [入口](https://huggingface.co/datasets/williamliu/ChiMed) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `chinese-medical-dialogue-data` | **Chinese-medical-dialogue-data** | `clinical-ehr` | 中文医疗对话（多科室） | 开放 | 未标注 | [入口](https://github.com/Toyhom/Chinese-medical-dialogue-data) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `disc-med-sft` | **DISC-Med-SFT** | `clinical-ehr` | 约 47 万医疗对话 SFT | 开放 | 未标注 | [入口](https://hf-mirror.com/datasets/Flmc/DISC-Med-SFT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `huatuo-26m` | **Huatuo-26M** | `clinical-ehr` | 约 2600 万中文医疗 QA（含中医） | 开放 | 未标注 | [入口](https://github.com/FreedomIntelligence/Huatuo-26M) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `imcs-21` | **IMCS-21** | `clinical-ehr` | 约 4116 场儿科问诊+标注 | 开放 | 未标注 | [入口](https://github.com/lemuria-wchen/imcs21) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `knapsack-kampo` | **KNApSAcK KAMPO 汉方库** | `east-asia` | 约 1581 处方 / 278 生药，可下载 | 开放 | 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `med-shicheng` | **Med-Shicheng 师承** | `masters-cases` | 5 位国医大师经验，7 类任务 | 开放 | 未标注 | [入口](https://github.com/NJUCM-BJUCM-TCM-AI/Med-Shicheng) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `promptcblue` | **PromptCBLUE** | `clinical-ehr` | CBLUE 16 任务指令化 | 开放 | 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `tcm-pd-ptm` | **TCM-PD / PTM 方剂–症状推荐集** | `formulas` | 原始 98,334 方 / 预处理 33,765 方（症状–中药 ID） | 开放 | CKCEST 版权，仅研究 | [入口](https://github.com/yao8839836/PTM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `tcmpr` | **TCMPR 处方推荐集** | `formulas` | 症状–处方数据集 + 代码 | 开放 | 未标注 | [入口](https://github.com/xdong97/TCMPR) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `cmedqa2` | **cMedQA2** | `clinical-ehr` | 约 10.8 万问 / 20 万答 | 开放 | 研究用 | [入口](https://github.com/zhangsheng93/cMedQA2) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `itcm-datasets` | **iTCM-Datasets** | `clinical-ehr` | GBIC 项目采集的中医数据集 | 开放 | 未标注 | [入口](https://github.com/cap-ntu/iTCM-Datasets) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `toemr` | **toemr 中医骨科电子病历数据集** | `clinical-ehr` | 中医骨科 EMR | 开放 | 未标注 | [入口](https://github.com/Nicolepingz/toemr) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `webmedqa` | **webMedQA** | `clinical-ehr` | 约 6.3 万在线问诊问 | 开放 | 未标注 | [入口](https://github.com/hejunqing/webMedQA) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `sft-pretrain` | **传统中医学 SFT/Pretrain 集** | `nlp-llm-kg` | 医案/典籍/百科约 1GB | 开放 | 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `github-com-renhuai123-nihai-renji-corpus` | **倪海厦《人纪》语料** | `masters-cases` | 名医讲解结构化 | 开放 | 未标注 | [入口](https://github.com/Renhuai123/nihai-renji-corpus) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | `github-com-lihan1206-rzz-minglaozhongyichuanchen` | **名老中医传承创新管理平台** | `masters-cases` | 结构化记录医案/处方/学术思想 | 开放 | 未标注 | [入口](https://github.com/lihan1206/rzz_minglaozhongyichuanchengchuangxin) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | `2025-2026` | **赵汉青门诊中医处方数据集（2025–2026）** | `formulas` | 335 张真实门诊处方、5,951 条药味级记录（122 患者 / 438 味药 / 90 病种 / 101 证型） | 开放（Zenodo） | CC BY 4.0 | [入口](https://doi.org/10.5281/zenodo.21973162) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | `kampodb` | **KampoDB 汉方数据库** | `east-asia` | 汉方处方 | 开放 | 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | `meddialog` | **MedDialog 中英医疗对话** | `clinical-ehr` | 中文约 110 万场医患对话 | 注册（gated） | 需同意 HF 条款 | [入口](https://hf-mirror.com/datasets/medical_dialog（gated) |
