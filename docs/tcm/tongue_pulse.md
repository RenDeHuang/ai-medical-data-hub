# 舌诊 / 脉诊 / 面诊 图像与多模态数据集

| 名称 | 官网 URL | 规模/内容 | 数据类型 | 门槛 | 许可证 | 特点/状态 |
|---|---|---|---|---|---|---|
| **TMC-Tongue 标准化舌象病理标注数据集** | https://doi.org/10.5061/dryad.1c59zw48r ；代码 https://github.com/btbuIntelliSense/Intelligent-tongue-diagnosis-detection-dataset | 6719 张标准化舌象、20 类病理多标签 + 检测基线 | 图像 | 开放（Dryad） | 见 Dryad | ✅ 当前最规整的公开舌象库 |
| **TongueImageDataset** | https://github.com/BioHit/TongeImageDataset | 300 张舌象图 | 图像 | 开放 | 未标注 | ✅ |
| **FDU-TC 舌裂图像数据集** | https://github.com/pengjianqiang/FDU-TC | 舌裂纹图像 | 图像 | 开放 | 未标注 | ✅ 复旦 |
| **TCM-Vision-Benchmark** | https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Vision-Benchmark | 约 7k 题：药材识别、望诊等 | 图像+文本 | 开放 | 未标注 | ✅ |
| **ZhongJing-OMNI** | https://hf-mirror.com/datasets/CMLM/ZhongJing-OMNI | 多模态（含舌诊） | 图像+文本 | 开放 | 未标注 | ✅ |
| **TCM-Ladder 多模态 QA 基准** | https://github.com/orangeshushu/TCM-Ladder ；榜单 https://tcmladder.com ；HF https://hf-mirror.com/datasets/timzzyus/TCM-Ladder | 中医多模态问答评测（NeurIPS 2025） | 图像+文本 | 开放 | 未标注 | ✅ |
| **ShizhenGPT 多模态指令数据** | https://hf-mirror.com/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT | 文本/视觉/语音/ECG 共约 31.1 万条 | 多模态 | 开放 | 未标注 | ✅ 含四诊方向 |
| **tcm-multimodal-diagnosis** | https://github.com/tqinger/tcm-multimodal-diagnosis | 舌象/面象/红外胸部 → 体质得分 | 代码+数据 | 开放 | 未标注 | ✅ |
| **CME-AQA（Durham）** | https://researchdata.durham.ac.uk/collections/r1jm214p229 | 针灸/推拿动作视频（各 61 人，双视角） | 视频 | 开放 | 见仓库 | ✅ |
| **岐黄脉镜 tcm-pulse-web** | https://github.com/SPA3K/tcm-pulse-web | 基于 Apple Health 数据的脉诊分析（工程/数据） | 代码 | 开放 | 未标注 | ✅ 脉诊数据稀缺，可参考方法 |
| **上海中医药大学多标签舌象数据集（v4）** | https://doi.org/10.57760/sciencedb.11000 ；详情 https://www.scidb.cn/en/detail?dataSetId=8417299de5ef4f3db5ec62e01a969d54 | 国自然资助的多标签标准舌象图像集（累计下载超 35 万次） | 图像 + 多标签 | 开放（ScienceDB 国内高速直下） | 见 ScienceDB | ✅ 2026-06 更新至 v4，与 `TMC-Tongue` 互补 |
| **MFF-TDF / STID 标准化分割舌象与脂肪肝多源数据集（5,717 例）** | https://github.com/MLDMXM2017/MFF-TDF ；论文 https://doi.org/10.1016/j.jare.2025.10.003 ；Drive https://drive.google.com/drive/folders/12sZ4l7LkiO9yo3xUTg0pY-Bghy_3hSLh | 5,717 张去黑底标准化分割舌象（RGB JPEG，453.69 MB）+ 8 项生理指标 + 超声脂肪肝标签（3,690 非 FLD / 2,027 FLD） | 图像 + 生理体征表格 | 开放（GitHub 直下 + Drive 已归档） | 论文 CC BY-NC-ND 4.0（仓内未单独标注，限科研非商） | ✅ 已校验入湖（L2 基础舌象预训练/质控库，注意非 CRC 标签） |
| **人类生物样本中医信息基本数据集规范** | https://www.scidb.cn/en/detail?dataSetId=8f89203acd13463ba9dbcff56ef4ed68 | 对标 `GB/T 42465-2023` 的生物样本库中医表型采集数据元规范 | 标准元数据 | 开放 | 见 ScienceDB | ✅ 多组学/生物样本库配对中医四诊采集标准 |

> 结论：**面诊/脉诊的公开发布图像数据集极少**，目前可验证的主要是舌象（TMC-Tongue、MFF-TDF/STID 5,717、TongueImageDataset、FDU-TC）与多模态基准；脉诊多为设备/工程仓，缺原始公开标注库。

---
