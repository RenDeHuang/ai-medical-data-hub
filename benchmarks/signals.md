# 生理信号公开库 (ECG / EEG / EMG)

### 3.1 心电 ECG

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **PTB-XL** | https://physionet.org/content/ptb-xl/ (200 → 1.0.3) | 多标签分类 | 21,837 记录 / 18,885 患者 | 12 导 ECG | 公开 | CC BY 4.0 | Wagner et al. 2020；ECG 深度学习主力 |
| **CPSC 2018 (CinC 2020)** | https://physionet.org/content/challenge-2020/ (200 → 1.0.2) | 分类 | 6,877+（多来源） | 12 导 ECG | 公开 | PhysioNet | 心律失常分类挑战 |
| **Chapman-Shaoxing** | https://physionet.org/content/ecg-arrhythmia/ (200 → 1.0.0) | 分类（11 类） | 10,646 记录 | 12 导 ECG | 公开 | ODC-BY | Zheng et al.；大规模单中心 ECG |
| **MIT-BIH Arrhythmia** | https://physionet.org/content/mitdb/ (200 → 1.0.0) | 分类（心搏） | 48 记录 / 110,000 心搏 | ECG | 公开 | ODC-BY | Moody & Mark 2001；心搏分类鼻祖 |
| **MIT-BIH NSR** | https://physionet.org/content/nsrdb/ (200 → 1.0.0) | 正常窦律 | 18 记录 | ECG | 公开 | ODC-BY | 正常对照 |
| **BIDMC** | https://physionet.org/content/bidmc/ (200 → 1.0.0) | 分类 | 53 记录 | ECG+PPG | 公开 | ODC-BY | 呼吸/心率估计 |
| **CinC 2017** | https://physionet.org/content/challenge-2017/ (200 → 1.0.0) | 分类（房颤） | 12,186 条 | 单导 ECG | 公开 | PhysioNet | AF 检测经典挑战 |

### 3.2 脑电 EEG / 睡眠

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **TUH EEG (Temple)** | https://isip.piconepress.com/projects/tuh_eeg/ (200) | 分类/癫痫 | 30,000+ 记录 / 医院级 | EEG | 需注册申请 | TUH 协议 | Obeid & Picone 2016；最大公开 EEG 库之一 |
| **CHB-MIT** | https://physionet.org/content/chbmit/ (200 → 1.0.0) | 癫痫检测 | 23 患者 / 686 记录 | EEG | 公开 | ODC-BY | Shoeb 2009；癫痫发作检测基准 |
| **Sleep-EDF** | https://physionet.org/content/sleep-edfx/ (200 → 1.0.0) | 睡眠分期 | 197 夜 | EEG/EOG/EMG | 公开 | ODC-BY | 睡眠分期经典 |
| **SHHS** | https://sleepdata.org/datasets/shhs (200) | 睡眠/心血管 | 6,441 人 | PSG | 注册（NSRR） | NSRR 条款 | 睡眠与心血管关联 |
| **EEGMMIDB** | https://physionet.org/content/eegmmidb/ (200 → 1.0.0) | 运动想象 | 109 受试 | EEG | 公开 | ODC-BY | BCI 运动想象 |
| **BCI Competition IV / BNCI** | http://bnci-horizon-2020.eu/database/data-sets (000 超时，浏览器可访问) | 运动想象/BCI | 多数据集 | EEG | 公开 | 研究用 | BCI 竞赛标准 |

### 3.3 肌电 EMG / 多模态生理

| 名称 | URL | 类别 | 规模 | 模态 | 访问门槛 | 许可证 | 代表论文/任务 |
|---|---|---|---|---|---|---|---|
| **Ninapro** | https://ninapro.hevs.ch/ (200) | 手势识别 | 多子库 / 100+ 受试 | EMG（+IMU） | 公开（部分申请） | 研究用 | Atzori et al.；假肢控制基准 |
| **UCI EMG for Gestures** | https://archive.ics.uci.edu/dataset/481/emg+data+for+gestures (200) | 手势分类 | 受试 EMG | EMG | 公开 | CC BY 4.0 | 手势识别 |
| **WESAD** | https://ubi29.informatik.uni-siegen.de/usi/data_wesad.html (200) | 压力识别 | 15 受试 | ECG/EMG/EDA/PPG | 公开 | 研究用 | Schmidt et al. 2018；可穿戴压力识别 |
| **DEAP** | https://www.eecs.qmul.ac.uk/mmv/datasets/deap/ (503，浏览器可访问) | 情绪识别 | 32 受试 | EEG/外周生理 | 公开 | 研究用 | Koelstra et al. 2012；情感计算基准 |

---
