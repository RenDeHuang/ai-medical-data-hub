# 中医临床 EHR 病案与访问门槛分级总表

> 纯中医及结直肠癌专病临床病历、真实处方与分档获取速查表（由 `etl/compile_db.py` 自动生成）。

## 一、中医临床 EHR / 真实世界医案与处方专表

| 质检 | 数据集名称 | 专科域 | 真实规模与字段内容 | 获取门槛 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `crc-oncology` | 292 例真实脱敏肠癌住院病历 + 148 证候词表 + 1,027 证候定义 + 3,642 篇 PubMed 肠癌中医分类语料 + 727 条 IF≥10 科学问题 + CTCAE v5.0 化疗毒性表 + 68 条口语四诊映射 | 开放（仓内直读） | 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| 🟢 AI-Ready | **CBLUE** | `clinical-ehr` | 中文生物医学 NLU 总榜 | 开放 | 未标注 | [入口](https://github.com/CBLUEbenchmark/CBLUE) |
| 🟢 AI-Ready | **CMB 中文综合医学评测** | `clinical-ehr` | CMB-Exam 约 28 万题 + CMB-Clin 病案 | 开放 | 未标注 | [入口](https://github.com/FreedomIntelligence/CMB) |
| 🟢 AI-Ready | **CMExam** | `clinical-ehr` | 约 6.8 万执业医师考题 | 开放 | 未标注 | [入口](https://github.com/williamliujl/CMExam) |
| 🟡 Raw-Open | **CMeKG** | `clinical-ehr` | 中文医学知识图谱 | 开放 | 未标注 | [入口](https://github.com/king-yyf/CMeKG_tools) |
| 🟢 AI-Ready | **ChiMed 中文医疗多阶段语料（Qilin-Med）** | `clinical-ehr` | 约 3 GB 中文医疗 CPT / SFT / DPO 多阶段训练数据 | 开放 | 未标注 | [入口](https://huggingface.co/datasets/williamliu/ChiMed) |
| 🟢 AI-Ready | **Chinese-medical-dialogue-data** | `clinical-ehr` | 中文医疗对话（多科室） | 开放 | 未标注 | [入口](https://github.com/Toyhom/Chinese-medical-dialogue-data) |
| 🟢 AI-Ready | **DISC-Med-SFT** | `clinical-ehr` | 约 47 万医疗对话 SFT | 开放 | 未标注 | [入口](https://hf-mirror.com/datasets/Flmc/DISC-Med-SFT) |
| 🟢 AI-Ready | **DongYuan 东垣中西医结合脾胃病诊疗框架** | `crc-oncology` | 面向脾胃/消化系统疾病的中西医双模型知识推理数据与代码 | 开放 | 未标注 | [入口](https://github.com/DYJG-research/DongYuan) |
| 🟢 AI-Ready | **GMrepo v3 人类肠道宏基因组结直肠癌专页** | `crc-oncology` | 全库 118,965 样本；提供 MeSH: D015179（结直肠肿瘤）专属菌群标志物页面与可编程 REST API | 开放 | CC BY-NC | [入口](https://gmrepo.humangut.info/phenotypes/D015179/909656) |
| 🟢 AI-Ready | **Huatuo-26M** | `clinical-ehr` | 约 2600 万中文医疗 QA（含中医） | 开放 | 未标注 | [入口](https://github.com/FreedomIntelligence/Huatuo-26M) |
| 🟢 AI-Ready | **IMCS-21** | `clinical-ehr` | 约 4116 场儿科问诊+标注 | 开放 | 未标注 | [入口](https://github.com/lemuria-wchen/imcs21) |
| 🟢 AI-Ready | **ITCM 整合中医药药效转录组平台** | `crc-oncology` | 25,857 方剂 + 496 个中药活性成分的 1,488 条统一 RNA-seq 扰动转录谱（支持 CMap/GSEA 逆向匹配肠癌差异基因） | 开放 | 学术使用 | [入口](http://itcm.biotcm.net/) |
| 🟢 AI-Ready | **KNApSAcK KAMPO 汉方库** | `east-asia` | 约 1581 处方 / 278 生药，可下载 | 开放 | 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| 🟢 AI-Ready | **Med-Shicheng 师承** | `masters-cases` | 5 位国医大师经验，7 类任务 | 开放 | 未标注 | [入口](https://github.com/NJUCM-BJUCM-TCM-AI/Med-Shicheng) |
| 🟢 AI-Ready | **PromptCBLUE** | `clinical-ehr` | CBLUE 16 任务指令化 | 开放 | 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| 🟢 AI-Ready | **ScienceDB 中医证候指数评定量表 V1** | `crc-oncology` | 中医证候量化评定量表数据（元数据含结直肠肿瘤应用场景） | 开放 | 见 ScienceDB | [入口](https://www.scidb.cn/en/detail?dataSetId=e26b47dcf53242689e511de2a037544c) |
| 🟢 AI-Ready | **ScienceDB 中西医结合结直肠癌预后因果分析代码集** | `crc-oncology` | 吉林省中西医结合医院肛肠/肿瘤团队 COADREAD 遗传因果与预后分析配套数据代码 | 开放 | 见 ScienceDB | [入口](https://doi.org/10.57760/sciencedb.0140t) |
| 🟢 AI-Ready | **SymMap 2.0（症状–UMLS 肠癌映射）** | `crc-oncology` | 1,717 中医症状 ↔ 961 西医 UMLS 症状（可锚定 UMLS: C0009402 结直肠肿瘤反查草药与靶点） | 开放 | 学术使用 | [入口](http://www.symmap.org/download/) |
| 🟢 AI-Ready | **TCM-DiagCommit 循证辨证决策智能体基准** | `benchmarks-exam` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | 开放 | CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| 🟢 AI-Ready | **TCM-PD / PTM 方剂–症状推荐集** | `formulas` | 原始 98,334 方 / 预处理 33,765 方（症状–中药 ID） | 开放 | CKCEST 版权，仅研究 | [入口](https://github.com/yao8839836/PTM) |
| 🟢 AI-Ready | **TCM-Prescription-Recommendation** | `formulas` | 基于教材的「症状–疾病–处方」集 | 开放 | 未标注 | [入口](https://github.com/lin-haust/TCM-Prescription-Recommendation) |
| 🟢 AI-Ready | **TCM-SD 辨证数据集** | `syndrome-ontology` | 54,152 条真实病历、148 证 | 开放 | CC BY-NC-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=139034) |
| 🟡 Raw-Open | **TCM-Symptom-NER 中医医案结构化摘要集** | `clinical-ehr` | 2,107 份医案全文与人工字段级摘要（TCM-Symptom-NER 仓，含 main/second/tongue/pulse/chinese/western） | 开放 | 未标注 | [入口](https://github.com/alexislintw) |
| 🟢 AI-Ready | **TCM4NSCLC 非小细胞肺癌长程门诊医案集** | `clinical-ehr` | 3,790 例名医结构化纵向门诊肿瘤病案（含汤剂+中成药任务及 10 类 NER 标注） | 开放（Zenodo 直下） | 见 Zenodo（*Sci Data* 2026） | [入口](https://doi.org/10.5281/zenodo.18870277) |
| 🟢 AI-Ready | **TCMEval-PA 中药处方审核评测集** | `benchmarks-exam` | 328 道处方安全与配伍禁忌审核题（单选 297 + 多选 31）+ 5 个评测 Notebook | 开放 | CC BY 4.0 | [入口](https://figshare.com/articles/dataset/TCMEval-PA/29651261) |
| 🟢 AI-Ready | **TCMIO 中医药免疫肿瘤学数据库** | `crc-oncology` | 400 个肿瘤免疫靶点（PD-1/PD-L1/VEGF/STAT3/EGFR 等）、1,493 首方剂、618 味中药、16,437 个成分、15.7 万配体–靶点互作 | 开放 | 学术使用 | [入口](http://tcmio.xielab.net/) |
| 🟢 AI-Ready | **TCMNSCLC 肺癌真实世界辨证医案** | `clinical-ehr` | 全标注肺癌辨证/治法/汤药/中成药推理集 | 开放 | 未标注 | [入口](https://hf-mirror.com/datasets/zhangxinxin0428/TCMNSCLC) |
| 🟢 AI-Ready | **TCMPR 处方推荐集** | `formulas` | 症状–处方数据集 + 代码 | 开放 | 未标注 | [入口](https://github.com/xdong97/TCMPR) |
| 🟢 AI-Ready | **TCM_EMR_text_mining_lung** | `clinical-ehr` | 中医电子病历文本挖掘（肺） | 开放 | 未标注 | [入口](https://github.com/zihuitang/TCM_EMR_text_mining_lung) |
| 🟢 AI-Ready | **cMedQA2** | `clinical-ehr` | 约 10.8 万问 / 20 万答 | 开放 | 研究用 | [入口](https://github.com/zhangsheng93/cMedQA2) |
| 🟢 AI-Ready | **gutMGene v2.0 肠道菌群与代谢物靶基因库** | `crc-oncology` | 4,860 条文献因果/相关关联 + 2,476,040 条人类与小鼠代谢重构关联 | 开放 | CC BY-NC 4.0 | [入口](http://bio-computing.hrbmu.edu.cn/gutmgene) |
| 🟢 AI-Ready | **iTCM-Datasets** | `clinical-ehr` | GBIC 项目采集的中医数据集 | 开放 | 未标注 | [入口](https://github.com/cap-ntu/iTCM-Datasets) |
| 🟢 AI-Ready | **toemr 中医骨科电子病历数据集** | `clinical-ehr` | 中医骨科 EMR | 开放 | 未标注 | [入口](https://github.com/Nicolepingz/toemr) |
| 🟢 AI-Ready | **webMedQA** | `clinical-ehr` | 约 6.3 万在线问诊问 | 开放 | 未标注 | [入口](https://github.com/hejunqing/webMedQA) |
| 🟢 AI-Ready | **传统中医学 SFT/Pretrain 集** | `nlp-llm-kg` | 医案/典籍/百科约 1GB | 开放 | 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| 🟢 AI-Ready | **倪海厦《人纪》语料** | `masters-cases` | 名医讲解结构化 | 开放 | 未标注 | [入口](https://github.com/Renhuai123/nihai-renji-corpus) |
| 🟢 AI-Ready | **名老中医传承创新管理平台** | `masters-cases` | 结构化记录医案/处方/学术思想 | 开放 | 未标注 | [入口](https://github.com/lihan1206/rzz_minglaozhongyichuanchengchuangxin) |
| 🟡 Raw-Open | **赵汉青门诊中医处方数据集（2025–2026）** | `formulas` | 335 张真实门诊处方、5,951 条药味级记录（122 患者 / 438 味药 / 90 病种 / 101 证型） | 开放（Zenodo） | CC BY 4.0 | [入口](https://doi.org/10.5281/zenodo.21973162) |
| 🔵 Web/API/DUA | **CancerHSP v1.3 抗癌中药系统药理学库** | `crc-oncology` | 2,439 味抗癌中药、3,575 个抗癌成分（含 9 项 ADME 参数）、832 个靶蛋白、492 种肿瘤细胞系（含 HCT116/HT-29/SW480/LoVo 等结肠癌细胞系）活性数据 | 开放 | 学术使用 | [入口](https://old.tcmsp-e.com/CancerHSP.php) |
| 🔵 Web/API/DUA | **Evi-BERT 中医临床 RCT 证据抽取语料** | `crc-oncology` | 覆盖结直肠癌、中风等 11 个国家中医药优势病种共 24,244 条中文 RCT 证据标注与 113 条抽取规则 | 附表开放 / 全量联系作者 | CC BY（论文） | [入口](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2024.1454945/full) |
| 🔵 Web/API/DUA | **HERB 2.0 本草组鉴（肿瘤检索）** | `crc-oncology` | 6,892 中药、44,595 成分、6,743 方剂、8,558 临床试验（可按 Colorectal Neoplasms / DisGeNET 过滤） | 开放 | 学术使用 | [入口](http://herb.ac.cn/v2) |
| 🔵 Web/API/DUA | **KampoDB 汉方数据库** | `east-asia` | 汉方处方 | 开放 | 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| 🔵 Web/API/DUA | **MASI 菌群–活性物质互作库** | `crc-oncology` | 806 种微生物、119 种草药活性物质、11,215 条物质↔菌群↔疾病互作记录 | 开放 | 学术使用 | [入口](https://www.aiddlab.com/MASI/) |
| 🔵 Web/API/DUA | **MedDialog 中英医疗对话** | `clinical-ehr` | 中文约 110 万场医患对话 | 注册（gated） | 需同意 HF 条款 | [入口](https://hf-mirror.com/datasets/medical_dialog（gated) |
| 🔵 Web/API/DUA | **MicrobeTCM 中医药微生物组数据库** | `crc-oncology` | 171 种疾病（含结直肠疾病）、725 种微生物、1,468 首方剂、1,032 味中药、35 组针灸处方对菌群调控记录 | 开放 | 学术使用 | [入口](https://www.microbetcm.com) |
| 🔵 Web/API/DUA | **NPACT 植物源抗癌化合物活性靶点库** | `crc-oncology` | 1,574 个经实验验证的植物抗癌化合物（含结肠癌等细胞系 IC50/EC50/GI50 与体内外活性） | 开放 | 学术使用 | [入口](http://crdd.osdd.net/raghava/npact/) |
| 🔵 Web/API/DUA | **TCM-Lung 肺系病案编码集** | `clinical-ehr` | 一附院 14,948 条，公开 4,484 条编码 | 部分需邮件申请 | 研究使用 | [入口](https://github.com/2020MEAI/PresRecST) |
| 🔵 Web/API/DUA | **TCM-TBOSD / QLU-NLP 中医辨证辨病与处方生成病历集** | `clinical-ehr` | 1,500 条医院脱敏住院病历（四诊/病史/体查/10 证型/4 病种/381 味中药处方） | 签承诺书申请（天池） | CC BY 4.0（CCL 2025 评测论文） | [入口](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation) |
| 🔵 Web/API/DUA | **ccTCM 肿瘤相关中药定量成分库** | `crc-oncology` | 273 味抗肿瘤药材、1,449 个定量化学成分与癌症信号通路关联 | 开放 | 学术使用 | [入口](http://www.cctcm.org.cn) |
| 🔵 Web/API/DUA | **结直肠癌多中心前瞻性舌象诊断队列（Sun et al.）** | `crc-oncology` | 多中心前瞻性结直肠癌临床舌象机器学习队列（*IEEE JBHI* 2026） | 需联系作者 DUA | 受控申请 | [入口](https://pubmed.ncbi.nlm.nih.gov/40601462/) |
| 🔵 Web/API/DUA | **结直肠癌术前中医证候–肠道菌群配对队列** | `crc-oncology` | 109 例排除手术/化疗干扰的初治结直肠癌患者中医证型与粪便菌群测序研究 | 需核查文末数据声明/申请 | 学术 | [入口](https://pmc.ncbi.nlm.nih.gov/articles/PMC10623286/) |
