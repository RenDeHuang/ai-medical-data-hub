# Project Scope & Positioning (`docs/project.md`)

> **文档职责**：唯一定义本仓库的使命、目标用户、专病覆盖边界与显式非目标。实时统计数据请查阅 [`generated/CATALOG_SUMMARY.md`](generated/CATALOG_SUMMARY.md) 或执行 `python3 interfaces/cli.py stats --json`。

## 1. 项目使命

打造面向科研人员与 AI Agent 的**中医结直肠癌专属 AI 数据库（TCM-CRC AI Data Hub）**，让任何接入本仓库的 AI 能够在零幻觉前提下自动回答 5 个核心问题：
1. **数据在哪里下载？**（统一提供官方入口、国内镜像、可执行拉取命令、权限门槛与肠癌抽提规则）
2. **仓库与全网有什么数据？**（以 L0/L1/L2 同心圆清晰区隔结直肠癌专病、肿瘤关联与中医通用底座）
3. **这些数据有什么用？**（绑定 7 大结直肠癌中西医科研课题 Playbook，明确“适合做什么”与“绝不能做什么”）
4. **数据结构是什么？**（为仓内 L0 表提供字段级数据字典、主键、跨库 Join 锚点与真实样例行）
5. **如何基于这些数据分析课题？**（通过 `SOP-02` 与 `skills/tcm-crc-research/SKILL.md` 输出可审计的课题数据蓝图）

## 2. 六大资源支柱（一站齐备）

权威定义见 [`contracts/domain_descriptor.json`](../contracts/domain_descriptor.json)：
- **临床与专病数据集**（结直肠癌脱敏住院病历、多中心临床 EHR、四诊多模态、PubMed 循证语料与 IF≥10 科学问题）
- **模型训练语料与开源中医模型**（CPT/SFT 训练语料 + ShizhenGPT / Zhongjing / HuatuoGPT-II / Sunsimiao / BianQue 等开源模型权重索引）
- **中医古籍与方药知识图谱**（历代中医古籍数字化全文、肠蕈/锁肛痔/脏毒条文溯源、方剂与知识图谱）
- **诊疗指南、编码与报告标准**（中华中医药学会/中西医结合学会、CSCO、CACA、NCCN、国家卫健委指南官方索引 + 仓内物化 CTCAE v5.0 / GB/T 16751 映射 + TRIPOD+AI/CONSORT-AI）
- **考试题库与 AI 评测基准**（国家/台湾执业中医师考题、辨证评测、处方安全审核与执业中医师人类基线）
- **药理靶点、转录组与肠道菌群**（CancerHSP、TCMIO、ITCM、HERB 2.0、SymMap 2.0、GMrepo v3、MicrobeTCM、gutMGene v2.0 等）

## 3. 显式非目标（Non-Goals）

- **不做泛西医全科大杂烩**：不收录与结直肠癌或中西医结合无直接锚点的通用西医分科库。
- **不做无质检的纯链接堆砌**：所有条目须经四段式契约校验并标识假开源/脏数据风险。
- **不做大文件或版权全文托管站**：不在 GitHub 存放 GB 级原始语料/影像、受版权保护的指南 PDF 或私有医院未脱敏数据。
- **不充当临床医疗决策器械**：仅服务学术科研、算法评测与课题规划，不替代执业医师诊疗。
