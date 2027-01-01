# 中医结直肠癌 AI 资源全栈任务选型总表 (Task Router)

> AUTO-GENERATED VIEW — DO NOT EDIT MANUALLY. Compiled deterministically by `python3 etl/compile_db.py` from SSOT (`contracts/` + `registry/`).

> 当前 SSOT（[`registry/catalog_tcm_crc.jsonl`](../registry/catalog_tcm_crc.jsonl)）共收录 **223** 项核验资源，涵盖**临床数据集、训练语料与开源模型、古籍、诊疗指南与标准、考试评测、药理菌群**。

| AI 任务与研究支柱 | 收录资源数 |
| :--- | ---: |
| **1. 继续预训练与古籍语料 (CPT & Classics)** (`CPT`) | **19** |
| **2. 指令微调与多轮问诊训练 (SFT & Dialogue)** (`SFT`) | **40** |
| **3. 开源中医与中文医疗模型权重 (Open TCM/Medical Models)** (`Model-Backbone`) | **7** |
| **4. 中药药理、菌群与知识图谱 (Pharmacology, Microbiome & RAG-KG)** (`RAG-KG`) | **119** |
| **5. 结直肠癌及中医临床 EHR 与智能体 (Clinical EHR & CRC Agent)** (`Agent-EHR`) | **83** |
| **6. 诊疗指南、临床标准与 AI 报告规范 (Guidelines & Standards)** (`Guideline-Anchor`) | **20** |
| **7. 四诊多模态视觉与针灸空间 (Tongue / Herb / Acupoint VLM)** (`VLM`) | **23** |
| **8. 中医执业考试与能力评测基准 (Exams & Benchmarks / Eval)** (`Eval`) | **48** |

## 1. 继续预训练与古籍语料 (CPT & Classics)（19 项）

> 古籍经典全文、中医教材、行业清洗预训练语料与多模态图文交错语料

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | **GMrepo v3 人类肠道宏基因组结直肠癌专页** | `Pharmacology-Omics-Relational` | 全库 118,965 样本；提供 MeSH: D015179（结直肠肿瘤）专属菌群标志物页面与可编程 REST API | CC BY-NC | [入口](https://gmrepo.humangut.info/phenotypes/D015179/909656) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **结直肠癌多中心前瞻性舌象诊断队列（Sun et al.）** | `Multimodal-Vision-Signal` | 多中心前瞻性结直肠癌临床舌象机器学习队列（*IEEE JBHI* 2026） | 受控申请 | [入口](https://pubmed.ncbi.nlm.nih.gov/40601462/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMPG 2.0 中药植物基因组数据库** | `Pharmacology-Omics-Relational` | 414 种药用植物基因组（含染色体级组装）并关联 11 大中药成分库 | 学术使用 | [入口](http://cbcb.cdutcm.edu.cn/TCMPG2/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **GPGD 全球药典基因组库** | `Pharmacology-Omics-Relational` | 药典物种基因组 | 未标注 | [入口](http://www.gpgenome.com/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **700 项中医药古籍文本** | `Unstructured-Text-Corpus` | 近 700 项古籍文本语料 | 未标注 | [入口](https://github.com/xiaopangxia/TCM-Ancient-Books) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **OpenTCM 妇科古籍知识图谱** | `Knowledge-Graph-Triples` | 约 4.8 万实体 / 15.2 万关系 | 未标注 | [入口](https://github.com/OpenTCM01/OpenTCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **PanckooAI/TCM_Datasets** | `Unstructured-Text-Corpus` | 中医书籍文献高质量文本 | 未标注 | [入口](https://github.com/PanckooAI/TCM_Datasets) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ShizhenGPT 时珍大模型多模态预训练语料** | `Multimodal-Vision-Signal` | 3,256 本中医书籍（~0.5B tokens）+ >5B tokens 网页语料 + 约 135 万张图文交错与合成视觉预训练图 | Apache-2.0 | [入口](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM NER 数据集（伤寒/温病/金匮）** | `Unstructured-Text-Corpus` | 中医古籍 NER 语料 | 未标注 | [入口](https://github.com/Lowryyyy/-) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中医经典全文语料（115 部）** | `Unstructured-Text-Corpus` | 内经/难经/伤寒/金匮/温病等经典全文 | 未标注 | [入口](https://hf-mirror.com/datasets/wangekxy/classical-tcm-canon) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **传统中医学 SFT/Pretrain 集** | `Structured-Clinical-EHR-Cohort` | 医案/典籍/百科约 1GB | 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **智源 BAAI IndustryCorpus2 中医药预训练语料** | `Unstructured-Text-Corpus` | 智源研究院行业高质量清洗语料 2.0「中医药」垂直子集（HF 下载 3,380+） | 见 BAAI 卡 | [入口](https://huggingface.co/datasets/BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **中医古籍知识库** | `Unstructured-Text-Corpus` | 中医古籍数字化 | 未标注 | [入口](http://www.zygj.net/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **中国哲学书电子化计划 ctext** | `Multimodal-Vision-Signal` | 古籍全文（含中医经典） | 混合 | [入口](https://ctext.org/zh) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **书格 Shuge** | `Multimodal-Vision-Signal` | 高清古籍影像（含中医典籍） | 多为公有领域 | [入口](https://www.shuge.org/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **古籍方剂核心数据集 V1.0（中国中医科学院）** | `Ontology-Terminology-Standard` | 双人核验的标准化古籍方剂与病案核心记录 | PHDA 协议 | [入口](https://www.ncmi.cn/phda/dataDetails.do?id=CSTR:17970.11.A008X.202601.4.V1.0&language=en) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **爱如生 · 中国基本古籍库** | `Unstructured-Text-Corpus` | 大规模古籍全文库（商业） | 商业 | [入口](http://www.er07.com/) |
| `L2-TCM-Foundation` | 🔴 Demo/Offline | **OpenTCM 古籍溯源应用仓（注意与妇科 KG 同名区分）** | `Knowledge-Graph-Triples` | 古籍检索溯源工程框架（预期本地 160k_index.jsonl） | 未标注 | [入口](https://github.com/XY1123-TCM/OpenTCM) |
| `L2-TCM-Foundation` | 🔴 Demo/Offline | **书同文 · 中华医典** | `Unstructured-Text-Corpus` | 书同文古籍数字化（中华医典为其产品） | 商业 | [入口](http://www.unihan.com.cn/) |

## 2. 指令微调与多轮问诊训练 (SFT & Dialogue)（40 项）

> 中医单轮知识问答、真实医患多轮问诊对话、国标术语解释与辨证思维链微调集

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例肠癌住院病案 + 5 例名家肠癌医案 + 345 条肠癌多轮问诊 + 41 条古籍病证条文 + 150 题肠癌医考与处方安全评测集 + 19,651 条抗肠癌药理三元组 + 114 条肠道菌群互作三元组 + 12 项指南分期/分子标志物锚点 + 3,642 篇 PubMed 分类题录 + 727 条 IF>=10 问题 + CTCAE/证候/口语本体 | 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **结直肠癌围手术期与化疗毒性真实医患随访语料切片（1,394 条精准主诉挖掘）** | `Instruction-Dialogue-SFT` | 1,394 条患者主诉精准筛选的肠癌术后造口(915)、消化道黏膜炎(598)、化疗腹泻(539)、OIPN(147)、骨髓抑制(138)、DILI(34)、HFS(7) 真实问诊叙事 | Layered Open (Apache-2.0 / Academic-Open per source) | [入口](https://drive.google.com/drive/folders/1zuSNMdIaWo5xNjex_cgmKoZgIj--WJi_) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **HuatuoGPT-II 华佗二代中文中西医与执业医考大模型** | `Open-Model-Weights` | 7B / 13B / 34B 开源中文医疗大模型系列，采用单阶段领域适配方法 | Apache-2.0（学术与合规商用见官方声明） | [入口](https://github.com/FreedomIntelligence/HuatuoGPT-II) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ShizhenGPT 多模态指令数据** | `Multimodal-Vision-Signal` | 文本/视觉/语音/ECG 共约 31.1 万条 | 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ShizhenGPT 李时珍开源多模态中医大模型家族（7B-Omni / 7B-VL / 32B-LLM）** | `Open-Model-Weights` | 7B-Omni / 7B-VL / 32B-LLM 开源权重，覆盖文本与望闻问切多模态中医理解 | Apache-2.0（以官方仓库为准） | [入口](https://github.com/FreedomIntelligence/ShizhenGPT) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCM-DiagCommit 循证辨证决策智能体基准** | `Structured-Clinical-EHR-Cohort` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BAAI IndustryInstruction Health-Medicine 医疗指令微调与评测隔离集** | `Instruction-Dialogue-SFT` | 710 MB 中文医疗高质量 SFT 训练语料（02_）+ 1 MB 物理隔离评测集（04_），已零泄漏分仓 | Apache-2.0 | [入口](https://huggingface.co/datasets/BAAI/IndustryInstruction_Health-Medicine) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Baize 白泽中医药语料库 V3** | `Instruction-Dialogue-SFT` | 约 15.7 万中医 QA | 未标注 | [入口](https://hf-mirror.com/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BenTsao / BenCao 本草（原华驼）知识图谱增强医疗大模型** | `Open-Model-Weights` | 哈工大 SCIR 实验室开源医学知识图谱指令微调框架与 LoRA 权重 | Apache-2.0（仅限研究用途，见仓库） | [入口](https://github.com/SCIR-HI/Huatuo-Llama-Med-Chinese) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BianQue 扁鹊多轮主动追问医疗对话大模型** | `Open-Model-Weights` | 基于 ChatGLM 与 BianQueCorpus 构建的主动追问式中文医疗对话模型 | Apache-2.0 / 学术研究（见仓库） | [入口](https://github.com/scutcyr/BianQue) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CME-AQA 针灸推拿动作质量评估数据集** | `Multimodal-Vision-Signal` | 针灸/推拿各 61 名受试者第一+第三人称同步视频 | 见仓库 | [入口](https://researchdata.durham.ac.uk/collections/r1jm214p229) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CMtMedQA（仲景）** | `Instruction-Dialogue-SFT` | 68,023 条真实医患多轮问诊（实测全量 167 MB；已抽提 345 条肠癌问诊物化入仓 crc_dialogues_sft.jsonl） | Apache-2.0 | [入口](https://hf-mirror.com/datasets/Suprit/CMtMedQA) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ChatMed KG** | `Knowledge-Graph-Triples` | 中医知识图谱 | 未标注 | [入口](https://github.com/ywjawmw/TCM_KG) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ChatMed_Consult_Dataset** | `Instruction-Dialogue-SFT` | 50w+ 在线问诊+回复 | 未标注 | [入口](https://hf-mirror.com/datasets/michaelwzhu/ChatMed_Consult_Dataset) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ChiMed 中文医疗多阶段语料（Qilin-Med）** | `Instruction-Dialogue-SFT` | 约 3 GB 中文医疗 CPT / SFT / DPO 多阶段训练数据 | 未标注 | [入口](https://huggingface.co/datasets/williamliu/ChiMed) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Chinese-medical-dialogue-data** | `Instruction-Dialogue-SFT` | 中文医疗对话（多科室） | 未标注 | [入口](https://github.com/Toyhom/Chinese-medical-dialogue-data) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **DISC-Med-SFT** | `Instruction-Dialogue-SFT` | 约 47 万医疗对话 SFT | 未标注 | [入口](https://hf-mirror.com/datasets/Flmc/DISC-Med-SFT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **HWTCM-SFT-v1 中医微调数据集** | `Instruction-Dialogue-SFT` | 魔搭社区托管的中医监督微调对话/指令数据 | 未标注 | [入口](https://www.modelscope.cn/datasets/huangxp/hwtcm-sft-v1) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Huatuo-26M** | `Instruction-Dialogue-SFT` | 约 2600 万中文医疗 QA（含中医） | 未标注 | [入口](https://github.com/FreedomIntelligence/Huatuo-26M) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **IMCS-21** | `Instruction-Dialogue-SFT` | 约 4116 场儿科问诊+标注 | 未标注 | [入口](https://github.com/lemuria-wchen/imcs21) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Liavan 中医多选题数据集** | `Evaluation-Benchmark-QA` | 中医专业多选问答评测数据（HF 累计下载 650+） | 未标注 | [入口](https://huggingface.co/datasets/Liavan/Traditional-Chinese-Medicine-Multiple_choice_question) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **MedChatZH 中医问诊数据** | `Instruction-Dialogue-SFT` | 中文医疗问诊 | 未标注 | [入口](https://hf-mirror.com/datasets/tyang816/MedChatZH) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **PromptCBLUE** | `Instruction-Dialogue-SFT` | CBLUE 16 任务指令化 | 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ShenNong-TCM-LLM 神农开源中医药大模型** | `Open-Model-Weights` | 面向中医药传承、方剂与辨证问答的 LoRA 开源中医大模型 | Apache-2.0（见仓库） | [入口](https://github.com/michael-wzhu/ShenNong-TCM-LLM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ShenNong_TCM_Dataset** | `Instruction-Dialogue-SFT` | 中医药指令数据 | 未标注 | [入口](https://hf-mirror.com/datasets/michaelwzhu/ShenNong_TCM_Dataset) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Sunsimiao 孙思邈开源中文医疗与中医大模型** | `Open-Model-Weights` | 基于 Baichuan/ChatGLM/Qwen 等底座微调的开源中文医疗与中医大模型系列 | Apache-2.0 / 见仓库模型协议 | [入口](https://github.com/thomas-yanxin/Sunsimiao) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **SylvanL 中医标准术语与方药指令集（SFT）** | `Ontology-Terminology-Standard` | 12,889 条融合 ICD-10、中医国标疾病证候、方剂（含君臣佐使）、中药与穴位解释指令 | 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **SylvanL 中医考试题库（TCM-Exam）** | `Evaluation-Benchmark-QA` | 中医综合考试选择题集（HF 累计下载 1,300+） | 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Exam) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-Ladder 文本部分** | `Instruction-Dialogue-SFT` | 官方全量 29,262 题（单选/多选 12,778 + 填空 7,682 + 视觉 8,802）+ 539 药材图 + 49 视频（实测 4.5 GB；文本肠癌考题已物化入 crc_exam_bench.jsonl） | Apache-2.0 | [入口](https://github.com/orangeshushu/TCM-Ladder) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | **TCM-QG 文献问题生成（CHIP2020）** | `Knowledge-Graph-Triples` | 约 5000 文本、1.3 万问答 | CC BY-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86895) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMChat-dataset-600k** | `Instruction-Dialogue-SFT` | 中药知识问答与推荐指令数据 | 未标注 | [入口](https://hf-mirror.com/datasets/ZJUFanLab/TCMChat-dataset-600k) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TechTCM / TCMQA（含执业中医师人类基线）** | `Evaluation-Benchmark-QA` | 33,872 道多选题 + 5,250 道 102 名执业中医师标注题（实测 Parquet 10 MB；含人类医生正确率基线的肠癌题已物化入 crc_exam_bench.jsonl） | Academic-Open (HF TechTCM/TCMQA) | [入口](https://huggingface.co/datasets/TechTCM/TCMQA) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Zhongjing / CMLM-ZhongJing 仲景开源中医多轮问诊大模型** | `Open-Model-Weights` | 完整 CPT+SFT+RLHF 流程的中医大模型系列（含轻量级 ZhongJing-2-1.8B） | Apache-2.0 / 学术研究（见仓库） | [入口](https://github.com/pariskang/CMLM-ZhongJing) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **cMedQA2** | `Instruction-Dialogue-SFT` | 约 10.8 万问 / 20 万答 | 研究用 | [入口](https://github.com/zhangsheng93/cMedQA2) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **webMedQA** | `Instruction-Dialogue-SFT` | 约 6.3 万在线问诊问 | 未标注 | [入口](https://github.com/hejunqing/webMedQA) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中国药典一部指令数据** | `Instruction-Dialogue-SFT` | 基于《中国药典》一部构建 KnowledgeQA + PrescriptionWriting | 未标注 | [入口](https://github.com/QLU-NLP/BianCang/tree/main/ChP-TCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **传统中医学 SFT/Pretrain 集** | `Structured-Clinical-EHR-Cohort` | 医案/典籍/百科约 1GB | 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **针灸症状–穴位 QA 数据集** | `Instruction-Dialogue-SFT` | 2000 条针灸症状–穴位问答对 | 未标注 | [入口](https://github.com/zxy3129966326-oss/acupuncture-qa-dataset) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **MedDialog 中英医疗对话** | `Instruction-Dialogue-SFT` | 中文约 110 万场医患对话 | 需同意 HF 条款 | [入口](https://hf-mirror.com/datasets/medical_dialog) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **TCM-Ladder** | `Evaluation-Benchmark-QA` | 多模态 QA | Apache-2.0 | [入口](https://tcmladder.com) |

## 3. 开源中医与中文医疗模型权重 (Open TCM/Medical Models)（7 项）

> 可直接用于结直肠癌专病 LoRA/SFT 微调或零样本对比基线的开源模型家族

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **HuatuoGPT-II 华佗二代中文中西医与执业医考大模型** | `Open-Model-Weights` | 7B / 13B / 34B 开源中文医疗大模型系列，采用单阶段领域适配方法 | Apache-2.0（学术与合规商用见官方声明） | [入口](https://github.com/FreedomIntelligence/HuatuoGPT-II) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ShizhenGPT 李时珍开源多模态中医大模型家族（7B-Omni / 7B-VL / 32B-LLM）** | `Open-Model-Weights` | 7B-Omni / 7B-VL / 32B-LLM 开源权重，覆盖文本与望闻问切多模态中医理解 | Apache-2.0（以官方仓库为准） | [入口](https://github.com/FreedomIntelligence/ShizhenGPT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BenTsao / BenCao 本草（原华驼）知识图谱增强医疗大模型** | `Open-Model-Weights` | 哈工大 SCIR 实验室开源医学知识图谱指令微调框架与 LoRA 权重 | Apache-2.0（仅限研究用途，见仓库） | [入口](https://github.com/SCIR-HI/Huatuo-Llama-Med-Chinese) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BianQue 扁鹊多轮主动追问医疗对话大模型** | `Open-Model-Weights` | 基于 ChatGLM 与 BianQueCorpus 构建的主动追问式中文医疗对话模型 | Apache-2.0 / 学术研究（见仓库） | [入口](https://github.com/scutcyr/BianQue) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ShenNong-TCM-LLM 神农开源中医药大模型** | `Open-Model-Weights` | 面向中医药传承、方剂与辨证问答的 LoRA 开源中医大模型 | Apache-2.0（见仓库） | [入口](https://github.com/michael-wzhu/ShenNong-TCM-LLM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Sunsimiao 孙思邈开源中文医疗与中医大模型** | `Open-Model-Weights` | 基于 Baichuan/ChatGLM/Qwen 等底座微调的开源中文医疗与中医大模型系列 | Apache-2.0 / 见仓库模型协议 | [入口](https://github.com/thomas-yanxin/Sunsimiao) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Zhongjing / CMLM-ZhongJing 仲景开源中医多轮问诊大模型** | `Open-Model-Weights` | 完整 CPT+SFT+RLHF 流程的中医大模型系列（含轻量级 ZhongJing-2-1.8B） | Apache-2.0 / 学术研究（见仓库） | [入口](https://github.com/pariskang/CMLM-ZhongJing) |

## 4. 中药药理、菌群与知识图谱 (Pharmacology, Microbiome & RAG-KG)（119 项）

> 抗肠癌中药药理库、免疫肿瘤靶点、药效转录谱、肠道菌群互作、药典与证候本体

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | **GB/T 16751 中医临床诊疗术语国家标准（病/证/治法 + 仓内肠癌口语映射）** | `Clinical-Guideline-Standard` | GB/T 16751.1/2/3 国家标准官方入口 + 仓内 198 条肠癌口语四诊标准映射表 | CC BY 4.0（仓内映射表）；国标原文见国家标准全文公开系统 | [直达](../db/ontology/symptom_mapping_gbt.tsv) |
| `L0-CRC-Core` | 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例肠癌住院病案 + 5 例名家肠癌医案 + 345 条肠癌多轮问诊 + 41 条古籍病证条文 + 150 题肠癌医考与处方安全评测集 + 19,651 条抗肠癌药理三元组 + 114 条肠道菌群互作三元组 + 12 项指南分期/分子标志物锚点 + 3,642 篇 PubMed 分类题录 + 727 条 IF>=10 问题 + CTCAE/证候/口语本体 | 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **WHO ICD-11 第 26 章传统医学病证本体（TM1 478 码）与结直肠癌 2B90–2B93 编码表（仓内已物化）** | `Ontology-Terminology-Standard` | 510 条官方 WHO ICD-11 编码（478 条第 26 章 TM1 病证及 PL01 中药不良事件码 + 32 条结直肠癌 2B90–2B93 码） | CC BY-ND 3.0 IGO (WHO ICD-11 Reference) | [直达](../db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl) |
| `L0-CRC-Core` | ✅ 仓内已物化非版权结构化指南锚点 | **中华中医药学会 / 中国中西医结合学会 结直肠癌诊疗指南与专家共识（官方元数据索引）** | `Clinical-Guideline-Standard` | 12 项非版权结直肠癌分期/围治疗期–标准证型–经方/中成药–分子标志物结构化锚点（严守零版权 PDF 红线） | Copyrighted — Metadata & Official Index Only | [入口](https://www.cacm.org.cn/) |
| `L0-CRC-Core` | ✅ 仓内已物化双向安全与协同知识表（含炮制与途径解耦） | **泛中医与结直肠癌双向用药安全及协同交互知识库（十八反十九畏/极量/途径解耦/中西药交互）** | `Clinical-Guideline-Standard` | 65 条结构化中药配伍/极量/检验红线与中西药双向交互（附 WHO ATC / UniProt / CTCAE NCIt 分子锚点） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **结直肠癌中医药注册临床试验(82)、PMC-OA 循证文献(203)与 Dev70 病例报告锚点表（仓内已物化·零 Eval30 泄漏）** | `Unstructured-Text-Corpus` | 303 条结直肠癌中医药循证锚点（82 ClinicalTrials.gov 试验 + 203 PMC-OA 同行评审研究 + 18 PMC-OA Dev70 病例报告，与 Eval30 零重叠） | Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl) |
| `L0-CRC-Core` | ✅ 仓内已物化公开文献种子规则卡（review_status=pending_clinician） | **结直肠癌名老中医辨证与随证加减 IF-THEN 规则卡种子库（待临床专家勾选审定）** | `Knowledge-Graph-Triples` | 28 条结构化结直肠癌 IF-THEN 随证加减规则卡（全部标注 pending_clinician 待名医勾选审定） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **ClinicalTrials.gov 结直肠癌中医药与针灸临床试验全量注册库（82 项）** | `Structured-Clinical-EHR-Cohort` | 82 项结直肠癌中医药/针灸/艾灸/草药注册临床试验完整 JSON 与结构化摘要表（已物化入仓） | Public Domain (US NLM ClinicalTrials.gov) | [入口](https://clinicaltrials.gov/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **DongYuan 东垣中西医结合脾胃病诊疗框架** | `Portal-Index-Meta` | 面向脾胃/消化系统疾病的中西医双模型知识推理数据与代码 | 未标注 | [入口](https://github.com/DYJG-research/DongYuan) |
| `L0-CRC-Core` | 🟢 AI-Ready | **GMrepo v3 人类肠道宏基因组结直肠癌专页** | `Pharmacology-Omics-Relational` | 全库 118,965 样本；提供 MeSH: D015179（结直肠肿瘤）专属菌群标志物页面与可编程 REST API | CC BY-NC | [入口](https://gmrepo.humangut.info/phenotypes/D015179/909656) |
| `L0-CRC-Core` | 🟢 AI-Ready | **ITCM 整合中医药药效转录组平台** | `Pharmacology-Omics-Relational` | 25,857 方剂 + 496 个中药活性成分的 1,488 条统一 RNA-seq 扰动转录谱（支持 CMap/GSEA 逆向匹配肠癌差异基因） | 学术使用 | [入口](http://itcm.biotcm.net/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **MSK-CHORD 2024 结直肠癌多模态纵向真实世界 EHR 队列（5,543 例 / 52 万时间轴事件）** | `Structured-Clinical-EHR-Cohort` | 5,543 例唯一结直肠癌患者（27 项临床/转移/总生存 OS 字段）+ 5,543 份肿瘤样本（26 项 MSI/TMB/病理分期字段）+ 520,207 条真实纵向 EHR 时间轴事件（Diagnosis 338,226 / Lab_Test 108,451 / Treatment 38,435 / Surgery 18,882 / Sequencing 5,584 / Sample acquisition 5,584 / Pathology 5,045） | CC BY 4.0 / MSK-CHORD Open Clinical-Genomic Cohort (Nature 2024) | [入口](https://www.cbioportal.org/study/summary?id=msk_chord_2024) |
| `L0-CRC-Core` | 🟢 AI-Ready | **OpenFDA FAERS 结直肠癌化疗方案与联用草药真实世界不良事件信号集** | `Structured-Clinical-EHR-Cohort` | 16 种结直肠癌核心药物与常用补益/活血草药 FAERS 真实世界不良事件聚合信号 | Public Domain (US FDA) | [入口](https://open.fda.gov/apis/drug/event/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **PMC Open Access 结直肠癌中医药循证全文与 PubTator3 生物实体库（248 篇）** | `Unstructured-Text-Corpus` | 218 篇 CRC+TCM 临床试验/队列研究 + 30 篇完整病例报告（18 篇 Dev70 锚点已入仓，12 篇 Eval30 物理隔离在 04_ 评测区） | CC BY 4.0 (PMC Open Access Subset) | [入口](https://pmc.ncbi.nlm.nih.gov/tools/openftlist/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **ScienceDB 中西医结合结直肠癌预后因果分析代码集** | `Portal-Index-Meta` | 吉林省中西医结合医院肛肠/肿瘤团队 COADREAD 遗传因果与预后分析配套数据代码 | 见 ScienceDB | [入口](https://doi.org/10.57760/sciencedb.0140t) |
| `L0-CRC-Core` | 🟢 AI-Ready | **SymMap 2.0（症状–UMLS 肠癌映射）** | `Ontology-Terminology-Standard` | SymMap v2.0 官方开放表与结直肠癌网络（SMDE07348 D015179 / SMDE07339 D003110：257 味中药、719 靶基因、2,108 分子；核心链路已物化入 crc_pharmacology_kg.tsv） | 学术使用 | [入口](http://www.symmap.org/download/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **TCGA-COAD & TCGA-READ (NCI GDC) 结直肠癌临床随访与生存队列** | `Structured-Clinical-EHR-Cohort` | 633 例 TCGA 结肠癌与直肠癌临床分期、治疗方案与长期生存随访数据 | Public Domain (NCI GDC Open Access) | [入口](https://portal.gdc.cancer.gov/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **TCMIO 中医药免疫肿瘤学数据库** | `Pharmacology-Omics-Relational` | 1,493 首药典复方、618 味中药、16,437 成分、400 肿瘤免疫靶点（实测 9 个官方开放下载包共 50.9 MB；12 肠癌免疫靶点全链路已物化入 crc_pharmacology_kg.tsv） | 学术使用 | [入口](http://tcmio.xielab.net/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **cBioPortal 多中心结直肠癌临床与分子分型队列（5 队列共 9,350 例，含中山大学/中科院中国队列）** | `Structured-Clinical-EHR-Cohort` | 5 大公开结直肠癌队列 9,350 名患者临床分期/生存/KRAS-BRAF-MSI 分子特征（含中山肿瘤 1,015 例、上海 146 例） | Academic-Open (cBioPortal / MSK / SYSUCC) | [入口](https://www.cbioportal.org/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **gutMGene v2.0 肠道菌群与代谢物靶基因库** | `Pharmacology-Omics-Relational` | 4,860 条文献因果/相关关联 + 2,476,040 条人类与小鼠代谢重构关联 | CC BY-NC 4.0 | [入口](http://bio-computing.hrbmu.edu.cn/gutmgene) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **CACA《中国肿瘤整合诊治指南（结直肠癌 / 中西医整合）》官方索引** | `Clinical-Guideline-Standard` | 中国抗癌协会结直肠癌整合诊治与中西医结合康复指南官方索引 | Copyrighted — Official Metadata Index Only | [入口](http://www.caca.org.cn/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **CancerHSP v1.3 抗癌中药系统药理学库** | `Multimodal-Vision-Signal` | 2,439 抗癌中药、3,575 成分、832 靶点、45 株大肠癌细胞系（641 条 HCT116/HT-29/SW480/LoVo/Caco-2 等实测 IC50 活性已物化入 crc_pharmacology_kg.tsv） | 学术使用 | [入口](https://old.tcmsp-e.com/CancerHSP.php) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **Evi-BERT 中医临床 RCT 证据抽取语料** | `Multimodal-Vision-Signal` | 覆盖结直肠癌、中风等 11 个国家中医药优势病种共 24,244 条中文 RCT 证据标注与 113 条抽取规则 | CC BY（论文） | [入口](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2024.1454945/full) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **HERB 2.0 本草组鉴（肿瘤检索）** | `Multimodal-Vision-Signal` | 6,892 中药、44,595 成分、6,743 方剂、8,558 临床试验（可按 Colorectal Neoplasms / DisGeNET 过滤） | 学术使用 | [入口](http://herb.ac.cn/v2) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **MASI 菌群–活性物质互作库** | `Pharmacology-Omics-Relational` | 806 种微生物、119 种草药活性物质、11,215 条物质↔菌群↔疾病互作记录 | 学术使用 | [入口](https://www.aiddlab.com/MASI/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **MicrobeTCM 中医药微生物组数据库** | `Pharmacology-Omics-Relational` | 171 种疾病（含结直肠疾病）、725 种微生物、1,468 首方剂、1,032 味中药、35 组针灸处方对菌群调控记录 | 学术使用 | [入口](https://www.microbetcm.com) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **ccTCM 肿瘤相关中药定量成分库** | `Multimodal-Vision-Signal` | 273 味抗肿瘤药材、1,449 个定量化学成分与癌症信号通路关联 | 学术使用 | [入口](http://www.cctcm.org.cn) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **结直肠癌术前中医证候–肠道菌群配对队列** | `Ontology-Terminology-Standard` | 109 例排除手术/化疗干扰的初治结直肠癌患者中医证型与粪便菌群测序研究 | 学术 | [入口](https://pmc.ncbi.nlm.nih.gov/articles/PMC10623286/) |
| `L0-CRC-Core` | ⚠️ 远端服务器宕机 (HTTP 502/Timeout) | **NPACT 植物源抗癌化合物活性靶点库** | `Multimodal-Vision-Signal` | 1,574 个经实验验证的植物抗癌化合物（含结肠癌等细胞系 IC50/EC50/GI50 与体内外活性） | 学术使用 | [入口](http://crdd.osdd.net/raghava/npact/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NCI CTCAE v5.0 & v6.0 全量肿瘤不良事件分级与 MedDRA 跨版本映射表（仓内已物化）** | `Clinical-Guideline-Standard` | 合并 CTCAE v5.0（837 项）与 v6.0（850 项）共 897 条全瘤种不良事件 1–5 级标准与 MedDRA 编码 | Public Domain (US NCI) | [直达](../db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **肿瘤核心药物 FDA 说明书/ATC、肝毒性(LiverTox/DILIrank)、药物基因组学(ClinPGx)与 Major DDI 融合安全库（仓内已物化）** | `Pharmacology-Omics-Relational` | 1310 条官方监管与药理安全记录（16 OpenFDA 说明书/ATC + 54 NIH LiverTox 肝损 + 14 FDA DILIrank/DILIst + 733 ClinPGx 药物基因组注释 + 493 DDInter 2.0 Major DDI） | Layered Open (US Public Domain / CC BY-SA 4.0 / CC BY-NC 4.0) | [直达](../db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **CMAUP** | `Pharmacology-Omics-Relational` | 有用植物（含中药）多靶点活性/通路/疾病景观 | 学术使用 | [入口](https://www.bidd.group/CMAUP/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **CTD 比较毒理基因组学数据库（化合物词表、基因通路与疾病通路）** | `Pharmacology-Omics-Relational` | CTD_chemicals、CTD_genes_pathways、CTD_diseases_pathways 官方全量 TSV.GZ（MeSH/CAS/KEGG/Reactome 桥接） | Academic-Open (CTD) | [入口](https://ctdbase.org/downloads/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ClinPGx (PharmGKB) 官方药物基因组学全量临床注释与药物标签库** | `Pharmacology-Omics-Relational` | 6 套官方全量 ZIP（5,186 临床注释、药物/基因/标签/通路；733 条 CRC+CYP450 注释已物化入仓） | CC BY-SA 4.0 | [入口](https://www.clinpgx.org/downloads) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **DCABM-TCM** | `Pharmacology-Omics-Relational` | 方剂/草药入血原型与代谢物 + 检测条件（约 1816 个有结构入血成分） | 未标注 | [入口](http://bionet.ncpsb.org.cn/dcabm-tcm/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **DDInter 2.0 西药药物相互作用数据库（全量 ATC 切片与 CRC 3,300 条 DDI）** | `Pharmacology-Omics-Relational` | 全量 ATC 分类 DDI 开源表 + 3,300 条结直肠癌核心药物 DDI（其中 493 条 Major DDI 已物化入仓） | CC BY-NC 4.0 / Academic Open | [入口](https://ddinter2.scbdd.com/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NIH NCBI LiverTox 药物与中草药肝毒性全量 XML 语料库** | `Pharmacology-Omics-Relational` | 1,300+ 药物与草药/膳食补充剂肝毒性 A–E 分级官方 NXML 章节（54 条 CRC+草药核心切片已物化入仓） | Public Domain (US NIH/NIDDK) | [入口](https://ftp.ncbi.nlm.nih.gov/pub/litarch/29/31/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NPASS** | `Pharmacology-Omics-Relational` | 天然产物活性/靶点 | 学术使用 | [入口](http://bidd.group/NPASS/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NPASS 3.0（2026 大版本更新）** | `Pharmacology-Omics-Relational` | 204,023 天然产物、48,940 物种、8,764 靶点、104.8 万实验活性记录、3.5 万毒性与 9,713 定量 ADME 记录 | 开放获取 | [入口](https://bidd.group/NPASS/index.php) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **PMC-Patients-V2 真实临床病例摘要大库（250,294 例全库 + 4,257 例结直肠癌专病切片）** | `Structured-Clinical-EHR-Cohort` | 250,294 例来自 PubMed Central OA 的真实英文临床病例摘要（254.99 MB GZ / 798.48 MB 原始 JSON）+ 预提取 4,257 例结直肠癌专病病例切片（含 PMID、年龄、性别、完整诊疗经过） | CC BY-SA 4.0 (PMC Open Access / Scientific Data 2023) | [入口](https://huggingface.co/datasets/zhengyun21/PMC-Patients) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **PharmGEO** | `Pharmacology-Omics-Relational` | 药物响应转录组图谱 | 未标注 | [入口](http://www.pharmgeo.net/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **SIDER 4.1 & OnSIDES FDA 说明书不良反应结构化关系库** | `Pharmacology-Omics-Relational` | SIDER 4.1 全 5 张不良反应/适应症/频次表 + OnSIDES FDA 说明书 MedDRA 提取工具与表 | CC BY-NC-SA 4.0 (SIDER) / MIT (OnSIDES) | [入口](http://sideeffects.embl.de/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **SymMap 2.0** | `Pharmacology-Omics-Relational` | 草药–中医症状–西医症状–成分–靶点–疾病，可下关系表 | 学术使用 | [入口](http://www.symmap.org/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMCPD 中医临床纵向复诊医案与网络药理一体化数据库（4,895 患者 × 12,900 诊次）** | `Structured-Clinical-EHR-Cohort` | 4,895 名患者 × 12,900 条纵向多诊次中医记录 + 63,192 条带精确克剂量与单位的诊次-中药关系 + 60,689 条诊次-症状 + 11,879 条诊次-证候 + 712 中药/12,640 成分/20,965 靶点 + 现成 Neo4j 图谱（53,823 节点 / 155,155 边） | CC BY 4.0 | [入口](https://zenodo.org/records/20929034) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMNetPharma (TCMNP) 中药网络药理开源表** | `Pharmacology-Omics-Relational` | 托管于 HuggingFace 的结构化中药网络药理关系数据集（HF 下载 900+） | 见数据卡 | [入口](https://huggingface.co/datasets/Zenodo-ML/TCMNetPharma-TCMNP-Traditional-Chinese-Medicine-Network-Pharmacology-Data) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMPG 2.0 中药植物基因组数据库** | `Pharmacology-Omics-Relational` | 414 种药用植物基因组（含染色体级组装）并关联 11 大中药成分库 | 学术使用 | [入口](http://cbcb.cdutcm.edu.cn/TCMPG2/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **US FDA DILIrank v2.0 & DILIst 官方肝损伤风险分级库** | `Pharmacology-Omics-Relational` | FDA DILIrank v2（1,336 药）+ DILIst（1,279 药）官方肝毒性分级（14 项 CRC 药物切片已物化入仓） | Public Domain (US FDA) | [入口](https://www.fda.gov/science-research/liver-toxicity-knowledge-base-ltkb/drug-induced-liver-injury-rank-dilirank-2-dataset) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **Zenodo 12,366 例人工核验中医真实临床医案集（含 102 例肠癌医案 · JSON/CSV）** | `Structured-Clinical-EHR-Cohort` | 12,366 条经人工核验的中国核心期刊公开发表真实中医医案（JSON 30.76 MB + CSV 30.18 MB，MD5 与 Zenodo 官方 100% 一致；含 102 例严格肠癌医案，覆盖主诉、舌脉、辨证、精确药味克剂量与复诊转归） | CDLA-Sharing-1.0 | [入口](https://zenodo.org/records/17097284) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **BATMAN-TCM 2.0** | `Pharmacology-Omics-Relational` | 中药成分–靶蛋白已知/预测互作，支持靶反查成分 | 学术使用 | [入口](http://bionet.ncpsb.org.cn/batman-tcm/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **CIGS** | `Portal-Index-Meta` | 化学诱导基因签名 | 未标注 | [入口](https://cigs.iomicscloud.com/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **DHerbKB** | `Portal-Index-Meta` | 慢性肾病饮食与中药查询 | 未标注 | [入口](https://dherbkb.hywanglab.org.cn/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **ETCM 2.0 方剂模块** | `Portal-Index-Meta` | 古代方剂 + 中成药（NGDC 记 4.8 万方） | 学术 | [入口](http://www.tcmip.cn/ETCM2/front/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **GNDC 天然成分库** | `Pharmacology-Omics-Relational` | 基因编码天然多样成分 | 未标注 | [入口](https://cbcb.cdutcm.edu.cn/gndc/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **GPGD 全球药典基因组库** | `Pharmacology-Omics-Relational` | 药典物种基因组 | 未标注 | [入口](http://www.gpgenome.com/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **HerbComb** | `Portal-Index-Meta` | 中药配伍 | 未标注 | [入口](https://herbcomb.com/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **MRCLinkdb** | `Pharmacology-Omics-Relational` | 代谢物–受体–细胞链接库 | 未标注 | [入口](https://www.cellknowledge.com.cn/mrclinkdb) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **MetaboLights** | `Pharmacology-Omics-Relational` | 通用代谢组库（含中药代谢研究数据） | CC0 | [入口](https://www.ebi.ac.uk/metabolights/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **NP-TCMtarget 转录组整合靶点药理库** | `Pharmacology-Omics-Relational` | 结合转录组扰动与草药成分的靶点级网络药理分析平台 | 学术使用 | [入口](http://www.bcxnfz.top/NP-TCMtarget) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **NPBS Atlas** | `Portal-Index-Meta` | 天然产物与生物来源图谱 | 未标注 | [入口](https://biochemai.cstspace.cn/npbs/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **RDF-TCM** | `Knowledge-Graph-Triples` | 基于 TCMGeneDIT 的中医药 RDF 知识 | 开放 | [入口](http://www.open-biomed.org.uk/rdf-tcm) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **SNOMED CT 中医语义网络扩展（Concept 723688009）** | `Multimodal-Vision-Signal` | 面向国际临床术语互操作的传统医学概念与性味归经扩展框架 | SNOMED 协议 | [入口](https://www.snomed.org/snomed-in-action/digital-health-china-2-of-2) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCM-ADIP** | `Portal-Index-Meta` | 中医治疗阿尔茨海默病平台 | 未标注 | [入口](https://cbcb.cdutcm.edu.cn/TCM-ADIP) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCM-Suite 本草组学与网络药理平台** | `Pharmacology-Omics-Relational` | 整合分子标记鉴定与约 70.4 万化学成分–靶点–疾病网络 | 学术使用 | [入口](http://tcm-suite.aimicrobiome.cn) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCM2COVID** | `Portal-Index-Meta` | 抗 COVID-19 中药作用与机制 | 未标注 | [入口](http://zhangy-lab.cn/tcm2covid) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCMAP** | `Portal-Index-Meta` | 中医治疗急性胰腺炎数据库 | 未标注 | [入口](https://cellknowledge.com.cn/tcmap) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCMKD 知识发现平台** | `Portal-Index-Meta` | 中医药知识发现 | 未标注 | [入口](https://cbcb.cdutcm.edu.cn/TCMKD) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCMM 中医药现代化融合知识库** | `Knowledge-Graph-Triples` | 20 类中医与生物概念、46 类关系，共 3,447,023 条整合记录 | 学术使用 | [入口](https://www.tcmm.net.cn) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCMToxDB** | `Pharmacology-Omics-Relational` | 中药毒性数据 | 未标注 | [入口](https://www.sdu-idea.cn/TCMToxDB) |
| `L1-CRC-Adjacent` | 🔴 Demo/Offline | **CEMTDD 中国民族药库** | `Pharmacology-Omics-Relational` | 维吾尔/哈萨克等民族药草药–化合物–靶点–疾病（约 621 草药） | 未标注 | [入口](http://www.cemtdd.com/) |
| `L1-CRC-Adjacent` | 🔴 Demo/Offline | **HIM 草药体内代谢库** | `Pharmacology-Omics-Relational` | 草药成分体内代谢 | 未标注 | [入口](http://www.bioinformatics.org.cn) |
| `L1-CRC-Adjacent` | 🔴 Demo/Offline | **HIT 2.0** | `Pharmacology-Omics-Relational` | 人工审核草药成分–靶点（约 1237 成分/2208 靶点） | 未标注 | [入口](http://hit2.badd-cao.net/) |
| `L1-CRC-Adjacent` | 🔴 Demo/Offline | **P450R** | `Portal-Index-Meta` | P450 反应库 | 未标注 | [入口](http://www.cellknowledge.com.cn/p450rdb) |
| `L1-CRC-Adjacent` | 🔴 Demo/Offline | **TCMSP / TCMSP 2.3** | `Pharmacology-Omics-Relational` | 草药–成分–靶点–疾病 + ADME/OB/DL 参数 | 学术使用 | [入口](https://tcmsp-e.com/tcmsp.php) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **174 首经典名方君臣佐使与药典核对剂量结构化数据集（仓内已物化）** | `Knowledge-Graph-Triples` | 174 首经典名方共 1249 条规范化药味组成、药典核对克重剂量与『君臣佐使』角色标注 | CC BY 4.0 | [直达](../db/packs/crc-tcm/classics_rag/classical_formulas_174.jsonl) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中国药典 115 条中药审方安全规则、毒性极量核验、155 炮制别名与 42 替代修复组（仓内已物化）** | `Clinical-Guideline-Standard` | 342 条结构化药典审方与处方自动修复记录（115 安全规则 + 30 毒性剂量核验 + 155 炮制别名毒变映射 + 42 功效替代组） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Awesome-TCM-LLM** | `Portal-Index-Meta` | 92 模型 / 85 数据集 / 157 论文 | 未标注 | [入口](https://github.com/tyang816/Awesome-TCM-LLM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BenTsao / BenCao 本草（原华驼）知识图谱增强医疗大模型** | `Open-Model-Weights` | 哈工大 SCIR 实验室开源医学知识图谱指令微调框架与 LoRA 权重 | Apache-2.0（仅限研究用途，见仓库） | [入口](https://github.com/SCIR-HI/Huatuo-Llama-Med-Chinese) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | **CMeKG** | `Knowledge-Graph-Triples` | 中文医学知识图谱 | 未标注 | [入口](https://github.com/king-yyf/CMeKG_tools) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ChatMed KG** | `Knowledge-Graph-Triples` | 中医知识图谱 | 未标注 | [入口](https://github.com/ywjawmw/TCM_KG) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **KNApSAcK KAMPO 汉方库** | `Structured-Clinical-EHR-Cohort` | 约 1581 处方 / 278 生药，可下载 | 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **LOTUS 天然产物化学结构与生物物种关系库（2026-04-13 CC0 冻结版）** | `Pharmacology-Omics-Relational` | 276,000+ 天然产物结构–物种关系（含精确 InChIKey、SMILES 与 NCBI TaxID，105.8 MB 压缩归档） | CC0-1.0 | [入口](https://zenodo.org/records/19360665) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **OpenTCM 妇科古籍知识图谱** | `Knowledge-Graph-Triples` | 约 4.8 万实体 / 15.2 万关系 | 未标注 | [入口](https://github.com/OpenTCM01/OpenTCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **SylvanL 中医标准术语与方药指令集（SFT）** | `Ontology-Terminology-Standard` | 12,889 条融合 ICD-10、中医国标疾病证候、方剂（含君臣佐使）、中药与穴位解释指令 | 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-MKG 多维中医药知识图谱（古籍–方剂–药材–证候）** | `Knowledge-Graph-Triples` | 多维中医药实体关系知识图谱，含中药、方剂、症状、证候与文献出处三元组 | Academic-Open | [入口](https://github.com/ZJU-BDI/TCM-MKG) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | **TCM-QG 文献问题生成（CHIP2020）** | `Knowledge-Graph-Triples` | 约 5000 文本、1.3 万问答 | CC BY-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86895) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMBank** | `Portal-Index-Meta` | 含方剂–疾病关系 | 未标注 | [入口](http://tcmbank.cn/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM_knowledge_graph** | `Knowledge-Graph-Triples` | 大型中医 KG | 未标注 | [入口](https://github.com/AI-HPC-Research-Team/TCM_knowledge_graph) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Tianchi2020 中医药 NER** | `Unstructured-Text-Corpus` | 竞赛 NER 数据 | 未标注 | [入口](https://github.com/menghuanlater/Tianchi2020ChineseMedicineNER) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **awesome_Chinese_medical_NLP** | `Knowledge-Graph-Triples` | 大量语料/KG/榜单 | 未标注 | [入口](https://github.com/GanjinZero/awesome_Chinese_medical_NLP) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中国药典一部指令数据** | `Instruction-Dialogue-SFT` | 基于《中国药典》一部构建 KnowledgeQA + PrescriptionWriting | 未标注 | [入口](https://github.com/QLU-NLP/BianCang/tree/main/ChP-TCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中成药公开数据集 RAG-CPMF** | `Portal-Index-Meta` | 持续更新大规模中成药公开数据 | 未标注 | [入口](https://gitee.com/tcmdoc/cpm) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | **中药说明书 NER（OpenKG/CHIP）** | `Knowledge-Graph-Triples` | 1997 说明书、13 类实体 59,803 标注 | CC BY-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86819) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **知识图谱 TCM demo** | `Knowledge-Graph-Triples` | 数据集+可视化 | 未标注 | [入口](https://github.com/fengxi177/Knowlegde_Graph_TCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **科学数据银行 ScienceDB** | `Portal-Index-Meta` | — | 视数据集 | [入口](https://www.scidb.cn/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **韩医 embedding 数据集** | `Knowledge-Graph-Triples` | 约 11.3 万三元组 | 未标注 | [入口](https://hf-mirror.com/datasets/cnupo23/korean-medicine-embedding-dataset) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **ACU-IKD 针灸适应症知识库** | `Portal-Index-Meta` | 针灸适应症知识库 | 未标注 | [入口](http://acuai.njucm.edu.cn:8081/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **FAIRsharing** | `Ontology-Terminology-Standard` | — | CC BY | [入口](https://fairsharing.org/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **KampoDB 汉方数据库** | `Structured-Clinical-EHR-Cohort` | 汉方处方 | 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **NGDC Database Commons** | `Portal-Index-Meta` | 全球数千库，TCM 关键词命中 28 条 | 未标注 | [入口](https://ngdc.cncb.ac.cn/databasecommons/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **NSTL 国家科技图书文献中心** | `Unstructured-Text-Corpus` | — | 受限 | [入口](https://www.nstl.gov.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **OASIS 韩国传统医学门户** | `Evaluation-Benchmark-QA` | 韩医文献/本草 | 未标注 | [入口](https://oasis.kiom.re.kr/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **TCMID (NUS/BIDD)** | `Pharmacology-Omics-Relational` | 方剂–药材–成分–靶点 | 未标注 | [入口](https://www.bidd.group/TCMID/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **TCMKB 中医药知识服务平台** | `Portal-Index-Meta` | 中国中医科学院中医药知识服务 | 未标注 | [入口](https://www.tcmkb.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **WHO ICD-11 传统医学章节** | `Ontology-Terminology-Standard` | 含传统医学证候/病名国际标准（TM1） | WHO | [入口](https://icd.who.int/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **re3data** | `Portal-Index-Meta` | 全球仓库目录 | CC0 | [入口](https://www.re3data.org/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **万方医学网** | `Unstructured-Text-Corpus` | — | 商业 | [入口](https://med.wanfangdata.com.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **世界针灸学会联合会 WFAS** | `Ontology-Terminology-Standard` | 针灸标准/组织资源 | 未标注 | [入口](https://www.wfas.org.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **中国中医科学院信息所** | `Portal-Index-Meta` | 中医药信息研究所门户 | 未标注 | [入口](http://www.cintcm.ac.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **中国中医药出版社** | `Portal-Index-Meta` | 出版资源 | 版权 | [入口](http://www.cptcm.com/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **中国生物医学文献服务系统 (SinoMed)** | `Unstructured-Text-Corpus` | — | 受限 | [入口](http://www.sinomed.ac.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **中国针灸学会** | `Portal-Index-Meta` | 学会资源 | 未标注 | [入口](https://www.caam.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **国家人口健康科学数据中心** | `Portal-Index-Meta` | 国家级 | 视数据集 | [入口](https://www.ncmi.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **国家药典委员会** | `Ontology-Terminology-Standard` | 《中国药典》一部等标准 | 官方 | [入口](https://www.chp.org.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **国家药监局 NMPA** | `Portal-Index-Meta` | 药品/中成药注册与批准信息 | 官方 | [入口](https://www.nmpa.gov.cn/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **灵枢症状中心知识图谱** | `Knowledge-Graph-Triples` | 约 1733 万实体 / 3947 万关系 | 未标注 | [入口](http://www.tcmkg.com/) |
| `L2-TCM-Foundation` | 🔴 Demo/Offline | **ETM-DB** | `Pharmacology-Omics-Relational` | 草药–靶点 | 未标注 | [入口](http://biosoft.kaist.ac.kr/etm/) |
| `L2-TCM-Foundation` | 🔴 Demo/Offline | **OpenTCM 古籍溯源应用仓（注意与妇科 KG 同名区分）** | `Knowledge-Graph-Triples` | 古籍检索溯源工程框架（预期本地 160k_index.jsonl） | 未标注 | [入口](https://github.com/XY1123-TCM/OpenTCM) |
| `L2-TCM-Foundation` | 🔴 Demo/Offline | **TM-MC 东北亚传统药物成分库** | `Pharmacology-Omics-Relational` | v1 约 536 药材，2.0 约 3.4 万化合物 | 未标注 | [入口](http://informatics.kiom.re.kr/compound/) |
| `L2-TCM-Foundation` | ⚠️ 死链已下线 (HTTP 404) | **倪海厦《人纪》语料** | `Unstructured-Text-Corpus` | 名医讲解结构化 | 未标注 | [入口](https://github.com/Renhuai123/nihai-renji-corpus) |

## 5. 结直肠癌及中医临床 EHR 与智能体 (Clinical EHR & CRC Agent)（83 项）

> 结直肠癌 292 例脱敏住院病案、真实世界脱敏门诊/住院病历、名医处方与分步辨证决策集

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | **GB/T 16751 中医临床诊疗术语国家标准（病/证/治法 + 仓内肠癌口语映射）** | `Clinical-Guideline-Standard` | GB/T 16751.1/2/3 国家标准官方入口 + 仓内 198 条肠癌口语四诊标准映射表 | CC BY 4.0（仓内映射表）；国标原文见国家标准全文公开系统 | [直达](../db/ontology/symptom_mapping_gbt.tsv) |
| `L0-CRC-Core` | 🟢 AI-Ready | **NCI CTCAE v5.0 结直肠癌核心化疗毒副反应分级标准（仓内已物化）** | `Clinical-Guideline-Standard` | 6 类肠癌核心化疗毒副反应 × 24 条官方 CTCAE v5.0 分级判定标准 + NCIt/MedDRA 编码 | Public Domain (US NCI) | [直达](../db/ontology/ctcae_v5_oncology.tsv) |
| `L0-CRC-Core` | 🟢 AI-Ready | **NCI PRO-CTCAE v1.0 简体中文官方肿瘤患者自报告随访量表（仓内已物化）** | `Clinical-Guideline-Standard` | 80 症状组 / 124 条官方简体中文随访问卷条目（含 30 组结直肠癌核心随访标记与 5 级选项） | Public Domain (US NCI) | [直达](../db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例肠癌住院病案 + 5 例名家肠癌医案 + 345 条肠癌多轮问诊 + 41 条古籍病证条文 + 150 题肠癌医考与处方安全评测集 + 19,651 条抗肠癌药理三元组 + 114 条肠道菌群互作三元组 + 12 项指南分期/分子标志物锚点 + 3,642 篇 PubMed 分类题录 + 727 条 IF>=10 问题 + CTCAE/证候/口语本体 | 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **WHO ICD-11 第 26 章传统医学病证本体（TM1 478 码）与结直肠癌 2B90–2B93 编码表（仓内已物化）** | `Ontology-Terminology-Standard` | 510 条官方 WHO ICD-11 编码（478 条第 26 章 TM1 病证及 PL01 中药不良事件码 + 32 条结直肠癌 2B90–2B93 码） | CC BY-ND 3.0 IGO (WHO ICD-11 Reference) | [直达](../db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl) |
| `L0-CRC-Core` | ✅ 仓内已物化双向安全与协同知识表（含炮制与途径解耦） | **泛中医与结直肠癌双向用药安全及协同交互知识库（十八反十九畏/极量/途径解耦/中西药交互）** | `Clinical-Guideline-Standard` | 65 条结构化中药配伍/极量/检验红线与中西药双向交互（附 WHO ATC / UniProt / CTCAE NCIt 分子锚点） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **结直肠癌中医药注册临床试验(82)、PMC-OA 循证文献(203)与 Dev70 病例报告锚点表（仓内已物化·零 Eval30 泄漏）** | `Unstructured-Text-Corpus` | 303 条结直肠癌中医药循证锚点（82 ClinicalTrials.gov 试验 + 203 PMC-OA 同行评审研究 + 18 PMC-OA Dev70 病例报告，与 Eval30 零重叠） | Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl) |
| `L0-CRC-Core` | ✅ 仓内已物化公开文献种子规则卡（review_status=pending_clinician） | **结直肠癌名老中医辨证与随证加减 IF-THEN 规则卡种子库（待临床专家勾选审定）** | `Knowledge-Graph-Triples` | 28 条结构化结直肠癌 IF-THEN 随证加减规则卡（全部标注 pending_clinician 待名医勾选审定） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **CPIC 官方药物基因组学临床实施指南（DPYD/UGT1A1/CYP450）** | `Clinical-Guideline-Standard` | CPIC 官方药物–基因对与氟尿嘧啶(DPYD)/伊立替康(UGT1A1)/CYP2C19 剂量调整指南表 | CC0-1.0 | [入口](https://github.com/cpicpgx/cpic-data) |
| `L0-CRC-Core` | 🟢 AI-Ready | **DongYuan 东垣中西医结合脾胃病诊疗框架** | `Portal-Index-Meta` | 面向脾胃/消化系统疾病的中西医双模型知识推理数据与代码 | 未标注 | [入口](https://github.com/DYJG-research/DongYuan) |
| `L0-CRC-Core` | 🟢 AI-Ready | **ITCM 整合中医药药效转录组平台** | `Pharmacology-Omics-Relational` | 25,857 方剂 + 496 个中药活性成分的 1,488 条统一 RNA-seq 扰动转录谱（支持 CMap/GSEA 逆向匹配肠癌差异基因） | 学术使用 | [入口](http://itcm.biotcm.net/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **MSK-CHORD 2024 结直肠癌多模态纵向真实世界 EHR 队列（5,543 例 / 52 万时间轴事件）** | `Structured-Clinical-EHR-Cohort` | 5,543 例唯一结直肠癌患者（27 项临床/转移/总生存 OS 字段）+ 5,543 份肿瘤样本（26 项 MSI/TMB/病理分期字段）+ 520,207 条真实纵向 EHR 时间轴事件（Diagnosis 338,226 / Lab_Test 108,451 / Treatment 38,435 / Surgery 18,882 / Sequencing 5,584 / Sample acquisition 5,584 / Pathology 5,045） | CC BY 4.0 / MSK-CHORD Open Clinical-Genomic Cohort (Nature 2024) | [入口](https://www.cbioportal.org/study/summary?id=msk_chord_2024) |
| `L0-CRC-Core` | 🟢 AI-Ready | **OpenFDA FAERS 结直肠癌化疗方案与联用草药真实世界不良事件信号集** | `Structured-Clinical-EHR-Cohort` | 16 种结直肠癌核心药物与常用补益/活血草药 FAERS 真实世界不良事件聚合信号 | Public Domain (US FDA) | [入口](https://open.fda.gov/apis/drug/event/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **OpenFDA 结直肠癌 16 核心药物官方 SPL 说明书与 RxNav WHO ATC 映射** | `Clinical-Guideline-Standard` | 16 种结直肠癌化疗/靶向/免疫药物官方黑框警告、DDI、不良反应及 WHO ATC 编码（摘要已物化入仓） | Public Domain (US FDA / NLM RxNav) | [入口](https://open.fda.gov/apis/drug/label/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **PMC Open Access 结直肠癌中医药循证全文与 PubTator3 生物实体库（248 篇）** | `Unstructured-Text-Corpus` | 218 篇 CRC+TCM 临床试验/队列研究 + 30 篇完整病例报告（18 篇 Dev70 锚点已入仓，12 篇 Eval30 物理隔离在 04_ 评测区） | CC BY 4.0 (PMC Open Access Subset) | [入口](https://pmc.ncbi.nlm.nih.gov/tools/openftlist/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **TCGA-COAD & TCGA-READ (NCI GDC) 结直肠癌临床随访与生存队列** | `Structured-Clinical-EHR-Cohort` | 633 例 TCGA 结肠癌与直肠癌临床分期、治疗方案与长期生存随访数据 | Public Domain (NCI GDC Open Access) | [入口](https://portal.gdc.cancer.gov/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **Zenodo 2026 化疗诱导周围神经病变（CIPN/OIPN）开放临床与患者报告数据集** | `Structured-Clinical-EHR-Cohort` | 化疗相关周围神经毒性（CIPN/OIPN）临床评估与随访表型开源数据集 | CC BY 4.0 | [入口](https://zenodo.org/records/24953582) |
| `L0-CRC-Core` | 🟢 AI-Ready | **cBioPortal 多中心结直肠癌临床与分子分型队列（5 队列共 9,350 例，含中山大学/中科院中国队列）** | `Structured-Clinical-EHR-Cohort` | 5 大公开结直肠癌队列 9,350 名患者临床分期/生存/KRAS-BRAF-MSI 分子特征（含中山肿瘤 1,015 例、上海 146 例） | Academic-Open (cBioPortal / MSK / SYSUCC) | [入口](https://www.cbioportal.org/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **结直肠癌围手术期与化疗毒性真实医患随访语料切片（1,394 条精准主诉挖掘）** | `Instruction-Dialogue-SFT` | 1,394 条患者主诉精准筛选的肠癌术后造口(915)、消化道黏膜炎(598)、化疗腹泻(539)、OIPN(147)、骨髓抑制(138)、DILI(34)、HFS(7) 真实问诊叙事 | Layered Open (Apache-2.0 / Academic-Open per source) | [入口](https://drive.google.com/drive/folders/1zuSNMdIaWo5xNjex_cgmKoZgIj--WJi_) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **MicrobeTCM 中医药微生物组数据库** | `Pharmacology-Omics-Relational` | 171 种疾病（含结直肠疾病）、725 种微生物、1,468 首方剂、1,032 味中药、35 组针灸处方对菌群调控记录 | 学术使用 | [入口](https://www.microbetcm.com) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NCI CTCAE v5.0 & v6.0 全量肿瘤不良事件分级与 MedDRA 跨版本映射表（仓内已物化）** | `Clinical-Guideline-Standard` | 合并 CTCAE v5.0（837 项）与 v6.0（850 项）共 897 条全瘤种不良事件 1–5 级标准与 MedDRA 编码 | Public Domain (US NCI) | [直达](../db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **肿瘤核心药物 FDA 说明书/ATC、肝毒性(LiverTox/DILIrank)、药物基因组学(ClinPGx)与 Major DDI 融合安全库（仓内已物化）** | `Pharmacology-Omics-Relational` | 1310 条官方监管与药理安全记录（16 OpenFDA 说明书/ATC + 54 NIH LiverTox 肝损 + 14 FDA DILIrank/DILIst + 733 ClinPGx 药物基因组注释 + 493 DDInter 2.0 Major DDI） | Layered Open (US Public Domain / CC BY-SA 4.0 / CC BY-NC 4.0) | [直达](../db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **2.1 万例中医体质辨识开源统计数据集** | `Evaluation-Benchmark-QA` | 基于 21,242 份在线中医体质量表构建的聚合 CSV 数据集与方法说明 | CC BY 4.0 | [入口](https://github.com/smartgifts2007/tcm-constitution-dataset) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ClinPGx (PharmGKB) 官方药物基因组学全量临床注释与药物标签库** | `Pharmacology-Omics-Relational` | 6 套官方全量 ZIP（5,186 临床注释、药物/基因/标签/通路；733 条 CRC+CYP450 注释已物化入仓） | CC BY-SA 4.0 | [入口](https://www.clinpgx.org/downloads) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **DDInter 2.0 西药药物相互作用数据库（全量 ATC 切片与 CRC 3,300 条 DDI）** | `Pharmacology-Omics-Relational` | 全量 ATC 分类 DDI 开源表 + 3,300 条结直肠癌核心药物 DDI（其中 493 条 Major DDI 已物化入仓） | CC BY-NC 4.0 / Academic Open | [入口](https://ddinter2.scbdd.com/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **JustinWYJ/TCMdataset 六经辨证** | `Unstructured-Text-Corpus` | 六经辨证数据 | 未标注 | [入口](https://github.com/JustinWYJ/TCMdataset) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NIH NCBI LiverTox 药物与中草药肝毒性全量 XML 语料库** | `Pharmacology-Omics-Relational` | 1,300+ 药物与草药/膳食补充剂肝毒性 A–E 分级官方 NXML 章节（54 条 CRC+草药核心切片已物化入仓） | Public Domain (US NIH/NIDDK) | [入口](https://ftp.ncbi.nlm.nih.gov/pub/litarch/29/31/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **PMC-Patients-V2 真实临床病例摘要大库（250,294 例全库 + 4,257 例结直肠癌专病切片）** | `Structured-Clinical-EHR-Cohort` | 250,294 例来自 PubMed Central OA 的真实英文临床病例摘要（254.99 MB GZ / 798.48 MB 原始 JSON）+ 预提取 4,257 例结直肠癌专病病例切片（含 PMID、年龄、性别、完整诊疗经过） | CC BY-SA 4.0 (PMC Open Access / Scientific Data 2023) | [入口](https://huggingface.co/datasets/zhengyun21/PMC-Patients) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ShizhenGPT 李时珍开源多模态中医大模型家族（7B-Omni / 7B-VL / 32B-LLM）** | `Open-Model-Weights` | 7B-Omni / 7B-VL / 32B-LLM 开源权重，覆盖文本与望闻问切多模态中医理解 | Apache-2.0（以官方仓库为准） | [入口](https://github.com/FreedomIntelligence/ShizhenGPT) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCM-DiagCommit 循证辨证决策智能体基准** | `Structured-Clinical-EHR-Cohort` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCM-Prescription-Recommendation** | `Structured-Clinical-EHR-Cohort` | 基于教材的「症状–疾病–处方」集 | 未标注 | [入口](https://github.com/lin-haust/TCM-Prescription-Recommendation) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCM-SD 辨证数据集** | `Structured-Clinical-EHR-Cohort` | 54,152 条真实病历、148 证 | CC BY-NC-SA 4.0 | [入口](https://tianchi.aliyun.com/dataset/dataDetail?dataId=139034) |
| `L1-CRC-Adjacent` | 🟡 Raw-Open | **TCM-Symptom-NER 中医医案结构化摘要集** | `Multimodal-Vision-Signal` | 2,107 份结构化医案摘要（实测 31 MB；修复 # 伪 JSON 与舌脉颠倒后的 5 例肠癌名家医案已物化入 crc_master_cases.jsonl） | Academic-Open (GitHub alexislintw/TCM-Symptom-NER) | [入口](https://github.com/alexislintw/TCM-Symptom-NER) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCM4NSCLC 非小细胞肺癌长程门诊医案集** | `Structured-Clinical-EHR-Cohort` | 3,790 例名医结构化纵向门诊肿瘤病案（含汤剂+中成药任务及 10 类 NER 标注） | 见 Zenodo（*Sci Data* 2026） | [入口](https://doi.org/10.5281/zenodo.18870277) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMCPD 中医临床纵向复诊医案与网络药理一体化数据库（4,895 患者 × 12,900 诊次）** | `Structured-Clinical-EHR-Cohort` | 4,895 名患者 × 12,900 条纵向多诊次中医记录 + 63,192 条带精确克剂量与单位的诊次-中药关系 + 60,689 条诊次-症状 + 11,879 条诊次-证候 + 712 中药/12,640 成分/20,965 靶点 + 现成 Neo4j 图谱（53,823 节点 / 155,155 边） | CC BY 4.0 | [入口](https://zenodo.org/records/20929034) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMEval-PA 中药处方审核评测集** | `Structured-Clinical-EHR-Cohort` | 328 道中药处方适宜性与配伍禁忌审核题（实测 TCMEval-PA.xlsx 66 KB；肿瘤/有毒中药安全子集已收入 crc_exam_bench.jsonl） | CC BY 4.0 | [入口](https://figshare.com/articles/dataset/TCMEval-PA/29651261) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMNSCLC 肺癌真实世界辨证医案** | `Structured-Clinical-EHR-Cohort` | 全标注肺癌辨证/治法/汤药/中成药推理集 | 未标注 | [入口](https://hf-mirror.com/datasets/zhangxinxin0428/TCMNSCLC) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCM_EMR_text_mining_lung** | `Structured-Clinical-EHR-Cohort` | 中医电子病历文本挖掘（肺） | 未标注 | [入口](https://github.com/zihuitang/TCM_EMR_text_mining_lung) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **US FDA DILIrank v2.0 & DILIst 官方肝损伤风险分级库** | `Pharmacology-Omics-Relational` | FDA DILIrank v2（1,336 药）+ DILIst（1,279 药）官方肝毒性分级（14 项 CRC 药物切片已物化入仓） | Public Domain (US FDA) | [入口](https://www.fda.gov/science-research/liver-toxicity-knowledge-base-ltkb/drug-induced-liver-injury-rank-dilirank-2-dataset) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **Zenodo 12,366 例人工核验中医真实临床医案集（含 102 例肠癌医案 · JSON/CSV）** | `Structured-Clinical-EHR-Cohort` | 12,366 条经人工核验的中国核心期刊公开发表真实中医医案（JSON 30.76 MB + CSV 30.18 MB，MD5 与 Zenodo 官方 100% 一致；含 102 例严格肠癌医案，覆盖主诉、舌脉、辨证、精确药味克剂量与复诊转归） | CDLA-Sharing-1.0 | [入口](https://zenodo.org/records/17097284) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **ETCM 2.0 方剂模块** | `Portal-Index-Meta` | 古代方剂 + 中成药（NGDC 记 4.8 万方） | 学术 | [入口](http://www.tcmip.cn/ETCM2/front/) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **SNOMED CT 中医语义网络扩展（Concept 723688009）** | `Multimodal-Vision-Signal` | 面向国际临床术语互操作的传统医学概念与性味归经扩展框架 | SNOMED 协议 | [入口](https://www.snomed.org/snomed-in-action/digital-health-china-2-of-2) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCM-Lung 肺系病案编码集** | `Structured-Clinical-EHR-Cohort` | 一附院 14,948 条，公开 4,484 条编码 | 研究使用 | [入口](https://github.com/2020MEAI/PresRecST) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCM-TBOSD / QLU-NLP 中医辨证辨病与处方生成病历集** | `Structured-Clinical-EHR-Cohort` | 1,500 条医院脱敏住院病历（四诊/病史/体查/10 证型/4 病种/381 味中药处方） | CC BY 4.0（CCL 2025 评测论文） | [入口](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **TCMSSD 中医证候标准化数据库** | `Ontology-Terminology-Standard` | 证候标准化 | 未标注 | [入口](http://tcmssd.ratcm.cn/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **174 首经典名方君臣佐使与药典核对剂量结构化数据集（仓内已物化）** | `Knowledge-Graph-Triples` | 174 首经典名方共 1249 条规范化药味组成、药典核对克重剂量与『君臣佐使』角色标注 | CC BY 4.0 | [直达](../db/packs/crc-tcm/classics_rag/classical_formulas_174.jsonl) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中国药典 115 条中药审方安全规则、毒性极量核验、155 炮制别名与 42 替代修复组（仓内已物化）** | `Clinical-Guideline-Standard` | 342 条结构化药典审方与处方自动修复记录（115 安全规则 + 30 毒性剂量核验 + 155 炮制别名毒变映射 + 42 功效替代组） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BianQue 扁鹊多轮主动追问医疗对话大模型** | `Open-Model-Weights` | 基于 ChatGLM 与 BianQueCorpus 构建的主动追问式中文医疗对话模型 | Apache-2.0 / 学术研究（见仓库） | [入口](https://github.com/scutcyr/BianQue) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CBLUE** | `Unstructured-Text-Corpus` | 中文生物医学 NLU 总榜 | 未标注 | [入口](https://github.com/CBLUEbenchmark/CBLUE) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CMB 中文综合医学评测** | `Structured-Clinical-EHR-Cohort` | CMB-Exam 约 28 万题 + CMB-Clin 病案 | 未标注 | [入口](https://github.com/FreedomIntelligence/CMB) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CMExam** | `Evaluation-Benchmark-QA` | 约 6.8 万执业医师考题 | 未标注 | [入口](https://github.com/williamliujl/CMExam) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | **CMeKG** | `Knowledge-Graph-Triples` | 中文医学知识图谱 | 未标注 | [入口](https://github.com/king-yyf/CMeKG_tools) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ChiMed 中文医疗多阶段语料（Qilin-Med）** | `Instruction-Dialogue-SFT` | 约 3 GB 中文医疗 CPT / SFT / DPO 多阶段训练数据 | 未标注 | [入口](https://huggingface.co/datasets/williamliu/ChiMed) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Chinese-medical-dialogue-data** | `Instruction-Dialogue-SFT` | 中文医疗对话（多科室） | 未标注 | [入口](https://github.com/Toyhom/Chinese-medical-dialogue-data) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **DISC-Med-SFT** | `Instruction-Dialogue-SFT` | 约 47 万医疗对话 SFT | 未标注 | [入口](https://hf-mirror.com/datasets/Flmc/DISC-Med-SFT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Fu-TCM 复旦多模态中医评测集（Fu_TCM）** | `Multimodal-Vision-Signal` | 311 例含 30 个中间辨证字段真实病案 + 1,000 文本题 + 500 视觉题 | 未标注 | [入口](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Huatuo-26M** | `Instruction-Dialogue-SFT` | 约 2600 万中文医疗 QA（含中医） | 未标注 | [入口](https://github.com/FreedomIntelligence/Huatuo-26M) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **IMCS-21** | `Instruction-Dialogue-SFT` | 约 4116 场儿科问诊+标注 | 未标注 | [入口](https://github.com/lemuria-wchen/imcs21) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **KNApSAcK KAMPO 汉方库** | `Structured-Clinical-EHR-Cohort` | 约 1581 处方 / 278 生药，可下载 | 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Med-Shicheng 师承** | `Portal-Index-Meta` | 5 位国医大师经验，7 类任务 | 未标注 | [入口](https://github.com/NJUCM-BJUCM-TCM-AI/Med-Shicheng) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **PanckooAI/TCM_Datasets** | `Unstructured-Text-Corpus` | 中医书籍文献高质量文本 | 未标注 | [入口](https://github.com/PanckooAI/TCM_Datasets) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **PromptCBLUE** | `Instruction-Dialogue-SFT` | CBLUE 16 任务指令化 | 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-BEST4SDT** | `Evaluation-Benchmark-QA` | 600 题双语辨证与安全伦理评测集（实测 2.9 MB；含 3 类评测器代码） | Apache-2.0 | [入口](https://github.com/DYJG-research/TCM-BEST4SDT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-PD / PTM 方剂–症状推荐集** | `Structured-Clinical-EHR-Cohort` | 原始 98,334 方 / 预处理 33,765 方（症状–中药 ID） | CKCEST 版权，仅研究 | [入口](https://github.com/yao8839836/PTM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMBank** | `Portal-Index-Meta` | 含方剂–疾病关系 | 未标注 | [入口](http://tcmbank.cn/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMClinicalReason-Bench 中医七步临床思维链零泄露评测基准（2,000 例 · EVAL_ONLY）** | `Evaluation-Benchmark-QA` | 2,000 例真实临床中医病例七步结构化诊疗推理评测输入（TCMCR-Reasoning.json，含 4 例 CRC 相关病例），由南京中医药大学/北京中医药大学团队构建 | CC BY-NC 4.0 | [入口](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMEval-SDT** | `Evaluation-Benchmark-QA` | 300 例中医辨证思维链评测集（Train 200 / Val 50 / Test 50，实测 580 KB） | CC BY 4.0 | [入口](https://github.com/zhuyan166/TCMEval) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMNER2026 中医临床病案 11 类精细实体标注语料（4,743 例 / 137,759 实体）** | `Unstructured-Text-Corpus` | 4,743 例中医临床病案（官方切分 train 2,845 / dev 949 / test 949），共 137,759 个 11 类精细临床实体（CMM 中药 / WMS 西医症状 / TCMSY 中医症状 / TCMS 证候 / TCMTM 治法 / TC 舌象 / PC 脉象 / WMDT 西医病名 / UD 剂量用法 / TCMP 方剂 / TCMDT 中医病名） | CC BY 4.0 | [入口](https://huggingface.co/datasets/TCMNER/TCMNER2026) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMPR 处方推荐集** | `Structured-Clinical-EHR-Cohort` | 症状–处方数据集 + 代码 | 未标注 | [入口](https://github.com/xdong97/TCMPR) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Zhongjing / CMLM-ZhongJing 仲景开源中医多轮问诊大模型** | `Open-Model-Weights` | 完整 CPT+SFT+RLHF 流程的中医大模型系列（含轻量级 ZhongJing-2-1.8B） | Apache-2.0 / 学术研究（见仓库） | [入口](https://github.com/pariskang/CMLM-ZhongJing) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **cMedQA2** | `Instruction-Dialogue-SFT` | 约 10.8 万问 / 20 万答 | 研究用 | [入口](https://github.com/zhangsheng93/cMedQA2) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **iTCM-Datasets** | `Portal-Index-Meta` | GBIC 项目采集的中医数据集 | 未标注 | [入口](https://github.com/cap-ntu/iTCM-Datasets) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **toemr 中医骨科电子病历数据集** | `Structured-Clinical-EHR-Cohort` | 中医骨科 EMR | 未标注 | [入口](https://github.com/Nicolepingz/toemr) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **webMedQA** | `Instruction-Dialogue-SFT` | 约 6.3 万在线问诊问 | 未标注 | [入口](https://github.com/hejunqing/webMedQA) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中国药典一部指令数据** | `Instruction-Dialogue-SFT` | 基于《中国药典》一部构建 KnowledgeQA + PrescriptionWriting | 未标注 | [入口](https://github.com/QLU-NLP/BianCang/tree/main/ChP-TCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中成药公开数据集 RAG-CPMF** | `Portal-Index-Meta` | 持续更新大规模中成药公开数据 | 未标注 | [入口](https://gitee.com/tcmdoc/cpm) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **传统中医学 SFT/Pretrain 集** | `Structured-Clinical-EHR-Cohort` | 医案/典籍/百科约 1GB | 未标注 | [入口](https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **名老中医传承创新管理平台** | `Structured-Clinical-EHR-Cohort` | 结构化记录医案/处方/学术思想 | 未标注 | [入口](https://github.com/lihan1206/rzz_minglaozhongyichuanchengchuangxin) |
| `L2-TCM-Foundation` | 🟡 Raw-Open | **赵汉青门诊中医处方数据集（2025–2026）** | `Structured-Clinical-EHR-Cohort` | 335 张真实门诊处方、5,951 条药味级记录（122 患者 / 438 味药 / 90 病种 / 101 证型） | CC BY 4.0 | [入口](https://doi.org/10.5281/zenodo.21973162) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **KampoDB 汉方数据库** | `Structured-Clinical-EHR-Cohort` | 汉方处方 | 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **MedDialog 中英医疗对话** | `Instruction-Dialogue-SFT` | 中文约 110 万场医患对话 | 需同意 HF 条款 | [入口](https://hf-mirror.com/datasets/medical_dialog) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **古籍方剂核心数据集 V1.0（中国中医科学院）** | `Ontology-Terminology-Standard` | 双人核验的标准化古籍方剂与病案核心记录 | PHDA 协议 | [入口](https://www.ncmi.cn/phda/dataDetails.do?id=CSTR:17970.11.A008X.202601.4.V1.0&language=en) |
| `L2-TCM-Foundation` | ⚠️ 死链已下线 (HTTP 404) | **倪海厦《人纪》语料** | `Unstructured-Text-Corpus` | 名医讲解结构化 | 未标注 | [入口](https://github.com/Renhuai123/nihai-renji-corpus) |

## 6. 诊疗指南、临床标准与 AI 报告规范 (Guidelines & Standards)（20 项）

> 结直肠癌中医/中西医结合/CSCO/CACA/NCCN 权威指南官方索引、CTCAE v5.0、GB/T 16751 与 TRIPOD+AI

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | **GB/T 16751 中医临床诊疗术语国家标准（病/证/治法 + 仓内肠癌口语映射）** | `Clinical-Guideline-Standard` | GB/T 16751.1/2/3 国家标准官方入口 + 仓内 198 条肠癌口语四诊标准映射表 | CC BY 4.0（仓内映射表）；国标原文见国家标准全文公开系统 | [直达](../db/ontology/symptom_mapping_gbt.tsv) |
| `L0-CRC-Core` | 🟢 AI-Ready | **NCI CTCAE v5.0 结直肠癌核心化疗毒副反应分级标准（仓内已物化）** | `Clinical-Guideline-Standard` | 6 类肠癌核心化疗毒副反应 × 24 条官方 CTCAE v5.0 分级判定标准 + NCIt/MedDRA 编码 | Public Domain (US NCI) | [直达](../db/ontology/ctcae_v5_oncology.tsv) |
| `L0-CRC-Core` | 🟢 AI-Ready | **NCI PRO-CTCAE v1.0 简体中文官方肿瘤患者自报告随访量表（仓内已物化）** | `Clinical-Guideline-Standard` | 80 症状组 / 124 条官方简体中文随访问卷条目（含 30 组结直肠癌核心随访标记与 5 级选项） | Public Domain (US NCI) | [直达](../db/packs/crc-tcm/clinical_standards/nci_pro_ctcae_zh_cn.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **WHO ICD-11 第 26 章传统医学病证本体（TM1 478 码）与结直肠癌 2B90–2B93 编码表（仓内已物化）** | `Ontology-Terminology-Standard` | 510 条官方 WHO ICD-11 编码（478 条第 26 章 TM1 病证及 PL01 中药不良事件码 + 32 条结直肠癌 2B90–2B93 码） | CC BY-ND 3.0 IGO (WHO ICD-11 Reference) | [直达](../db/packs/crc-tcm/clinical_standards/who_icd11_tm1_oncology.jsonl) |
| `L0-CRC-Core` | ✅ 仓内已物化非版权结构化指南锚点 | **中华中医药学会 / 中国中西医结合学会 结直肠癌诊疗指南与专家共识（官方元数据索引）** | `Clinical-Guideline-Standard` | 12 项非版权结直肠癌分期/围治疗期–标准证型–经方/中成药–分子标志物结构化锚点（严守零版权 PDF 红线） | Copyrighted — Metadata & Official Index Only | [入口](https://www.cacm.org.cn/) |
| `L0-CRC-Core` | ✅ 仓内已物化双向安全与协同知识表（含炮制与途径解耦） | **泛中医与结直肠癌双向用药安全及协同交互知识库（十八反十九畏/极量/途径解耦/中西药交互）** | `Clinical-Guideline-Standard` | 65 条结构化中药配伍/极量/检验红线与中西药双向交互（附 WHO ATC / UniProt / CTCAE NCIt 分子锚点） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **结直肠癌中医药注册临床试验(82)、PMC-OA 循证文献(203)与 Dev70 病例报告锚点表（仓内已物化·零 Eval30 泄漏）** | `Unstructured-Text-Corpus` | 303 条结直肠癌中医药循证锚点（82 ClinicalTrials.gov 试验 + 203 PMC-OA 同行评审研究 + 18 PMC-OA Dev70 病例报告，与 Eval30 零重叠） | Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_cases/crc_clinical_evidence_anchors.jsonl) |
| `L0-CRC-Core` | ✅ 仓内已物化公开文献种子规则卡（review_status=pending_clinician） | **结直肠癌名老中医辨证与随证加减 IF-THEN 规则卡种子库（待临床专家勾选审定）** | `Knowledge-Graph-Triples` | 28 条结构化结直肠癌 IF-THEN 随证加减规则卡（全部标注 pending_clinician 待名医勾选审定） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **CPIC 官方药物基因组学临床实施指南（DPYD/UGT1A1/CYP450）** | `Clinical-Guideline-Standard` | CPIC 官方药物–基因对与氟尿嘧啶(DPYD)/伊立替康(UGT1A1)/CYP2C19 剂量调整指南表 | CC0-1.0 | [入口](https://github.com/cpicpgx/cpic-data) |
| `L0-CRC-Core` | 🟢 AI-Ready | **ClinicalTrials.gov 结直肠癌中医药与针灸临床试验全量注册库（82 项）** | `Structured-Clinical-EHR-Cohort` | 82 项结直肠癌中医药/针灸/艾灸/草药注册临床试验完整 JSON 与结构化摘要表（已物化入仓） | Public Domain (US NLM ClinicalTrials.gov) | [入口](https://clinicaltrials.gov/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **OpenFDA 结直肠癌 16 核心药物官方 SPL 说明书与 RxNav WHO ATC 映射** | `Clinical-Guideline-Standard` | 16 种结直肠癌化疗/靶向/免疫药物官方黑框警告、DDI、不良反应及 WHO ATC 编码（摘要已物化入仓） | Public Domain (US FDA / NLM RxNav) | [入口](https://open.fda.gov/apis/drug/label/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **CACA《中国肿瘤整合诊治指南（结直肠癌 / 中西医整合）》官方索引** | `Clinical-Guideline-Standard` | 中国抗癌协会结直肠癌整合诊治与中西医结合康复指南官方索引 | Copyrighted — Official Metadata Index Only | [入口](http://www.caca.org.cn/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **CSCO《结直肠癌诊疗指南》官方索引与分子分型锚点** | `Clinical-Guideline-Standard` | 中国临床肿瘤学会（CSCO）年度更新结直肠癌分级推荐诊疗指南索引 | Copyrighted — Official Metadata Index Only | [入口](https://www.csco.org.cn/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **NCCN Colorectal Cancer Clinical Practice Guidelines 官方索引** | `Clinical-Guideline-Standard` | NCCN 结肠癌与直肠癌临床实践指南（国际金标准）官方入口 | NCCN Proprietary — Official Portal Index Only | [入口](https://www.nccn.org/guidelines/category_1) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **国家卫生健康委员会《中国结直肠癌诊疗规范》官方与 PubMed 索引** | `Clinical-Guideline-Standard` | 国家卫健委最新版《中国结直肠癌诊疗规范》官方与英文精简版 PubMed 索引 | Official Government Protocol — Metadata Index Only | [入口](https://pubmed.ncbi.nlm.nih.gov/?term=Chinese+Protocol+of+Diagnosis+and+Treatment+of+Colorectal+Cancer) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NCI CTCAE v5.0 & v6.0 全量肿瘤不良事件分级与 MedDRA 跨版本映射表（仓内已物化）** | `Clinical-Guideline-Standard` | 合并 CTCAE v5.0（837 项）与 v6.0（850 项）共 897 条全瘤种不良事件 1–5 级标准与 MedDRA 编码 | Public Domain (US NCI) | [直达](../db/packs/crc-tcm/clinical_standards/nci_ctcae_v5_v6_full.jsonl) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **肿瘤核心药物 FDA 说明书/ATC、肝毒性(LiverTox/DILIrank)、药物基因组学(ClinPGx)与 Major DDI 融合安全库（仓内已物化）** | `Pharmacology-Omics-Relational` | 1310 条官方监管与药理安全记录（16 OpenFDA 说明书/ATC + 54 NIH LiverTox 肝损 + 14 FDA DILIrank/DILIst + 733 ClinPGx 药物基因组注释 + 493 DDInter 2.0 Major DDI） | Layered Open (US Public Domain / CC BY-SA 4.0 / CC BY-NC 4.0) | [直达](../db/packs/crc-tcm/clinical_standards/oncology_drug_safety_pgx.jsonl) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **EQUATOR 医学 AI 研究报告与偏倚评估规范套件（TRIPOD+AI / CONSORT-AI / SPIRIT-AI / PROBAST）** | `Clinical-Guideline-Standard` | TRIPOD+AI（预测模型）、CONSORT-AI（AI 临床试验）、SPIRIT-AI（试验方案）、PROBAST（偏倚评估）权威核查表入口 | Open Access Reporting Checklists | [入口](https://www.equator-network.org/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NIH NCBI LiverTox 药物与中草药肝毒性全量 XML 语料库** | `Pharmacology-Omics-Relational` | 1,300+ 药物与草药/膳食补充剂肝毒性 A–E 分级官方 NXML 章节（54 条 CRC+草药核心切片已物化入仓） | Public Domain (US NIH/NIDDK) | [入口](https://ftp.ncbi.nlm.nih.gov/pub/litarch/29/31/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中国药典 115 条中药审方安全规则、毒性极量核验、155 炮制别名与 42 替代修复组（仓内已物化）** | `Clinical-Guideline-Standard` | 342 条结构化药典审方与处方自动修复记录（115 安全规则 + 30 毒性剂量核验 + 155 炮制别名毒变映射 + 42 功效替代组） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl) |

## 7. 四诊多模态视觉与针灸空间 (Tongue / Herb / Acupoint VLM)（23 项）

> 标准化病理多标签舌象图像、中药材视觉集、361 穴位三维坐标与操作视频

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | **TCM-CRC 结直肠癌中西医结合开源 AI 数据包** | `Multimodal-Vision-Signal` | 292 例肠癌住院病案 + 5 例名家肠癌医案 + 345 条肠癌多轮问诊 + 41 条古籍病证条文 + 150 题肠癌医考与处方安全评测集 + 19,651 条抗肠癌药理三元组 + 114 条肠道菌群互作三元组 + 12 项指南分期/分子标志物锚点 + 3,642 篇 PubMed 分类题录 + 727 条 IF>=10 问题 + CTCAE/证候/口语本体 | 分层：CC BY-NC-SA 4.0 / Public Domain / CC BY 4.0 | [直达](../db/packs/crc-tcm/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **结直肠癌多中心前瞻性舌象诊断队列（Sun et al.）** | `Multimodal-Vision-Signal` | 多中心前瞻性结直肠癌临床舌象机器学习队列（*IEEE JBHI* 2026） | 受控申请 | [入口](https://pubmed.ncbi.nlm.nih.gov/40601462/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **FDU-TC 舌裂图像数据集** | `Multimodal-Vision-Signal` | 舌裂纹图像 | 未标注 | [入口](https://github.com/pengjianqiang/FDU-TC) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ShizhenGPT 多模态指令数据** | `Multimodal-Vision-Signal` | 文本/视觉/语音/ECG 共约 31.1 万条 | 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ShizhenGPT 李时珍开源多模态中医大模型家族（7B-Omni / 7B-VL / 32B-LLM）** | `Open-Model-Weights` | 7B-Omni / 7B-VL / 32B-LLM 开源权重，覆盖文本与望闻问切多模态中医理解 | Apache-2.0（以官方仓库为准） | [入口](https://github.com/FreedomIntelligence/ShizhenGPT) |
| `L1-CRC-Adjacent` | 🟡 Raw-Open | **TCM-Symptom-NER 中医医案结构化摘要集** | `Multimodal-Vision-Signal` | 2,107 份结构化医案摘要（实测 31 MB；修复 # 伪 JSON 与舌脉颠倒后的 5 例肠癌名家医案已物化入 crc_master_cases.jsonl） | Academic-Open (GitHub alexislintw/TCM-Symptom-NER) | [入口](https://github.com/alexislintw/TCM-Symptom-NER) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TMC-Tongue 标准化舌象病理标注数据集** | `Multimodal-Vision-Signal` | 6719 张标准化舌象、20 类病理多标签 + 检测基线 | 见 Dryad | [入口](https://doi.org/10.5061/dryad.1c59zw48r) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TongueImageDataset** | `Multimodal-Vision-Signal` | 300 张舌象图 | 未标注 | [入口](https://github.com/BioHit/TongeImageDataset) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **ZhongJing-OMNI** | `Multimodal-Vision-Signal` | 多模态（含舌诊） | 未标注 | [入口](https://hf-mirror.com/datasets/CMLM/ZhongJing-OMNI) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **tcm-multimodal-diagnosis** | `Multimodal-Vision-Signal` | 舌象/面象/红外胸部 → 体质得分 | 未标注 | [入口](https://github.com/tqinger/tcm-multimodal-diagnosis) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **人类生物样本中医信息基本数据集规范** | `Ontology-Terminology-Standard` | 对标 GB/T 42465-2023 的生物样本库中医表型采集数据元规范 | 见 ScienceDB | [入口](https://www.scidb.cn/en/detail?dataSetId=8f89203acd13463ba9dbcff56ef4ed68) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **岐黄脉镜 tcm-pulse-web** | `Portal-Index-Meta` | 基于 Apple Health 数据的脉诊分析（工程/数据） | 未标注 | [入口](https://github.com/SPA3K/tcm-pulse-web) |
| `L1-CRC-Adjacent` | 🔵 Web/API/DUA | **上海中医药大学多标签舌象数据集（v4）** | `Multimodal-Vision-Signal` | 国自然资助的多标签标准舌象图像集（累计下载超 35 万次） | 见 ScienceDB | [入口](https://doi.org/10.57760/sciencedb.11000) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Acu361 三维精准人体腧穴空间数据集** | `Multimodal-Vision-Signal` | 361 个专家共识标注的三维人体经穴精确空间坐标数据集 | 见仓库 | [入口](https://github.com/Elwyn921/Acu361) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CME-AQA 针灸推拿动作质量评估数据集** | `Multimodal-Vision-Signal` | 针灸/推拿各 61 名受试者第一+第三人称同步视频 | 见仓库 | [入口](https://researchdata.durham.ac.uk/collections/r1jm214p229) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Fu-TCM 复旦多模态中医评测集（Fu_TCM）** | `Multimodal-Vision-Signal` | 311 例含 30 个中间辨证字段真实病案 + 1,000 文本题 + 500 视觉题 | 未标注 | [入口](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **MFF-TDF / STID 标准化分割舌象与脂肪肝多源数据集（5,717 例）** | `Multimodal-Vision-Signal` | 5,717 张统一中医诊断仪拍摄并去黑底的标准化分割舌象（RGB JPEG，453.69 MB）+ 8 项基础生理指标 + 超声脂肪肝二分类标签（3,690 非 FLD / 2,027 FLD） | 论文 CC BY-NC-ND 4.0（仓库未单独标注，限科研非商用途） | [入口](https://github.com/MLDMXM2017/MFF-TDF) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **ShizhenGPT 时珍大模型多模态预训练语料** | `Multimodal-Vision-Signal` | 3,256 本中医书籍（~0.5B tokens）+ >5B tokens 网页语料 + 约 135 万张图文交错与合成视觉预训练图 | Apache-2.0 | [入口](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-Ladder 文本部分** | `Instruction-Dialogue-SFT` | 官方全量 29,262 题（单选/多选 12,778 + 填空 7,682 + 视觉 8,802）+ 539 药材图 + 49 视频（实测 4.5 GB；文本肠癌考题已物化入 crc_exam_bench.jsonl） | Apache-2.0 | [入口](https://github.com/orangeshushu/TCM-Ladder) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-Vision-Benchmark** | `Multimodal-Vision-Signal` | 约 7k 视觉题 | 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Vision-Benchmark) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM_NER_datasets（多模态 NER）** | `Unstructured-Text-Corpus` | 中医 NER | 未标注 | [入口](https://github.com/cshan-github/TCM_NER_datasets) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **TCM-Ladder** | `Evaluation-Benchmark-QA` | 多模态 QA | Apache-2.0 | [入口](https://tcmladder.com) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **书格 Shuge** | `Multimodal-Vision-Signal` | 高清古籍影像（含中医典籍） | 多为公有领域 | [入口](https://www.shuge.org/) |

## 8. 中医执业考试与能力评测基准 (Exams & Benchmarks / Eval)（48 项）

> 国家与台湾执业中医师考题、辨证论治评测、处方安全审核基准与执业中医师人类基线

| 专病层级 | 质检 | 名称 | 数据类型 | 规模与内容 | 协议 | 入口 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L0-CRC-Core` | 🟢 AI-Ready | **NCI CTCAE v5.0 结直肠癌核心化疗毒副反应分级标准（仓内已物化）** | `Clinical-Guideline-Standard` | 6 类肠癌核心化疗毒副反应 × 24 条官方 CTCAE v5.0 分级判定标准 + NCIt/MedDRA 编码 | Public Domain (US NCI) | [直达](../db/ontology/ctcae_v5_oncology.tsv) |
| `L0-CRC-Core` | ✅ 仓内已物化非版权结构化指南锚点 | **中华中医药学会 / 中国中西医结合学会 结直肠癌诊疗指南与专家共识（官方元数据索引）** | `Clinical-Guideline-Standard` | 12 项非版权结直肠癌分期/围治疗期–标准证型–经方/中成药–分子标志物结构化锚点（严守零版权 PDF 红线） | Copyrighted — Metadata & Official Index Only | [入口](https://www.cacm.org.cn/) |
| `L0-CRC-Core` | ✅ 仓内已物化双向安全与协同知识表（含炮制与途径解耦） | **泛中医与结直肠癌双向用药安全及协同交互知识库（十八反十九畏/极量/途径解耦/中西药交互）** | `Clinical-Guideline-Standard` | 65 条结构化中药配伍/极量/检验红线与中西药双向交互（附 WHO ATC / UniProt / CTCAE NCIt 分子锚点） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl) |
| `L0-CRC-Core` | 🟢 AI-Ready | **PMC Open Access 结直肠癌中医药循证全文与 PubTator3 生物实体库（248 篇）** | `Unstructured-Text-Corpus` | 218 篇 CRC+TCM 临床试验/队列研究 + 30 篇完整病例报告（18 篇 Dev70 锚点已入仓，12 篇 Eval30 物理隔离在 04_ 评测区） | CC BY 4.0 (PMC Open Access Subset) | [入口](https://pmc.ncbi.nlm.nih.gov/tools/openftlist/) |
| `L0-CRC-Core` | 🟢 AI-Ready | **ScienceDB 中医证候指数评定量表 V1** | `Evaluation-Benchmark-QA` | 中医证候量化评定量表数据（元数据含结直肠肿瘤应用场景） | 见 ScienceDB | [入口](https://www.scidb.cn/en/detail?dataSetId=e26b47dcf53242689e511de2a037544c) |
| `L0-CRC-Core` | 🟢 AI-Ready | **Zenodo 2026 化疗诱导周围神经病变（CIPN/OIPN）开放临床与患者报告数据集** | `Structured-Clinical-EHR-Cohort` | 化疗相关周围神经毒性（CIPN/OIPN）临床评估与随访表型开源数据集 | CC BY 4.0 | [入口](https://zenodo.org/records/24953582) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **CSCO《结直肠癌诊疗指南》官方索引与分子分型锚点** | `Clinical-Guideline-Standard` | 中国临床肿瘤学会（CSCO）年度更新结直肠癌分级推荐诊疗指南索引 | Copyrighted — Official Metadata Index Only | [入口](https://www.csco.org.cn/) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **HERB 2.0 本草组鉴（肿瘤检索）** | `Multimodal-Vision-Signal` | 6,892 中药、44,595 成分、6,743 方剂、8,558 临床试验（可按 Colorectal Neoplasms / DisGeNET 过滤） | 学术使用 | [入口](http://herb.ac.cn/v2) |
| `L0-CRC-Core` | 🔵 Web/API/DUA | **NCCN Colorectal Cancer Clinical Practice Guidelines 官方索引** | `Clinical-Guideline-Standard` | NCCN 结肠癌与直肠癌临床实践指南（国际金标准）官方入口 | NCCN Proprietary — Official Portal Index Only | [入口](https://www.nccn.org/guidelines/category_1) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **2.1 万例中医体质辨识开源统计数据集** | `Evaluation-Benchmark-QA` | 基于 21,242 份在线中医体质量表构建的聚合 CSV 数据集与方法说明 | CC BY 4.0 | [入口](https://github.com/smartgifts2007/tcm-constitution-dataset) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **EQUATOR 医学 AI 研究报告与偏倚评估规范套件（TRIPOD+AI / CONSORT-AI / SPIRIT-AI / PROBAST）** | `Clinical-Guideline-Standard` | TRIPOD+AI（预测模型）、CONSORT-AI（AI 临床试验）、SPIRIT-AI（试验方案）、PROBAST（偏倚评估）权威核查表入口 | Open Access Reporting Checklists | [入口](https://www.equator-network.org/) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **HuatuoGPT-II 华佗二代中文中西医与执业医考大模型** | `Open-Model-Weights` | 7B / 13B / 34B 开源中文医疗大模型系列，采用单阶段领域适配方法 | Apache-2.0（学术与合规商用见官方声明） | [入口](https://github.com/FreedomIntelligence/HuatuoGPT-II) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **NPASS 3.0（2026 大版本更新）** | `Pharmacology-Omics-Relational` | 204,023 天然产物、48,940 物种、8,764 靶点、104.8 万实验活性记录、3.5 万毒性与 9,713 定量 ADME 记录 | 开放获取 | [入口](https://bidd.group/NPASS/index.php) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCM-DiagCommit 循证辨证决策智能体基准** | `Structured-Clinical-EHR-Cohort` | 1,834 例真实病案 × 13 种任务变体（t1/t2/t3 三阶段证据视图，考核 commit/acquire/defer/abstain） | CC BY 4.0 / MIT | [入口](https://github.com/Ethan-ai637/TCM-DiagCommit) |
| `L1-CRC-Adjacent` | 🟢 AI-Ready | **TCMEval-PA 中药处方审核评测集** | `Structured-Clinical-EHR-Cohort` | 328 道中药处方适宜性与配伍禁忌审核题（实测 TCMEval-PA.xlsx 66 KB；肿瘤/有毒中药安全子集已收入 crc_exam_bench.jsonl） | CC BY 4.0 | [入口](https://figshare.com/articles/dataset/TCMEval-PA/29651261) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **中国药典 115 条中药审方安全规则、毒性极量核验、155 炮制别名与 42 替代修复组（仓内已物化）** | `Clinical-Guideline-Standard` | 342 条结构化药典审方与处方自动修复记录（115 安全规则 + 30 毒性剂量核验 + 155 炮制别名毒变映射 + 42 功效替代组） | CC BY 4.0 | [直达](../db/packs/crc-tcm/clinical_standards/tcm_rx_safety_repair_rules.jsonl) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **BAAI IndustryInstruction Health-Medicine 医疗指令微调与评测隔离集** | `Instruction-Dialogue-SFT` | 710 MB 中文医疗高质量 SFT 训练语料（02_）+ 1 MB 物理隔离评测集（04_），已零泄漏分仓 | Apache-2.0 | [入口](https://huggingface.co/datasets/BAAI/IndustryInstruction_Health-Medicine) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CBLUE** | `Unstructured-Text-Corpus` | 中文生物医学 NLU 总榜 | 未标注 | [入口](https://github.com/CBLUEbenchmark/CBLUE) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CMB 中文综合医学评测** | `Structured-Clinical-EHR-Cohort` | CMB-Exam 约 28 万题 + CMB-Clin 病案 | 未标注 | [入口](https://github.com/FreedomIntelligence/CMB) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CMExam** | `Evaluation-Benchmark-QA` | 约 6.8 万执业医师考题 | 未标注 | [入口](https://github.com/williamliujl/CMExam) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **CMMLU-TCM 中医子集** | `Ontology-Terminology-Standard` | 185 道标准多选题 | 未标注 | [入口](https://huggingface.co/datasets/shuyuej/CMMLU-Traditional-Chinese-Medicine-Benchmark) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Fu-TCM 复旦多模态中医评测集（Fu_TCM）** | `Multimodal-Vision-Signal` | 311 例含 30 个中间辨证字段真实病案 + 1,000 文本题 + 500 视觉题 | 未标注 | [入口](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **HWTCMBench** | `Evaluation-Benchmark-QA` | 中医能力评测 | 未标注 | [入口](https://hf-mirror.com/datasets/Monor/hwtcm) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **KNApSAcK KAMPO 汉方库** | `Structured-Clinical-EHR-Cohort` | 约 1581 处方 / 278 生药，可下载 | 未标注 | [入口](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Liavan 中医多选题数据集** | `Evaluation-Benchmark-QA` | 中医专业多选问答评测数据（HF 累计下载 650+） | 未标注 | [入口](https://huggingface.co/datasets/Liavan/Traditional-Chinese-Medicine-Multiple_choice_question) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **LingLanMedBench 灵兰中医评测基准** | `Evaluation-Benchmark-QA` | 全量 25,620 题 / Hard 5,200 题（5 大域 13 任务：医考/基础/中成药/古今抽取/临床决策/联合推理） | CC BY 4.0 | [入口](https://github.com/TCMAI-BJTU/LingLan) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **MTCMB** | `Evaluation-Benchmark-QA` | 12 子任务共 7,100 条评测集（实测 5.4 MB；肠癌子集已收入 crc_exam_bench.jsonl） | Apache-2.0 | [入口](https://github.com/Wayyuanyuan/MTCMB) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **PromptCBLUE** | `Instruction-Dialogue-SFT` | CBLUE 16 任务指令化 | 未标注 | [入口](https://github.com/michael-wzhu/PromptCBLUE) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **Sunsimiao 孙思邈开源中文医疗与中医大模型** | `Open-Model-Weights` | 基于 Baichuan/ChatGLM/Qwen 等底座微调的开源中文医疗与中医大模型系列 | Apache-2.0 / 见仓库模型协议 | [入口](https://github.com/thomas-yanxin/Sunsimiao) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **SylvanL 中医考试题库（TCM-Exam）** | `Evaluation-Benchmark-QA` | 中医综合考试选择题集（HF 累计下载 1,300+） | 未标注 | [入口](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Exam) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-BEST4SDT** | `Evaluation-Benchmark-QA` | 600 题双语辨证与安全伦理评测集（实测 2.9 MB；含 3 类评测器代码） | Apache-2.0 | [入口](https://github.com/DYJG-research/TCM-BEST4SDT) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-Ladder 文本部分** | `Instruction-Dialogue-SFT` | 官方全量 29,262 题（单选/多选 12,778 + 填空 7,682 + 视觉 8,802）+ 539 药材图 + 49 视频（实测 4.5 GB；文本肠癌考题已物化入 crc_exam_bench.jsonl） | Apache-2.0 | [入口](https://github.com/orangeshushu/TCM-Ladder) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-Text-Exams** | `Evaluation-Benchmark-QA` | 执业/考研真题 | 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Text-Exams) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCM-Vision-Benchmark** | `Multimodal-Vision-Signal` | 约 7k 视觉题 | 未标注 | [入口](https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Vision-Benchmark) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMBank** | `Portal-Index-Meta` | 含方剂–疾病关系 | 未标注 | [入口](http://tcmbank.cn/) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMBench** | `Evaluation-Benchmark-QA` | 综合评测 | 未标注 | [入口](https://github.com/ywjawmw/TCMBench) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMClinicalReason-Bench 中医七步临床思维链零泄露评测基准（2,000 例 · EVAL_ONLY）** | `Evaluation-Benchmark-QA` | 2,000 例真实临床中医病例七步结构化诊疗推理评测输入（TCMCR-Reasoning.json，含 4 例 CRC 相关病例），由南京中医药大学/北京中医药大学团队构建 | CC BY-NC 4.0 | [入口](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TCMEval-SDT** | `Evaluation-Benchmark-QA` | 300 例中医辨证思维链评测集（Train 200 / Val 50 / Test 50，实测 580 KB） | CC BY 4.0 | [入口](https://github.com/zhuyan166/TCMEval) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **TechTCM / TCMQA（含执业中医师人类基线）** | `Evaluation-Benchmark-QA` | 33,872 道多选题 + 5,250 道 102 名执业中医师标注题（实测 Parquet 10 MB；含人类医生正确率基线的肠癌题已物化入 crc_exam_bench.jsonl） | Academic-Open (HF TechTCM/TCMQA) | [入口](https://huggingface.co/datasets/TechTCM/TCMQA) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **taiwan-tcm-exam-data 台湾中医国考题库** | `Ontology-Terminology-Standard` | 180 份试卷共 14,400 道台湾中医师国考结构化真题与官方答案（实测 29 MB；22 道繁体肠癌真题已物化入 crc_exam_bench.jsonl） | Academic-Open (Taiwan National Exam Public Papers) | [入口](https://github.com/cbliu1127) |
| `L2-TCM-Foundation` | 🟢 AI-Ready | **韩医 embedding 数据集** | `Knowledge-Graph-Triples` | 约 11.3 万三元组 | 未标注 | [入口](https://hf-mirror.com/datasets/cnupo23/korean-medicine-embedding-dataset) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **KampoDB 汉方数据库** | `Structured-Clinical-EHR-Cohort` | 汉方处方 | 未标注 | [入口](http://wakanmoview.inm.u-toyama.ac.jp/kampo) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **OASIS 韩国传统医学门户** | `Evaluation-Benchmark-QA` | 韩医文献/本草 | 未标注 | [入口](https://oasis.kiom.re.kr/) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **TCM-Eval** | `Evaluation-Benchmark-QA` | 动态可扩展 | 未标注 | [入口](https://tcmeval.bamaidical.com) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **TCM-Ladder** | `Evaluation-Benchmark-QA` | 多模态 QA | Apache-2.0 | [入口](https://tcmladder.com) |
| `L2-TCM-Foundation` | 🔵 Web/API/DUA | **TCMID (NUS/BIDD)** | `Pharmacology-Omics-Relational` | 方剂–药材–成分–靶点 | 未标注 | [入口](https://www.bidd.group/TCMID/) |
| `L2-TCM-Foundation` | 🔴 Demo/Offline | **ETM-DB** | `Pharmacology-Omics-Relational` | 草药–靶点 | 未标注 | [入口](http://biosoft.kaist.ac.kr/etm/) |
| `L2-TCM-Foundation` | 🔴 Demo/Offline | **TM-MC 东北亚传统药物成分库** | `Pharmacology-Omics-Relational` | v1 约 536 药材，2.0 约 3.4 万化合物 | 未标注 | [入口](http://informatics.kiom.re.kr/compound/) |
