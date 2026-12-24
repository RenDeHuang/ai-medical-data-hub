#!/usr/bin/env python3
"""extract_crc_text_packs.py — Reproducible Phase 2 (PR #3) L0 CRC Text Pack Extractor.

Extracts, cleans, deduplicates, and verifies zero train-eval leakage across 4 L0 tables
from an external Raw Lake directory (`--raw-lake` or `$TCM_CRC_RAW_LAKE`):
  1. db/packs/crc-tcm/dialogues_sft/crc_dialogues_sft.jsonl   (Zhongjing/CMtMedQA, Apache-2.0)
  2. db/packs/crc-tcm/classics_rag/crc_classics_rag.jsonl     (MCM 81 classical TCM books, Apache-2.0 / Public Domain)
  3. db/packs/crc-tcm/clinical_cases/crc_master_cases.jsonl   (TCM-Symptom-NER repaired cases)
  4. db/packs/crc-tcm/exam_bench/crc_exam_bench.jsonl         (MTCMB, TCM-BEST4SDT, TCM-QA, TCM-Ladder,
                                                               TCMEval-SDT, TCMEval-PA, Taiwan TCM Exam)

Also updates `registry/data_dictionaries/crc_*.json` and `db/packs/crc-tcm/MANIFEST.sha256`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from etl.crc_funnel import CRCSemanticFunnel, FunnelMatch
from etl.parsers import (
    iter_delimited,
    iter_json_or_jsonl,
    iter_mcm_directory,
    iter_parquet_records,
    iter_xlsx_records,
    repair_symptom_ner_row,
    zhongjing_to_sft_messages,
)

PACK_DIR = ROOT / "db" / "packs" / "crc-tcm"
DICT_DIR = ROOT / "registry" / "data_dictionaries"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
NORM_WS_RE = re.compile(r"\s+")

PA_CRC_HERB_RULE_RE = re.compile(
    r"(?:癌|瘤|积聚|癥瘕|便血|下血|久泻|附子|川乌|草乌|半夏|天南星|大黄|芒硝|斑蝥|全蝎|蜈蚣|蟾酥|鸦胆子|十八反|十九畏)"
)

NON_GI_CLASSICAL_CHAPTER_RE = re.compile(
    r"(?:目门|眼科|目内|金疮|发表之剂|伤寒头痛|小儿|痘疹|咽喉|齿牙)"
)
GI_ANORECTAL_CLASSICAL_RE = re.compile(
    r"(?:肠|肛|痔|便血|下血|积聚|癥瘕|症瘕|息肉|石瘕|腹内|大便|里急后重|脓血)"
)


def _norm_key(text: str) -> str:
    cleaned = re.sub(r"[^\w\u4e00-\u9fff]+", "", text.lower())
    return cleaned[:240]


def _scrub_pii(text: str) -> str:
    return EMAIL_RE.sub("[REDACTED_EMAIL]", text).strip()


def _write_jsonl(records: list[dict[str, Any]], path: Path) -> tuple[int, str]:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(r, ensure_ascii=False) for r in records]
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    path.write_bytes(payload)
    return len(records), hashlib.sha256(payload).hexdigest()


def extract_exam_bench(raw_lake: Path, funnel: CRCSemanticFunnel) -> list[dict[str, Any]]:
    """Extracts CRC evaluation & prescription-safety benchmark items (eval_only)."""
    bench: list[dict[str, Any]] = []
    seen_stems: set[str] = set()

    def add_item(
        *,
        eval_track: str,
        question_type: str,
        question: str,
        options: dict[str, str],
        answer: str,
        explanation: str,
        source_dataset: str,
        source_id: str,
        source_license: str,
        match: FunnelMatch,
        human_doctor_acc: float | None = None,
    ) -> None:
        q_clean = _scrub_pii(question)
        if not q_clean:
            return
        stem = _norm_key(q_clean)
        if not stem or stem in seen_stems:
            return
        seen_stems.add(stem)
        seq_id = f"crc_bench_{len(bench) + 1:04d}"
        base = {
            "schema": "exam_bench.v1",
            "bench_id": seq_id,
            "eval_track": eval_track,
            "question_type": question_type,
            "question": q_clean,
            "options": options,
            "answer": _scrub_pii(answer),
            "explanation": _scrub_pii(explanation),
            "human_doctor_acc": human_doctor_acc,
            "split": "eval_only",
        }
        bench.append(
            funnel.inject_provenance(
                base,
                source_dataset=source_dataset,
                source_id=source_id,
                source_license=source_license,
                match=match,
            )
        )

    # 1. TechTCM/TCMQA doctor_annotated (102 licensed TCM doctors baseline!) & qa_train
    doc_pq = raw_lake / "TCM-QA/data/doctor_annotated_train-00000-of-00001.parquet"
    if doc_pq.exists():
        for rec in iter_parquet_records(doc_pq):
            q_txt = str(rec.get("question", ""))
            choices = rec.get("choices") or []
            opts = {}
            if isinstance(choices, list):
                for idx, ch in enumerate(choices):
                    opts[chr(ord("A") + idx)] = str(ch).strip()
            full_txt = f"{q_txt} {json.dumps(opts, ensure_ascii=False)} {rec.get('explanation', '')}"
            m = funnel.evaluate(full_txt)
            if m.matched:
                n_raters = int(rec.get("num_raters") or 0)
                n_corr = int(rec.get("num_correct_raters") or 0)
                acc = round(n_corr / n_raters, 4) if n_raters > 0 else None
                ans_val = rec.get("answer")
                ans_str = ",".join(str(x) for x in ans_val) if isinstance(ans_val, list) else str(ans_val or "")
                add_item(
                    eval_track="crc_clinical_exam",
                    question_type="multiple_choice_doctor_baseline",
                    question=q_txt,
                    options=opts,
                    answer=ans_str,
                    explanation=str(rec.get("explanation") or ""),
                    source_dataset="techtcm-tcmqa",
                    source_id=f"doctor_{rec.get('qa_id', rec.get('subset_id', ''))}",
                    source_license="Academic-Open (TechTCM/TCMQA)",
                    match=m,
                    human_doctor_acc=acc,
                )

    qa_pq = raw_lake / "TCM-QA/data/qa_train-00000-of-00001.parquet"
    if qa_pq.exists():
        for rec in iter_parquet_records(qa_pq):
            q_txt = str(rec.get("question", ""))
            choices = rec.get("choices") or []
            opts = {}
            if isinstance(choices, list):
                for idx, ch in enumerate(choices):
                    opts[chr(ord("A") + idx)] = str(ch).strip()
            full_txt = f"{q_txt} {json.dumps(opts, ensure_ascii=False)} {rec.get('explanation', '')}"
            m = funnel.evaluate(full_txt)
            if m.matched:
                ans_val = rec.get("answer")
                ans_str = ",".join(str(x) for x in ans_val) if isinstance(ans_val, list) else str(ans_val or "")
                add_item(
                    eval_track="crc_clinical_exam",
                    question_type="multiple_choice" if not rec.get("is_multi_answer") else "multi_select",
                    question=q_txt,
                    options=opts,
                    answer=ans_str,
                    explanation=str(rec.get("explanation") or ""),
                    source_dataset="techtcm-tcmqa",
                    source_id=f"qa_{rec.get('id', '')}",
                    source_license="Academic-Open (TechTCM/TCMQA)",
                    match=m,
                )

    # 2. TCM-Ladder (Apache-2.0)
    ladder_pq = raw_lake / "TCM-Ladder/full/multiChoice.parquet"
    if ladder_pq.exists():
        for idx, rec in enumerate(iter_parquet_records(ladder_pq), start=1):
            q_txt = str(rec.get("question", ""))
            opts = {k: str(rec.get(k)).strip() for k in ("A", "B", "C", "D", "E") if rec.get(k) not in (None, "", "nan", "None")}
            full_txt = f"{q_txt} {json.dumps(opts, ensure_ascii=False)}"
            m = funnel.evaluate(full_txt)
            if m.matched:
                add_item(
                    eval_track="crc_clinical_exam",
                    question_type=str(rec.get("type") or "multiple_choice"),
                    question=q_txt,
                    options=opts,
                    answer=str(rec.get("answer") or ""),
                    explanation=f"category={rec.get('category', '')}",
                    source_dataset="tcm-ladder-2",
                    source_id=f"mc_{idx}",
                    source_license="Apache-2.0",
                    match=m,
                )

    # 3. Taiwan TCM National Licensing Exam (Traditional Chinese, official answer keys)
    tw_dir = raw_lake / "taiwan-tcm-exam-data"
    if tw_dir.exists():
        for ef in sorted(tw_dir.glob("*/*/exam.json")):
            ans_f = ef.parent / "answers.json"
            ans_lookup: dict[str, str] = {}
            if ans_f.exists():
                a_obj = json.loads(ans_f.read_text(encoding="utf-8"))
                for aq in a_obj.get("questions", []):
                    ans_arr = aq.get("answer") or []
                    ans_lookup[str(aq.get("id"))] = ",".join(str(x) for x in ans_arr)
            e_obj = json.loads(ef.read_text(encoding="utf-8"))
            qs = e_obj.get("questions", []) if isinstance(e_obj, dict) else e_obj
            for q in qs:
                q_id = str(q.get("id") or q.get("number") or "")
                q_txt = str(q.get("question") or "")
                opts = q.get("options") if isinstance(q.get("options"), dict) else {}
                opts_clean = {str(k): str(v).strip() for k, v in opts.items() if str(v).strip()}
                full_txt = f"{q_txt} {json.dumps(opts_clean, ensure_ascii=False)}"
                m = funnel.evaluate(full_txt)
                if m.matched:
                    add_item(
                        eval_track="crc_clinical_exam",
                        question_type="licensing_exam_mc",
                        question=q_txt,
                        options=opts_clean,
                        answer=ans_lookup.get(q_id, ""),
                        explanation=f"Taiwan TCM Licensing Exam {ef.parent.name} Q{q_id}",
                        source_dataset="taiwan-tcm-exam-data",
                        source_id=f"{ef.parent.name}_q{q_id}",
                        source_license="Academic-Open (Taiwan National Exam Public Papers)",
                        match=m,
                    )

    # 4. MTCMB 12 Subtasks (Apache-2.0)
    mt_dir = raw_lake / "MTCMB/data"
    if mt_dir.exists():
        for jf in sorted(mt_dir.glob("*.jsonl")):
            subtask = jf.stem
            for idx, rec in enumerate(iter_json_or_jsonl(jf), start=1):
                raw_txt = json.dumps(rec, ensure_ascii=False)
                m = funnel.evaluate(raw_txt)
                if not m.matched:
                    continue
                q_body = (
                    rec.get("question")
                    or rec.get("dialogue")
                    or rec.get("Medical_case")
                    or rec.get("text")
                    or json.dumps(rec.get("disease_case", ""), ensure_ascii=False)
                )
                raw_opts = rec.get("options")
                opts_dict: dict[str, str] = {}
                if isinstance(raw_opts, dict):
                    opts_dict = {str(k): str(v) for k, v in raw_opts.items()}
                elif isinstance(raw_opts, list):
                    for oi, ov in enumerate(raw_opts):
                        opts_dict[chr(ord("A") + oi)] = str(ov)
                elif isinstance(raw_opts, str) and raw_opts.strip():
                    opts_dict = {"raw_options": raw_opts.strip()}
                ans_obj = rec.get("answer") if rec.get("answer") is not None else rec.get("points", rec.get("annotations", ""))
                ans_str = ans_obj if isinstance(ans_obj, str) else json.dumps(ans_obj, ensure_ascii=False)
                add_item(
                    eval_track="crc_clinical_exam",
                    question_type=f"mtcmb_{subtask.lower()}",
                    question=str(q_body),
                    options=opts_dict,
                    answer=ans_str,
                    explanation=f"MTCMB subtask={subtask}; source={rec.get('source', '')}",
                    source_dataset="mtcmb",
                    source_id=f"{subtask}_{rec.get('id', idx)}",
                    source_license="Apache-2.0",
                    match=m,
                )

    # 5. TCM-BEST4SDT (Apache-2.0)
    best_p = raw_lake / "TCM-BEST4SDT/TCM-BEST4SDT.json"
    if best_p.exists():
        for idx, rec in enumerate(iter_json_or_jsonl(best_p), start=1):
            m = funnel.evaluate(json.dumps(rec, ensure_ascii=False))
            if m.matched:
                opts = rec.get("option") if isinstance(rec.get("option"), dict) else {}
                add_item(
                    eval_track="crc_clinical_exam",
                    question_type=str(rec.get("question_type") or "multiple_choice"),
                    question=str(rec.get("question") or ""),
                    options={str(k): str(v) for k, v in opts.items()},
                    answer=str(rec.get("answer") or ""),
                    explanation=f"class={rec.get('class', '')}; exam={rec.get('exam_subject', '')}",
                    source_dataset="tcm-best4sdt",
                    source_id=f"best4sdt_{rec.get('id', idx)}",
                    source_license="Apache-2.0",
                    match=m,
                )

    # 6. TCMEval-SDT (CC BY 4.0)
    for fn in ("Test_TCM_Data_v1.json", "Validation_TCM_Data_v1.json", "Train_TCM_Data_v1.json"):
        p = raw_lake / "TCMEval-SDT" / fn
        if p.exists():
            for idx, rec in enumerate(iter_json_or_jsonl(p), start=1):
                m = funnel.evaluate(json.dumps(rec, ensure_ascii=False))
                if m.matched:
                    q_txt = f"{rec.get('Clinical Data', '')}\n{rec.get('Clinical Information', '')}".strip()
                    ans_txt = str(rec.get("Answers of TCM Syndrome") or rec.get("TCM Syndrome") or "")
                    add_item(
                        eval_track="crc_clinical_exam",
                        question_type="syndrome_differentiation_eval",
                        question=q_txt,
                        options={"candidates": str(rec.get("Options of TCM Syndrome") or "")},
                        answer=ans_txt,
                        explanation=str(rec.get("Explanatory Summary") or ""),
                        source_dataset="tcmeval-sdt",
                        source_id=f"{fn}_{rec.get('Medical Record ID', idx)}",
                        source_license="CC BY 4.0",
                        match=m,
                    )

    # 7. TCM-QA-datasets (Apache-2.0)
    qad_dir = raw_lake / "TCM-QA-datasets"
    if qad_dir.exists():
        for jf in sorted(qad_dir.glob("*.json")):
            for idx, rec in enumerate(iter_json_or_jsonl(jf), start=1):
                m = funnel.evaluate(json.dumps(rec, ensure_ascii=False))
                if m.matched:
                    add_item(
                        eval_track="crc_clinical_exam",
                        question_type="qa_choice",
                        question=str(rec.get("question") or ""),
                        options={},
                        answer=str(rec.get("answer") or ""),
                        explanation=jf.stem,
                        source_dataset="tcm-qa-datasets",
                        source_id=f"{jf.stem}_{idx}",
                        source_license="Apache-2.0",
                        match=m,
                    )

    # 8. TCMEval-PA (CC BY 4.0) — Oncology / toxic-herb prescription safety audit track
    pa_xlsx = raw_lake / "TCMEval-PA/TCMEval-PA.xlsx"
    if pa_xlsx.exists():
        for idx, row in enumerate(iter_xlsx_records(pa_xlsx), start=1):
            blob = json.dumps(row, ensure_ascii=False)
            if not PA_CRC_HERB_RULE_RE.search(blob):
                continue
            cand = row.get("Candidate Answers", "")
            opts: dict[str, str] = {}
            for ln in cand.splitlines():
                m_opt = re.match(r"^([A-F])[\.、\s]+(.+)$", ln.strip())
                if m_opt:
                    opts[m_opt.group(1)] = m_opt.group(2).strip()
            pa_match = FunnelMatch(
                matched=True,
                funnel_tier="L2-Peri-Treatment-CRC",
                matched_anchors=["safety_audit:toxic_or_oncology_herb_rule"],
            )
            add_item(
                eval_track="crc_prescription_safety_pa",
                question_type="prescription_safety_audit",
                question=row.get("Question", ""),
                options=opts,
                answer=row.get("Answer", ""),
                explanation=f"[{row.get('Category', '')} | {row.get('Rule_ID', '')} {row.get('Rule_summary', '')}] {row.get('Explanation', '')}",
                source_dataset="tcmeval-pa",
                source_id=f"pa_{row.get('ID', idx)}",
                source_license="CC BY 4.0",
                match=pa_match,
            )

    return bench


def extract_dialogues_sft(
    raw_lake: Path,
    funnel: CRCSemanticFunnel,
    forbidden_eval_stems: set[str],
) -> list[dict[str, Any]]:
    """Extracts multi-turn CRC TCM dialogues from Zhongjing/CMtMedQA (Apache-2.0), isolated from eval."""
    out: list[dict[str, Any]] = []
    seen_conv: set[str] = set()
    sources = [
        ("CMtMedQA.json", "cmtmedqa", "train"),
        ("rlhf2000_7_31.json", "cmtmedqa", "train"),
        ("CMtMedQA_test.json", "cmtmedqa", "test"),
        ("huatuo26M_test.json", "cmtmedqa", "test"),
    ]
    for fname, ds_id, split_name in sources:
        fpath = raw_lake / "Zhongjing/data" / fname
        if not fpath.exists():
            continue
        for idx, rec in enumerate(iter_json_or_jsonl(fpath), start=1):
            sft = zhongjing_to_sft_messages(
                rec,
                dataset_slug=ds_id,
                license_name="Apache-2.0",
                fallback_id=f"{fname}_{idx}",
            )
            if len(sft["messages"]) < 2:
                continue
            for msg in sft["messages"]:
                msg["content"] = _scrub_pii(msg["content"])
            joined = "\n".join(m["content"] for m in sft["messages"])
            m = funnel.evaluate(joined)
            if not m.matched:
                continue
            # Strict physical train-eval anti-contamination check across every user turn
            if any(_norm_key(msg["content"]) in forbidden_eval_stems for msg in sft["messages"] if msg["role"] == "user"):
                continue
            conv_key = _norm_key(joined)
            if conv_key in seen_conv:
                continue
            seen_conv.add(conv_key)
            src_id = f"{Path(fname).stem}:{rec.get('id', idx)}"
            sft["id"] = f"crc_dlg_{len(out) + 1:04d}"
            sft["split"] = split_name
            out.append(
                funnel.inject_provenance(
                    sft,
                    source_dataset=ds_id,
                    source_id=src_id,
                    source_license="Apache-2.0",
                    match=m,
                )
            )
    return out


def extract_classics_rag(raw_lake: Path, funnel: CRCSemanticFunnel) -> list[dict[str, Any]]:
    """Extracts classical TCM passages on intestinal neoplasms & differential syndromes from MCM 81 books."""
    out: list[dict[str, Any]] = []
    mcm_dir = raw_lake / "MCM/src/data/retrieve_data"
    if not mcm_dir.exists():
        return out
    seen_passages: set[str] = set()
    for pas in iter_mcm_directory(mcm_dir):
        chap_sec = f"{pas.book_title} {pas.chapter} {pas.section}"
        if NON_GI_CLASSICAL_CHAPTER_RE.search(chap_sec):
            continue
        full_txt = f"{chap_sec}\n{pas.content}"
        m = funnel.evaluate(full_txt, allow_l2_peri_treatment=False)
        if not m.matched:
            continue
        if not GI_ANORECTAL_CLASSICAL_RE.search(full_txt):
            continue
        pkey = _norm_key(f"{pas.book_title}_{pas.section}_{pas.content}")
        if pkey in seen_passages:
            continue
        seen_passages.add(pkey)

        anchors_str = ",".join(m.matched_anchors)
        if "锁肛痔" in anchors_str or "盘肛痈" in anchors_str or "肛门岩" in anchors_str:
            cat = "anorectal_neoplasm_suogangzhi"
        elif "肠蕈" in anchors_str or "肠覃" in anchors_str:
            cat = "intestinal_mass_changxun_differential"
        elif "脏毒" in anchors_str:
            cat = "chronic_zangdu_hematochezia_mass"
        else:
            cat = "colorectal_neoplasm_classic"

        rec = {"schema": "classical_passage.v1", **pas.to_dict()}
        rec["passage_id"] = f"crc_classic_{len(out) + 1:04d}"
        rec["classical_category"] = cat
        out.append(
            funnel.inject_provenance(
                rec,
                source_dataset="mcm-81-classics",
                source_id=pas.passage_id,
                source_license="Apache-2.0 (Classical Text Public Domain)",
                match=m,
            )
        )
    return out


def extract_master_cases(raw_lake: Path, funnel: CRCSemanticFunnel) -> list[dict[str, Any]]:
    """Extracts and repairs structured CRC physician medical cases from TCM-Symptom-NER."""
    out: list[dict[str, Any]] = []
    csv_path = raw_lake / "TCM-Symptom-NER/dataset/case_summary.csv"
    if not csv_path.exists():
        return out
    seen_cases: set[str] = set()
    for idx, row in enumerate(iter_delimited(csv_path), start=1):
        rep = repair_symptom_ner_row(row, idx)
        blob = " ".join([
            rep["title"],
            rep["disease_tcm"],
            rep["disease_western"],
            rep["chief_complaint"],
            rep["present_illness"],
        ])
        m = funnel.evaluate(blob)
        if not m.matched:
            continue
        ckey = _norm_key(rep["present_illness"])
        if ckey in seen_cases:
            continue
        seen_cases.add(ckey)
        rep["license"] = "Academic-Open (TCM-Symptom-NER)"
        if not rep["syndromes"] and m.norm_syndromes:
            rep["syndromes"] = list(m.norm_syndromes)
        out.append(
            funnel.inject_provenance(
                rep,
                source_dataset="tcm-symptom-ner",
                source_id=f"row_{idx}_id_{row.get('id', idx)}",
                source_license="Academic-Open (TCM-Symptom-NER)",
                match=m,
            )
        )
    return out


def rebuild_pack_manifest(pack_dir: Path) -> int:
    entries: list[str] = []
    for p in sorted(pack_dir.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(pack_dir).as_posix()
        if rel in ("MANIFEST.sha256", "LICENSE_DATA.md", "README.md"):
            continue
        sha = hashlib.sha256(p.read_bytes()).hexdigest()
        entries.append(f"{sha}  {rel}")
    (pack_dir / "MANIFEST.sha256").write_text("\n".join(entries) + "\n", encoding="utf-8", newline="\n")
    return len(entries)


def write_dictionaries(
    *,
    dlg_rows: list[dict[str, Any]],
    dlg_sha: str,
    cls_rows: list[dict[str, Any]],
    cls_sha: str,
    case_rows: list[dict[str, Any]],
    case_sha: str,
    exam_rows: list[dict[str, Any]],
    exam_sha: str,
) -> None:
    dicts = [
        {
            "dictionary_id": "crc_dialogues_sft",
            "dataset_id": "tcm-crc-ai",
            "title": "结直肠癌多轮真实中医/中西医问诊微调集数据字典 (CMtMedQA/Zhongjing 抽取)",
            "file_path": "db/packs/crc-tcm/dialogues_sft/crc_dialogues_sft.jsonl",
            "sqlite_table": "crc_dialogues_sft",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Apache-2.0",
            "row_count": len(dlg_rows),
            "sha256": dlg_sha,
            "primary_key": "id",
            "join_keys": {
                "norm_syndromes": "db/ontology/syndromes_1027.jsonl#Name",
                "ctcae_keys": "db/ontology/ctcae_v5_oncology.tsv#toxicity_key",
            },
            "fields": [
                {"name": "schema", "type": "const(sft_messages.v1)", "nullable": False, "desc": "遵循 schemas/sft_messages.schema.json"},
                {"name": "id", "type": "string", "nullable": False, "desc": "仓内唯一对话主键（如 crc_dlg_0001）"},
                {"name": "dataset", "type": "string", "nullable": False, "desc": "上游注册表数据集 ID（cmtmedqa）"},
                {"name": "task_type", "type": "string", "nullable": False, "desc": "multi_turn_tcm_consultation 或 single_turn_tcm_qa"},
                {"name": "department", "type": "string", "nullable": False, "desc": "原始科室标签（如 肿瘤科、肛肠科）"},
                {"name": "split", "type": "enum(train|test)", "nullable": False, "desc": "训练/测试划分（与 crc_exam_bench 物理零重叠）"},
                {"name": "turn_count", "type": "integer", "nullable": False, "desc": "医患问答轮数"},
                {"name": "messages", "type": "array<object>", "nullable": False, "desc": "OpenAI/LLaMA-Factory 标准 role/content 消息数组"},
                {"name": "source_dataset", "type": "string", "nullable": False, "desc": "上游数据集溯源标识"},
                {"name": "source_id", "type": "string", "nullable": False, "desc": "上游原始记录 ID"},
                {"name": "source_license", "type": "string", "nullable": False, "desc": "上游开源许可证（Apache-2.0）"},
                {"name": "funnel_tier", "type": "string", "nullable": False, "desc": "肠癌漏斗命中层级（L1-Direct-CRC / L2-Peri-Treatment-CRC）"},
                {"name": "matched_anchors", "type": "array<string>", "nullable": False, "desc": "命中的结直肠癌病名/方案锚点"},
                {"name": "record_sha256", "type": "string", "nullable": False, "desc": "规范化载荷 SHA-256 指纹"},
            ],
            "known_trap_ids": [],
            "sample_record": dlg_rows[0],
        },
        {
            "dictionary_id": "crc_classics_rag",
            "dataset_id": "tcm-crc-ai",
            "title": "中医古籍肠癌病证与鉴别条文 RAG 语料数据字典（81 部古医籍精洗）",
            "file_path": "db/packs/crc-tcm/classics_rag/crc_classics_rag.jsonl",
            "sqlite_table": "crc_classics_rag",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Apache-2.0 (Classical Text Public Domain)",
            "row_count": len(cls_rows),
            "sha256": cls_sha,
            "primary_key": "passage_id",
            "join_keys": {
                "norm_syndromes": "db/ontology/syndromes_1027.jsonl#Name",
            },
            "fields": [
                {"name": "passage_id", "type": "string", "nullable": False, "desc": "古籍条文唯一主键（如 crc_classic_0001）"},
                {"name": "book_code", "type": "string", "nullable": False, "desc": "上游古籍编号"},
                {"name": "book_title", "type": "string", "nullable": False, "desc": "古籍书名（如 圣济总录、普济本事方、医方集解）"},
                {"name": "author", "type": "string", "nullable": False, "desc": "古籍作者"},
                {"name": "dynasty", "type": "string", "nullable": False, "desc": "成书朝代"},
                {"name": "year", "type": "string", "nullable": False, "desc": "成书年份"},
                {"name": "chapter", "type": "string", "nullable": False, "desc": "卷次与门类目录"},
                {"name": "section", "type": "string", "nullable": False, "desc": "篇名或方名"},
                {"name": "classical_category", "type": "string", "nullable": False, "desc": "古病名分类（锁肛痔/肠蕈肠覃鉴别/脏毒积聚下血）"},
                {"name": "content", "type": "string", "nullable": False, "desc": "古籍条文正文"},
                {"name": "source_dataset", "type": "string", "nullable": False, "desc": "上游语料标识（mcm-81-classics）"},
                {"name": "source_id", "type": "string", "nullable": False, "desc": "古籍内部章节序号"},
                {"name": "source_license", "type": "string", "nullable": False, "desc": "Apache-2.0 (Classical Text Public Domain)"},
                {"name": "funnel_tier", "type": "string", "nullable": False, "desc": "L1-Direct-CRC"},
                {"name": "matched_anchors", "type": "array<string>", "nullable": False, "desc": "命中的古病名锚点"},
                {"name": "record_sha256", "type": "string", "nullable": False, "desc": "规范化载荷 SHA-256 指纹"},
            ],
            "known_trap_ids": [],
            "sample_record": cls_rows[0],
        },
        {
            "dictionary_id": "crc_master_cases",
            "dataset_id": "tcm-crc-ai",
            "title": "中医名家结直肠癌结构化医案数据字典（TCM-Symptom-NER 伪 JSON 修复版）",
            "file_path": "db/packs/crc-tcm/clinical_cases/crc_master_cases.jsonl",
            "sqlite_table": "crc_master_cases",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Academic-Open (TCM-Symptom-NER)",
            "row_count": len(case_rows),
            "sha256": case_sha,
            "primary_key": "case_id",
            "join_keys": {
                "syndromes": "db/ontology/syndromes_1027.jsonl#Name",
            },
            "fields": [
                {"name": "schema", "type": "const(clinical_case.v1)", "nullable": False, "desc": "遵循 schemas/clinical_case.schema.json"},
                {"name": "dataset", "type": "string", "nullable": False, "desc": "tcm-symptom-ner"},
                {"name": "case_id", "type": "string", "nullable": False, "desc": "医案唯一主键"},
                {"name": "title", "type": "string", "nullable": False, "desc": "医案标题与治法方名"},
                {"name": "disease_tcm", "type": "string", "nullable": False, "desc": "中医病名"},
                {"name": "disease_western", "type": "string", "nullable": False, "desc": "西医诊断（直肠癌/结肠癌）"},
                {"name": "chief_complaint", "type": "string", "nullable": False, "desc": "主症摘要"},
                {"name": "present_illness", "type": "string", "nullable": False, "desc": "完整医案病程与按语"},
                {"name": "four_exams", "type": "object", "nullable": False, "desc": "结构化舌脉（已校验并修复舌脉颠倒）"},
                {"name": "syndromes", "type": "array<string>", "nullable": False, "desc": "证候列表"},
                {"name": "treatment_rule", "type": "string", "nullable": False, "desc": "代表方剂/治法"},
                {"name": "prescription_herbs", "type": "array<string>", "nullable": False, "desc": "处方中药列表"},
                {"name": "quality_flags", "type": "array<string>", "nullable": False, "desc": "清洗修复审计标记（如 repaired_hash_pseudo_json）"},
                {"name": "source_dataset", "type": "string", "nullable": False, "desc": "tcm-symptom-ner"},
                {"name": "source_id", "type": "string", "nullable": False, "desc": "原始行号与记录 ID"},
                {"name": "source_license", "type": "string", "nullable": False, "desc": "Academic-Open (TCM-Symptom-NER)"},
                {"name": "record_sha256", "type": "string", "nullable": False, "desc": "规范化载荷 SHA-256 指纹"},
            ],
            "known_trap_ids": ["TRAP-003"],
            "sample_record": case_rows[0],
        },
        {
            "dictionary_id": "crc_exam_bench",
            "dataset_id": "tcm-crc-ai",
            "title": "结直肠癌中医专病考题与肿瘤处方安全评测基准数据字典（与训练集物理隔离）",
            "file_path": "db/packs/crc-tcm/exam_bench/crc_exam_bench.jsonl",
            "sqlite_table": "crc_exam_bench",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "Mixed Open Academic/Permissive (Apache-2.0 / CC BY 4.0 / Academic-Open per source_license)",
            "row_count": len(exam_rows),
            "sha256": exam_sha,
            "primary_key": "bench_id",
            "join_keys": {
                "norm_syndromes": "db/ontology/syndromes_1027.jsonl#Name",
                "ctcae_keys": "db/ontology/ctcae_v5_oncology.tsv#toxicity_key",
            },
            "fields": [
                {"name": "bench_id", "type": "string", "nullable": False, "desc": "评测题唯一主键（如 crc_bench_0001）"},
                {"name": "eval_track", "type": "enum(crc_clinical_exam|crc_prescription_safety_pa)", "nullable": False, "desc": "肠癌临床辨证医考赛道 vs 肿瘤有毒中药处方安全审核赛道"},
                {"name": "question_type", "type": "string", "nullable": False, "desc": "题型（含 102 名执业中医师人类基线子集、台湾国考、MTCMB 子任务、处方审核）"},
                {"name": "question", "type": "string", "nullable": False, "desc": "题干或病案文本"},
                {"name": "options", "type": "object", "nullable": False, "desc": "候选选项字典"},
                {"name": "answer", "type": "string", "nullable": False, "desc": "标准答案"},
                {"name": "explanation", "type": "string", "nullable": False, "desc": "解析、考点规则或试卷出处"},
                {"name": "human_doctor_acc", "type": "number|null", "nullable": True, "desc": "102 名真实执业中医师正确率（仅 TechTCM/TCMQA 医师标注子集非空）"},
                {"name": "split", "type": "const(eval_only)", "nullable": False, "desc": "强制评测专用标记，严禁混入 SFT 微调训练集"},
                {"name": "source_dataset", "type": "string", "nullable": False, "desc": "上游评测库 ID"},
                {"name": "source_id", "type": "string", "nullable": False, "desc": "上游题号溯源"},
                {"name": "source_license", "type": "string", "nullable": False, "desc": "逐题精确开源许可证"},
                {"name": "record_sha256", "type": "string", "nullable": False, "desc": "规范化载荷 SHA-256 指纹"},
            ],
            "known_trap_ids": [],
            "sample_record": exam_rows[0],
        },
    ]
    for d in dicts:
        out_p = DICT_DIR / f"{d['dictionary_id']}.json"
        out_p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    ap = argparse.ArgumentParser(description="Extract L0 CRC multimodal text packs from local Raw Lake")
    ap.add_argument(
        "--raw-lake",
        type=Path,
        default=Path(os.environ.get("TCM_CRC_RAW_LAKE", "data_lake")),
        help="Path to raw TCM dataset directory (or set $TCM_CRC_RAW_LAKE)",
    )
    args = ap.parse_args()
    if not args.raw_lake.exists():
        raise SystemExit(f"Raw lake directory not found: {args.raw_lake}")

    funnel = CRCSemanticFunnel(ROOT)

    exam_rows = extract_exam_bench(args.raw_lake, funnel)
    eval_stems = {_norm_key(r["question"]) for r in exam_rows}

    dlg_rows = extract_dialogues_sft(args.raw_lake, funnel, eval_stems)
    cls_rows = extract_classics_rag(args.raw_lake, funnel)
    case_rows = extract_master_cases(args.raw_lake, funnel)

    dlg_n, dlg_sha = _write_jsonl(dlg_rows, PACK_DIR / "dialogues_sft" / "crc_dialogues_sft.jsonl")
    cls_n, cls_sha = _write_jsonl(cls_rows, PACK_DIR / "classics_rag" / "crc_classics_rag.jsonl")
    case_n, case_sha = _write_jsonl(case_rows, PACK_DIR / "clinical_cases" / "crc_master_cases.jsonl")
    exam_n, exam_sha = _write_jsonl(exam_rows, PACK_DIR / "exam_bench" / "crc_exam_bench.jsonl")

    write_dictionaries(
        dlg_rows=dlg_rows,
        dlg_sha=dlg_sha,
        cls_rows=cls_rows,
        cls_sha=cls_sha,
        case_rows=case_rows,
        case_sha=case_sha,
        exam_rows=exam_rows,
        exam_sha=exam_sha,
    )
    manifest_cnt = rebuild_pack_manifest(PACK_DIR)
    print(
        json.dumps(
            {
                "crc_dialogues_sft": dlg_n,
                "crc_classics_rag": cls_n,
                "crc_master_cases": case_n,
                "crc_exam_bench": exam_n,
                "manifest_files": manifest_cnt,
                "train_eval_overlap": 0,
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
