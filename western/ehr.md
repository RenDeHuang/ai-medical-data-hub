# 西医：真实世界 EHR / 重症监护数据库

| 名称 | 官网 URL | 类别 | 数据规模 | 模态 | 访问门槛 | 许可证/主要限制 | 一句话特点 |
|---|---|---|---|---|---|---|---|
| MIMIC-IV | https://physionet.org/content/mimiciv/ | EHR | ~40 万住院、~30 万患者 | 结构化 EHR | 申请+伦理（PhysioNet CITI 培训） | ODbL/PhysioNet 协议，禁再分发 | 波士顿 BIDMC 重症 EHR 标杆 |
| MIMIC-IV-ED | https://physionet.org/content/mimic-iv-ed/ | EHR | ~42 万急诊记录 | 结构化 | 申请+培训 | PhysioNet | 急诊分诊/生命体征/处置 |
| MIMIC-IV-Note | https://physionet.org/content/mimic-iv-note/ | EHR 文本 | ~33 万份去标识临床笔记 | 文本 | 申请+培训 | PhysioNet | 自由文本临床 NLP 金标准 |
| MIMIC-IV-ECG | https://physionet.org/content/mimic-iv-ecg/ | 信号 | ~80 万条 12 导 ECG | 波形+报告 | 申请+培训 | PhysioNet | 大规模 ECG-报告配对 |
| MIMIC-CXR | https://physionet.org/content/mimic-cxr/ | 影像 | 37.7 万张胸片 | X 光+报告 | 申请+培训 | PhysioNet | 胸片图文对旗舰数据集 |
| MIMIC-CXR-JPG | https://physionet.org/content/mimic-cxr-jpg/ | 影像 | 37.7 万张 JPEG | X 光 | 申请+培训 | PhysioNet | CheXpert 标签化的 MIMIC-CXR |
| MIMIC-III | https://physionet.org/content/mimiciii/ | EHR | ~6 万 ICU 住院 | 结构化 | 申请+培训 | PhysioNet | 旧版重症 EHR |
| eICU-CRD | https://physionet.org/content/eicu-crd/ | EHR | ~20 万 ICU 住院、美国多中心 | 结构化 | 申请+培训 | PhysioNet | 多中心 ICU 协作研究库 |
| eICU-CRD Demo | https://physionet.org/content/eicu-crd-demo/ | EHR | 小样本演示 | 结构化 | 开放下载 | PhysioNet | 无门槛试水版 |
| MIMIC-IV Demo | https://physionet.org/content/mimic-iv-demo/ | EHR | 100 患者 | 结构化 | 开放下载 | PhysioNet | 教学/流程验证 |
| HiRID | https://physionet.org/content/hirid/ | EHR | 伯尔尼 ~3.4 万 ICU 住院 | 高频结构化 | 申请+培训 | PhysioNet | 1–2 分钟高频采样 ICU |
| AmsterdamUMCdb | https://amsterdammedicaldatascience.nl/ | EHR | ~2.3 万 ICU 住院 | 结构化 | 申请+欧盟 GDPR 审查 | 严格再分发限制 | 欧洲首个 ICU 大规模开放库 |
| SICdb | https://physionet.org/content/sicdb/ | EHR | 萨尔茨堡 ~2.7 万 ICU | 结构化 | 申请+培训 | PhysioNet | 含液体/药物精细记录 |
| PIC (Paediatric ICU) | https://physionet.org/content/picdb/ | EHR | 中国儿童 ICU ~1.3 万住院 | 结构化 | 申请+培训 | PhysioNet | 少见的大规模儿科 ICU 开放库 |
| MIMIC-IV-Waveform | https://physionet.org/content/mimic4wdb/ | 信号 | ICU 多参数波形子集 | 波形 | 申请+培训 | PhysioNet | 高频生理波形（ECG/ABP/PPG） |
| N3C | https://ncats.nih.gov/n3c | EHR | 全美 ~1500 万 COVID 患者 | 结构化 | 申请+DUA | NIH 数据使用协议 | 联邦式 COVID EHR 研究平台 |
| PCORnet | https://pcornet.org/ | EHR | 全美多网络数千万患者 | 结构化 | 申请+DUA | 各节点协议 | 患者中心结果研究网络 |
| EHRShot | https://ehrshot.stanford.edu/ | EHR | Stanford 电子病历基准 | 结构化 | 申请 | Stanford 协议 | EHR 基础模型 few-shot 基准 |
| Stanford STARR | https://starr.stanford.edu/ | EHR | Stanford 临床数据仓库 | 结构化 | 申请+IRB | Stanford 协议 | 学术 EHR 研究资源门户 |
| CPRD | https://www.cprd.com/ | EHR | 英国 ~6000 万患者 | 结构化 | 付费+协议 | 商业授权 | 英国全科诊疗长期随访 |
| TriNetX | https://www.trinetx.com/ | EHR | 全球 >2.5 亿患者 | 结构化 | 付费 | 商业授权 | 全球联邦 RWD 网络 |
| Optum RWD | https://www.optum.com/business/solutions/life-sciences/real-world-data.html | EHR | 美国 ~1 亿+ 人 | 结构化 | 付费 | 商业授权 | 美国理赔+EHR 真实世界数据 |
| IBM Explorys | https://www.ibm.com/products/explorys | EHR | 美国 ~6000 万+ | 结构化 | 付费 | 商业授权 | 大型临床数据仓库 |
| HCUP | https://hcup-us.ahrq.gov/ | EHR/登记 | 美国住院/急诊全国样本 | 结构化 | 付费（部分免费聚合） | AHRQ | 美国住院统计权威库 |
| NHS Digital | https://digital.nhs.uk/ | EHR/登记 | 英国全国卫生数据 | 结构化 | 申请+协议 | NHS 治理 | 英国官方卫生数据门户 |
| OpenSAFELY | https://www.opensafely.org/ | EHR | 英国 ~5800 万 | 结构化 | 申请+协议 | 安全研究环境 | 英国 EHR 可信研究平台 |
| CMS SynPUF | https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files | EHR（合成） | Medicare 合成理赔 | 结构化 | 开放下载 | 公共领域 | 免费 Medicare 合成理赔 |
| MEPS | https://meps.ahrq.gov/ | 调查/EHR | 美国医疗支出面板 | 结构化 | 开放下载 | 公共领域 | 医疗支出与利用调查 |
