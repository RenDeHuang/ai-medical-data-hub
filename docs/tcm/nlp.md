# 中医 NLP 语料 / 指令 / 知识图谱

| 名称 | 官网 URL | 规模/内容 | 数据类型 | 门槛 | 许可证 | 特点/状态 |
|---|---|---|---|---|---|---|
| **TCM-Ancient-Books** | https://github.com/xiaopangxia/TCM-Ancient-Books | 近 700 项古籍文本 | 文本 | 开放 | 未标注 | ✅ |
| **classical-tcm-canon** | https://hf-mirror.com/datasets/wangekxy/classical-tcm-canon | 115 部经典全文 | 文本 | 开放 | 未标注 | ✅ |
| **Baize 白泽中医药语料库 V3** | https://hf-mirror.com/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3 | 约 15.7 万中医 QA | 文本 | 开放 | 未标注 | ✅ 中国中医科学院中药所 |
| **TCMChat-dataset-600k** | https://hf-mirror.com/datasets/ZJUFanLab/TCMChat-dataset-600k | 中药知识问答与推荐指令数据 | 指令 | 开放 | 未标注 | ✅ |
| **ShenNong_TCM_Dataset** | https://hf-mirror.com/datasets/michaelwzhu/ShenNong_TCM_Dataset | 中医药指令数据 | 指令 | 开放 | 未标注 | ✅ |
| **CMtMedQA（仲景）** | https://hf-mirror.com/datasets/Suprit/CMtMedQA | 约 7 万条真实多轮医患对话 | 对话 | 开放 | 未标注 | ✅ |
| **MedChatZH 中医问诊数据** | https://hf-mirror.com/datasets/tyang816/MedChatZH | 中文医疗问诊 | 对话 | 开放 | 未标注 | ✅ |
| **传统中医学 SFT/Pretrain 集** | https://hf-mirror.com/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain | 医案/典籍/百科约 1GB | 文本 | 开放 | 未标注 | ✅ |
| **ChatMed_Consult_Dataset** | https://hf-mirror.com/datasets/michaelwzhu/ChatMed_Consult_Dataset | 50w+ 在线问诊+回复 | 对话 | 开放 | 未标注 | ✅ |
| **倪海厦《人纪》结构化语料** | https://github.com/Renhuai123/nihai-renji-corpus | 19,294 条判语、117 集 | 文本 | 开放 | 未标注 | ✅ |
| **TCM NER 数据集（伤寒/温病/金匮）** | https://github.com/Lowryyyy/- | 中医古籍 NER 语料 | 标注文本 | 开放 | 未标注 | ✅ |
| **Tianchi2020 中医药 NER** | https://github.com/menghuanlater/Tianchi2020ChineseMedicineNER | 竞赛 NER 数据 | 标注文本 | 开放 | 未标注 | ✅ |
| **中药说明书 NER（OpenKG/CHIP）** | https://tianchi.aliyun.com/dataset/dataDetail?dataId=86819 ；OpenKG http://openkg.cn/dataset/tcm-ner | 1997 说明书、13 类实体 59,803 标注 | 标注文本 | 开放 | CC BY-SA 4.0 | ⚠️ OpenKG 直连不可达，天池可用 |
| **TCM-QG 文献问题生成（CHIP2020）** | https://tianchi.aliyun.com/dataset/dataDetail?dataId=86895 ；OpenKG http://openkg.cn/dataset/tcm-qg | 约 5000 文本、1.3 万问答 | 文本 | 开放 | CC BY-SA 4.0 | ⚠️ OpenKG 直连不可达，天池可用 |
| **TCM_NER_datasets（多模态 NER）** | https://github.com/cshan-github/TCM_NER_datasets | 中医 NER | 标注文本 | 开放 | 未标注 | ✅ |
| **灵枢症状中心知识图谱** | http://www.tcmkg.com/ | 约 1733 万实体 / 3947 万关系 | KG | 开放 | 未标注 | ✅ |
| **ChatMed KG** | https://github.com/ywjawmw/TCM_KG | 中医知识图谱 | KG | 开放 | 未标注 | ✅ |
| **知识图谱 TCM demo** | https://github.com/fengxi177/Knowlegde_Graph_TCM | 数据集+可视化 | KG | 开放 | 未标注 | ✅ |
| **TCM_knowledge_graph** | https://github.com/AI-HPC-Research-Team/TCM_knowledge_graph | 大型中医 KG | KG | 开放 | 未标注 | ✅ |
| **TCM-Ladder 文本部分** | https://github.com/orangeshushu/TCM-Ladder | 多模态 QA | 文本+图 | 开放 | 未标注 | ✅ |
| **ShizhenGPT 时珍大模型多模态预训练语料** | https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT | **3,256 本**中医书籍（~0.5B tokens）+ **>5B tokens** 网页语料 + **约 135 万张**图文交错与合成视觉预训练图 | JSONL + 图像 | 开放 | Apache-2.0 | ✅ 2025 目前规模最大且协议最清晰的开源中医图文预训练底座（国内可将域名换为 `hf-mirror.com`） |
| **SylvanL 中医标准术语与方药指令集（SFT）** | https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT | **12,889 条**融合 ICD-10、中医国标疾病证候、方剂（含君臣佐使）、中药与穴位解释指令 | HF Dataset | 开放 | 未标注 | ✅ 2026-08 更新，ChatTCM 配套指令集 |
| **HWTCM-SFT-v1 中医微调数据集** | https://www.modelscope.cn/datasets/huangxp/hwtcm-sft-v1 | 魔搭社区托管的中医监督微调对话/指令数据 | ModelScope | 国内直连 | 未标注 | ✅ ModelScope 国内高速直拉 |
| **OpenTCM 古籍溯源应用仓（注意与妇科 KG 同名区分）** | https://github.com/XY1123-TCM/OpenTCM | 古籍检索溯源工程框架（预期本地 `160k_index.jsonl`） | 代码框架 | 开放 | 未标注 | 🔴 **仅代码避坑**：公仓未附带大语料与 SQLite 库，需要真 KG 数据请用 `OpenTCM01/OpenTCM` |
| **智源 BAAI IndustryCorpus2 中医药预训练语料** | https://huggingface.co/datasets/BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine | 智源研究院行业高质量清洗语料 2.0「中医药」垂直子集（HF 下载 3,380+） | Parquet / 文本 | 开放 | 见 BAAI 卡 | ✅ 大规模高质量过滤预训练语料 |

---
