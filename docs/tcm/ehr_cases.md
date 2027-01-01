# 中西医结合临床数据 / EHR / 病案

| 名称 | 官网 URL | 规模/内容 | 数据类型 | 门槛 | 许可证 | 特点/状态 |
|---|---|---|---|---|---|---|
| **TCM-Lung 肺系病案编码集** | https://github.com/2020MEAI/PresRecST | 一附院 14,948 条，公开 4,484 条编码 | 结构化 | 部分需邮件申请 | 研究使用 | ✅ |
| **TCMNSCLC 非小细胞肺癌真实世界医案** | https://hf-mirror.com/datasets/zhangxinxin0428/TCMNSCLC | 全标注（辨证/治法/汤药/中成药） | 结构化 | 开放 | 未标注 | ✅ |
| **toemr 中医骨科电子病历数据集** | https://github.com/Nicolepingz/toemr | 中医骨科 EMR | 结构化 | 开放 | 未标注 | ✅ |
| **TCM_EMR_text_mining_lung** | https://github.com/zihuitang/TCM_EMR_text_mining_lung | 中医电子病历文本挖掘（肺） | 代码/数据 | 开放 | 未标注 | ✅ |
| **iTCM-Datasets** | https://github.com/cap-ntu/iTCM-Datasets | GBIC 项目采集的中医数据集 | 多类 | 开放 | 未标注 | ✅ 台大 |
| **TCM_Datasets** | https://github.com/PanckooAI/TCM_Datasets | 书籍文献文本 | 文本 | 开放 | 未标注 | ✅ |
| **Huatuo-26M** | https://github.com/FreedomIntelligence/Huatuo-26M ；精简版 https://hf-mirror.com/datasets/FreedomIntelligence/Huatuo26M-Lite | 约 2600 万中文医疗 QA（含中医） | 文本 | 开放 | 未标注 | ✅ 最大中文医疗 QA |
| **CMB 中文综合医学评测** | https://github.com/FreedomIntelligence/CMB | CMB-Exam 约 28 万题 + CMB-Clin 病案 | 文本 | 开放 | 未标注 | ✅ 最常作对照 |
| **CMExam** | https://github.com/williamliujl/CMExam | 约 6.8 万执业医师考题 | 文本 | 开放 | 未标注 | ✅ |
| **CBLUE** | https://github.com/CBLUEbenchmark/CBLUE | 中文生物医学 NLU 总榜 | 文本 | 开放 | 未标注 | ✅ |
| **PromptCBLUE** | https://github.com/michael-wzhu/PromptCBLUE | CBLUE 16 任务指令化 | 文本 | 开放 | 未标注 | ✅ CCKS-2023 |
| **MedDialog 中英医疗对话** | HF 数据集 https://hf-mirror.com/datasets/medical_dialog（gated，需登录接受条款） | 中文约 110 万场医患对话 | 文本 | 注册（gated） | 需同意 HF 条款 | ⚠️ 原 GitHub 仓库 `UCSD-AI4H/Medical-Dialogue-System` 已 404，改走 HF 镜像（需登录） |
| **webMedQA** | https://github.com/hejunqing/webMedQA | 约 6.3 万在线问诊问 | 文本 | 开放 | 未标注 | ✅ |
| **cMedQA2** | https://github.com/zhangsheng93/cMedQA2 | 约 10.8 万问 / 20 万答 | 文本 | 开放 | 研究用 | ✅ |
| **DISC-Med-SFT** | https://hf-mirror.com/datasets/Flmc/DISC-Med-SFT | 约 47 万医疗对话 SFT | 文本 | 开放 | 未标注 | ✅ 复旦 |
| **Chinese-medical-dialogue-data** | https://github.com/Toyhom/Chinese-medical-dialogue-data | 中文医疗对话（多科室） | 文本 | 开放 | 未标注 | ✅ |
| **IMCS-21** | https://github.com/lemuria-wchen/imcs21 | 约 4116 场儿科问诊+标注 | 文本 | 开放 | 未标注 | ✅ |
| **CMeKG** | https://github.com/king-yyf/CMeKG_tools | 中文医学知识图谱 | KG | 开放 | 未标注 | ⚠️ 原门户不稳，走工具仓 |
| **TCM-SD-CRC-292 结直肠癌中医住院病历集（本仓托管）** | [`db/packs/crc-tcm/`](../../db/packs/crc-tcm/) | **292 例**真实脱敏结直肠癌住院病历（主诉/手术病理/四诊舌脉/标准证型）+ 148 证候词表 + 1,027 证候定义 | JSONL / TSV | 开放（仓内直读） | CC BY-NC-SA 4.0 | ✅ 已统一清洗为 UTF-8 标准表，克隆即用 |
| **TCM4NSCLC 非小细胞肺癌长程门诊真实世界数据集** | https://doi.org/10.5281/zenodo.18870277 | **3,790 例**名医纵向复诊门诊病案（汤剂+中成药任务 + 10 类 NER 标注） | JSONL | 开放 | 见 Zenodo | ✅ *Scientific Data* 2026-09，肿瘤随访标杆 |
| **TCM-TBOSD / QLU-NLP 中医辨证辨病与处方生成病历集** | https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation ；天池 https://tianchi.aliyun.com/competition/entrance/532301 | **1,500 条**医院脱敏住院病历（四诊/病史/体查/10 证型/4 病种/381 味中药处方） | JSONL | 签承诺书申请（天池） | CC BY 4.0（CCL 2025 评测论文） | ✅ 字段极全，含真实中药处方药味集合 |
| **TCM-Symptom-NER 中医医案结构化摘要集** | https://github.com/alexislintw/TCM-Symptom-NER | **2,107 份**医案全文与人工字段级摘要（含 `main`/`second`/`tongue`/`pulse`/`chinese`/`western`，已归档 Drive `01_/tcm_symptom_ner_2107`） | CSV | 开放 | 未标注 | ⚠️ **质检必看**：原生 `summary` 用 `#` 作分隔符直解 JSON 会挂，且第 102 条舌脉反置、第 194 条混入二诊舌象；请用本仓 `etl/pull_and_clean.py` 一键清洗 |
| **DongYuan 东垣中西医结合脾胃病诊疗集** | https://github.com/DYJG-research/DongYuan | 脾胃/消化系统疾病中西医双模型知识推理数据与框架 | JSONL + 代码 | 开放 | 未标注 | ✅ 2026 开源 |
| **ChiMed 中文医疗多阶段语料（Qilin-Med）** | https://huggingface.co/datasets/williamliu/ChiMed | 约 3 GB 中文医疗 CPT / SFT / DPO 多阶段训练数据 | 文本/指令 | 开放 | 未标注 | ✅ 常作中西医大模型对照基座语料 |
| **PMC-Patients-V2 真实临床病例摘要大库** | https://huggingface.co/datasets/zhengyun21/PMC-Patients | **250,294 例** PMC OA 真实英文病例摘要 + 预提取 **4,257 例**结直肠癌专病切片（已归档 Drive `01_/pmc_patients_v2_250k_and_crc_4257`） | JSON.GZ / JSONL | 开放 | CC BY-SA 4.0 | ✅ *Scientific Data* 2023，已校验入湖 |
| **Zenodo 12,366 例人工核验中医真实医案** | https://zenodo.org/records/17097284 | **12,366 条**核心期刊人工核验中医临床医案（含 **102 例**严格结直肠癌医案，每条带 `citation` 引文及初复诊处方剂量；已归档 Drive `01_/zenodo_tcm_case_records_12366`） | JSON / CSV | 开放 | CDLA-Sharing-1.0 | ✅ DOI `10.5281/zenodo.17097284`，MD5 全通过 |
| **TCMCPD 中医纵向复诊与网络药理一体化库** | https://zenodo.org/records/20929034 | **4,895 患者 × 12,900 纵向诊次**（含 12 例肠癌）+ **63,192** 带克剂量诊次-中药关系 + 12,640 成分 / 20,965 靶点 + Neo4j 图谱（已归档 Drive `01_/tcmcpd_longitudinal_12900_visits`） | 关系 CSV / Neo4j | 开放 | CC BY 4.0 | ✅ DOI `10.5281/zenodo.20929034`，2026 新库 |
| **TCMNER2026 中医临床病案 11 类实体语料** | https://huggingface.co/datasets/TCMNER/TCMNER2026 | **4,743 例**中医临床病案（`train` 2,845 / `dev` 949 / `test` 949，含 11 例肠癌），**137,759** 个 11 类精细临床实体（已归档 Drive `01_/tcmner2026_cases_4743`） | BIO TXT | 开放 | CC BY 4.0 | ✅ 覆盖舌象/脉象/症状/证候/药味/用法用量 |
| **TCMClinicalReason-Bench 七步推理评测基准** | https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench | **2,000 例**真实临床七步中医推理评测输入（含 4 例肠癌；物理隔离于 Drive `04_/track2_syndrome_and_rx_eval/tcm_clinical_reason_bench_2k`） | JSON | 开放 | CC BY-NC 4.0 | 🔒 **严格 EVAL_ONLY**，严禁混入训练或检索库 |

---
