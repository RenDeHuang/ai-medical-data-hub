# 医学 NLP benchmark (AI 医疗论文常用)

### 2.1 临床文本 / EHR

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **MIMIC-III** | https://physionet.org/content/mimiciii/ (200 → 1.4) | 临床文本 + 时序 | 53,423 住院 / 2001–2012 | 文本/表格 | PhysioNet 认证 + DUA | PhysioNet 1.5.0 | Johnson et al. 2016；临床 NLP 奠基 |
| **MIMIC-IV** | https://physionet.org/content/mimiciv/ (200 → 3.1) | 临床文本 + 时序 | 299,712 住院 / 2008–2019 | 文本/表格 | PhysioNet 认证 + DUA | 同上 | Johnson et al. 2023；疾病预测主力 |
| **MIMIC-IV-Note** | https://physionet.org/content/mimic-iv-note/ (200 → 2.2) | 临床自由文本 | 2,000,000+ 报告 | 文本 | PhysioNet 认证 | 同上 | 报告生成/信息抽取 |
| **n2c2** | https://n2c2.dbmi.hms.harvard.edu/ (403 WAF)<br>备用: https://portal.dbmi.hms.harvard.edu/projects/n2c2-nlp/ (200) | 信息抽取 / 问答 | 历年任务 | 临床文本 | DUA 申请 | 各任务条款 | 临床 NLP 共享任务系列（NER/RE/概念归一化） |
| **i2b2** | https://www.i2b2.org/ (403/781 拦截)；NLP 数据集 https://www.i2b2.org/NLP/DataSets/ (500) | 去标识/概念抽取 | 历年任务 | 临床文本 | 需申请 | i2b2 条款 | 临床 NLP 早期共享任务（de-id、SMoking） |
| **emrQA** | https://microsoft.github.io/BLURB/ ; 论文 https://arxiv.org/abs/1904.03349 (200) | 问答 | 400,000+ QA | 临床文本 | 公开（代码） | MIT | Pampari et al. 2018；i2b2 转换 QA |
| **MedNLI** | https://physionet.org/content/mednli/ (200 → 1.0.0) | 自然语言推理 | 14,049 对 | 临床文本 | PhysioNet 认证 | PhysioNet | Romanov & Shivade 2018；临床 NLI |
| **MTS-Dialog** | https://github.com/abachaa/MTS-Dialog (200) | 对话摘要 | 1,701 对话 | 医患对话 | 公开 | 研究用 | 医学对话摘要基准 |
| **MedQuAD** | https://github.com/abachaa/MedQuAD (200) | 问答 | 47,457 QA | 文本 | 公开 | MIT | 医学问答数据集 |

### 2.2 医学问答 / 考试题（LLM 评测主力）

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **PubMedQA** | https://pubmedqa.github.io/ (200) | 问答（是否/事实） | 273,000 QA 候选 / 1,000 专家标注 | 文本 | 公开 | MIT | Jin et al. 2019；生物医学文献 QA |
| **MedQA (USMLE)** | https://github.com/jind11/MedQA (200) | 问答（选择题） | 12,723 题（4 选项） | 文本 | 公开 | MIT | Jin et al. 2021；LLM 医学推理核心基准 |
| **MedMCQA** | https://medmcqa.github.io/ (200) | 问答（选择题） | 194,000 题 / 21 学科 | 文本 | 公开 | MIT | Pal et al. 2022；印度医考 |
| **MedS-Bench** | https://arxiv.org/abs/2411.10861 (200) | 综合评测（11 任务） | — | 文本 | 公开 | 研究用 | LLM 临床任务综合评测 |
| **MultiMedQA** | https://arxiv.org/abs/2305.09617 (200) | 综合评测 | 6 数据集组合 | 文本 | 公开 | 研究用 | Singhal et al. 2023（Med-PaLM）；含 MedQA/MedMCQA/PubMedQA |
| **BioASQ** | https://bioasq.org/ (200)<br>代码: https://github.com/BioASQ/ (200) | 问答/检索 | 历年挑战 | 文本 | 注册（挑战赛） | 研究用 | 生物医学语义索引与 QA 系列 |
| **BLURB** | https://microsoft.github.io/BLURB/ (200) | 综合榜单（13 数据集） | — | 文本 | 公开 | MIT | 生物医学 NLP 统一榜单 |
| **BioNLP (ACL)** | https://aclanthology.org/venues/bionlp/ (200) | 共享任务集合 | — | 文本 | 公开 | 各任务条款 | BioNLP 共享任务历史 |
| **PMC Open Access** | https://pmc.ncbi.nlm.nih.gov/tools/openftlist/ (200) | 语料库 | 百万级全文 | 文本 | 公开（部分需注册） | CC 系列 | 生物医学语料预训练 |
| **RadGraph** | https://physionet.org/content/radgraph/ (200 → 1.0.0) | 信息抽取（放射报告） | 500+ 报告（+MIMIC） | 文本 | PhysioNet 认证 | PhysioNet | Jain et al. 2021；放射报告实体关系 |

---
