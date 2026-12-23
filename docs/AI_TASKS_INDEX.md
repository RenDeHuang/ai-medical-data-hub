# 中医与中西医 AI 数据集任务选型总表 (AI-Task Dataset Router)

> 本视图由 `python3 etl/compile_db.py` 从 [`../db/catalog_tcm.jsonl`](../db/catalog_tcm.jsonl)（**176** 项中医资源）与 [`../db/catalog_western.jsonl`](../db/catalog_western.jsonl)（**302** 项西医配对资源）自动编译生成。

| AI 服务任务 | 中医资源数 | 西医配对数 | 合计 | 中医首选开箱即用推荐 |
| :--- | ---: | ---: | ---: | :--- |
| **1. 继续预训练语料** (`CPT`) | 19 | 41 | **60** | `ShizhenGPT-Pretrain` (3256本书+5B网页图文)、`BAAI IndustryCorpus2 中医药`、`classical-tcm-canon` (115部) |
| **2. 指令微调与多轮问诊** (`SFT`) | 31 | 9 | **40** | `Baize-TCM V3` (15.7万QA)、`CMtMedQA` (7万多轮问诊)、`ShizhenGPT-SFT` (31万多模态)、`SylvanL-TCM-SFT` |
| **3. 知识图谱与检索增强** (`RAG-KG`) | 91 | 107 | **198** | `HERB 2.0`、`SymMap 2.0`、`NPASS 3.0`、`CancerHSP v1.3`、`DCABM-TCM` (API)、`TCMM` (344万关系)、`db/ontology/` |
| **4. 临床辨证处方智能体与真实病案** (`Agent-EHR`) | 53 | 99 | **152** | [`db/packs/crc-tcm`](../db/packs/crc-tcm/) (结直肠癌292例病案+循证表)、`TCM-SD` (5.4万病历)、`TCM4NSCLC` (3790例肺癌)、`TCM-DiagCommit` |
| **5. 四诊多模态视觉与生理信号** (`VLM`) | 21 | 119 | **140** | `TMC-Tongue` (6719张舌象)、`ScienceDB 上中医多标签舌象 v4`、`Acu361` (361穴位3D坐标)、`TCM-Ladder` |
| **6. 评测基准与人类医师对齐** (`Eval`) | 35 | 103 | **138** | `LingLanMedBench` (2.56万题)、`TechTCM/TCMQA` (3.8万题+102名中医师62.1%基线)、`Fu_TCM`、`TCMEval-SDT/PA`、`TCM-BEST4SDT` |

## 1. 继续预训练语料 (Continual Pretraining / CPT) — 中医与中西医结合资源（19 项）

> 面向基座大模型领域知识注入：中医古籍典籍全文、教材百科、生物医学文献与图文交错预训练流

| 质检 | 数据集 / 数据库 | 数据类型 (`data_type`) | 规模与内容 | 门槛 / 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | **700 项中医药古籍文本** | `Unstructured-Text-Corpus` | 近 700 项古籍文本语料 | 开放 / 未标注 | [入口](https://github.com/xiaopangxia/TCM-Ancient-Books) |
| 🟢 AI-Ready | **GMrepo v3 人类肠道宏基因组结直肠癌专页** | `Pharmacology-Omics-Relational` | 全库 118,965 样本；提供 MeSH: D015179（结直肠肿瘤）专属菌群标志物页面与可编程 REST API | 开放 / CC BY-NC | [入口](https://gmrepo.humangut.info/phenotypes/D015179/909656) |
| 🟢 AI-Ready | **OpenTCM 妇科古籍知识图谱** | `Knowledge-Graph-Triples` | 约 4.8 万实体 / 15.2 万关系 | 开放 / 未标注 | [入口](https://github.com/OpenTCM01/OpenTCM) |
| 🟢 AI-Ready | **PanckooAI/TCM_Datasets** | `Unstructured-Text-Corpus` | 中医书籍文献高质量文本 | 开放 / 未标注 | [入口](https://github.com/PanckooAI/TCM_Datasets) |
| 🟢 AI-Ready | **ShizhenGPT 时珍大模型多模态预训练语料** | `Multimodal-Vision-Signal` | 3,256 本中医书籍（~0.5B tokens）+ >5B tokens 网页语料 + 约 135 万张图文交错与合成视觉预训练图 | 开放 / Apache-2.0 | [入口](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) |
| 🟢 AI-Ready | **TCM NER 数据集（伤寒/温病/金匮）** | `Unstructured-Text-Corpus` | 中医古籍 NER 语料 | 开放 / 未标注 | [入口](https://github.com/Lowryyyy/-) |
| 🟢 AI-Ready | **TCMPG 2.0 中药植物基因组数据库** | `Pharmacology-Omics-Relational` | 414 种药用植物基因组（含染色体级组装）并关联 11 大中药成分库 | 开放 / 学术使用 | [入口](http://cbcb.cdutcm.edu.cn/TCMPG2/) |
| 🟢 AI-Ready | **中医经典全文语料（115 部）** | `Unstructured-Text-Corpus` | 内经/难经/伤寒/金匮/温病等经典全文 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/wangekxy/classical-tcm-canon) |
| 🟢 AI-Ready | **传统中医学 SFT/Pretrain 集** | `Structured-Clinical-EHR-Cohort` | 医案/典籍/百科约 1GB | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| 🟢 AI-Ready | **智源 BAAI IndustryCorpus2 中医药预训练语料** | `Unstructured-Text-Corpus` | 智源研究院行业高质量清洗语料 2.0「中医药」垂直子集（HF 下载 3,380+） | 开放 / 见 BAAI 卡 | [入口](https://huggingface.co/datasets/BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine) |
| 🔵 Web/API/DUA | **GPGD 全球药典基因组库** | `Pharmacology-Omics-Relational` | 药典物种基因组 | 开放 / 未标注 | [入口](http://www.gpgenome.com/) |
| 🔵 Web/API/DUA | **中医古籍知识库** | `Unstructured-Text-Corpus` | 中医古籍数字化 | 开放 / 未标注 | [入口](http://www.zygj.net/) |
| 🔵 Web/API/DUA | **中国哲学书电子化计划 ctext** | `Multimodal-Vision-Signal` | 古籍全文（含中医经典） | 开放 / 混合 | [入口](https://ctext.org/zh) |
| 🔵 Web/API/DUA | **书格 Shuge** | `Multimodal-Vision-Signal` | 高清古籍影像（含中医典籍） | 开放 / 多为公有领域 | [入口](https://www.shuge.org/) |
| 🔵 Web/API/DUA | **古籍方剂核心数据集 V1.0（中国中医科学院）** | `Ontology-Terminology-Standard` | 双人核验的标准化古籍方剂与病案核心记录 | 注册申请（国家人口健康科学数据中心） / PHDA 协议 | [入口](https://www.ncmi.cn/phda/dataDetails.do?id=CSTR:17970.11.A008X.202601.4.V1.0&language=en) |
| 🔵 Web/API/DUA | **爱如生 · 中国基本古籍库** | `Unstructured-Text-Corpus` | 大规模古籍全文库（商业） | 付费/机构 / 商业 | [入口](http://www.er07.com/) |
| 🔵 Web/API/DUA | **结直肠癌多中心前瞻性舌象诊断队列（Sun et al.）** | `Multimodal-Vision-Signal` | 多中心前瞻性结直肠癌临床舌象机器学习队列（*IEEE JBHI* 2026） | 需联系作者 DUA / 受控申请 | [入口](https://pubmed.ncbi.nlm.nih.gov/40601462/) |
| 🔴 Demo/Offline | **OpenTCM 古籍溯源应用仓（注意与妇科 KG 同名区分）** | `Knowledge-Graph-Triples` | 古籍检索溯源工程框架（预期本地 160k_index.jsonl） | 开放 / 未标注 | [入口](https://github.com/XY1123-TCM/OpenTCM) |
| 🔴 Demo/Offline | **书同文 · 中华医典** | `Unstructured-Text-Corpus` | 书同文古籍数字化（中华医典为其产品） | 付费/机构 / 商业 | [入口](http://www.unihan.com.cn/) |

## 2. 指令微调与多轮问诊 (Instruction Tuning & Dialogue / SFT) — 中医与中西医结合资源（31 项）

> 面向临床追问与思维链对齐：单轮知识问答、真实医患多轮问诊、名老中医辨证推理链指令集

| 质检 | 数据集 / 数据库 | 数据类型 (`data_type`) | 规模与内容 | 门槛 / 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例真实脱敏肠癌住院病历 + 148 证候词表 + 1,027 证候定义 + 3,642 篇 PubMed 肠癌中医分类语料 + 727 条 IF≥10 科学问题 + CTCAE v5.0 化疗毒性表 + 68 条口语四诊映射 | 开放（仓内直读） / 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| 🟢 AI-Ready | **Baize 白泽中医药语料库 V3** | `Instruction-Dialogue-SFT` | 约 15.7 万中医 QA | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) |
| 🟢 AI-Ready | **CME-AQA 针灸推拿动作质量评估数据集** | `Multimodal-Vision-Signal` | 针灸/推拿各 61 名受试者第一+第三人称同步视频 | 开放 / 见仓库 | [入口](https://researchdata.durham.ac.uk/collections/r1jm214p229) |
| 🟢 AI-Ready | **CMtMedQA（仲景）** | `Instruction-Dialogue-SFT` | 约 7 万条真实多轮医患对话 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/Suprit/CMtMedQA) |
| 🟢 AI-Ready | **ChatMed KG** | `Knowledge-Graph-Triples` | 中医知识图谱 | 开放 / 未标注 | [入口](https://github.com/ywjawmw/TCM_KG) |
| 🟢 AI-Ready | **ChatMed_Consult_Dataset** | `Instruction-Dialogue-SFT` | 50w+ 在线问诊+回复 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/michaelwzhu/ChatMed_Consult_Dataset) |
| 🟢 AI-Ready | **ChiMed 中文医疗多阶段语料（Qilin-Med）** | `Instruction-Dialogue-SFT` | 约 3 GB 中文医疗 CPT / SFT / DPO 多阶段训练数据 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/williamliu/ChiMed) |
| 🟢 AI-Ready | **Chinese-medical-dialogue-data** | `Instruction-Dialogue-SFT` | 中文医疗对话（多科室） | 开放 / 未标注 | [入口](https://github.com/Toyhom/Chinese-medical-dialogue-data) |
| 🟢 AI-Ready | **DISC-Med-SFT** | `Instruction-Dialogue-SFT` | 约 47 万医疗对话 SFT | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/Flmc/DISC-Med-SFT) |
| 🟢 AI-Ready | **HWTCM-SFT-v1 中医微调数据集** | `Instruction-Dialogue-SFT` | 魔搭社区托管的中医监督微调对话/指令数据 | 国内直连 / 未标注 | [入口](https://www.modelscope.cn/datasets/huangxp/hwtcm-sft-v1) |
| 🟢 AI-Ready | **Huatuo-26M** | `Instruction-Dialogue-SFT` | 约 2600 万中文医疗 QA（含中医） | 开放 / 未标注 | [入口](https://github.com/FreedomIntelligence/Huatuo-26M) |
| 🟢 AI-Ready | **IMCS-21** | `Instruction-Dialogue-SFT` | 约 4116 场儿科问诊+标注 | 开放 / 未标注 | [入口](https://github.com/lemuria-wchen/imcs21) |
| 🟢 AI-Ready | **Liavan 中医多选题数据集** | `Evaluation-Benchmark-QA` | 中医专业多选问答评测数据（HF 累计下载 650+） | 开放 / 未标注 | [入口](https://huggingface.co/datasets/Liavan/Traditional-Chinese-Medicine-Multiple_choice_question) |
| 🟢 AI-Ready | **MedChatZH 中医问诊数据** | `Instruction-Dialogue-SFT` | 中文医疗问诊 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/tyang816/MedChatZH) |
| 🟢 AI-Ready | **PromptCBLUE** | `Instruction-Dialogue-SFT` | CBLUE 16 任务指令化 | 开放 / 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| 🟢 AI-Ready | **ShenNong_TCM_Dataset** | `Instruction-Dialogue-SFT` | 中医药指令数据 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/michaelwzhu/ShenNong_TCM_Dataset) |
| 🟢 AI-Ready | **ShizhenGPT 多模态指令数据** | `Multimodal-Vision-Signal` | 文本/视觉/语音/ECG 共约 31.1 万条 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT) |
| 🟢 AI-Ready | **SylvanL 中医标准术语与方药指令集（SFT）** | `Ontology-Terminology-Standard` | 12,889 条融合 ICD-10、中医国标疾病证候、方剂（含君臣佐使）、中药与穴位解释指令 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT) |
| 🟢 AI-Ready | **SylvanL 中医考试题库（TCM-Exam）** | `Evaluation-Benchmark-QA` | 中医综合考试选择题集（HF 累计下载 1,300+） | 开放 / 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Exam) |
| 🟢 AI-Ready | **TCM-DiagCommit 循证辨证决策智能体基准** | `Structured-Clinical-EHR-Cohort` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | 开放 / CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| 🟢 AI-Ready | **TCM-Ladder 文本部分** | `Instruction-Dialogue-SFT` | 多模态 QA | 开放 / 未标注 | [入口](https://github.com/orangeshushu/TCM-Ladder) |
| 🟡 Raw-Open | **TCM-QG 文献问题生成（CHIP2020）** | `Knowledge-Graph-Triples` | 约 5000 文本、1.3 万问答 | 开放 / CC BY-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86895) |
| 🟢 AI-Ready | **TCMChat-dataset-600k** | `Instruction-Dialogue-SFT` | 中药知识问答与推荐指令数据 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/ZJUFanLab/TCMChat-dataset-600k) |
| 🟢 AI-Ready | **TechTCM / TCMQA（含执业中医师人类基线）** | `Evaluation-Benchmark-QA` | 33,872+ 道中医多选题 + 5,250 题由 102 名执业中医师作答记录（人类基线 62.10%） | 开放 / 未标注 | [入口](https://huggingface.co/datasets/TechTCM/TCMQA) |
| 🟢 AI-Ready | **cMedQA2** | `Instruction-Dialogue-SFT` | 约 10.8 万问 / 20 万答 | 开放 / 研究用 | [入口](https://github.com/zhangsheng93/cMedQA2) |
| 🟢 AI-Ready | **webMedQA** | `Instruction-Dialogue-SFT` | 约 6.3 万在线问诊问 | 开放 / 未标注 | [入口](https://github.com/hejunqing/webMedQA) |
| 🟢 AI-Ready | **中国药典一部指令数据** | `Instruction-Dialogue-SFT` | 基于《中国药典》一部构建 KnowledgeQA + PrescriptionWriting | 开放 / 未标注 | [入口](https://github.com/QLU-NLP/BianCang/tree/main/ChP-TCM) |
| 🟢 AI-Ready | **传统中医学 SFT/Pretrain 集** | `Structured-Clinical-EHR-Cohort` | 医案/典籍/百科约 1GB | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| 🟢 AI-Ready | **针灸症状–穴位 QA 数据集** | `Instruction-Dialogue-SFT` | 2000 条针灸症状–穴位问答对 | 开放 / 未标注 | [入口](https://github.com/zxy3129966326-oss/acupuncture-qa-dataset) |
| 🔵 Web/API/DUA | **MedDialog 中英医疗对话** | `Instruction-Dialogue-SFT` | 中文约 110 万场医患对话 | 注册（gated） / 需同意 HF 条款 | [入口](https://hf-mirror.com/datasets/medical_dialog（gated) |
| 🔵 Web/API/DUA | **TCM-Ladder** | `Evaluation-Benchmark-QA` | 多模态 QA | 开放 / 未标注 | [入口](https://tcmladder.com) |

## 3. 知识图谱与检索增强 (Knowledge Graph, Pharmacology & RAG) — 中医与中西医结合资源（91 项）

> 面向外部循证与靶点推理：草药–成分–靶点–疾病库、转录组/代谢组/肠道菌群库、药典与国际术语本体

| 质检 | 数据集 / 数据库 | 数据类型 (`data_type`) | 规模与内容 | 门槛 / 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例真实脱敏肠癌住院病历 + 148 证候词表 + 1,027 证候定义 + 3,642 篇 PubMed 肠癌中医分类语料 + 727 条 IF≥10 科学问题 + CTCAE v5.0 化疗毒性表 + 68 条口语四诊映射 | 开放（仓内直读） / 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| 🟢 AI-Ready | **Awesome-TCM-LLM** | `Portal-Index-Meta` | 92 模型 / 85 数据集 / 157 论文 | 开放 / 未标注 | [入口](https://github.com/tyang816/Awesome-TCM-LLM) |
| 🟢 AI-Ready | **CMAUP** | `Pharmacology-Omics-Relational` | 有用植物（含中药）多靶点活性/通路/疾病景观 | 开放 / 学术使用 | [入口](https://www.bidd.group/CMAUP/) |
| 🟡 Raw-Open | **CMeKG** | `Knowledge-Graph-Triples` | 中文医学知识图谱 | 开放 / 未标注 | [入口](https://github.com/king-yyf/CMeKG_tools) |
| 🟢 AI-Ready | **ChatMed KG** | `Knowledge-Graph-Triples` | 中医知识图谱 | 开放 / 未标注 | [入口](https://github.com/ywjawmw/TCM_KG) |
| 🟢 AI-Ready | **DCABM-TCM** | `Pharmacology-Omics-Relational` | 方剂/草药入血原型与代谢物 + 检测条件（约 1816 个有结构入血成分） | 开放 / 未标注 | [入口](http://bionet.ncpsb.org.cn/dcabm-tcm/) |
| 🟢 AI-Ready | **DongYuan 东垣中西医结合脾胃病诊疗框架** | `Portal-Index-Meta` | 面向脾胃/消化系统疾病的中西医双模型知识推理数据与代码 | 开放 / 未标注 | [入口](https://github.com/DYJG-research/DongYuan) |
| 🟢 AI-Ready | **GMrepo v3 人类肠道宏基因组结直肠癌专页** | `Pharmacology-Omics-Relational` | 全库 118,965 样本；提供 MeSH: D015179（结直肠肿瘤）专属菌群标志物页面与可编程 REST API | 开放 / CC BY-NC | [入口](https://gmrepo.humangut.info/phenotypes/D015179/909656) |
| 🟢 AI-Ready | **ITCM 整合中医药药效转录组平台** | `Pharmacology-Omics-Relational` | 25,857 方剂 + 496 个中药活性成分的 1,488 条统一 RNA-seq 扰动转录谱（支持 CMap/GSEA 逆向匹配肠癌差异基因） | 开放 / 学术使用 | [入口](http://itcm.biotcm.net/) |
| 🟢 AI-Ready | **KNApSAcK KAMPO 汉方库** | `Structured-Clinical-EHR-Cohort` | 约 1581 处方 / 278 生药，可下载 | 开放 / 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| 🟢 AI-Ready | **NPASS** | `Pharmacology-Omics-Relational` | 天然产物活性/靶点 | 开放 / 学术使用 | [入口](http://bidd.group/NPASS/) |
| 🟢 AI-Ready | **NPASS 3.0（2026 大版本更新）** | `Pharmacology-Omics-Relational` | 204,023 天然产物、48,940 物种、8,764 靶点、104.8 万实验活性记录、3.5 万毒性与 9,713 定量 ADME 记录 | 开放 / 开放获取 | [入口](https://bidd.group/NPASS/index.php) |
| 🟢 AI-Ready | **OpenTCM 妇科古籍知识图谱** | `Knowledge-Graph-Triples` | 约 4.8 万实体 / 15.2 万关系 | 开放 / 未标注 | [入口](https://github.com/OpenTCM01/OpenTCM) |
| 🟢 AI-Ready | **PharmGEO** | `Pharmacology-Omics-Relational` | 药物响应转录组图谱 | 开放 / 未标注 | [入口](http://www.pharmgeo.net/) |
| 🟢 AI-Ready | **ScienceDB 中西医结合结直肠癌预后因果分析代码集** | `Portal-Index-Meta` | 吉林省中西医结合医院肛肠/肿瘤团队 COADREAD 遗传因果与预后分析配套数据代码 | 开放 / 见 ScienceDB | [入口](https://doi.org/10.57760/sciencedb.0140t) |
| 🟢 AI-Ready | **SylvanL 中医标准术语与方药指令集（SFT）** | `Ontology-Terminology-Standard` | 12,889 条融合 ICD-10、中医国标疾病证候、方剂（含君臣佐使）、中药与穴位解释指令 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT) |
| 🟢 AI-Ready | **SymMap 2.0** | `Pharmacology-Omics-Relational` | 草药–中医症状–西医症状–成分–靶点–疾病，可下关系表 | 开放 / 学术使用 | [入口](http://www.symmap.org/) |
| 🟢 AI-Ready | **SymMap 2.0（症状–UMLS 肠癌映射）** | `Ontology-Terminology-Standard` | 1,717 中医症状 ↔ 961 西医 UMLS 症状（可锚定 UMLS: C0009402 结直肠肿瘤反查草药与靶点） | 开放 / 学术使用 | [入口](http://www.symmap.org/download/) |
| 🟡 Raw-Open | **TCM-QG 文献问题生成（CHIP2020）** | `Knowledge-Graph-Triples` | 约 5000 文本、1.3 万问答 | 开放 / CC BY-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86895) |
| 🟢 AI-Ready | **TCMBank** | `Portal-Index-Meta` | 含方剂–疾病关系 | 开放 / 未标注 | [入口](http://tcmbank.cn/) |
| 🟢 AI-Ready | **TCMIO 中医药免疫肿瘤学数据库** | `Pharmacology-Omics-Relational` | 400 个肿瘤免疫靶点（PD-1/PD-L1/VEGF/STAT3/EGFR 等）、1,493 首方剂、618 味中药、16,437 个成分、15.7 万配体–靶点互作 | 开放 / 学术使用 | [入口](http://tcmio.xielab.net/) |
| 🟢 AI-Ready | **TCMNetPharma (TCMNP) 中药网络药理开源表** | `Pharmacology-Omics-Relational` | 托管于 HuggingFace 的结构化中药网络药理关系数据集（HF 下载 900+） | 开放 / 见数据卡 | [入口](https://huggingface.co/datasets/Zenodo-ML/TCMNetPharma-TCMNP-Traditional-Chinese-Medicine-Network-Pharmacology-Data) |
| 🟢 AI-Ready | **TCMPG 2.0 中药植物基因组数据库** | `Pharmacology-Omics-Relational` | 414 种药用植物基因组（含染色体级组装）并关联 11 大中药成分库 | 开放 / 学术使用 | [入口](http://cbcb.cdutcm.edu.cn/TCMPG2/) |
| 🟢 AI-Ready | **TCM_knowledge_graph** | `Knowledge-Graph-Triples` | 大型中医 KG | 开放 / 未标注 | [入口](https://github.com/AI-HPC-Research-Team/TCM_knowledge_graph) |
| 🟢 AI-Ready | **Tianchi2020 中医药 NER** | `Unstructured-Text-Corpus` | 竞赛 NER 数据 | 开放 / 未标注 | [入口](https://github.com/menghuanlater/Tianchi2020ChineseMedicineNER) |
| 🟢 AI-Ready | **WHO ICD-11 第 26 章传统医学病证本体（TM1 & TM2）** | `Ontology-Terminology-Standard` | TM1 含 150 种传统医学疾病与 196 种证候编码（2025 新增 TM2），官方 REST API 支持本地容器离线部署 | 免费注册 API / CC BY-ND 3.0 IGO | [入口](https://icd.who.int/icdapi) |
| 🟢 AI-Ready | **awesome_Chinese_medical_NLP** | `Knowledge-Graph-Triples` | 大量语料/KG/榜单 | 开放 / 未标注 | [入口](https://github.com/GanjinZero/awesome_Chinese_medical_NLP) |
| 🟢 AI-Ready | **gutMGene v2.0 肠道菌群与代谢物靶基因库** | `Pharmacology-Omics-Relational` | 4,860 条文献因果/相关关联 + 2,476,040 条人类与小鼠代谢重构关联 | 开放 / CC BY-NC 4.0 | [入口](http://bio-computing.hrbmu.edu.cn/gutmgene) |
| 🟢 AI-Ready | **中国药典一部指令数据** | `Instruction-Dialogue-SFT` | 基于《中国药典》一部构建 KnowledgeQA + PrescriptionWriting | 开放 / 未标注 | [入口](https://github.com/QLU-NLP/BianCang/tree/main/ChP-TCM) |
| 🟢 AI-Ready | **中成药公开数据集 RAG-CPMF** | `Portal-Index-Meta` | 持续更新大规模中成药公开数据 | 开放 / 未标注 | [入口](https://gitee.com/tcmdoc/cpm) |
| 🟡 Raw-Open | **中药说明书 NER（OpenKG/CHIP）** | `Knowledge-Graph-Triples` | 1997 说明书、13 类实体 59,803 标注 | 开放 / CC BY-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86819) |
| 🟢 AI-Ready | **倪海厦《人纪》语料** | `Unstructured-Text-Corpus` | 名医讲解结构化 | 开放 / 未标注 | [入口](https://github.com/Renhuai123/nihai-renji-corpus) |
| 🟢 AI-Ready | **知识图谱 TCM demo** | `Knowledge-Graph-Triples` | 数据集+可视化 | 开放 / 未标注 | [入口](https://github.com/fengxi177/Knowlegde_Graph_TCM) |
| 🟢 AI-Ready | **科学数据银行 ScienceDB** | `Portal-Index-Meta` | — | 开放 / 视数据集 | [入口](https://www.scidb.cn/) |
| 🟢 AI-Ready | **韩医 embedding 数据集** | `Knowledge-Graph-Triples` | 约 11.3 万三元组 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/cnupo23/korean-medicine-embedding-dataset) |
| 🔵 Web/API/DUA | **ACU-IKD 针灸适应症知识库** | `Portal-Index-Meta` | 针灸适应症知识库 | 登录 / 未标注 | [入口](http://acuai.njucm.edu.cn:8081/) |
| 🔵 Web/API/DUA | **BATMAN-TCM 2.0** | `Pharmacology-Omics-Relational` | 中药成分–靶蛋白已知/预测互作，支持靶反查成分 | 开放 / 学术使用 | [入口](http://bionet.ncpsb.org.cn/batman-tcm/) |
| 🔵 Web/API/DUA | **CIGS** | `Portal-Index-Meta` | 化学诱导基因签名 | 开放 / 未标注 | [入口](https://cigs.iomicscloud.com/) |
| 🔵 Web/API/DUA | **CancerHSP v1.3 抗癌中药系统药理学库** | `Multimodal-Vision-Signal` | 2,439 味抗癌中药、3,575 个抗癌成分（含 9 项 ADME 参数）、832 个靶蛋白、492 种肿瘤细胞系（含 HCT116/HT-29/SW480/LoVo 等结肠癌细胞系）活性数据 | 开放 / 学术使用 | [入口](https://old.tcmsp-e.com/CancerHSP.php) |
| 🔵 Web/API/DUA | **DHerbKB** | `Portal-Index-Meta` | 慢性肾病饮食与中药查询 | 开放 / 未标注 | [入口](https://dherbkb.hywanglab.org.cn/) |
| 🔵 Web/API/DUA | **ETCM 2.0 方剂模块** | `Portal-Index-Meta` | 古代方剂 + 中成药（NGDC 记 4.8 万方） | 开放 / 学术 | [入口](http://www.tcmip.cn/ETCM2/front/) |
| 🔵 Web/API/DUA | **Evi-BERT 中医临床 RCT 证据抽取语料** | `Multimodal-Vision-Signal` | 覆盖结直肠癌、中风等 11 个国家中医药优势病种共 24,244 条中文 RCT 证据标注与 113 条抽取规则 | 附表开放 / 全量联系作者 / CC BY（论文） | [入口](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2024.1454945/full) |
| 🔵 Web/API/DUA | **FAIRsharing** | `Ontology-Terminology-Standard` | — | 开放 / CC BY | [入口](https://fairsharing.org/) |
| 🔵 Web/API/DUA | **GNDC 天然成分库** | `Pharmacology-Omics-Relational` | 基因编码天然多样成分 | 开放 / 未标注 | [入口](https://cbcb.cdutcm.edu.cn/gndc/) |
| 🔵 Web/API/DUA | **GPGD 全球药典基因组库** | `Pharmacology-Omics-Relational` | 药典物种基因组 | 开放 / 未标注 | [入口](http://www.gpgenome.com/) |
| 🔵 Web/API/DUA | **HERB 2.0 本草组鉴（肿瘤检索）** | `Multimodal-Vision-Signal` | 6,892 中药、44,595 成分、6,743 方剂、8,558 临床试验（可按 Colorectal Neoplasms / DisGeNET 过滤） | 开放 / 学术使用 | [入口](http://herb.ac.cn/v2) |
| 🔵 Web/API/DUA | **HerbComb** | `Portal-Index-Meta` | 中药配伍 | 开放 / 未标注 | [入口](https://herbcomb.com/) |
| 🔵 Web/API/DUA | **KampoDB 汉方数据库** | `Structured-Clinical-EHR-Cohort` | 汉方处方 | 开放 / 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| 🔵 Web/API/DUA | **MASI 菌群–活性物质互作库** | `Pharmacology-Omics-Relational` | 806 种微生物、119 种草药活性物质、11,215 条物质↔菌群↔疾病互作记录 | 开放 / 学术使用 | [入口](https://www.aiddlab.com/MASI/) |
| 🔵 Web/API/DUA | **MRCLinkdb** | `Pharmacology-Omics-Relational` | 代谢物–受体–细胞链接库 | 开放 / 未标注 | [入口](https://www.cellknowledge.com.cn/mrclinkdb) |
| 🔵 Web/API/DUA | **MetaboLights** | `Pharmacology-Omics-Relational` | 通用代谢组库（含中药代谢研究数据） | 开放 / CC0 | [入口](https://www.ebi.ac.uk/metabolights/) |
| 🔵 Web/API/DUA | **MicrobeTCM 中医药微生物组数据库** | `Pharmacology-Omics-Relational` | 171 种疾病（含结直肠疾病）、725 种微生物、1,468 首方剂、1,032 味中药、35 组针灸处方对菌群调控记录 | 开放 / 学术使用 | [入口](https://www.microbetcm.com) |
| 🔵 Web/API/DUA | **NGDC Database Commons** | `Portal-Index-Meta` | 全球数千库，TCM 关键词命中 28 条 | 开放 / 未标注 | [入口](https://ngdc.cncb.ac.cn/databasecommons/) |
| 🔵 Web/API/DUA | **NP-TCMtarget 转录组整合靶点药理库** | `Pharmacology-Omics-Relational` | 结合转录组扰动与草药成分的靶点级网络药理分析平台 | 开放 / 学术使用 | [入口](http://www.bcxnfz.top/NP-TCMtarget) |
| 🔵 Web/API/DUA | **NPACT 植物源抗癌化合物活性靶点库** | `Multimodal-Vision-Signal` | 1,574 个经实验验证的植物抗癌化合物（含结肠癌等细胞系 IC50/EC50/GI50 与体内外活性） | 开放 / 学术使用 | [入口](http://crdd.osdd.net/raghava/npact/) |
| 🔵 Web/API/DUA | **NPBS Atlas** | `Portal-Index-Meta` | 天然产物与生物来源图谱 | 开放 / 未标注 | [入口](https://biochemai.cstspace.cn/npbs/) |
| 🔵 Web/API/DUA | **NSTL 国家科技图书文献中心** | `Unstructured-Text-Corpus` | — | 注册 / 受限 | [入口](https://www.nstl.gov.cn/) |
| 🔵 Web/API/DUA | **OASIS 韩国传统医学门户** | `Evaluation-Benchmark-QA` | 韩医文献/本草 | 开放 / 未标注 | [入口](https://oasis.kiom.re.kr/) |
| 🔵 Web/API/DUA | **RDF-TCM** | `Knowledge-Graph-Triples` | 基于 TCMGeneDIT 的中医药 RDF 知识 | 开放 / 开放 | [入口](http://www.open-biomed.org.uk/rdf-tcm) |
| 🔵 Web/API/DUA | **SNOMED CT 中医语义网络扩展（Concept 723688009）** | `Multimodal-Vision-Signal` | 面向国际临床术语互操作的传统医学概念与性味归经扩展框架 | Web 参考 / SNOMED 协议 | [入口](https://www.snomed.org/snomed-in-action/digital-health-china-2-of-2) |
| 🔵 Web/API/DUA | **TCM-ADIP** | `Portal-Index-Meta` | 中医治疗阿尔茨海默病平台 | 开放 / 未标注 | [入口](https://cbcb.cdutcm.edu.cn/TCM-ADIP) |
| 🔵 Web/API/DUA | **TCM-Suite 本草组学与网络药理平台** | `Pharmacology-Omics-Relational` | 整合分子标记鉴定与约 70.4 万化学成分–靶点–疾病网络 | 开放 / 学术使用 | [入口](http://tcm-suite.aimicrobiome.cn) |
| 🔵 Web/API/DUA | **TCM2COVID** | `Portal-Index-Meta` | 抗 COVID-19 中药作用与机制 | 开放 / 未标注 | [入口](http://zhangy-lab.cn/tcm2covid) |
| 🔵 Web/API/DUA | **TCMAP** | `Portal-Index-Meta` | 中医治疗急性胰腺炎数据库 | 开放 / 未标注 | [入口](https://cellknowledge.com.cn/tcmap) |
| 🔵 Web/API/DUA | **TCMID (NUS/BIDD)** | `Pharmacology-Omics-Relational` | 方剂–药材–成分–靶点 | 开放 / 未标注 | [入口](https://www.bidd.group/TCMID/) |
| 🔵 Web/API/DUA | **TCMKB 中医药知识服务平台** | `Portal-Index-Meta` | 中国中医科学院中医药知识服务 | 开放 / 未标注 | [入口](https://www.tcmkb.cn/) |
| 🔵 Web/API/DUA | **TCMKD 知识发现平台** | `Portal-Index-Meta` | 中医药知识发现 | 开放 / 未标注 | [入口](https://cbcb.cdutcm.edu.cn/TCMKD) |
| 🔵 Web/API/DUA | **TCMM 中医药现代化融合知识库** | `Knowledge-Graph-Triples` | 20 类中医与生物概念、46 类关系，共 3,447,023 条整合记录 | 开放 / 学术使用 | [入口](https://www.tcmm.net.cn) |
| 🔵 Web/API/DUA | **TCMToxDB** | `Pharmacology-Omics-Relational` | 中药毒性数据 | 开放 / 未标注 | [入口](https://www.sdu-idea.cn/TCMToxDB) |
| 🔵 Web/API/DUA | **WHO ICD-11 传统医学章节** | `Ontology-Terminology-Standard` | 含传统医学证候/病名国际标准（TM1） | 开放 / WHO | [入口](https://icd.who.int/) |
| 🔵 Web/API/DUA | **ccTCM 肿瘤相关中药定量成分库** | `Multimodal-Vision-Signal` | 273 味抗肿瘤药材、1,449 个定量化学成分与癌症信号通路关联 | 开放 / 学术使用 | [入口](http://www.cctcm.org.cn) |
| 🔵 Web/API/DUA | **re3data** | `Portal-Index-Meta` | 全球仓库目录 | 开放 / CC0 | [入口](https://www.re3data.org/) |
| 🔵 Web/API/DUA | **万方医学网** | `Unstructured-Text-Corpus` | — | 付费 / 商业 | [入口](https://med.wanfangdata.com.cn/) |
| 🔵 Web/API/DUA | **世界针灸学会联合会 WFAS** | `Ontology-Terminology-Standard` | 针灸标准/组织资源 | 开放 / 未标注 | [入口](https://www.wfas.org.cn/) |
| 🔵 Web/API/DUA | **中国中医科学院信息所** | `Portal-Index-Meta` | 中医药信息研究所门户 | 开放 / 未标注 | [入口](http://www.cintcm.ac.cn/) |
| 🔵 Web/API/DUA | **中国中医药出版社** | `Portal-Index-Meta` | 出版资源 | 开放 / 版权 | [入口](http://www.cptcm.com/) |
| 🔵 Web/API/DUA | **中国生物医学文献服务系统 (SinoMed)** | `Unstructured-Text-Corpus` | — | 注册 / 受限 | [入口](http://www.sinomed.ac.cn/) |
| 🔵 Web/API/DUA | **中国针灸学会** | `Portal-Index-Meta` | 学会资源 | 开放 / 未标注 | [入口](https://www.caam.cn/) |
| 🔵 Web/API/DUA | **国家人口健康科学数据中心** | `Portal-Index-Meta` | 国家级 | 注册 / 视数据集 | [入口](https://www.ncmi.cn/) |
| 🔵 Web/API/DUA | **国家药典委员会** | `Ontology-Terminology-Standard` | 《中国药典》一部等标准 | 开放 / 官方 | [入口](https://www.chp.org.cn/) |
| 🔵 Web/API/DUA | **国家药监局 NMPA** | `Portal-Index-Meta` | 药品/中成药注册与批准信息 | 开放 / 官方 | [入口](https://www.nmpa.gov.cn/) |
| 🔵 Web/API/DUA | **灵枢症状中心知识图谱** | `Knowledge-Graph-Triples` | 约 1733 万实体 / 3947 万关系 | 开放 / 未标注 | [入口](http://www.tcmkg.com/) |
| 🔵 Web/API/DUA | **结直肠癌术前中医证候–肠道菌群配对队列** | `Ontology-Terminology-Standard` | 109 例排除手术/化疗干扰的初治结直肠癌患者中医证型与粪便菌群测序研究 | 需核查文末数据声明/申请 / 学术 | [入口](https://pmc.ncbi.nlm.nih.gov/articles/PMC10623286/) |
| 🔴 Demo/Offline | **CEMTDD 中国民族药库** | `Pharmacology-Omics-Relational` | 维吾尔/哈萨克等民族药草药–化合物–靶点–疾病（约 621 草药） | 开放 / 未标注 | [入口](http://www.cemtdd.com/) |
| 🔴 Demo/Offline | **ETM-DB** | `Pharmacology-Omics-Relational` | 草药–靶点 | — / 未标注 | [入口](http://biosoft.kaist.ac.kr/etm/) |
| 🔴 Demo/Offline | **HIM 草药体内代谢库** | `Pharmacology-Omics-Relational` | 草药成分体内代谢 | 开放 / 未标注 | [入口](http://www.bioinformatics.org.cn) |
| 🔴 Demo/Offline | **HIT 2.0** | `Pharmacology-Omics-Relational` | 人工审核草药成分–靶点（约 1237 成分/2208 靶点） | 开放 / 未标注 | [入口](http://hit2.badd-cao.net/) |
| 🔴 Demo/Offline | **OpenTCM 古籍溯源应用仓（注意与妇科 KG 同名区分）** | `Knowledge-Graph-Triples` | 古籍检索溯源工程框架（预期本地 160k_index.jsonl） | 开放 / 未标注 | [入口](https://github.com/XY1123-TCM/OpenTCM) |
| 🔴 Demo/Offline | **P450R** | `Portal-Index-Meta` | P450 反应库 | 开放 / 未标注 | [入口](http://www.cellknowledge.com.cn/p450rdb) |
| 🔴 Demo/Offline | **TCMSP / TCMSP 2.3** | `Pharmacology-Omics-Relational` | 草药–成分–靶点–疾病 + ADME/OB/DL 参数 | 开放（邮箱注册下载） / 学术使用 | [入口](https://tcmsp-e.com/tcmsp.php) |
| 🔴 Demo/Offline | **TM-MC 东北亚传统药物成分库** | `Pharmacology-Omics-Relational` | v1 约 536 药材，2.0 约 3.4 万化合物 | — / 未标注 | [入口](http://informatics.kiom.re.kr/compound/) |

## 4. 临床辨证处方智能体与真实病案 (Clinical Agent & EHR) — 中医与中西医结合资源（53 项）

> 面向诊疗闭环执行：真实脱敏住院/门诊病案、结直肠癌首发专病包、处方生成、化疗不良反应与临床队列

| 质检 | 数据集 / 数据库 | 数据类型 (`data_type`) | 规模与内容 | 门槛 / 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例真实脱敏肠癌住院病历 + 148 证候词表 + 1,027 证候定义 + 3,642 篇 PubMed 肠癌中医分类语料 + 727 条 IF≥10 科学问题 + CTCAE v5.0 化疗毒性表 + 68 条口语四诊映射 | 开放（仓内直读） / 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| 🟢 AI-Ready | **174 首经典名方君臣佐使结构化数据集** | `Unstructured-Text-Corpus` | 174 首经典方剂完整组成与“君、臣、佐、使”配伍角色标注 | 开放 / 见 ScienceDB | [入口](https://www.scidb.cn/en/detail?dataSetId=975ad8c99352465da519add9135ca105) |
| 🟢 AI-Ready | **2.1 万例中医体质辨识开源统计数据集** | `Evaluation-Benchmark-QA` | 基于 21,242 份在线中医体质量表构建的聚合 CSV 数据集与方法说明 | 开放 / CC BY 4.0 | [入口](https://github.com/smartgifts2007/tcm-constitution-dataset) |
| 🟢 AI-Ready | **CBLUE** | `Unstructured-Text-Corpus` | 中文生物医学 NLU 总榜 | 开放 / 未标注 | [入口](https://github.com/CBLUEbenchmark/CBLUE) |
| 🟢 AI-Ready | **CMB 中文综合医学评测** | `Structured-Clinical-EHR-Cohort` | CMB-Exam 约 28 万题 + CMB-Clin 病案 | 开放 / 未标注 | [入口](https://github.com/FreedomIntelligence/CMB) |
| 🟢 AI-Ready | **CMExam** | `Evaluation-Benchmark-QA` | 约 6.8 万执业医师考题 | 开放 / 未标注 | [入口](https://github.com/williamliujl/CMExam) |
| 🟡 Raw-Open | **CMeKG** | `Knowledge-Graph-Triples` | 中文医学知识图谱 | 开放 / 未标注 | [入口](https://github.com/king-yyf/CMeKG_tools) |
| 🟢 AI-Ready | **ChiMed 中文医疗多阶段语料（Qilin-Med）** | `Instruction-Dialogue-SFT` | 约 3 GB 中文医疗 CPT / SFT / DPO 多阶段训练数据 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/williamliu/ChiMed) |
| 🟢 AI-Ready | **Chinese-medical-dialogue-data** | `Instruction-Dialogue-SFT` | 中文医疗对话（多科室） | 开放 / 未标注 | [入口](https://github.com/Toyhom/Chinese-medical-dialogue-data) |
| 🟢 AI-Ready | **DISC-Med-SFT** | `Instruction-Dialogue-SFT` | 约 47 万医疗对话 SFT | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/Flmc/DISC-Med-SFT) |
| 🟢 AI-Ready | **DongYuan 东垣中西医结合脾胃病诊疗框架** | `Portal-Index-Meta` | 面向脾胃/消化系统疾病的中西医双模型知识推理数据与代码 | 开放 / 未标注 | [入口](https://github.com/DYJG-research/DongYuan) |
| 🟢 AI-Ready | **Fu-TCM 复旦多模态中医评测集（Fu_TCM）** | `Multimodal-Vision-Signal` | 311 例含 30 个中间辨证字段真实病案 + 1,000 文本题 + 500 视觉题 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| 🟢 AI-Ready | **Huatuo-26M** | `Instruction-Dialogue-SFT` | 约 2600 万中文医疗 QA（含中医） | 开放 / 未标注 | [入口](https://github.com/FreedomIntelligence/Huatuo-26M) |
| 🟢 AI-Ready | **IMCS-21** | `Instruction-Dialogue-SFT` | 约 4116 场儿科问诊+标注 | 开放 / 未标注 | [入口](https://github.com/lemuria-wchen/imcs21) |
| 🟢 AI-Ready | **ITCM 整合中医药药效转录组平台** | `Pharmacology-Omics-Relational` | 25,857 方剂 + 496 个中药活性成分的 1,488 条统一 RNA-seq 扰动转录谱（支持 CMap/GSEA 逆向匹配肠癌差异基因） | 开放 / 学术使用 | [入口](http://itcm.biotcm.net/) |
| 🟢 AI-Ready | **JustinWYJ/TCMdataset 六经辨证** | `Unstructured-Text-Corpus` | 六经辨证数据 | 开放 / 未标注 | [入口](https://github.com/JustinWYJ/TCMdataset) |
| 🟢 AI-Ready | **KNApSAcK KAMPO 汉方库** | `Structured-Clinical-EHR-Cohort` | 约 1581 处方 / 278 生药，可下载 | 开放 / 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| 🟢 AI-Ready | **Med-Shicheng 师承** | `Portal-Index-Meta` | 5 位国医大师经验，7 类任务 | 开放 / 未标注 | [入口](https://github.com/NJUCM-BJUCM-TCM-AI/Med-Shicheng) |
| 🟢 AI-Ready | **PanckooAI/TCM_Datasets** | `Unstructured-Text-Corpus` | 中医书籍文献高质量文本 | 开放 / 未标注 | [入口](https://github.com/PanckooAI/TCM_Datasets) |
| 🟢 AI-Ready | **PromptCBLUE** | `Instruction-Dialogue-SFT` | CBLUE 16 任务指令化 | 开放 / 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| 🟢 AI-Ready | **TCM-BEST4SDT** | `Evaluation-Benchmark-QA` | 辨证论治病例 | 开放 / 未标注 | [入口](https://github.com/DYJG-research/TCM-BEST4SDT) |
| 🟢 AI-Ready | **TCM-DiagCommit 循证辨证决策智能体基准** | `Structured-Clinical-EHR-Cohort` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | 开放 / CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| 🟢 AI-Ready | **TCM-PD / PTM 方剂–症状推荐集** | `Structured-Clinical-EHR-Cohort` | 原始 98,334 方 / 预处理 33,765 方（症状–中药 ID） | 开放 / CKCEST 版权，仅研究 | [入口](https://github.com/yao8839836/PTM) |
| 🟢 AI-Ready | **TCM-Prescription-Recommendation** | `Structured-Clinical-EHR-Cohort` | 基于教材的「症状–疾病–处方」集 | 开放 / 未标注 | [入口](https://github.com/lin-haust/TCM-Prescription-Recommendation) |
| 🟢 AI-Ready | **TCM-SD 辨证数据集** | `Structured-Clinical-EHR-Cohort` | 54,152 条真实病历、148 证 | 开放 / CC BY-NC-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=139034) |
| 🟡 Raw-Open | **TCM-Symptom-NER 中医医案结构化摘要集** | `Multimodal-Vision-Signal` | 2,107 份医案全文与人工字段级摘要（TCM-Symptom-NER 仓，含 main/second/tongue/pulse/chinese/western） | 开放 / 未标注 | [入口](https://github.com/alexislintw) |
| 🟢 AI-Ready | **TCM4NSCLC 非小细胞肺癌长程门诊医案集** | `Structured-Clinical-EHR-Cohort` | 3,790 例名医结构化纵向门诊肿瘤病案（含汤剂+中成药任务及 10 类 NER 标注） | 开放（Zenodo 直下） / 见 Zenodo（*Sci Data* 2026） | [入口](https://doi.org/10.5281/zenodo.18870277) |
| 🟢 AI-Ready | **TCMBank** | `Portal-Index-Meta` | 含方剂–疾病关系 | 开放 / 未标注 | [入口](http://tcmbank.cn/) |
| 🟢 AI-Ready | **TCMEval-PA 中药处方审核评测集** | `Structured-Clinical-EHR-Cohort` | 328 道处方安全与配伍禁忌审核题（单选 297 + 多选 31）+ 5 个评测 Notebook | 开放 / CC BY 4.0 | [入口](https://figshare.com/articles/dataset/TCMEval-PA/29651261) |
| 🟢 AI-Ready | **TCMEval-SDT** | `Evaluation-Benchmark-QA` | 300 例证候 | 开放 / 未标注 | [入口](https://github.com/zhuyan166/TCMEval) |
| 🟢 AI-Ready | **TCMNSCLC 肺癌真实世界辨证医案** | `Structured-Clinical-EHR-Cohort` | 全标注肺癌辨证/治法/汤药/中成药推理集 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/zhangxinxin0428/TCMNSCLC) |
| 🟢 AI-Ready | **TCMPR 处方推荐集** | `Structured-Clinical-EHR-Cohort` | 症状–处方数据集 + 代码 | 开放 / 未标注 | [入口](https://github.com/xdong97/TCMPR) |
| 🟢 AI-Ready | **TCM_EMR_text_mining_lung** | `Structured-Clinical-EHR-Cohort` | 中医电子病历文本挖掘（肺） | 开放 / 未标注 | [入口](https://github.com/zihuitang/TCM_EMR_text_mining_lung) |
| 🟢 AI-Ready | **WHO ICD-11 第 26 章传统医学病证本体（TM1 & TM2）** | `Ontology-Terminology-Standard` | TM1 含 150 种传统医学疾病与 196 种证候编码（2025 新增 TM2），官方 REST API 支持本地容器离线部署 | 免费注册 API / CC BY-ND 3.0 IGO | [入口](https://icd.who.int/icdapi) |
| 🟢 AI-Ready | **cMedQA2** | `Instruction-Dialogue-SFT` | 约 10.8 万问 / 20 万答 | 开放 / 研究用 | [入口](https://github.com/zhangsheng93/cMedQA2) |
| 🟢 AI-Ready | **iTCM-Datasets** | `Portal-Index-Meta` | GBIC 项目采集的中医数据集 | 开放 / 未标注 | [入口](https://github.com/cap-ntu/iTCM-Datasets) |
| 🟢 AI-Ready | **toemr 中医骨科电子病历数据集** | `Structured-Clinical-EHR-Cohort` | 中医骨科 EMR | 开放 / 未标注 | [入口](https://github.com/Nicolepingz/toemr) |
| 🟢 AI-Ready | **webMedQA** | `Instruction-Dialogue-SFT` | 约 6.3 万在线问诊问 | 开放 / 未标注 | [入口](https://github.com/hejunqing/webMedQA) |
| 🟢 AI-Ready | **中国药典一部指令数据** | `Instruction-Dialogue-SFT` | 基于《中国药典》一部构建 KnowledgeQA + PrescriptionWriting | 开放 / 未标注 | [入口](https://github.com/QLU-NLP/BianCang/tree/main/ChP-TCM) |
| 🟢 AI-Ready | **中成药公开数据集 RAG-CPMF** | `Portal-Index-Meta` | 持续更新大规模中成药公开数据 | 开放 / 未标注 | [入口](https://gitee.com/tcmdoc/cpm) |
| 🟢 AI-Ready | **传统中医学 SFT/Pretrain 集** | `Structured-Clinical-EHR-Cohort` | 医案/典籍/百科约 1GB | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| 🟢 AI-Ready | **倪海厦《人纪》语料** | `Unstructured-Text-Corpus` | 名医讲解结构化 | 开放 / 未标注 | [入口](https://github.com/Renhuai123/nihai-renji-corpus) |
| 🟢 AI-Ready | **名老中医传承创新管理平台** | `Structured-Clinical-EHR-Cohort` | 结构化记录医案/处方/学术思想 | 开放 / 未标注 | [入口](https://github.com/lihan1206/rzz_minglaozhongyichuanchengchuangxin) |
| 🟡 Raw-Open | **赵汉青门诊中医处方数据集（2025–2026）** | `Structured-Clinical-EHR-Cohort` | 335 张真实门诊处方、5,951 条药味级记录（122 患者 / 438 味药 / 90 病种 / 101 证型） | 开放（Zenodo） / CC BY 4.0 | [入口](https://doi.org/10.5281/zenodo.21973162) |
| 🔵 Web/API/DUA | **ETCM 2.0 方剂模块** | `Portal-Index-Meta` | 古代方剂 + 中成药（NGDC 记 4.8 万方） | 开放 / 学术 | [入口](http://www.tcmip.cn/ETCM2/front/) |
| 🔵 Web/API/DUA | **KampoDB 汉方数据库** | `Structured-Clinical-EHR-Cohort` | 汉方处方 | 开放 / 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| 🔵 Web/API/DUA | **MedDialog 中英医疗对话** | `Instruction-Dialogue-SFT` | 中文约 110 万场医患对话 | 注册（gated） / 需同意 HF 条款 | [入口](https://hf-mirror.com/datasets/medical_dialog（gated) |
| 🔵 Web/API/DUA | **MicrobeTCM 中医药微生物组数据库** | `Pharmacology-Omics-Relational` | 171 种疾病（含结直肠疾病）、725 种微生物、1,468 首方剂、1,032 味中药、35 组针灸处方对菌群调控记录 | 开放 / 学术使用 | [入口](https://www.microbetcm.com) |
| 🔵 Web/API/DUA | **SNOMED CT 中医语义网络扩展（Concept 723688009）** | `Multimodal-Vision-Signal` | 面向国际临床术语互操作的传统医学概念与性味归经扩展框架 | Web 参考 / SNOMED 协议 | [入口](https://www.snomed.org/snomed-in-action/digital-health-china-2-of-2) |
| 🔵 Web/API/DUA | **TCM-Lung 肺系病案编码集** | `Structured-Clinical-EHR-Cohort` | 一附院 14,948 条，公开 4,484 条编码 | 部分需邮件申请 / 研究使用 | [入口](https://github.com/2020MEAI/PresRecST) |
| 🔵 Web/API/DUA | **TCM-TBOSD / QLU-NLP 中医辨证辨病与处方生成病历集** | `Structured-Clinical-EHR-Cohort` | 1,500 条医院脱敏住院病历（四诊/病史/体查/10 证型/4 病种/381 味中药处方） | 签承诺书申请（天池） / CC BY 4.0（CCL 2025 评测论文） | [入口](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation) |
| 🔵 Web/API/DUA | **TCMSSD 中医证候标准化数据库** | `Ontology-Terminology-Standard` | 证候标准化 | 开放 / 未标注 | [入口](http://tcmssd.ratcm.cn/) |
| 🔵 Web/API/DUA | **古籍方剂核心数据集 V1.0（中国中医科学院）** | `Ontology-Terminology-Standard` | 双人核验的标准化古籍方剂与病案核心记录 | 注册申请（国家人口健康科学数据中心） / PHDA 协议 | [入口](https://www.ncmi.cn/phda/dataDetails.do?id=CSTR:17970.11.A008X.202601.4.V1.0&language=en) |

## 5. 四诊多模态视觉与生理信号 (Multimodal Vision & Biosignals / VLM) — 中医与中西医结合资源（21 项）

> 面向望闻问切感知建模：标准化舌象分割检测、药材识别、针灸三维经穴与动作视频、西医放射病理信号

| 质检 | 数据集 / 数据库 | 数据类型 (`data_type`) | 规模与内容 | 门槛 / 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例真实脱敏肠癌住院病历 + 148 证候词表 + 1,027 证候定义 + 3,642 篇 PubMed 肠癌中医分类语料 + 727 条 IF≥10 科学问题 + CTCAE v5.0 化疗毒性表 + 68 条口语四诊映射 | 开放（仓内直读） / 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| 🟢 AI-Ready | **Acu361 三维精准人体腧穴空间数据集** | `Multimodal-Vision-Signal` | 361 个专家共识标注的三维人体经穴精确空间坐标数据集 | 开放 / 见仓库 | [入口](https://github.com/Elwyn921/Acu361) |
| 🟢 AI-Ready | **CME-AQA 针灸推拿动作质量评估数据集** | `Multimodal-Vision-Signal` | 针灸/推拿各 61 名受试者第一+第三人称同步视频 | 开放 / 见仓库 | [入口](https://researchdata.durham.ac.uk/collections/r1jm214p229) |
| 🟢 AI-Ready | **FDU-TC 舌裂图像数据集** | `Multimodal-Vision-Signal` | 舌裂纹图像 | 开放 / 未标注 | [入口](https://github.com/pengjianqiang/FDU-TC) |
| 🟢 AI-Ready | **Fu-TCM 复旦多模态中医评测集（Fu_TCM）** | `Multimodal-Vision-Signal` | 311 例含 30 个中间辨证字段真实病案 + 1,000 文本题 + 500 视觉题 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| 🟢 AI-Ready | **ShizhenGPT 多模态指令数据** | `Multimodal-Vision-Signal` | 文本/视觉/语音/ECG 共约 31.1 万条 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT) |
| 🟢 AI-Ready | **ShizhenGPT 时珍大模型多模态预训练语料** | `Multimodal-Vision-Signal` | 3,256 本中医书籍（~0.5B tokens）+ >5B tokens 网页语料 + 约 135 万张图文交错与合成视觉预训练图 | 开放 / Apache-2.0 | [入口](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) |
| 🟢 AI-Ready | **TCM-Ladder 文本部分** | `Instruction-Dialogue-SFT` | 多模态 QA | 开放 / 未标注 | [入口](https://github.com/orangeshushu/TCM-Ladder) |
| 🟡 Raw-Open | **TCM-Symptom-NER 中医医案结构化摘要集** | `Multimodal-Vision-Signal` | 2,107 份医案全文与人工字段级摘要（TCM-Symptom-NER 仓，含 main/second/tongue/pulse/chinese/western） | 开放 / 未标注 | [入口](https://github.com/alexislintw) |
| 🟢 AI-Ready | **TCM-Vision-Benchmark** | `Multimodal-Vision-Signal` | 约 7k 视觉题 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Vision-Benchmark) |
| 🟢 AI-Ready | **TCM_NER_datasets（多模态 NER）** | `Unstructured-Text-Corpus` | 中医 NER | 开放 / 未标注 | [入口](https://github.com/cshan-github/TCM_NER_datasets) |
| 🟢 AI-Ready | **TMC-Tongue 标准化舌象病理标注数据集** | `Multimodal-Vision-Signal` | 6719 张标准化舌象、20 类病理多标签 + 检测基线 | 开放（Dryad） / 见 Dryad | [入口](https://doi.org/10.5061/dryad.1c59zw48r) |
| 🟢 AI-Ready | **TongueImageDataset** | `Multimodal-Vision-Signal` | 300 张舌象图 | 开放 / 未标注 | [入口](https://github.com/BioHit/TongeImageDataset) |
| 🟢 AI-Ready | **ZhongJing-OMNI** | `Multimodal-Vision-Signal` | 多模态（含舌诊） | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/CMLM/ZhongJing-OMNI) |
| 🟢 AI-Ready | **tcm-multimodal-diagnosis** | `Multimodal-Vision-Signal` | 舌象/面象/红外胸部 → 体质得分 | 开放 / 未标注 | [入口](https://github.com/tqinger/tcm-multimodal-diagnosis) |
| 🟢 AI-Ready | **人类生物样本中医信息基本数据集规范** | `Ontology-Terminology-Standard` | 对标 GB/T 42465-2023 的生物样本库中医表型采集数据元规范 | 开放 / 见 ScienceDB | [入口](https://www.scidb.cn/en/detail?dataSetId=8f89203acd13463ba9dbcff56ef4ed68) |
| 🟢 AI-Ready | **岐黄脉镜 tcm-pulse-web** | `Portal-Index-Meta` | 基于 Apple Health 数据的脉诊分析（工程/数据） | 开放 / 未标注 | [入口](https://github.com/SPA3K/tcm-pulse-web) |
| 🔵 Web/API/DUA | **TCM-Ladder** | `Evaluation-Benchmark-QA` | 多模态 QA | 开放 / 未标注 | [入口](https://tcmladder.com) |
| 🔵 Web/API/DUA | **上海中医药大学多标签舌象数据集（v4）** | `Multimodal-Vision-Signal` | 国自然资助的多标签标准舌象图像集（累计下载超 35 万次） | 开放（ScienceDB 国内高速直下） / 见 ScienceDB | [入口](https://doi.org/10.57760/sciencedb.11000) |
| 🔵 Web/API/DUA | **书格 Shuge** | `Multimodal-Vision-Signal` | 高清古籍影像（含中医典籍） | 开放 / 多为公有领域 | [入口](https://www.shuge.org/) |
| 🔵 Web/API/DUA | **结直肠癌多中心前瞻性舌象诊断队列（Sun et al.）** | `Multimodal-Vision-Signal` | 多中心前瞻性结直肠癌临床舌象机器学习队列（*IEEE JBHI* 2026） | 需联系作者 DUA / 受控申请 | [入口](https://pubmed.ncbi.nlm.nih.gov/40601462/) |

## 6. 评测基准与人类医师对齐 (Evaluation Benchmarks & Human Baselines) — 中医与中西医结合资源（35 项）

> 面向模型能力客观量化：执业医师考题、分步辨证评测、处方安全审核及真实执业中医师对照基线

| 质检 | 数据集 / 数据库 | 数据类型 (`data_type`) | 规模与内容 | 门槛 / 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 🟢 AI-Ready | **2.1 万例中医体质辨识开源统计数据集** | `Evaluation-Benchmark-QA` | 基于 21,242 份在线中医体质量表构建的聚合 CSV 数据集与方法说明 | 开放 / CC BY 4.0 | [入口](https://github.com/smartgifts2007/tcm-constitution-dataset) |
| 🟢 AI-Ready | **CBLUE** | `Unstructured-Text-Corpus` | 中文生物医学 NLU 总榜 | 开放 / 未标注 | [入口](https://github.com/CBLUEbenchmark/CBLUE) |
| 🟢 AI-Ready | **CMB 中文综合医学评测** | `Structured-Clinical-EHR-Cohort` | CMB-Exam 约 28 万题 + CMB-Clin 病案 | 开放 / 未标注 | [入口](https://github.com/FreedomIntelligence/CMB) |
| 🟢 AI-Ready | **CMExam** | `Evaluation-Benchmark-QA` | 约 6.8 万执业医师考题 | 开放 / 未标注 | [入口](https://github.com/williamliujl/CMExam) |
| 🟢 AI-Ready | **CMMLU-TCM 中医子集** | `Ontology-Terminology-Standard` | 185 道标准多选题 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/shuyuej/CMMLU-Traditional-Chinese-Medicine-Benchmark) |
| 🟢 AI-Ready | **Fu-TCM 复旦多模态中医评测集（Fu_TCM）** | `Multimodal-Vision-Signal` | 311 例含 30 个中间辨证字段真实病案 + 1,000 文本题 + 500 视觉题 | 开放 / 未标注 | [入口](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| 🟢 AI-Ready | **HWTCMBench** | `Evaluation-Benchmark-QA` | 中医能力评测 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/Monor/hwtcm) |
| 🟢 AI-Ready | **KNApSAcK KAMPO 汉方库** | `Structured-Clinical-EHR-Cohort` | 约 1581 处方 / 278 生药，可下载 | 开放 / 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| 🟢 AI-Ready | **Liavan 中医多选题数据集** | `Evaluation-Benchmark-QA` | 中医专业多选问答评测数据（HF 累计下载 650+） | 开放 / 未标注 | [入口](https://huggingface.co/datasets/Liavan/Traditional-Chinese-Medicine-Multiple_choice_question) |
| 🟢 AI-Ready | **LingLanMedBench 灵兰中医评测基准** | `Evaluation-Benchmark-QA` | 全量 25,620 题 / Hard 5,200 题（5 大域 13 任务：医考/基础/中成药/古今抽取/临床决策/联合推理） | 开放 / CC BY 4.0 | [入口](https://github.com/TCMAI-BJTU/LingLan) |
| 🟢 AI-Ready | **MTCMB** | `Evaluation-Benchmark-QA` | 12 子集约 7100 样本 | 开放 / 未标注 | [入口](https://github.com/Wayyuanyuan/MTCMB) |
| 🟢 AI-Ready | **NPASS 3.0（2026 大版本更新）** | `Pharmacology-Omics-Relational` | 204,023 天然产物、48,940 物种、8,764 靶点、104.8 万实验活性记录、3.5 万毒性与 9,713 定量 ADME 记录 | 开放 / 开放获取 | [入口](https://bidd.group/NPASS/index.php) |
| 🟢 AI-Ready | **PromptCBLUE** | `Instruction-Dialogue-SFT` | CBLUE 16 任务指令化 | 开放 / 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| 🟢 AI-Ready | **ScienceDB 中医证候指数评定量表 V1** | `Evaluation-Benchmark-QA` | 中医证候量化评定量表数据（元数据含结直肠肿瘤应用场景） | 开放 / 见 ScienceDB | [入口](https://www.scidb.cn/en/detail?dataSetId=e26b47dcf53242689e511de2a037544c) |
| 🟢 AI-Ready | **SylvanL 中医考试题库（TCM-Exam）** | `Evaluation-Benchmark-QA` | 中医综合考试选择题集（HF 累计下载 1,300+） | 开放 / 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Exam) |
| 🟢 AI-Ready | **TCM-BEST4SDT** | `Evaluation-Benchmark-QA` | 辨证论治病例 | 开放 / 未标注 | [入口](https://github.com/DYJG-research/TCM-BEST4SDT) |
| 🟢 AI-Ready | **TCM-DiagCommit 循证辨证决策智能体基准** | `Structured-Clinical-EHR-Cohort` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | 开放 / CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| 🟢 AI-Ready | **TCM-Ladder 文本部分** | `Instruction-Dialogue-SFT` | 多模态 QA | 开放 / 未标注 | [入口](https://github.com/orangeshushu/TCM-Ladder) |
| 🟢 AI-Ready | **TCM-Text-Exams** | `Evaluation-Benchmark-QA` | 执业/考研真题 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Text-Exams) |
| 🟢 AI-Ready | **TCM-Vision-Benchmark** | `Multimodal-Vision-Signal` | 约 7k 视觉题 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Vision-Benchmark) |
| 🟢 AI-Ready | **TCMBank** | `Portal-Index-Meta` | 含方剂–疾病关系 | 开放 / 未标注 | [入口](http://tcmbank.cn/) |
| 🟢 AI-Ready | **TCMBench** | `Evaluation-Benchmark-QA` | 综合评测 | 开放 / 未标注 | [入口](https://github.com/ywjawmw/TCMBench) |
| 🟢 AI-Ready | **TCMEval-PA 中药处方审核评测集** | `Structured-Clinical-EHR-Cohort` | 328 道处方安全与配伍禁忌审核题（单选 297 + 多选 31）+ 5 个评测 Notebook | 开放 / CC BY 4.0 | [入口](https://figshare.com/articles/dataset/TCMEval-PA/29651261) |
| 🟢 AI-Ready | **TCMEval-SDT** | `Evaluation-Benchmark-QA` | 300 例证候 | 开放 / 未标注 | [入口](https://github.com/zhuyan166/TCMEval) |
| 🟢 AI-Ready | **TechTCM / TCMQA（含执业中医师人类基线）** | `Evaluation-Benchmark-QA` | 33,872+ 道中医多选题 + 5,250 题由 102 名执业中医师作答记录（人类基线 62.10%） | 开放 / 未标注 | [入口](https://huggingface.co/datasets/TechTCM/TCMQA) |
| 🟢 AI-Ready | **taiwan-tcm-exam-data 台湾中医国考题库** | `Ontology-Terminology-Standard` | 约 14,400 道台湾中医师执业考试结构化 JSON 题（taiwan-tcm-exam-data 仓库，含图表与标准答案） | 开放 / 未标注 | [入口](https://github.com/cbliu1127) |
| 🟢 AI-Ready | **韩医 embedding 数据集** | `Knowledge-Graph-Triples` | 约 11.3 万三元组 | 开放 / 未标注 | [入口](https://hf-mirror.com/datasets/cnupo23/korean-medicine-embedding-dataset) |
| 🔵 Web/API/DUA | **HERB 2.0 本草组鉴（肿瘤检索）** | `Multimodal-Vision-Signal` | 6,892 中药、44,595 成分、6,743 方剂、8,558 临床试验（可按 Colorectal Neoplasms / DisGeNET 过滤） | 开放 / 学术使用 | [入口](http://herb.ac.cn/v2) |
| 🔵 Web/API/DUA | **KampoDB 汉方数据库** | `Structured-Clinical-EHR-Cohort` | 汉方处方 | 开放 / 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| 🔵 Web/API/DUA | **OASIS 韩国传统医学门户** | `Evaluation-Benchmark-QA` | 韩医文献/本草 | 开放 / 未标注 | [入口](https://oasis.kiom.re.kr/) |
| 🔵 Web/API/DUA | **TCM-Eval** | `Evaluation-Benchmark-QA` | 动态可扩展 | 开放 / 未标注 | [入口](https://tcmeval.bamaidical.com) |
| 🔵 Web/API/DUA | **TCM-Ladder** | `Evaluation-Benchmark-QA` | 多模态 QA | 开放 / 未标注 | [入口](https://tcmladder.com) |
| 🔵 Web/API/DUA | **TCMID (NUS/BIDD)** | `Pharmacology-Omics-Relational` | 方剂–药材–成分–靶点 | 开放 / 未标注 | [入口](https://www.bidd.group/TCMID/) |
| 🔴 Demo/Offline | **ETM-DB** | `Pharmacology-Omics-Relational` | 草药–靶点 | — / 未标注 | [入口](http://biosoft.kaist.ac.kr/etm/) |
| 🔴 Demo/Offline | **TM-MC 东北亚传统药物成分库** | `Pharmacology-Omics-Relational` | v1 约 536 药材，2.0 约 3.4 万化合物 | — / 未标注 | [入口](http://informatics.kiom.re.kr/compound/) |
