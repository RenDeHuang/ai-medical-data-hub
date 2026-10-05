# 合规 / 伦理 / 去标识化 / 联邦学习 / 报告规范

### 6.1 法规与隐私框架

| 名称 | URL | 类别 | 适用范围 | 访问门槛 | 要点 |
|---|---|---|---|---|---|
| **HIPAA** | https://www.hhs.gov/hipaa/index.html (403 WAF，浏览器可访问)<br>专业人员: https://www.hhs.gov/hipaa/for-professionals/index.html (403) | 美国健康隐私法 | 美国 | 公开 | Privacy/Security Rule；Safe Harbor 与 Expert Determination 两条去标识路径；18 项 PHI 标识符 |
| **GDPR** | https://gdpr-info.eu/ (200) | 欧盟数据保护法 | 欧盟 | 公开 | 第 4 条定义、第 9 条健康数据特殊类别、第 89 条科研例外、数据最小化 |
| **中国《个人信息保护法》(PIPL)** | http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html (200) | 中国个人数据法 | 中国 | 公开 | 敏感个人信息（含医疗）；单独同意；最小必要 |
| **中国《数据安全法》(DSL)** | https://www.gov.cn/xinwen/2021-06/11/content_5616919.htm (404，路径变更；建议 gov.cn 站内检索现行文本) | 中国数据安全法 | 中国 | 公开 | 数据分类分级、重要数据、跨境传输 |
| **DICOM PS3.15 去标识化** | https://dicom.nema.org/medical/dicom/current/output/chtml/part15/PS3.15.html (200) | 影像去标识化配置文件 | 国际 | 公开 | Basic Application Level Confidentiality Profile；影像去标识黄金标准 |
| **ISO/TS 25237 健康信息学去标识化** | https://www.iso.org/standard/63553.html (403 WAF) | 去标识化标准 | 国际 | 付费 | 去标识化方法框架（已被 ISO 25237:2017 取代） |
| **NIST Privacy Framework** | https://www.nist.gov/privacy-framework (200) | 隐私风险管理 | 国际 | 公开 | 隐私工程与风险评估 |
| **ICH GCP** | https://www.ich.org/page/efficacy-guidelines (200) | 临床试验规范 | 国际 | 公开 | 涉及人类受试者研究的伦理与质量规范 |

### 6.2 医疗 AI 监管 / 质量体系

| 名称 | URL | 类别 | 说明 |
|---|---|---|---|
| **FDA AI/ML 医疗器械清单** | https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices (404，入口持续变动；建议 FDA 站内检索 "AI-enabled medical devices") | 监管 | 已授权 AI/ML 医疗器械清单 |
| **EU AI Act** | https://artificialintelligenceact.eu/ (200) | 监管 | 欧盟 AI 法案；医疗 AI 多属高风险 |
| **EU MDR** | https://www.medical-device-regulation.eu/ (200) | 监管 | 欧盟医疗器械法规 |
| **ISO 13485** | https://www.iso.org/standard/59752.html (403 WAF) | 质量体系 | 医疗器械质量管理（付费标准） |
| **ISO 14971** | https://www.iso.org/standard/72704.html (403 WAF) | 风险管理 | 医疗器械风险管理（付费标准） |
| **IEC 62304** | https://www.iso.org/standard/38421.html (403 WAF) | 软件生命周期 | 医疗器械软件（付费标准） |

### 6.3 报告规范（AI 医学论文必读）

| 名称 | URL | 说明 |
|---|---|---|
| **TRIPOD+AI** | https://www.tripod-statement.org/ (200) | 预测模型报告规范（2024 AI 扩展） |
| **CONSORT-AI** | https://www.equator-network.org/reporting-guidelines/consort-artificial-intelligence/ (200) | AI 干预临床试验报告 |
| **SPIRIT-AI** | https://www.equator-network.org/reporting-guidelines/spirit-artificial-intelligence/ (200) | AI 试验方案报告 |
| **PROBAST** | https://www.probast.org/ (200) | 预测模型偏倚风险评估 |
| **CLAIM** | https://pubs.rsna.org/doi/10.1148/ryai.2020200029 (403 WAF) | 医学影像 AI 清单 |
| **EQUATOR Network** | https://www.equator-network.org/ | 报告规范总库 |

### 6.4 联邦学习 / 隐私保护训练基准

| 名称 | URL | 说明 |
|---|---|---|
| **NVIDIA FLARE** | https://flare.nci.nih.gov/ (000 超时，浏览器可访问) | NCI 联邦学习框架与挑战 |
| **FedML** | https://fedml.ai/ (200) | 开源联邦学习平台与基准 |
| **OpenFL (Intel)** | https://github.com/intel/openfl | 医疗联邦学习框架 |
| **Flower** | https://flower.ai/ | 联邦学习框架（多用于医疗试点） |
| **OHDSI / OMOP 联邦分析** | https://www.ohdsi.org/ (200) | 分布式网络研究（非模型联邦，但为跨站点分析范式） |

---
