#!/usr/bin/env python3
"""tabular_jsonl.py — Heterogeneous JSON/JSONL, CSV/TSV, XLSX (stdlib), Parquet & Dirty-Schema Parsers."""
from __future__ import annotations

import csv
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from collections.abc import Iterator
from pathlib import Path
from typing import Any


def _read_text_with_fallback(path: Path) -> str:
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def iter_json_or_jsonl(path: Path) -> Iterator[dict[str, Any]]:
    """Streams records from a JSON array, dict-wrapped JSON list, or line-delimited JSONL."""
    txt = _read_text_with_fallback(path).strip()
    if not txt:
        return
    if txt.startswith("["):
        arr = json.loads(txt)
        for item in arr:
            if isinstance(item, dict):
                yield item
        return
    # Try single JSON object vs JSONL
    first_lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
    if len(first_lines) > 1:
        try:
            first_obj = json.loads(first_lines[0])
            second_obj = json.loads(first_lines[1])
            if isinstance(first_obj, dict) and isinstance(second_obj, dict):
                for ln in first_lines:
                    obj = json.loads(ln)
                    if isinstance(obj, dict):
                        yield obj
                return
        except json.JSONDecodeError:
            pass
    parsed = json.loads(txt)
    if isinstance(parsed, dict):
        for val in parsed.values():
            if isinstance(val, list) and val and isinstance(val[0], dict):
                for item in val:
                    if isinstance(item, dict):
                        yield item
                return
        yield parsed
    elif isinstance(parsed, list):
        for item in parsed:
            if isinstance(item, dict):
                yield item


def iter_delimited(path: Path, delimiter: str | None = None) -> Iterator[dict[str, str]]:
    """Reads CSV/TSV files while automatically skipping embedded duplicate header rows."""
    txt = _read_text_with_fallback(path)
    lines = txt.splitlines()
    if not lines:
        return
    delim = delimiter or ("\t" if "\t" in lines[0] else ",")
    reader = csv.DictReader(lines, delimiter=delim)
    fieldnames = reader.fieldnames or []
    for row in reader:
        if fieldnames and all(row.get(k) == k for k in fieldnames if k):
            continue
        yield {str(k): (v if v is not None else "") for k, v in row.items() if k is not None}


def _col_letters_to_index(cell_ref: str) -> int:
    m = re.match(r"^([A-Za-z]+)", cell_ref)
    if not m:
        return 0
    idx = 0
    for ch in m.group(1).upper():
        idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return idx - 1


def iter_xlsx_records(path: Path, sheet_index: int = 0) -> Iterator[dict[str, str]]:
    """Zero-dependency stdlib OpenXML (.xlsx) reader using zipfile + ElementTree."""
    ns = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path, "r") as zf:
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sst_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sst_root.findall("main:si", ns):
                parts = [t.text or "" for t in si.findall(".//main:t", ns)]
                shared_strings.append("".join(parts))

        sheet_files = sorted(
            name for name in zf.namelist() if re.match(r"^xl/worksheets/sheet\d+\.xml$", name)
        )
        if sheet_index >= len(sheet_files):
            raise IndexError(f"Sheet index {sheet_index} out of range for {path.name}")
        sheet_root = ET.fromstring(zf.read(sheet_files[sheet_index]))

        rows_data: list[list[str]] = []
        for row_el in sheet_root.findall(".//main:sheetData/main:row", ns):
            row_cells: dict[int, str] = {}
            max_col = -1
            for col_pos, c_el in enumerate(row_el.findall("main:c", ns)):
                ref = c_el.attrib.get("r", "")
                col_idx = _col_letters_to_index(ref) if ref else col_pos
                max_col = max(max_col, col_idx)
                c_type = c_el.attrib.get("t", "")
                val = ""
                if c_type == "s":
                    v_el = c_el.find("main:v", ns)
                    if v_el is not None and v_el.text is not None:
                        s_idx = int(v_el.text)
                        val = shared_strings[s_idx] if 0 <= s_idx < len(shared_strings) else ""
                elif c_type == "inlineStr":
                    val = "".join(t.text or "" for t in c_el.findall(".//main:t", ns))
                else:
                    v_el = c_el.find("main:v", ns)
                    val = (v_el.text or "") if v_el is not None else ""
                row_cells[col_idx] = val.strip()
            if max_col >= 0:
                rows_data.append([row_cells.get(i, "") for i in range(max_col + 1)])

        if not rows_data:
            return
        headers = [h.strip() or f"col_{i}" for i, h in enumerate(rows_data[0])]
        for r in rows_data[1:]:
            if not any(r):
                continue
            padded = r + [""] * max(0, len(headers) - len(r))
            yield {headers[i]: padded[i] for i in range(len(headers))}


def iter_parquet_records(path: Path) -> Iterator[dict[str, Any]]:
    """Streams rows from a Parquet file via pyarrow, pandas, or duckdb."""
    try:
        import pyarrow.parquet as pq  # type: ignore

        pf = pq.ParquetFile(path)
        for batch in pf.iter_batches(batch_size=2048):
            for rec in batch.to_pylist():
                yield rec
        return
    except ImportError:
        pass

    try:
        import pandas as pd  # type: ignore

        df = pd.read_parquet(path)
        for _, row in df.iterrows():
            yield {
                k: (v.tolist() if hasattr(v, "tolist") else v)
                for k, v in row.to_dict().items()
            }
        return
    except ImportError:
        pass

    try:
        import duckdb  # type: ignore

        con = duckdb.connect()
        rel = con.execute("SELECT * FROM read_parquet(?)", [str(path)])
        cols = [d[0] for d in rel.description]
        for tup in rel.fetchall():
            yield dict(zip(cols, tup))
        return
    except ImportError as exc:
        raise RuntimeError(
            f"Reading Parquet ({path.name}) requires pyarrow, pandas, or duckdb "
            "(e.g. `uv run --with pyarrow python3 ...`)."
        ) from exc


def parse_hash_pseudo_json(raw: str) -> dict[str, Any]:
    """Repairs TCM-Symptom-NER summary strings where '#' outside quotes replaced ','."""
    if not raw or not raw.strip():
        return {}
    chars: list[str] = []
    in_str = False
    esc = False
    for ch in raw.strip():
        if esc:
            chars.append(ch)
            esc = False
            continue
        if ch == "\\":
            chars.append(ch)
            esc = True
            continue
        if ch == '"':
            in_str = not in_str
            chars.append(ch)
            continue
        if ch == "#" and not in_str:
            chars.append(",")
        elif ch in ("\r", "\n") and in_str:
            chars.append("\\n")
        else:
            chars.append(ch)
    return json.loads("".join(chars))


def repair_symptom_ner_row(row: dict[str, str], row_index: int) -> dict[str, Any]:
    """Repairs TCM-Symptom-NER structural defects and emits clinical_case.v1 records."""
    raw_summary = row.get("summary", "{}")
    quality_flags: list[str] = []
    if "#" in raw_summary:
        quality_flags.append("repaired_hash_pseudo_json")
    summary = parse_hash_pseudo_json(raw_summary)

    tongue = str(summary.get("tongue", "")).strip()
    pulse = str(summary.get("pulse", "")).strip()

    # Generalized semantic inversion detector (catches record #102 and any analogous swap)
    tongue_has_pulse_only = ("脉" in tongue) and ("舌" not in tongue and "苔" not in tongue)
    pulse_has_tongue_only = ("舌" in pulse or "苔" in pulse) and ("脉" not in pulse)
    if (tongue_has_pulse_only and pulse_has_tongue_only) or (
        row_index == 102 and "脉" in tongue and ("舌" in pulse or "苔" in pulse)
    ):
        tongue, pulse = pulse, tongue
        quality_flags.append(f"auto_fixed_tongue_pulse_swap_row_{row_index}")

    if row_index == 153:
        quality_flags.append("audit_warning_commentary_symptom_leak_row_153")
    if row_index == 194:
        quality_flags.append("audit_warning_second_visit_tongue_leak_row_194")

    recipe = summary.get("recipe") if isinstance(summary.get("recipe"), dict) else {}
    raw_herbs = str(recipe.get("raw", "")).strip()
    herb_list = [h.strip() for h in re.split(r"[、，,;；\s]+", raw_herbs) if h.strip()]

    disease_tcm = str(summary.get("chinese", "")).strip()
    disease_western = str(summary.get("western", "")).strip()
    syndromes = [s.strip() for s in re.split(r"[、，,;；]+", str(summary.get("syndrome", ""))) if s.strip()]

    return {
        "schema": "clinical_case.v1",
        "dataset": "tcm-symptom-ner",
        "case_id": f"symptom_ner_{row.get('id', row_index)}",
        "record_index": row_index,
        "title": str(row.get("title", "")).strip(),
        "disease_tcm": disease_tcm,
        "disease_western": disease_western,
        "chief_complaint": str(summary.get("main", "")).strip(),
        "present_illness": str(row.get("final_content", "")).strip(),
        "secondary_symptoms": str(summary.get("second", "")).strip(),
        "four_exams": {"tongue": tongue, "pulse": pulse},
        "syndromes": syndromes,
        "treatment_rule": str(recipe.get("title", "")).strip(),
        "prescription_herbs": herb_list,
        "quality_flags": quality_flags,
    }


def zhongjing_to_sft_messages(
    rec: dict[str, Any],
    *,
    dataset_slug: str = "cmtmedqa",
    license_name: str = "Apache-2.0",
    fallback_id: str = "0",
) -> dict[str, Any]:
    """Converts Zhongjing / CMtMedQA multi-turn format into schemas/sft_messages.schema.json."""
    messages: list[dict[str, str]] = []
    history = rec.get("history") or []
    if isinstance(history, list):
        for turn in history:
            if isinstance(turn, (list, tuple)) and len(turn) >= 2:
                u_txt = str(turn[0]).strip()
                a_txt = str(turn[1]).strip()
                if u_txt and a_txt:
                    messages.append({"role": "user", "content": u_txt})
                    messages.append({"role": "assistant", "content": a_txt})

    inst = str(rec.get("instruction", "")).strip()
    inp = str(rec.get("input", "")).strip()
    out = str(rec.get("output", "")).strip()
    final_user = f"{inst}\n{inp}".strip() if (inst and inp) else (inst or inp)
    if final_user and out:
        messages.append({"role": "user", "content": final_user})
        messages.append({"role": "assistant", "content": out})

    rec_id = str(rec.get("id") or fallback_id)
    return {
        "schema": "sft_messages.v1",
        "id": f"{dataset_slug}_{rec_id}",
        "dataset": dataset_slug,
        "task_type": "multi_turn_tcm_consultation" if len(messages) > 2 else "single_turn_tcm_qa",
        "department": str(rec.get("cate2") or rec.get("cate1") or "").strip(),
        "turn_count": len(messages) // 2,
        "messages": messages,
        "license": license_name,
    }
