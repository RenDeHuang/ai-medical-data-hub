# 合规 · 伦理 · 去标识化

使用真实患者数据（EHR、影像、病历文本）前必须处理的合规框架。

## 法规

| 名称 | 适用范围 | URL | 要点 |
| --- | --- | --- | --- |
| HIPAA | 美国 | https://www.hhs.gov/hipaa/ | 受保护健康信息（PHI）的使用与披露；"安全港"与"专家评审"两种去标识化路径 |
| GDPR | 欧盟 | https://gdpr.eu/ | 个人数据保护；健康数据属特殊类别；数据主体权利 |
| 中国《个人信息保护法》 | 中国 | https://www.gov.cn/xinwen/2021-08/20/content_5632486.htm | 敏感个人信息（含医疗健康）单独同意 |
| 中国《数据安全法》 | 中国 | http://www.npc.gov.cn/ | 数据分级分类、重要数据出境 |
| 健康医疗大数据管理办法 | 中国 | http://www.nhc.gov.cn/ | 医疗数据安全与利用规范 |

## 去标识化 / 隐私增强技术

- **De-identification**：HIPAA Safe Harbor（移除 18 类标识符）、Expert Determination。
- **差分隐私（Differential Privacy）**：发布统计量时加噪声。
- **联邦学习（Federated Learning）**：数据不出院，仅交换模型参数。
- **可信执行环境（TEE）**：跨机构联合分析时保护数据。
- **合成数据**：Synthea 等，无隐私风险，用于流水线开发。

## 数据使用协议常见类型

- **DUA（Data Use Agreement）**：使用目的、不得再识别、不得再分发。
- **IRB / 伦理审查**：涉及人的研究需伦理委员会批准。
- **CITI 培训**：MIMIC 等 PhysioNet 数据集要求完成 CITI 数据/受试者保护培训。
