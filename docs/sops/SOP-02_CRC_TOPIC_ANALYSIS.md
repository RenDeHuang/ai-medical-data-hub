# SOP-02: AI 驱动的中医结直肠癌课题可行性与数据分析规程 (CRC Topic Analysis)

> **适用角色**：读取本仓库进行科研选题、标书论证、数据盘点、建模规划或文献分析的任何 AI Agent（Claude / Antigravity / Codex / Cursor）与科研人员  
> **对应可执行技能**：[`skills/tcm-crc-research/SKILL.md`](../../skills/tcm-crc-research/SKILL.md)

## 核心铁律

AI 在分析任何中医结直肠癌课题前，**禁止凭记忆臆造数据集、下载链接、字段名或样本量**。必须通过 `interfaces/cli.py --json` 或 `interfaces/mcp_server.py` 走完以下 **6 步标准闭环**。

---

## Step 1：课题结构化拆解

将用户的自然语言课题拆解为 4 个结构化维度：
1. **临床阶段**：癌前病变 / 围手术期 / 辅助化疗期 / 晚期转移 / 康复防复发。
2. **中医研究环节**：四诊客观化 / 辨证分型 / 方药处方 / 减毒增效 / 药理靶点与肠道菌群 / 古籍溯源 / 循证文献 / 大模型微调与评测。
3. **目标载体**：SCI 论文（含 *Scientific Data* / 临床研究 / 综述）/ 基金标书（国自然/省重点）/ 专病大模型或临床 Agent 原型。
4. **核心检验假设**：明确需要验证的科学问题、自变量、因变量（结局指标）及对照基线。

## Step 2：调用课题路由与盘点全量资产

立即运行：
```bash
python3 interfaces/cli.py stats --json
python3 interfaces/cli.py match-topic "<课题核心关键词>" --json
```
并按**三环同心圆**清点可用资源：
- **L0 仓内直读核心**：优先检查 `crc_clinical_cases`（292 例）、`crc_literature`（3,642 篇）、`crc_if10_questions`（727 条）、`syndromes`（1,027 条）、`symptom_mappings`（68 条）、`ctcae_grades`（24 条）、`tcm_oncology_endpoints`（22 类）、`crc_pharmacology_bridges`（6 桥接）。
- **L0/L1 外部可拉取资源**：药理/菌群/多模态/肿瘤队列/开源中医模型/指南索引。
- **L2 中医通用底座**：仅用于基座模型训练、古籍检索或通用医考基线，**绝不可与 L0 肠癌临床队列混计样本量**。

## Step 3：逐一核验“在哪下 / 有什么 / 干嘛用 / 长啥样”

对拟纳入方案的每个核心资源 ID，必须执行以下检查：
```bash
python3 interfaces/cli.py describe <id> --json
python3 interfaces/cli.py schema <dictionary_or_table_id> --json
python3 interfaces/cli.py download-plan <playbook_or_id> --mirror cn --json
```
核验要点：
- **下载可行性**：区分 `in_repo`（零下载）、`Tier-B`（可执行命令+国内镜像）、`Tier-C`（需人工导出/注册/DUA）、严禁纳入 `Tier-D` 失效项。
- **结构与连接键**：依据 `contracts/ontology_alignment.json` 和 `data_dictionaries/` 明确多表 Join 键（如 `norm_syndrome`、`pmid`、`MeSH:D015179`、`UMLS:C0009402`、`toxicity_key+grade`）。
- **仓内探索性实测**：对仓内表直接运行只读 `cli.py sql "SELECT ..."` 获取真实分布数据（如高频证型例数、近 5 年 PubMed 研究类型分布），用真实数字支撑论证。

## Step 4：强制排雷与防泄漏审查

运行 `python3 interfaces/cli.py traps --json`，对照当前课题检查 5 项必查门禁：
1. **患者级防泄漏**：使用 `crc_clinical_cases` 时，必须按 `user_id`（290 名唯一患者）分组切分训练/验证/测试集（`TRAP-001`）。
2. **评测防污染**：训练语料不得混入 `TechTCM/TCMQA`、`LingLanMedBench`、`MTCMB`、`Fu_TCM` 或 `test` 分片（`TRAP-010`）。
3. **假开源与脏数据**：剔除 `TCMBench` Demo 仓（`TRAP-002`），清洗 `TCM-Symptom-NER`（`TRAP-003`），避开 `XY1123-TCM/OpenTCM` 空壳仓（`TRAP-004`）。
4. **许可证兼容**：确认 `CC BY-NC-SA 4.0` 非商业限制（`TCM-SD` 衍生集）与指南版权红线（`TRAP-008`）。
5. **诚实声明数据缺口**：明确告知用户公开数据中**没有**的字段（例如 OS/DFS 生存随访、具体处方克数剂量、化疗周期动态血常规），并给出替代方案或院内队列补充建议。

## Step 5：对齐临床指南与方法学报告规范

根据课题类型，自动绑定对应规范：
- 预测模型 / 辨证分类器 → `TRIPOD+AI` + `PROBAST` 偏倚自查；
- AI 临床试验 / 随访干预 → `CONSORT-AI` / `SPIRIT-AI` + `CTCAE v5.0` + 22 类肿瘤结局指标；
- 中西医临床对照 → `guide-cacm-crc-tcm`、`guide-csco-crc`、`guide-caca-crc`、`guide-nccn-crc`、`guide-gbt-16751`。

## Step 6：交付标准《中医结直肠癌课题数据与分析蓝图》

AI 最终向研究者输出结构化蓝图，固定包含以下 6 个板块：
1. **课题拆解与可行性评级**（高/中/需补充院内数据 + 理由）
2. **分级数据、模型与指南清单**（明确 L0 / L1 / L2、样本量、许可证与局限性）
3. **可执行获取计划**（按国内 `hf-mirror` / Git / Zenodo 排好拉取命令与肠癌抽取规则）
4. **数据结构与跨库连接方案**（精确字段名、主键、Join 键与仓内 SQL 实测基线统计）
5. **排雷、防泄漏与合规门禁清单**（逐条列出适用的 `TRAP-xxx` 与报告规范）
6. **下游实验/建模/统计分析路线图**（可直接转交代码执行或 `med-autoscience` 推进）
