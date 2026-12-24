#!/usr/bin/env python3
"""export_hf_dataset.py — Multi-Config HuggingFace Dataset Builder for Open-CRC-TCM (Phase 3 / PR #6).

Packages all 15 in-repo L0 CRC-TCM tables plus extended multi-omics slices from `data_lake/`
(full 27,072-edge SymMap v2.0 SMDE07348 CRC network & full 41,527-row TCMIO Immuno-Oncology
ingredient-target matrix when present in `data_lake/`) into a standard HuggingFace Datasets
repository layout (`data/<config>/<split>-00000-of-00001.parquet` or `.jsonl`), complete with:
  - HuggingFace YAML-frontmatter Dataset Card (`README.md`) declaring all configs & split files
  - License isolation table preserving upstream CC BY-NC-SA 4.0 / Apache-2.0 / CC BY 4.0 / Public Domain
  - `SHA256SUMS.txt` integrity manifest
  - Optional `--push-to-hub` via `huggingface_hub` when `$HF_TOKEN` is authenticated.
"""
from __future__ import annotations

import argparse
import csv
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

from etl.parsers import iter_delimited, iter_json_or_jsonl, iter_xlsx_records

MANIFEST_PATH = ROOT / "hub-manifest.json"


def _write_split_file(records: list[dict[str, Any]], out_dir: Path, split_name: str, prefer_parquet: bool = True) -> tuple[Path, int]:
    out_dir.mkdir(parents=True, exist_ok=True)
    # Normalize nested dicts/lists into JSON strings for uniform Arrow/Parquet typing
    flat_rows: list[dict[str, Any]] = []
    all_keys: list[str] = []
    seen_k: set[str] = set()
    for rec in records:
        for k in rec.keys():
            if k not in seen_k:
                seen_k.add(k)
                all_keys.append(k)
    for rec in records:
        row: dict[str, Any] = {}
        for k in all_keys:
            val = rec.get(k)
            if isinstance(val, (dict, list)):
                row[k] = json.dumps(val, ensure_ascii=False)
            else:
                row[k] = val
        flat_rows.append(row)

    if prefer_parquet:
        try:
            import pyarrow as pa  # type: ignore
            import pyarrow.parquet as pq  # type: ignore

            out_p = out_dir / f"{split_name}-00000-of-00001.parquet"
            table = pa.Table.from_pylist(flat_rows)
            pq.write_table(table, out_p, compression="zstd")
            return out_p, len(flat_rows)
        except ImportError:
            pass

    out_p = out_dir / f"{split_name}-00000-of-00001.jsonl"
    lines = [json.dumps(r, ensure_ascii=False) for r in flat_rows]
    out_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_p, len(flat_rows)


def _collect_extended_omics(pharma_lake: Path) -> list[dict[str, Any]]:
    """Builds the cloud-tier extended multi-omics slice from local data_lake (too large for GitHub <35MB)."""
    ext_rows: list[dict[str, Any]] = []
    net_p = pharma_lake / "symmap_SMDE07348_network.js"
    if net_p.exists():
        raw_js = net_p.read_text(encoding="utf-8")
        elems, _ = json.JSONDecoder().raw_decode(raw_js[raw_js.find("[") :])
        nodes = {}
        for e in elems:
            if e.get("group") == "nodes":
                info = e["data"].get("info", "")
                m = re.search(r"Name:\s*([^<]+)", info)
                nodes[e["data"]["id"]] = (e.get("classes", ""), m.group(1).strip() if m else e["data"]["id"])
        for e in elems:
            if e.get("group") == "edges":
                s, t = e["data"]["source"], e["data"]["target"]
                sc, sname = nodes.get(s, ("Unknown", s))
                tc, tname = nodes.get(t, ("Unknown", t))
                ext_rows.append(
                    {
                        "edge_id": e["data"].get("id", f"{s}_{t}"),
                        "source_id": s,
                        "source_type": sc,
                        "source_name": sname,
                        "target_id": t,
                        "target_type": tc,
                        "target_name": tname,
                        "upstream_db": "symmap-2-0-smde07348-full",
                        "license": "Academic-Open (SymMap 2.0)",
                    }
                )
    t8_p = pharma_lake / "tcmio_8_ingredient_target_relation.xlsx"
    if t8_p.exists():
        for r in iter_xlsx_records(t8_p):
            ext_rows.append(
                {
                    "edge_id": f"tcmio_it_{r.get('id','')}",
                    "source_id": f"ING_{r.get('ingredient_id','')}",
                    "source_type": "Ingredient",
                    "source_name": f"TCMIO_Ingredient_{r.get('ingredient_id','')}",
                    "target_id": f"TGT_{r.get('target_id','')}",
                    "target_type": "ImmunoOncologyTarget",
                    "target_name": f"TCMIO_Target_{r.get('target_id','')}",
                    "upstream_db": "tcmio-full-io-matrix",
                    "license": "Academic-Open (TCMIO)",
                }
            )
    return ext_rows


def export_open_crc_tcm(
    out_root: Path,
    *,
    pharma_lake: Path | None = None,
    prefer_parquet: bool = True,
) -> dict[str, Any]:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    pack_dir = ROOT / "db" / "packs" / "crc-tcm"
    onto_dir = ROOT / "db" / "ontology"
    out_root.mkdir(parents=True, exist_ok=True)

    specs: list[tuple[str, Path, str, str]] = [
        ("clinical_cases", pack_dir / "clinical_cases" / "tcm_sd_crc_292.jsonl", "jsonl", "CC BY-NC-SA 4.0"),
        ("master_cases", pack_dir / "clinical_cases" / "crc_master_cases.jsonl", "jsonl", "Academic-Open (TCM-Symptom-NER)"),
        ("dialogues_sft", pack_dir / "dialogues_sft" / "crc_dialogues_sft.jsonl", "jsonl", "Apache-2.0"),
        ("classics_rag", pack_dir / "classics_rag" / "crc_classics_rag.jsonl", "jsonl", "Apache-2.0 / Public Domain"),
        ("exam_bench", pack_dir / "exam_bench" / "crc_exam_bench.jsonl", "jsonl", "Apache-2.0 / CC BY 4.0 / Academic-Open"),
        ("pharmacology_kg", pack_dir / "pharmacology_links" / "crc_pharmacology_kg.tsv", "tsv", "Academic-Open (SymMap 2.0 / CancerHSP / TCMIO)"),
        ("microbiome_kg", pack_dir / "pharmacology_links" / "crc_microbiome_kg.tsv", "tsv", "CC BY 4.0"),
        ("literature_pubmed", pack_dir / "literature_corpus" / "pubmed_tcm_crc_3642.tsv", "tsv", "CC BY 4.0"),
        ("if10_questions", pack_dir / "literature_corpus" / "tcm_crc_if10_questions_727.jsonl", "jsonl", "CC BY 4.0"),
        ("guideline_anchors", pack_dir / "clinical_standards" / "crc_guideline_anchors.jsonl", "jsonl", "CC BY 4.0"),
        ("ctcae_v5_crc", onto_dir / "ctcae_v5_oncology.tsv", "tsv", "Public Domain (U.S. NCI)"),
        ("symptom_mapping_gbt", onto_dir / "symptom_mapping_gbt.tsv", "tsv", "CC BY 4.0"),
        ("syndromes_kb", onto_dir / "syndromes_1027.jsonl", "jsonl", "CC BY-NC-SA 4.0"),
    ]

    exported_configs: list[dict[str, Any]] = []
    for cfg_name, src_p, fmt, lic in specs:
        if not src_p.exists():
            continue
        if fmt == "jsonl":
            rows = list(iter_json_or_jsonl(src_p))
        else:
            rows = list(iter_delimited(src_p, delimiter="\t"))

        cfg_dir = out_root / "data" / cfg_name
        # Keep exam_bench as test split, split-tagged tables split by train/dev/test, others train
        if cfg_name == "exam_bench":
            fp, cnt = _write_split_file(rows, cfg_dir, "test", prefer_parquet=prefer_parquet)
            rel_files = [("test", fp.relative_to(out_root).as_posix(), cnt)]
        elif rows and "split" in rows[0] and {r.get("split") for r in rows} <= {"train", "dev", "test"}:
            rel_files = []
            for sp in ("train", "dev", "test"):
                sub = [r for r in rows if r.get("split") == sp]
                if sub:
                    fp, cnt = _write_split_file(sub, cfg_dir, sp, prefer_parquet=prefer_parquet)
                    rel_files.append((sp, fp.relative_to(out_root).as_posix(), cnt))
        else:
            fp, cnt = _write_split_file(rows, cfg_dir, "train", prefer_parquet=prefer_parquet)
            rel_files = [("train", fp.relative_to(out_root).as_posix(), cnt)]

        exported_configs.append(
            {
                "config_name": cfg_name,
                "total_rows": sum(x[2] for x in rel_files),
                "license": lic,
                "splits": rel_files,
            }
        )

    # Cloud-only extended multi-omics config (68k+ edges exceeding GitHub <35MB budget)
    if pharma_lake and pharma_lake.exists():
        ext_rows = _collect_extended_omics(pharma_lake)
        if ext_rows:
            cfg_dir = out_root / "data" / "extended_omics_network"
            fp, cnt = _write_split_file(ext_rows, cfg_dir, "train", prefer_parquet=prefer_parquet)
            exported_configs.append(
                {
                    "config_name": "extended_omics_network",
                    "total_rows": cnt,
                    "license": "Academic-Open (SymMap 2.0 Full CRC 27k + TCMIO Full IO 41.5k)",
                    "splits": [("train", fp.relative_to(out_root).as_posix(), cnt)],
                }
            )

    # Generate HuggingFace Dataset Card YAML frontmatter + documentation
    yaml_lines = [
        "---",
        "language:",
        "  - zh",
        "  - en",
        "license: other",
        "license_name: layered-open-academic-licenses",
        "license_link: LICENSE_DATA.md",
        "task_categories:",
        "  - text-generation",
        "  - question-answering",
        "  - text-classification",
        "tags:",
        "  - traditional-chinese-medicine",
        "  - colorectal-cancer",
        "  - medical-llm",
        "  - clinical-ehr",
        "  - knowledge-graph",
        "  - gut-microbiome",
        "pretty_name: Open-CRC-TCM (Multimodal Traditional Chinese Medicine x Colorectal Cancer AI Dataset)",
        "configs:",
    ]
    for cfg in exported_configs:
        yaml_lines.append(f"  - config_name: {cfg['config_name']}")
        yaml_lines.append("    data_files:")
        for sp_name, rel_p, _ in cfg["splits"]:
            yaml_lines.append(f"      - split: {sp_name}")
            yaml_lines.append(f"        path: {rel_p}")
    yaml_lines.append("---")

    hf_url = manifest["storage_endpoints"]["tier_b_hf_planned"]
    hf_mirror = manifest["storage_endpoints"]["tier_b_hf_mirror"]
    gh_url = manifest["storage_endpoints"]["tier_a_github_repo"]

    body_lines = [
        "",
        "# Open-CRC-TCM: Turnkey Multimodal TCM × Colorectal Cancer AI Dataset",
        "",
        f"- **Upstream SSOT & Governance Hub**: `{gh_url}` (`v{manifest['version']}`)",
        f"- **Global HuggingFace Endpoint**: `{hf_url}`",
        f"- **Mainland China Mirror Endpoint**: `{hf_mirror}`",
        "",
        "## Dataset Configurations & License Isolation",
        "",
        "| Config Name | Splits | Total Rows | Upstream License |",
        "| :--- | :--- | ---: | :--- |",
    ]
    for cfg in exported_configs:
        sp_desc = ", ".join(f"`{s}` ({n:,})" for s, _, n in cfg["splits"])
        body_lines.append(f"| `{cfg['config_name']}` | {sp_desc} | {cfg['total_rows']:,} | {cfg['license']} |")

    body_lines.extend(
        [
            "",
            "## Quick Load (Global & China Mirror)",
            "",
            "```python",
            "from datasets import load_dataset",
            "ds_cases = load_dataset('RenDeHuang/Open-CRC-TCM', 'clinical_cases')",
            "ds_sft   = load_dataset('RenDeHuang/Open-CRC-TCM', 'dialogues_sft')",
            "ds_eval  = load_dataset('RenDeHuang/Open-CRC-TCM', 'exam_bench', split='test')",
            "ds_kg    = load_dataset('RenDeHuang/Open-CRC-TCM', 'pharmacology_kg')",
            "```",
            "",
        ]
    )
    (out_root / "README.md").write_text("\n".join(yaml_lines + body_lines), encoding="utf-8")
    (out_root / "LICENSE_DATA.md").write_text(
        (pack_dir / "LICENSE_DATA.md").read_text(encoding="utf-8"), encoding="utf-8"
    )

    sha_entries: list[str] = []
    total_bytes = 0
    for fpath in sorted(out_root.rglob("*")):
        if fpath.is_file() and fpath.name != "SHA256SUMS.txt":
            raw = fpath.read_bytes()
            total_bytes += len(raw)
            sha_entries.append(f"{hashlib.sha256(raw).hexdigest()}  {fpath.relative_to(out_root).as_posix()}")
    (out_root / "SHA256SUMS.txt").write_text("\n".join(sha_entries) + "\n", encoding="utf-8")

    return {
        "export_dir": str(out_root),
        "configs_exported": len(exported_configs),
        "total_rows_across_configs": sum(c["total_rows"] for c in exported_configs),
        "total_bytes": total_bytes,
        "files_hashed": len(sha_entries),
    }


def push_export_to_hf_hub(export_dir: Path, repo_id: str = "RenDeHuang/Open-CRC-TCM") -> None:
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("Set $HF_TOKEN with write access before running --push-to-hub.")
    from huggingface_hub import HfApi  # type: ignore

    api = HfApi(token=token)
    api.create_repo(repo_id=repo_id, repo_type="dataset", exist_ok=True)
    api.upload_folder(folder_path=str(export_dir), repo_id=repo_id, repo_type="dataset")


def main() -> None:
    ap = argparse.ArgumentParser(description="Export Open-CRC-TCM multi-config HuggingFace dataset bundle")
    ap.add_argument("--output-dir", type=Path, default=ROOT / "data_lake" / "hf_export" / "Open-CRC-TCM")
    ap.add_argument("--pharma-lake", type=Path, default=ROOT / "data_lake" / "pharmacology_microbiome")
    ap.add_argument("--jsonl-only", action="store_true", help="Force JSONL output even if pyarrow is installed")
    ap.add_argument("--push-to-hub", action="store_true", help="Upload exported bundle to HuggingFace Datasets")
    ap.add_argument("--repo-id", default="RenDeHuang/Open-CRC-TCM")
    args = ap.parse_args()

    summary = export_open_crc_tcm(
        args.output_dir,
        pharma_lake=args.pharma_lake,
        prefer_parquet=not args.jsonl_only,
    )
    if args.push_to_hub:
        push_export_to_hf_hub(args.output_dir, repo_id=args.repo_id)
        summary["pushed_repo_id"] = args.repo_id
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
