# AI 医疗 · 中西医公开数据资源索引

> AI for Healthcare / Medical AI 的公开数据库、数据集、术语本体与合规框架汇总。
> 面向 **EHR / 真实世界临床数据 / 多模态 / 医学 NLP / 影像 / 信号 / 组学 / 中医药 / benchmark**。
> 所有 URL 均经过实际连通性核验（状态说明见下）。

## 为什么做这个

做 AI 医疗，最重要的两件事：

1. **术语与数据模型地基**：多源医院数据要接进来，必须靠 FHIR / OMOP CDM / UMLS / SNOMED 等标准统一。
2. **能拿到的真实数据**：真正的 EHR 极少直接公开，多数需申请 + 伦理 + 去标识化。公开的多为去标识化衍生库或竞赛 benchmark。

中西医差异：西医有成熟的大规模公开 EHR（MIMIC / eICU 等）；中医**没有成体系的公开 EHR**，能拿到的主要是古籍方剂 + 中药成分靶点库 + 少量小样本四诊数据。

## 目录结构

### 西医 `western/`
| 文件 | 内容 |
| --- | --- |
| [`western/ehr.md`](western/ehr.md) | **真实世界 EHR / 重症监护数据库（重点，含 MIMIC 家族）** |
| [`western/cohorts.md`](western/cohorts.md) | 大型人群队列 / 生物样本库 |
| [`western/registries.md`](western/registries.md) | 肿瘤登记 / 随访数据库 |
| [`western/imaging.md`](western/imaging.md) | 医学影像：放射 / 病理 / 眼科 / 皮肤 / 超声 |
| [`western/signals.md`](western/signals.md) | 生理信号 / 可穿戴 / ECG / EEG / 睡眠 |
| [`western/nlp.md`](western/nlp.md) | 医学 NLP / 文本语料 / 文献 |
| [`western/standards.md`](western/standards.md) | 术语 / 本体 / 互操作标准 |
| [`western/drugs.md`](western/drugs.md) | 药物 / 靶点 / 不良反应 / 临床试验 |
| [`western/omics.md`](western/omics.md) | 组学 / 基因组 / 蛋白质 / 单细胞 |
| [`western/neuro.md`](western/neuro.md) | 神经影像 / 脑科学 |
| [`western/federated.md`](western/federated.md) | 联邦学习 / 隐私计算基准 |
| [`western/synthetic.md`](western/synthetic.md) | 合成数据 / 去标识化工具 |
| [`western/china.md`](western/china.md) | 中国本土公开医疗数据集 / 平台 |
| [`western/wearables.md`](western/wearables.md) | 可穿戴 / 数字健康 |
| [`western/unverified.md`](western/unverified.md) | 本网络未验证资源（非失效） |

### 中医 `tcm/`
| 文件 | 内容 |
| --- | --- |
| [`tcm/index.md`](tcm/index.md) | 综合资源索引（权威线索源） |
| [`tcm/herb_targets.md`](tcm/herb_targets.md) | 中药成分–靶点–疾病库（网络药理学核心） |
| [`tcm/formulas.md`](tcm/formulas.md) | 方剂 / 处方库 |
| [`tcm/classics.md`](tcm/classics.md) | 古籍数字化 / 经典全文 |
| [`tcm/syndrome.md`](tcm/syndrome.md) | 证候 / 辨证库 |
| [`tcm/metabolism_tox.md`](tcm/metabolism_tox.md) | 代谢组 / 毒性 / 药代 |
| [`tcm/acupuncture.md`](tcm/acupuncture.md) | 针灸 / 腧穴 |
| [`tcm/ehr_cases.md`](tcm/ehr_cases.md) | 中西医结合临床数据 / EHR / 病案 |
| [`tcm/pharmacopoeia.md`](tcm/pharmacopoeia.md) | 中成药 / 药典 / 监管 |
| [`tcm/tongue_pulse.md`](tcm/tongue_pulse.md) | 舌诊 / 脉诊 / 面诊 图像与多模态 |
| [`tcm/nlp.md`](tcm/nlp.md) | NLP 语料 / 指令 / 知识图谱 |
| [`tcm/masters_cases.md`](tcm/masters_cases.md) | 名老中医医案 / 传承库 |
| [`tcm/benchmarks.md`](tcm/benchmarks.md) | 中医评测基准 / 考试集 |
| [`tcm/east_asia.md`](tcm/east_asia.md) | 东亚传统医学对照（韩医 / 汉方） |
| [`tcm/offline.md`](tcm/offline.md) | 已下线 / 不可达资源（避坑） |

### benchmark 与合规
| 文件 | 内容 |
| --- | --- |
| [`benchmarks/imaging.md`](benchmarks/imaging.md) | 医学影像 benchmark |
| [`benchmarks/nlp.md`](benchmarks/nlp.md) | 临床 NLP benchmark |
| [`benchmarks/signals.md`](benchmarks/signals.md) | 生理信号 benchmark |
| [`benchmarks/cohorts.md`](benchmarks/cohorts.md) | 流行病 / 队列 benchmark |
| [`compliance/README.md`](compliance/README.md) | 合规 · 伦理 · 去标识化 |
| [`compliance/standards.md`](compliance/standards.md) | 监管 / 报告规范 / 联邦学习 |

## 核验状态图例

- `✅ 200` — 直接可访问
- `🔒 403` — 站点存在，Cloudflare/反爬拦截，浏览器可正常访问
- `⛔ 超时/下线` — 当前网络不可达或资源已下线（见各目录 `offline.md` / `unverified.md`）

## 快速起步

- **起步三件套**：MIMIC-IV + eICU-CRD + Synthea
- **数据模型**：OMOP CDM（分析层）+ HL7 FHIR（交换层）
- **术语地基**：UMLS / SNOMED CT / LOINC / RxNorm / ICD-10-11 / HPO
- **中医基线**：TCMSP / HERB / SymMap / ETCM / TCMBank

## 核验工具

`scripts/check_urls.sh` 可批量复测本仓库所有 URL 的可达性。

## 免责声明

本仓库仅收集公开资源的索引与元信息，**不托管任何数据**。各资源的许可证、访问门槛与合规要求以其官网为准。使用真实患者数据前请遵守 HIPAA / GDPR / 中国《个人信息保护法》《数据安全法》及相关伦理审查要求。
