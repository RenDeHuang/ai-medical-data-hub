#!/usr/bin/env python3
"""export_clinician_review_templates.py — One-Click Clinician Review & Task 1.1/1.4 Data Collection Workbook Generator.

Generates a clean, formatted 4-sheet `.xlsx` workbook for hospital clinicians and Task 1.1 partners:
  1. `01_纵向病例采集表(22字段)`   — Aligned 1:1 with `schemas/longitudinal_case.schema.json` and
                                      `crc-tcm-agent/scripts/ingest_tcm_excel.py` (includes 2 clearly marked
                                      public-literature example rows for zero-friction onboarding).
  2. `02_名医规则卡审核表(待勾选)`  — Pre-populated from `db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl`
                                      with clinician checkbox columns (`审核结论`, `修订意见`, `审定专家`, `审定日期`).
  3. `03_冲突优先级确认表(P0-P3)`   — Pre-populated P0–P3 four-dimensional conflict priority table for clinician sign-off.
  4. `04_院外随访事件表(13字段)`    — Aligned 1:1 with `schemas/followup_event.schema.json` covering OIPN/CID/HFS/WBC/PLT/ALT.

Usage:
  python3 scripts/export_clinician_review_templates.py --output /tmp/CRC_TCM_Clinician_Review_v1.xlsx
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, List

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = ROOT / "db" / "packs" / "crc-tcm" / "clinical_standards" / "crc_master_rule_cards.jsonl"

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=10)
SUB_FILL = PatternFill("solid", fgColor="E8F1F8")
SUB_FONT = Font(color="1F4E78", italic=True, size=9)
EXAMPLE_FILL = PatternFill("solid", fgColor="FFF8E7")
WRAP = Alignment(wrap_text=True, vertical="top")


def _style_header(ws, headers: List[str], hints: List[str] | None = None, widths: List[int] | None = None) -> None:
    ws.append(headers)
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 28

    if hints:
        ws.append(hints)
        for col_idx in range(1, len(hints) + 1):
            cell = ws.cell(row=2, column=col_idx)
            cell.fill = SUB_FILL
            cell.font = SUB_FONT
            cell.alignment = WRAP
        ws.row_dimensions[2].height = 30
        ws.freeze_panes = "A3"
    else:
        ws.freeze_panes = "A2"

    if widths:
        for i, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(i)].width = w


def build_workbook(out_path: Path) -> Path:
    wb = openpyxl.Workbook()

    # ------------------------------------------------------------------
    # Sheet 1: 22-Field Longitudinal Clinical Case Collection Template
    # ------------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "01_纵向病例采集表(22字段)"
    headers1 = [
        "patient_uid", "visit_id", "visit_no", "visit_date", "primary_site", "tnm_stage",
        "chemo_regimen", "chemo_cycle", "day_post_chemo", "chief_complaint",
        "positive_symptoms", "negative_symptoms", "tongue_desc", "pulse_desc",
        "wbc", "plt", "alt", "ctcae_oipn", "ctcae_cid", "ctcae_hfs",
        "syndrome_primary", "syndrome_secondary", "formula_name", "herbs_with_dose",
        "outcome_note", "next_visit",
    ]
    hints1 = [
        "脱敏患者ID(入库自动SHA256哈希)", "就诊唯一ID(可留空自动生成)", "该患者第几次就诊(1,2,3...)", "YYYY-MM-DD",
        "升结肠/降结肠/乙状结肠/直肠", "如 pT3N1bM0 IIIB期", "CAPEOX/FOLFOX/FOLFIRI/靶向", "数字(如2)", "数字(如7)",
        "患者主诉与现病史摘要", "逗号分隔标准阳性症状", "逗号分隔明确无/阴性症状", "舌质+舌苔客观描述", "诊室切脉描述",
        "×10^9/L", "×10^9/L", "U/L", "0-4级", "0-5级", "0-3级",
        "主证(对齐GB/T 16751.2)", "兼证(逗号分隔)", "基础方名", "饮片+克重(如 太子参30g 白术10g)",
        "复诊疗效/毒性变化/转归", "下次复诊ID或日期",
    ]
    _style_header(
        ws1, headers1, hints1,
        widths=[16, 16, 10, 13, 14, 18, 18, 10, 11, 28, 24, 18, 18, 14, 9, 9, 9, 10, 10, 10, 22, 16, 20, 36, 26, 16],
    )
    examples1 = [
        [
            "DEMO-EXAMPLE-001(示例请删)", "DEMO-V01", 1, "2026-10-01", "乙状结肠", "pT3N1bM0 IIIB期",
            "CAPEOX", 2, 7, "术后第2周期化疗后乏力、胃口差、大便偏稀，无便血无手麻",
            "神疲乏力,纳呆食少,便溏", "便血,手足麻木", "舌淡胖边有齿痕苔白腻", "脉濡缓",
            3.4, 118, 32, 0, 1, 0,
            "脾虚证", "", "六君安胃汤加减", "太子参30g 白术10g 茯苓10g 薏苡仁20g 黄芪15g 陈皮6g 姜半夏10g 炙甘草6g",
            "服药14剂后纳食转佳、大便成形", "DEMO-V02",
        ],
        [
            "DEMO-EXAMPLE-001(示例请删)", "DEMO-V02", 2, "2026-10-22", "乙状结肠", "pT3N1bM0 IIIB期",
            "CAPEOX", 3, 10, "第3周期后双手遇冷麻木刺痛、扣纽扣费劲，无腹泻",
            "手足麻木,遇冷加重,扣纽扣困难,神疲乏力", "便溏,便血", "舌淡暗苔薄白", "脉沉细涩",
            3.9, 136, 28, 2, 0, 0,
            "气虚血瘀兼寒凝络阻证", "脾虚证", "黄芪桂枝五物汤加减", "生黄芪30g 桂枝10g 白芍15g 当归12g 鸡血藤20g 生姜9g 大枣10g",
            "联合温经泡洗14天后扣纽扣改善，OIPN降至1级", "2026-11-12",
        ],
    ]
    for r_idx, row in enumerate(examples1, start=3):
        ws1.append(row)
        for c_idx in range(1, len(row) + 1):
            cell = ws1.cell(row=r_idx, column=c_idx)
            cell.fill = EXAMPLE_FILL
            cell.alignment = WRAP
        ws1.row_dimensions[r_idx].height = 36

    # ------------------------------------------------------------------
    # Sheet 2: Pre-populated 28 CRC Master IF-THEN Rule Cards for Review
    # ------------------------------------------------------------------
    ws2 = wb.create_sheet("02_名医规则卡审核表(待勾选)")
    headers2 = [
        "rule_id", "审核结论(请下拉勾选)", "临床修订意见(如修改克重/加减药)", "审定专家签名", "审定日期",
        "disease_stage", "treatment_phase", "syndrome", "if_symptoms", "if_tongue", "if_pulse", "if_labs",
        "then_formula", "add_herbs", "remove_herbs", "dose_change", "contraindications",
        "evidence_level", "physician", "source_ref", "review_status",
    ]
    _style_header(
        ws2, headers2, None,
        widths=[15, 18, 28, 14, 13, 14, 22, 24, 24, 18, 14, 20, 26, 36, 24, 28, 28, 10, 20, 32, 16],
    )
    dv_review = DataValidation(type="list", formula1='"通过(clinician_approved),修改后通过(clinician_revised),删除/弃用(deprecated)"', allow_blank=True)
    ws2.add_data_validation(dv_review)

    rules = [json.loads(ln) for ln in RULES_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for r_idx, rc in enumerate(rules, start=2):
        row = [
            rc["rule_id"], "", "", "", "",
            rc["disease_stage"], rc["treatment_phase"], rc["syndrome"],
            "、".join(rc["if_symptoms"]), "、".join(rc["if_tongue"]), "、".join(rc["if_pulse"]), rc["if_labs"],
            rc["then_formula"], "、".join(rc["add_herbs"]), "、".join(rc["remove_herbs"]),
            rc["dose_change"], rc["contraindications"], rc["evidence_level"],
            rc["physician"], rc["source_ref"], rc["review_status"],
        ]
        ws2.append(row)
        for c_idx in range(1, len(row) + 1):
            ws2.cell(row=r_idx, column=c_idx).alignment = WRAP
        ws2.row_dimensions[r_idx].height = 42
        dv_review.add(ws2.cell(row=r_idx, column=2))

    # ------------------------------------------------------------------
    # Sheet 3: P0-P3 Four-Dimensional Conflict Priority Sign-Off Table
    # ------------------------------------------------------------------
    ws3 = wb.create_sheet("03_冲突优先级确认表(P0-P3)")
    headers3 = [
        "priority", "conflict_type", "blocks_signing", "default_action", "routing_level",
        "临床裁决规则说明", "主任医师确认(同意/调整)", "调整说明",
    ]
    _style_header(ws3, headers3, None, widths=[10, 14, 15, 20, 14, 52, 20, 28])
    dv_conf = DataValidation(type="list", formula1='"同意默认优先级,需调整(见右侧说明)"', allow_blank=True)
    ws3.add_data_validation(dv_conf)
    conflict_rows = [
        ["P0", "安全冲突", "TRUE(强制阻断)", "BLOCK", "L3", "血象/肝功危急红线、十八反/十九畏（含炮制品）、CYP3A4强诱导或超2倍内服极量：强制 Fail-Closed 禁止自动签方，须处理危急项或双签放行。", "", ""],
        ["P1", "时序冲突", "FALSE", "VERIFY_TIMELINE", "L2", "症状起始时间与末次化疗周期/日期倒置：优先核对化疗周期与给药日期，区分本周期新发毒性与既往残留基线。", "", ""],
        ["P2", "证治冲突", "FALSE", "ADJUDICATE_SYNDROME", "L2", "寒象症状配黄腻苔或舌脉相悖：结合患者饮品染苔澄清、诊室切脉与实验室结果裁决舍苔从症或寒热并调。", "", ""],
        ["P3", "语义冲突", "FALSE", "CLARIFY_SYMPTOM", "L2", "多轮口语同时出现互悖症状（如腹泻与便秘）：靶向追问近3日真实排便性状，排除结直肠占位/吻合口狭窄交替征象后由医生确认。", "", ""],
    ]
    for r_idx, row in enumerate(conflict_rows, start=2):
        ws3.append(row)
        for c_idx in range(1, len(row) + 1):
            ws3.cell(row=r_idx, column=c_idx).alignment = WRAP
        ws3.row_dimensions[r_idx].height = 44
        dv_conf.add(ws3.cell(row=r_idx, column=7))

    # ------------------------------------------------------------------
    # Sheet 4: 13-Field Out-of-Hospital Follow-up Event Table
    # ------------------------------------------------------------------
    ws4 = wb.create_sheet("04_院外随访事件表(13字段)")
    headers4 = [
        "patient_uid", "visit_id", "followup_day", "raw_patient_text", "functional_checks",
        "daily_watery_stools", "cannot_button", "selfcare_adl_limited", "toxicity_key",
        "baseline_grade", "current_grade", "triage_action", "outcome", "labs_optional",
    ]
    hints4 = [
        "脱敏患者ID", "关联本周期visit_id", "化疗后第N天", "患者随访原话（保留淡化口语如还好/没事）",
        "功能核查JSON或要点", "每日水样便次数(整数)", "TRUE/FALSE", "TRUE/FALSE",
        "oipn|cid|hfs|wbc|plt|alt", "周期初基线分级(0-4)", "本次核定分级(0-4)",
        "GREEN_HOME|AMBER_ALERT|RED_URGENT", "处置与转归结果", "可选：WBC/PLT/ALT数值",
    ]
    _style_header(
        ws4, headers4, hints4,
        widths=[16, 15, 13, 34, 22, 16, 14, 18, 16, 14, 14, 24, 28, 22],
    )
    dv_tox = DataValidation(type="list", formula1='"oipn,cid,hfs,wbc,plt,alt"', allow_blank=True)
    dv_tri = DataValidation(type="list", formula1='"GREEN_HOME,AMBER_ALERT,RED_URGENT"', allow_blank=True)
    ws4.add_data_validation(dv_tox)
    ws4.add_data_validation(dv_tri)
    fu_example = [
        "DEMO-EXAMPLE-001(示例请删)", "DEMO-V02", 9, "还好没事，就是昨天扣衬衫扣子老扣不上，碰冷水刺痛",
        "{\"instrumental_adl_limited\": true}", 0, "TRUE", "FALSE", "oipn", 1, 2,
        "AMBER_ALERT", "触发抗口头淡化识别，提前3天复诊切换黄芪桂枝五物汤+温经泡洗", "WBC=3.9, PLT=136, ALT=28",
    ]
    ws4.append(fu_example)
    for c_idx in range(1, len(fu_example) + 1):
        cell = ws4.cell(row=3, column=c_idx)
        cell.fill = EXAMPLE_FILL
        cell.alignment = WRAP
    ws4.row_dimensions[3].height = 38
    for r in range(3, 103):
        dv_tox.add(ws4.cell(row=r, column=9))
        dv_tri.add(ws4.cell(row=r, column=12))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(out_path))
    return out_path


def main() -> None:
    ap = argparse.ArgumentParser(description="Export formatted 4-sheet clinician review & 22-field longitudinal data collection Excel workbook.")
    ap.add_argument("--output", required=True, help="Target .xlsx output path (keep outside git-tracked repo folders)")
    args = ap.parse_args()
    out = build_workbook(Path(args.output))
    print(f"[OK] Exported 4-sheet clinician review & data collection workbook -> {out}")


if __name__ == "__main__":
    main()
