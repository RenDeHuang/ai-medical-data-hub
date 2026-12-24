#!/usr/bin/env python3
"""foundry_adapter.py — Deterministic Domain Substrate Adapter for OPL `med-autoscience` (Phase 4 / PR #8).

Generates a machine-verifiable, zero-hallucination Study Evidence Bundle (`medautoscience` domain_id)
for any TCM × Colorectal Cancer research topic by querying the compiled SSOT SQLite engine directly.

Usage:
  python3 interfaces/foundry_adapter.py --topic "奥沙利铂周围神经毒性 OIPN 中药辨证随访智能体" --study-id crc-oipn-01 --json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

SQLITE_PATH = ROOT / "db" / "tcm_ai_hub.sqlite"
PACK_CONTRACT_PATH = ROOT / "contracts" / "med_autoscience_domain_pack.json"


def build_study_evidence_bundle(topic: str, study_id: str = "tcm-crc-study", mirror: str = "cn") -> dict[str, Any]:
    if not SQLITE_PATH.exists():
        raise RuntimeError("Compiled SQLite missing; run `python3 etl/compile_db.py` first.")
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row

    domain_pack = json.loads(PACK_CONTRACT_PATH.read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "hub-manifest.json").read_text(encoding="utf-8"))

    q_low = topic.strip().lower()
    playbooks = [json.loads(r["playbook_json"]) for r in conn.execute("SELECT playbook_json FROM research_playbooks").fetchall()]
    scored: list[tuple[int, list[str], dict[str, Any]]] = []
    for pb in playbooks:
        kws = [kw for kw in pb.get("keywords", []) if kw.lower() in q_low]
        if kws:
            scored.append((len(kws) * 3, kws, pb))
    scored.sort(key=lambda x: x[0], reverse=True)
    chosen = scored[:2] if scored else [(0, [], playbooks[0])]

    rec_ids: list[str] = []
    for _, _, pb in chosen:
        for field in ("primary_datasets_l0", "supporting_datasets_l1_l2", "recommended_models", "recommended_guidelines"):
            for did in pb.get(field, []):
                if did not in rec_ids:
                    rec_ids.append(did)

    active_resources: list[dict[str, Any]] = []
    quarantined_tier_d: list[str] = []
    trap_ids: set[str] = {"TRAP-001", "TRAP-010"}
    for did in rec_ids:
        row = conn.execute("SELECT contract_json FROM catalog WHERE id = ?", (did,)).fetchone()
        if not row:
            continue
        ct = json.loads(row["contract_json"])
        for tid in ct["structure"].get("known_trap_ids", []):
            trap_ids.add(tid)
        if ct["hosting_tier"] == "Tier-D-BrokenOrDemo":
            quarantined_tier_d.append(did)
            continue
        cmd = ct["acquisition"]["download_cmd"]
        if mirror == "global":
            cmd = cmd.replace("HF_ENDPOINT=https://hf-mirror.com ", "")
        active_resources.append(
            {
                "id": ct["id"],
                "name": ct["name"],
                "crc_tier": ct["crc_tier"],
                "resource_pillar": ct["resource_pillar"],
                "hosting_tier": ct["hosting_tier"],
                "materialized_in_repo": ct["inventory"]["materialized_in_repo"],
                "license": ct["acquisition"]["license"],
                "download_cmd": cmd,
                "dictionary_ref": ct["structure"].get("dictionary_ref"),
                "limitations": ct["inventory"].get("limitations", ""),
            }
        )

    # Topic-relevant traps
    if any(k in q_low for k in ("oipn", "奥沙利铂", "熏洗", "外治", "附子", "细辛", "处方")):
        trap_ids.add("TRAP-013")
    if any(k in q_low for k in ("菌群", "microbio", "fusobacterium", "具核梭杆菌", "akkermansia", "丁酸")):
        trap_ids.add("TRAP-014")

    traps = []
    for tid in sorted(trap_ids):
        tr = conn.execute("SELECT trap_json FROM known_traps WHERE trap_id = ?", (tid,)).fetchone()
        if tr:
            traps.append(json.loads(tr["trap_json"]))

    # Live empirical baseline queries directly from materialized L0 SQLite tables
    top_syndromes = [
        dict(r)
        for r in conn.execute(
            "SELECT norm_syndrome, COUNT(*) AS cases FROM crc_clinical_cases GROUP BY norm_syndrome ORDER BY cases DESC LIMIT 6"
        ).fetchall()
    ]
    guideline_anchors = [
        dict(r)
        for r in conn.execute(
            "SELECT anchor_id, anchor_category, stage_or_phase, molecular_or_ctcae_tag, tcm_syndromes_csv, classical_formulas_csv FROM crc_guideline_anchors"
        ).fetchall()
    ]
    table_counts = {
        t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        for t in (
            "crc_clinical_cases", "crc_master_cases", "crc_dialogues_sft",
            "crc_classics_rag", "crc_exam_bench", "crc_pharmacology_kg",
            "crc_microbiome_kg", "crc_guideline_anchors", "crc_literature",
            "crc_if10_questions",
        )
    }
    conn.close()

    bundle = {
        "schema_version": "medautoscience.specialty_evidence_bundle.v1",
        "domain_id": domain_pack["domain_id"],
        "item_id": f"medautoscience:study:{study_id}",
        "substrate_pack": {
            "pack_id": domain_pack["pack_id"],
            "hub_version": manifest["version"],
            "runtime_bindings": domain_pack["runtime_bindings"],
            "mandatory_guardrails": domain_pack["mandatory_guardrails"],
        },
        "study_topic": topic,
        "matched_playbooks": [
            {
                "id": pb["id"],
                "title_zh": pb["title_zh"],
                "matched_keywords": kws,
                "join_keys": pb["join_keys"],
                "standard_methods": pb["standard_methods"],
                "deliverables": pb["deliverables"],
            }
            for _, kws, pb in chosen
        ],
        "live_l0_sqlite_baseline": {
            "materialized_table_counts": table_counts,
            "top_crc_inpatient_syndromes": top_syndromes,
            "guideline_and_biomarker_anchors": guideline_anchors,
        },
        "curated_resources": active_resources,
        "quarantined_tier_d_excluded": quarantined_tier_d,
        "enforced_traps": traps,
    }
    digest = hashlib.sha256(json.dumps(bundle, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
    bundle["bundle_sha256"] = digest
    return bundle


def main() -> None:
    ap = argparse.ArgumentParser(description="Export deterministic Study Evidence Bundle for OPL med-autoscience")
    ap.add_argument("--topic", required=True, help="TCM x CRC research topic or hypothesis")
    ap.add_argument("--study-id", default="crc-tcm-001", help="med-autoscience study identifier")
    ap.add_argument("--mirror", choices=["cn", "global"], default="cn")
    ap.add_argument("--output", type=Path, help="Optional JSON output file")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    bundle = build_study_evidence_bundle(args.topic, study_id=args.study_id, mirror=args.mirror)
    rendered = json.dumps(bundle, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
