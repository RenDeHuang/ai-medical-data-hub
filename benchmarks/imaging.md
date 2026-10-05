# 医学影像 benchmark (AI 医疗论文常用)

### 1.1 胸部 X 光（CXR）

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **ChestX-ray14 (NIH)** | https://nihcc.app.box.com/v/ChestXray-NIHCC （Box，实测 000 超时，浏览器可访问）<br>镜像: https://www.kaggle.com/datasets/nih-chest-xrays/data (200)<br>论文: https://arxiv.org/abs/1705.02315 (200) | 分类（14 类多标签） | 112,120 张 / 30,805 患者 | X 光 | 公开直下（Box/Kaggle） | 开放（无限制再分发） | Wang et al. 2017；CheXNet 基线；几乎所有 CXR 多标签论文 |
| **CheXpert** | https://stanfordmlgroup.github.io/competitions/chexpert/ (200) | 分类（14 类，含不确定标签） | 224,316 张 / 65,240 患者 | X 光 | 需注册/接受协议（Stanford AIMI） | Stanford 研究用条款 | Irvin et al. 2019；CXR 不确定性标签经典基准 |
| **MIMIC-CXR** | https://physionet.org/content/mimic-cxr/ (200 → 2.1.0) | 图文多模态 / 报告生成 | 377,110 张 / 227,835 研究 | X 光 + 报告 | 需 PhysioNet 认证（CITI 培训 + 签署 DUA） | PhysioNet Credentialed Health Data License 1.5.0 | Johnson et al. 2019；RadGraph、CXR 报告生成主力 |
| **MIMIC-CXR-JPG** | https://physionet.org/content/mimic-cxr-jpg/ (200 → 2.1.0) | 分类 / 多标签 | 377,110 张 | X 光 | 同上（PhysioNet 认证） | 同上 | CheXpert labeler 衍生标签，广泛用于弱监督 |
| **PadChest** | https://arxiv.org/abs/1902.05613 (200)；官网 https://bimcv.cipf.es/ (000 超时) | 分类/检测（174 类） | 160,000+ 张 / 67,000 患者 | X 光 | 需申请（BIMCV） | 研究用 | Bustos et al. 2020；多语言报告标签 |
| **VinDr-CXR** | https://physionet.org/content/vindr-cxr/ (200 → 1.0.0) | 检测 / 定位 | 18,000 张（15,000 训练/3,000 测试） | X 光 | 需 PhysioNet DUA | PhysioNet | Nguyen et al. 2022；胸部异常定位 |
| **RSNA Pneumonia Detection** | https://www.kaggle.com/c/rsna-pneumonia-detection-challenge (200) | 检测 | 26,684 张 | X 光 | Kaggle 账号 | Kaggle 竞赛条款 | RSNA 2018；肺炎框检测经典赛 |
| **NIH ChestX-Det** | https://arxiv.org/abs/1908.08718 (200) | 检测（14 类框） | 3,578 张 | X 光 | 公开 | 研究用 | ChestX-Det 检测基线 |
| **Object-CXR** | https://arxiv.org/abs/2001.11767 (200) | 检测（异物） | 10,000 张 | X 光 | 公开（GitHub/JF Healthcare） | 研究用 | 异物检测，弱监督 |
| **Open-i (Indiana)** | https://openi.nlm.nih.gov/ (200) | 图文检索 | 7,470 图 + 报告 | X 光 + 报告 | 公开 | NLM 条款 | 图像-报告检索经典 |

### 1.2 CT / 病灶与器官

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **NIH DeepLesion** | https://nihcc.app.box.com/v/DeepLesion (200)<br>论文: https://arxiv.org/abs/1710.10569 (200) | 检测（多病灶） | 32,735 病灶 / 10,594 CT 扫描 | CT | 公开直下 | 开放 | Yan et al. 2018；通用病灶检测 |
| **LIDC-IDRI** | https://www.cancerimagingarchive.net/collection/lidc-idri/ (000 超时，浏览器可访问) | 检测 / 分割（肺结节） | 1,018 扫描 | CT | TCIA 公开（部分需登录） | CC BY 3.0 | Armato et al. 2011；肺结节四读片者标注金标准 |
| **LiTS (Liver Tumor)** | https://competitions.codalab.org/competitions/17094 (200) | 分割（肝 + 瘤） | 201 CT（131 训练/70 测试） | CT | CodaLab 注册 | 研究用 | Bilic et al. 2019；肝肿瘤分割经典 |
| **KiTS (Kidney Tumor)** | https://kits-challenge.org/ (200 → KITS23) | 分割（肾 + 瘤） | 489+（KiTS23） | CT | 注册（挑战赛） | 研究用 | Heller et al. 2019/2021/2023；肾肿瘤分割系列 |
| **MosMedData (COVID-19 CT)** | https://mosmed.ai/en/datasets/covid19_1110/ (404) ；COVID-CT: https://arxiv.org/abs/2003.13865 (200) | 分类（COVID） | 1,110 研究 | CT | 公开 | 研究用 | Morozov et al. 2020 |
| **COVID-19 CT (UCSD)** | https://arxiv.org/abs/2003.13865 (200) | 分类 | 349 COVID + 397 正常 | CT | 公开 | 研究用 | COVID-CT 早期基准 |
| **STOIC (COVID-19)** | https://arxiv.org/abs/2002.09060 (200) | 分类 | 23,000+ | CT | 公开 | 研究用 | AI 辅助 COVID 分诊（早期） |
| **Medical Segmentation Decathlon** | https://medicaldecathlon.com/ | 分割（10 任务） | 10 任务 | CT/MRI | 公开 | CC BY-SA 4.0 | MSD 泛化基准 |

### 1.3 MRI / 脑与心脏

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **BraTS** | https://www.synapse.org/#!Synapse:syn27046444 (403 WAF)<br>备用: https://www.med.upenn.edu/cbica/brats2020/ (200) | 分割（脑胶质瘤） | 每年 2,000+ 例 | MRI（多序列） | 需 Synapse 账号/注册 | 研究用 | Menze/Bakas et al.；脑肿瘤分割金标准系列 |
| **ACDC (Automated Cardiac Diagnosis Challenge)** | https://www.creatis.insa-lyon.fr/Challenge/acdc/ (200) | 分割（心腔） | 150 例 | MRI | 需注册 | 研究用 | Bernard et al. 2018；心脏 MRI 分割经典 |
| **ADNI** | https://adni.loni.usc.edu/ (200) | 分类/回归（AD/MCI） | 数千例 | MRI/PET/基因/临床 | 需申请 DUA | ADNI 数据使用条款 | 阿尔茨海默影像 AI 主力 |
| **OASIS** | https://www.oasis-brains.org/ (200 → sites.wustl.edu) | 分类（衰老/AD） | OASIS-1/2/3/4 | MRI | 需注册/部分开放 | OASIS 许可 | Marcus et al.；跨队列脑影像 |
| **MURA (Stanford)** | https://stanfordmlgroup.github.io/competitions/mura/ (200) | 分类 | 40,561 图 / 14,863 研究 | X 光（肌骨） | 公开 | 研究用 | Rajpurkar et al. 2017；肌骨异常检测 |
| **OpenNeuro** | https://openneuro.org/ (200) | 多模态神经影像 | 700+ 数据集 | MRI/MEG/EEG | 公开（部分需登录） | CC0 / 各数据集 | BIDS 标准托管，海量神经影像 |

### 1.4 皮肤 / 眼底 / 病理（切片）

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **ISIC Archive** | https://challenge.isic-archive.com/data/ (200) | 分类/分割（皮肤） | 70,000+ 图 | 皮肤镜 | 公开（注册部分挑战数据） | CC BY-NC | ISIC 系列挑战；黑色素瘤识别 |
| **HAM10000** | https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/DBW86T (202) | 分类 | 10,015 图 | 皮肤镜 | 公开 | CC BY-NC 4.0 | Tschandl et al. 2018 |
| **DRIVE** | https://drive.grand-challenge.org/ (200) | 分割（血管） | 40 图 | 眼底 | 公开 | 研究用 | Staal et al. 2004；视网膜血管分割 |
| **Messidor** | https://www.adcis.net/en/third-party/messidor/ (200) | 分类（糖网分级） | 1,200 图 | 眼底 | 公开 | ADCIS 研究用 | DR 分级经典 |
| **MedMNIST v2** | https://medmnist.com/ (200)<br>代码: https://github.com/MedMNIST/MedMNIST (200) | 多任务（分类/回归/分割） | 12 数据集 / 70 万+ 图 | 多模态（28–224px） | 公开（Python 包） | CC BY 4.0 | Yang et al. 2021/2023；轻量医学影像统一基准，含 PathMNIST |
| **TCGA** | https://www.cancer.gov/ccg/research/genome-sequencing/tcga (200)<br>数据门户: https://portal.gdc.cancer.gov/ (200) | 病理切片 + 基因组 | 33 癌种 / 11,000+ 病例 | WSI/组学/临床 | 开放层 + 受控层（dbGaP） | 分层许可 | 泛癌分析基石；WSI 弱监督分类 |

### 1.5 病理切片挑战赛

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **CAMELYON16** | https://camelyon16.grand-challenge.org/ (200) | 检测/分类（淋巴结转移） | 400 WSI | 病理 WSI | 公开 | 研究用 | Bejnordi et al. 2017；WSI 里程碑 |
| **CAMELYON17** | https://camelyon17.grand-challenge.org/ (200) | 分类（pN 分期） | 1,000 WSI | 病理 WSI | 公开 | 研究用 | 多中心转移检测 |
| **PANDA (Prostate cANcer graDe Assessment)** | https://www.kaggle.com/c/prostate-cancer-grade-assessment (200) | 分类（Gleason 分级） | 10,616 WSI | 病理 WSI | Kaggle 账号 | Kaggle 条款 | Bulten et al. 2020；前列腺癌分级 |
| **Kvasir-SEG** | https://datasets.simula.no/kvasir-seg/ (200) | 分割（息肉） | 1,000 图 | 内镜 | 公开 | 研究用 | 息肉分割基准 |

### 1.6 联邦学习 / 隐私保护影像基准

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 说明 |
|---|---|---|---|---|---|---|---|
| **NVIDIA FLARE / FLARE Challenge** | https://flare.nci.nih.gov/ (000 超时，浏览器可访问) | 联邦学习框架/基准 | NCI 多机构 | CT | 公开/注册 | Apache-2.0（框架） | NCI 联邦学习影像评测 |
| **FedML** | https://fedml.ai/ (200) | 联邦学习平台 | — | 通用 | 公开 | Apache-2.0 | 联邦学习基准与仿真 |
| **Grand Challenge** | https://grand-challenge.org/ (200) | 挑战赛平台（含大量影像 benchmark） | 300+ 挑战 | 多模态 | 各异 | 平台条款 | 医学影像算法评测主平台 |

---
