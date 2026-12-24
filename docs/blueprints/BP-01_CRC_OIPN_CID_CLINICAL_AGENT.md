# BP-01 · 实战课题数据蓝图：结直肠癌围化疗期毒副反应（OIPN / CID）中西医辨证随访与处方安全智能体

> **生成依据**：按 [`docs/sops/SOP-02_CRC_TOPIC_ANALYSIS.md`](../sops/SOP-02_CRC_TOPIC_ANALYSIS.md) 与 `interfaces/foundry_adapter.py --study-id crc-oipn-cid-agent` 实跑产出（基于仓库 `v3.2.1` 实测 SQLite 表，零手写臆造）。

## 1. 课题拆解与可行性评级

- **临床阶段**：Stage II–IV 结直肠癌含奥沙利铂（`FOLFOX/CAPEOX`）与含伊立替康（`FOLFIRI`）围化疗期。
- **核心痛点与假设**：患者居家口语上报“手脚发麻、怕凉水、扣不上纽扣、拉水样便”时，构建多智能体实现 **口语标准化 → `CTCAE v5.0` 1–4 级自动分层 → `GB/T 16751.2` 辨证与经方/中成药参考 → 内服/外洗给药途径与有毒中药安全硬拦截**。
- **可行性评级**：**高（原型构建与静态评测开箱即用；纵向多周期风险预测需补充院内前瞻性 PROs 随访队列）**。

## 2. 三环数据、模型与指南配置表（实测核验）

| 层级 | 资源 / 仓内表 ID | 实测可用规模 | 开源许可 | 在本课题中的精确职责 |
| :--- | :--- | ---: | :--- | :--- |
| `L0-CRC-Core` | `symptom_mappings` | **68 条** | `CC BY 4.0` | 口语主诉（手脚麻/拉水）→ `GB/T 16751` 标准四诊词确定性映射 |
| `L0-CRC-Core` | `ctcae_grades` | **24 条** | `Public Domain` | `oipn` / `cid` / `hfs` / `wbc` / `plt` / `alt` 1–4 级 NCIt & MedDRA 判定锚点 |
| `L0-CRC-Core` | `crc_guideline_anchors` | **12 项** | `CC BY 4.0` | `crc_guide_stage_02`（OIPN 黄芪桂枝五物汤/当归四逆汤）与 `stage_03`（CID 半夏泻心汤/黄芩汤/葛根芩连汤）结构化锚点 |
| `L0-CRC-Core` | `crc_clinical_cases` | **292 例**（290 人） | `CC BY-NC-SA 4.0` | 真实肠癌住院病历四诊查体与 148 标准证候基线分布 |
| `L0-CRC-Core` | `crc_dialogues_sft` | **345 条**（化疗/症状相关 **225 条**） | `Apache-2.0` | 多轮医患真实问诊追问策略 SFT 微调（与评测集 0 重叠） |
| `L0-CRC-Core` | `crc_literature` | **3,642 篇**（化疗/神经毒性 **775 篇**，腹泻 **44 篇**） | `CC BY 4.0` | 循证文献 RAG 证据溯源（精确到 `PMID/DOI`） |
| `L0-CRC-Core` | `crc_exam_bench` | **150 题**（处方安全赛道 **71 题**） | 分层开源 | 独立留出只读评测集（临床辨证准确性 + 乌附/十八反/十九畏安全拦截率） |
| `L1/L2 底座` | `model-shizhengpt` / `model-huatuogpt-ii` | 7B–32B 权重 | 开源学术/商用协议 | 专病 LoRA / Agent 推理基座 |

## 3. 跨表连接键与复现实验命令

```bash
# 一键导出供 med-autoscience 消费的零幻觉课题证据包
python3 interfaces/foundry_adapter.py \
  --topic "结直肠癌 奥沙利铂 周围神经毒性 OIPN 伊立替康 腹泻 CID 中医随访智能体" \
  --study-id bp01-crc-oipn-cid --json

# 联查 OIPN 与 CID 的 CTCAE v5.0 分级与指南证候经方锚点
python3 interfaces/cli.py sql "SELECT toxicity_key, grade, ncit_code, criteria FROM ctcae_grades WHERE toxicity_key IN ('oipn','cid') ORDER BY toxicity_key, grade"
python3 interfaces/cli.py sql "SELECT anchor_id, stage_or_phase, tcm_syndromes_csv, classical_formulas_csv FROM crc_guideline_anchors WHERE anchor_id IN ('crc_guide_stage_02','crc_guide_stage_03')"
```

## 4. 实战反哺排雷与合规门禁

- **`TRAP-001`（同患者防泄漏）**：`crc_clinical_cases` 切分必须按 `user_id` 执行 `GroupKFold`。
- **`TRAP-010`（评测零污染）**：`crc_exam_bench`（`split='eval_only'`）严禁混入微调。
- **`TRAP-013`（Phase 4 实战新增：外洗熏洗 vs 内服乌附/细辛途径隔离）**：Agent 输出必须显式区分 `oral` 与 `topical_wash` 给药途径，内服制附子/川乌强制附带先煎 30–60 分钟安全提示，细辛内服严禁超 3g。
- **方法学报告规范**：智能体临床验证遵循 **`CONSORT-AI` / `SPIRIT-AI`**，风险预测遵循 **`TRIPOD+AI` + `PROBAST`**。
