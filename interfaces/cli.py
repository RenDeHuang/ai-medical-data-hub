#!/usr/bin/env python3
"""cli.py — v3.0 AI-First CLI for TCM-CRC AI Data Hub (backed by db/tcm_ai_hub.sqlite).

Answers the 5 core AI research questions deterministically with --json:
  1. Where to download?       -> download-plan <id_or_playbook> --mirror cn|global
  2. What data exists?        -> stats / search / describe <id>
  3. What is it useful for?   -> describe <id> / playbooks / match-topic "<question>"
  4. What is its structure?   -> schema <dictionary_or_dataset_id>
  5. How to analyze a topic?  -> match-topic "<question>" + sql "<SELECT ...>"
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQLITE_PATH = ROOT / "db" / "tcm_ai_hub.sqlite"


def get_conn() -> sqlite3.Connection:
    if not SQLITE_PATH.exists():
        sys.exit(f"Database missing: {SQLITE_PATH}. Run: python3 etl/compile_db.py")
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _print_json(obj: object) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def _get_hub_version() -> str:
    mp = ROOT / "hub-manifest.json"
    if mp.is_file():
        return str(json.loads(mp.read_text(encoding="utf-8")).get("version") or "3.3.0")
    return "3.3.0"


def cmd_stats(args: argparse.Namespace) -> None:
    conn = get_conn()
    hub_ver = _get_hub_version()
    summary = {
        "hub_version": hub_ver,
        "total_verified_resources": conn.execute("SELECT COUNT(*) FROM catalog").fetchone()[0],
        "by_crc_tier": dict(conn.execute("SELECT crc_tier, COUNT(*) FROM catalog GROUP BY crc_tier ORDER BY crc_tier").fetchall()),
        "by_resource_pillar": dict(conn.execute("SELECT resource_pillar, COUNT(*) FROM catalog GROUP BY resource_pillar ORDER BY COUNT(*) DESC").fetchall()),
        "by_hosting_tier": dict(conn.execute("SELECT hosting_tier, COUNT(*) FROM catalog GROUP BY hosting_tier ORDER BY hosting_tier").fetchall()),
        "by_domain": dict(conn.execute("SELECT domain, COUNT(*) FROM catalog GROUP BY domain ORDER BY COUNT(*) DESC").fetchall()),
        "governance_assets": {
            "data_dictionaries": conn.execute("SELECT COUNT(*) FROM data_dictionaries").fetchone()[0],
            "research_playbooks": conn.execute("SELECT COUNT(*) FROM research_playbooks").fetchone()[0],
            "known_traps": conn.execute("SELECT COUNT(*) FROM known_traps").fetchone()[0],
        },
        "materialized_builtin_tables": {
            "crc_clinical_cases": conn.execute("SELECT COUNT(*) FROM crc_clinical_cases").fetchone()[0],
            "crc_master_cases": conn.execute("SELECT COUNT(*) FROM crc_master_cases").fetchone()[0],
            "crc_dialogues_sft": conn.execute("SELECT COUNT(*) FROM crc_dialogues_sft").fetchone()[0],
            "crc_classics_rag": conn.execute("SELECT COUNT(*) FROM crc_classics_rag").fetchone()[0],
            "crc_exam_bench": conn.execute("SELECT COUNT(*) FROM crc_exam_bench").fetchone()[0],
            "crc_literature": conn.execute("SELECT COUNT(*) FROM crc_literature").fetchone()[0],
            "crc_if10_questions": conn.execute("SELECT COUNT(*) FROM crc_if10_questions").fetchone()[0],
            "syndromes": conn.execute("SELECT COUNT(*) FROM syndromes").fetchone()[0],
            "symptom_mappings": conn.execute("SELECT COUNT(*) FROM symptom_mappings").fetchone()[0],
            "ctcae_grades": conn.execute("SELECT COUNT(*) FROM ctcae_grades").fetchone()[0],
            "tcm_oncology_endpoints": conn.execute("SELECT COUNT(*) FROM tcm_oncology_endpoints").fetchone()[0],
            "crc_pharmacology_bridges": conn.execute("SELECT COUNT(*) FROM crc_pharmacology_bridges").fetchone()[0],
            "crc_pharmacology_kg": conn.execute("SELECT COUNT(*) FROM crc_pharmacology_kg").fetchone()[0],
            "crc_microbiome_kg": conn.execute("SELECT COUNT(*) FROM crc_microbiome_kg").fetchone()[0],
            "crc_guideline_anchors": conn.execute("SELECT COUNT(*) FROM crc_guideline_anchors").fetchone()[0],
            "tcm_safety_interactions": conn.execute("SELECT COUNT(*) FROM tcm_safety_interactions").fetchone()[0],
            "crc_master_rule_cards": conn.execute("SELECT COUNT(*) FROM crc_master_rule_cards").fetchone()[0],
            "nci_pro_ctcae_zh_cn": conn.execute("SELECT COUNT(*) FROM nci_pro_ctcae_zh_cn").fetchone()[0],
            "nci_ctcae_v5_v6_full": conn.execute("SELECT COUNT(*) FROM nci_ctcae_v5_v6_full").fetchone()[0],
            "tcm_rx_safety_repair_rules": conn.execute("SELECT COUNT(*) FROM tcm_rx_safety_repair_rules").fetchone()[0],
            "classical_formulas_174": conn.execute("SELECT COUNT(*) FROM classical_formulas_174").fetchone()[0],
            "who_icd11_tm1_oncology": conn.execute("SELECT COUNT(*) FROM who_icd11_tm1_oncology").fetchone()[0],
            "oncology_drug_safety_pgx": conn.execute("SELECT COUNT(*) FROM oncology_drug_safety_pgx").fetchone()[0],
            "crc_clinical_evidence_anchors": conn.execute("SELECT COUNT(*) FROM crc_clinical_evidence_anchors").fetchone()[0],
        },
    }
    if args.json:
        _print_json(summary)
        return
    print(f"=== TCM-CRC AI Data Hub (v{hub_ver}) — Live Database Stats ===")
    print(f"Total Verified Resources : {summary['total_verified_resources']}")
    print("CRC Tiers                :", json.dumps(summary["by_crc_tier"], ensure_ascii=False))
    print("Resource Pillars         :", json.dumps(summary["by_resource_pillar"], ensure_ascii=False))
    print("Hosting Tiers            :", json.dumps(summary["by_hosting_tier"], ensure_ascii=False))
    print("Governance Assets        :", json.dumps(summary["governance_assets"], ensure_ascii=False))
    print("Materialized Tables      :", json.dumps(summary["materialized_builtin_tables"], ensure_ascii=False))


def cmd_search(args: argparse.Namespace) -> None:
    conn = get_conn()
    clauses, params = ["1=1"], []
    if args.tier:
        tier_map = {"L0": "L0-CRC-Core", "L1": "L1-CRC-Adjacent", "L2": "L2-TCM-Foundation"}
        clauses.append("crc_tier = ?")
        params.append(tier_map.get(args.tier, args.tier))
    if args.pillar:
        clauses.append("resource_pillar = ?")
        params.append(args.pillar)
    if args.task:
        clauses.append("(',' || ai_tasks_csv || ',') LIKE ?")
        params.append(f"%,{args.task},%")
    if args.type:
        clauses.append("data_type = ?")
        params.append(args.type)
    if args.domain:
        clauses.append("domain = ?")
        params.append(args.domain)
    if args.hosting:
        clauses.append("hosting_tier = ?")
        params.append(args.hosting)
    if args.keyword:
        kw = f"%{args.keyword}%"
        clauses.append("(id LIKE ? OR name LIKE ? OR scale LIKE ? OR notes LIKE ? OR domain LIKE ? OR research_tracks_csv LIKE ?)")
        params.extend([kw] * 6)

    sql = (
        "SELECT id, name, crc_tier, resource_pillar, domain, data_type, ai_tasks_csv, "
        "hosting_tier, quality_badge, materialized_in_repo, acquisition_method, primary_url, "
        "download_cmd, scale, access, license, notes "
        f"FROM catalog WHERE {' AND '.join(clauses)} "
        "ORDER BY crc_tier, hosting_tier, name LIMIT ?"
    )
    params.append(args.limit)
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    if args.json:
        _print_json(rows)
        return
    print(f"Matched {len(rows)} resource(s):")
    for r in rows:
        print(f"- [{r['crc_tier']} | {r['quality_badge']}] {r['name']} (`{r['id']}`)")
        print(f"    Pillar: {r['resource_pillar']} | Domain: {r['domain']} | Tasks: {r['ai_tasks_csv']}")
        print(f"    Scale : {r['scale']}")
        print(f"    URL   : {r['primary_url']} ({r['acquisition_method']})")


def cmd_describe(args: argparse.Namespace) -> None:
    conn = get_conn()
    row = conn.execute("SELECT contract_json FROM catalog WHERE id = ?", (args.id,)).fetchone()
    if not row:
        sys.exit(f"Dataset/resource not found: {args.id}")
    contract = json.loads(row["contract_json"])
    dicts = [
        json.loads(r["dictionary_json"])
        for r in conn.execute("SELECT dictionary_json FROM data_dictionaries WHERE dataset_id = ?", (args.id,)).fetchall()
    ]
    trap_ids = contract.get("structure", {}).get("known_trap_ids", [])
    traps = []
    for tid in trap_ids:
        tr = conn.execute("SELECT trap_json FROM known_traps WHERE trap_id = ?", (tid,)).fetchone()
        if tr:
            traps.append(json.loads(tr["trap_json"]))

    payload = {
        "contract": contract,
        "linked_data_dictionaries": [
            {
                "dictionary_id": d["dictionary_id"],
                "title": d["title"],
                "file_path": d["file_path"],
                "sqlite_table": d.get("sqlite_table"),
                "row_count": d["row_count"],
                "fields": [f["name"] for f in d["fields"]],
            }
            for d in dicts
        ],
        "known_traps": traps,
    }
    if args.json:
        _print_json(payload)
        return
    c = contract
    print(f"=== {c['name']} ({c['id']}) ===")
    print(f"Tier: {c['crc_tier']} | Pillar: {c['resource_pillar']} | Domain: {c['domain']} | Status: {c['quality_badge']}")
    print(f"[1. Acquisition] method={c['acquisition']['method']} | auth={c['acquisition']['auth_required']} | license={c['acquisition']['license']}")
    print(f"    URL: {c['acquisition']['primary_url']}")
    print(f"    CMD: {c['acquisition']['download_cmd']}")
    if c["acquisition"].get("crc_extraction_rule"):
        print(f"    CRC Rule: {c['acquisition']['crc_extraction_rule']}")
    print(f"[2. Inventory] materialized={c['inventory']['materialized_in_repo']} | scale={c['inventory']['scale_summary']}")
    print(f"[3. Research Utility] tasks={c['research_utility']['ai_tasks']} | tracks={c['research_utility']['crc_research_tracks']}")
    print(f"[4. Structure] format={c['structure']['format']} | schema={c['structure']['schema_ref']} | join_keys={c['structure']['join_keys']}")
    if dicts:
        print(f"    Linked Data Dictionaries ({len(dicts)}): {[d['dictionary_id'] for d in dicts]}")
    if traps:
        print(f"    ⚠️ Known Traps: {[t['trap_id'] + ': ' + t['title'] for t in traps]}")


def cmd_schema(args: argparse.Namespace) -> None:
    conn = get_conn()
    if not args.target:
        rows = [
            dict(r)
            for r in conn.execute(
                "SELECT dictionary_id, dataset_id, title, file_path, sqlite_table, format, row_count, license FROM data_dictionaries ORDER BY dictionary_id"
            ).fetchall()
        ]
        _print_json(rows) if args.json else print("\n".join(f"- {r['dictionary_id']} ({r['row_count']} rows) -> {r['file_path']}" for r in rows))
        return

    row = conn.execute(
        "SELECT dictionary_json FROM data_dictionaries WHERE dictionary_id = ? OR sqlite_table = ?",
        (args.target, args.target),
    ).fetchone()
    if row:
        d = json.loads(row["dictionary_json"])
        _print_json(d) if args.json else print(json.dumps(d, ensure_ascii=False, indent=2))
        return

    # Fallback: check if target is a catalog dataset_id
    ds_dicts = [
        json.loads(r["dictionary_json"])
        for r in conn.execute("SELECT dictionary_json FROM data_dictionaries WHERE dataset_id = ?", (args.target,)).fetchall()
    ]
    if ds_dicts:
        _print_json({"dataset_id": args.target, "dictionaries": ds_dicts})
        return

    cat_row = conn.execute("SELECT contract_json FROM catalog WHERE id = ?", (args.target,)).fetchone()
    if cat_row:
        c = json.loads(cat_row["contract_json"])
        schema_path = ROOT / c["structure"]["schema_ref"]
        out = {
            "dataset_id": args.target,
            "note": "External dataset without materialized local table; returning target normalized schema contract and join_keys.",
            "structure": c["structure"],
            "target_schema": json.loads(schema_path.read_text(encoding="utf-8")) if schema_path.exists() else None,
        }
        _print_json(out)
        return

    sys.exit(f"No data dictionary or dataset found for: {args.target}")


def _build_download_item(contract: dict, mirror: str) -> dict:
    acq = contract["acquisition"]
    cmd = acq["download_cmd"]
    if mirror == "global" and "HF_ENDPOINT=https://hf-mirror.com " in cmd:
        cmd = cmd.replace("HF_ENDPOINT=https://hf-mirror.com ", "")
    return {
        "id": contract["id"],
        "name": contract["name"],
        "crc_tier": contract["crc_tier"],
        "hosting_tier": contract["hosting_tier"],
        "method": acq["method"],
        "primary_url": acq["primary_url"],
        "mirror_url": acq.get("mirror_url"),
        "download_cmd": cmd,
        "auth_required": acq["auth_required"],
        "size_tier": acq.get("size_tier"),
        "license": acq["license"],
        "crc_extraction_rule": acq.get("crc_extraction_rule"),
    }


def cmd_download_plan(args: argparse.Namespace) -> None:
    conn = get_conn()
    # Check if target is a playbook ID first
    pb_row = conn.execute("SELECT playbook_json FROM research_playbooks WHERE id = ?", (args.target,)).fetchone()
    if pb_row:
        pb = json.loads(pb_row["playbook_json"])
        all_ids = (
            pb.get("primary_datasets_l0", [])
            + pb.get("supporting_datasets_l1_l2", [])
            + pb.get("recommended_models", [])
            + pb.get("recommended_guidelines", [])
        )
        seen = []
        for did in all_ids:
            if did not in seen:
                seen.append(did)
        items = []
        for did in seen:
            r = conn.execute("SELECT contract_json FROM catalog WHERE id = ?", (did,)).fetchone()
            if r:
                ct_obj = json.loads(r["contract_json"])
                if ct_obj["hosting_tier"] != "Tier-D-BrokenOrDemo":
                    items.append(_build_download_item(ct_obj, args.mirror))
        out = {"playbook_id": pb["id"], "title": pb["title_zh"], "mirror": args.mirror, "resources": items}
        _print_json(out) if args.json else print(json.dumps(out, ensure_ascii=False, indent=2))
        return

    row = conn.execute("SELECT contract_json FROM catalog WHERE id = ?", (args.target,)).fetchone()
    if not row:
        sys.exit(f"Neither dataset ID nor playbook ID found: {args.target}")
    item = _build_download_item(json.loads(row["contract_json"]), args.mirror)
    _print_json(item) if args.json else print(json.dumps(item, ensure_ascii=False, indent=2))


def cmd_playbooks(args: argparse.Namespace) -> None:
    conn = get_conn()
    rows = [json.loads(r["playbook_json"]) for r in conn.execute("SELECT playbook_json FROM research_playbooks ORDER BY id").fetchall()]
    if args.json:
        _print_json(rows)
        return
    for pb in rows:
        print(f"- `{pb['id']}`: {pb['title_zh']}")
        print(f"    L0 Primary: {pb['primary_datasets_l0']} | Models: {pb['recommended_models']}")


def cmd_traps(args: argparse.Namespace) -> None:
    conn = get_conn()
    rows = [json.loads(r["trap_json"]) for r in conn.execute("SELECT trap_json FROM known_traps ORDER BY trap_id").fetchall()]
    if args.dataset:
        rows = [t for t in rows if args.dataset in t.get("dataset_ids", [])]
    if args.json:
        _print_json(rows)
        return
    for t in rows:
        print(f"- [{t['severity'].upper()}] {t['trap_id']} ({', '.join(t['dataset_ids'])}): {t['title']}")
        print(f"    Mitigation: {t['mitigation']}")



def _collect_live_l0_evidence(conn: sqlite3.Connection) -> dict[str, int]:
    """Returns live materialized row counts across built-in core tables for zero-hallucination topic grounding."""
    tables = [
        "crc_clinical_cases", "crc_master_cases", "crc_dialogues_sft",
        "crc_classics_rag", "crc_exam_bench", "crc_pharmacology_kg",
        "crc_microbiome_kg", "crc_guideline_anchors", "tcm_safety_interactions",
        "crc_master_rule_cards", "nci_pro_ctcae_zh_cn", "nci_ctcae_v5_v6_full",
        "tcm_rx_safety_repair_rules", "classical_formulas_174",
        "who_icd11_tm1_oncology", "oncology_drug_safety_pgx",
        "crc_clinical_evidence_anchors", "crc_literature",
        "crc_if10_questions", "syndromes", "symptom_mappings",
        "ctcae_grades", "tcm_oncology_endpoints", "crc_pharmacology_bridges",
    ]
    return {t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in tables}


def cmd_match_topic(args: argparse.Namespace) -> None:
    conn = get_conn()
    query = args.query.strip()
    q_low = query.lower()
    playbooks = [json.loads(r["playbook_json"]) for r in conn.execute("SELECT playbook_json FROM research_playbooks").fetchall()]

    generic_stops = {"结直肠癌", "肠癌", "大肠癌", "中医", "中药", "中西医", "crc", "tcm", "ai"}
    scored = []
    for pb in playbooks:
        score = 0
        matched_kws = []
        for kw in pb.get("keywords", []):
            if kw.lower() in q_low:
                score += 3
                matched_kws.append(kw)
        for token in [t for t in q_low.replace("，", " ").replace("、", " ").split() if len(t) >= 2 and t not in generic_stops]:
            if token in pb["title_zh"].lower() or token in pb["title_en"].lower():
                score += 2
        if score > 0:
            scored.append((score, matched_kws, pb))
    scored.sort(key=lambda x: x[0], reverse=True)
    if scored:
        top_score = scored[0][0]
        top_pbs = [x for x in scored[:2] if x[0] >= max(3, top_score * 0.4)]
    else:
        top_pbs = [(0, [], playbooks[0])]

    rec_ids: list[str] = []
    trap_ids: set[str] = set()
    for _, _, pb in top_pbs:
        for k in ("primary_datasets_l0", "supporting_datasets_l1_l2", "recommended_models", "recommended_guidelines"):
            for did in pb.get(k, []):
                if did not in rec_ids:
                    rec_ids.append(did)

    resources = []
    skipped_tier_d = []
    for did in rec_ids:
        r = conn.execute("SELECT contract_json FROM catalog WHERE id = ?", (did,)).fetchone()
        if r:
            c = json.loads(r["contract_json"])
            for tid in c["structure"].get("known_trap_ids", []):
                trap_ids.add(tid)
            if c["hosting_tier"] == "Tier-D-BrokenOrDemo":
                skipped_tier_d.append(c["id"])
                continue
            resources.append({
                "id": c["id"],
                "name": c["name"],
                "crc_tier": c["crc_tier"],
                "resource_pillar": c["resource_pillar"],
                "hosting_tier": c["hosting_tier"],
                "method": c["acquisition"]["method"],
                "primary_url": c["acquisition"]["primary_url"],
                "download_cmd": c["acquisition"]["download_cmd"],
                "license": c["acquisition"]["license"],
                "dictionary_ref": c["structure"].get("dictionary_ref"),
            })

    traps = []
    for tid in sorted(trap_ids):
        tr = conn.execute("SELECT trap_json FROM known_traps WHERE trap_id = ?", (tid,)).fetchone()
        if tr:
            traps.append(json.loads(tr["trap_json"]))

    out = {
        "query": query,
        "sop_reference": "docs/sops/SOP-02_CRC_TOPIC_ANALYSIS.md",
        "matched_playbooks": [
            {
                "id": pb["id"],
                "title_zh": pb["title_zh"],
                "score": sc,
                "matched_keywords": kws,
                "join_keys": pb["join_keys"],
                "standard_methods": pb["standard_methods"],
                "key_gaps_and_warnings": pb["key_gaps_and_warnings"],
                "deliverables": pb["deliverables"],
            }
            for sc, kws, pb in top_pbs
        ],
        "live_l0_materialized_inventory": _collect_live_l0_evidence(conn),
        "recommended_resources": resources,
        "quarantined_tier_d_excluded": skipped_tier_d,
        "applicable_traps": traps,
        "next_commands": [
            f"python3 interfaces/cli.py download-plan {top_pbs[0][2]['id']} --mirror cn --json",
            "python3 interfaces/cli.py schema --json",
        ],
    }
    _print_json(out) if args.json else print(json.dumps(out, ensure_ascii=False, indent=2))


def cmd_sql(args: argparse.Namespace) -> None:
    if not args.query.strip().upper().startswith("SELECT"):
        sys.exit("Only read-only SELECT queries are permitted via CLI.")
    conn = get_conn()
    rows = [dict(r) for r in conn.execute(args.query).fetchall()]
    _print_json(rows)




def _extract_hf_repo_id(url: str) -> str | None:
    parsed = urllib.parse.urlparse(url)
    parts = [p for p in parsed.path.strip("/").split("/") if p]
    if len(parts) >= 3 and parts[0] == "datasets":
        return f"{parts[1]}/{parts[2]}"
    return None


def _resolve_hf_endpoint_host(mirror: str) -> tuple[str, str]:
    manifest = json.loads((ROOT / "hub-manifest.json").read_text(encoding="utf-8"))
    ep_url = (
        manifest["storage_endpoints"]["tier_b_hf_mirror"]
        if mirror == "cn"
        else manifest["storage_endpoints"]["tier_b_hf_planned"]
    )
    p = urllib.parse.urlparse(ep_url)
    return p.scheme, p.netloc


def cmd_pull_cloud(args: argparse.Namespace) -> None:
    """Inspects or downloads a HuggingFace dataset via domestic hf-mirror.com or global HF Hub."""
    conn = get_conn()
    manifest = json.loads((ROOT / "hub-manifest.json").read_text(encoding="utf-8"))

    if args.target in ("open-crc-tcm", "huangrende/Open-CRC-TCM"):
        repo_id = "huangrende/Open-CRC-TCM"
        license_str = "Layered Open Academic (see LICENSE_DATA.md)"
    else:
        row = conn.execute("SELECT contract_json FROM catalog WHERE id = ?", (args.target,)).fetchone()
        if not row:
            repo_id = args.target if "/" in args.target else None
            license_str = "unknown"
        else:
            contract = json.loads(row["contract_json"])
            license_str = contract["acquisition"]["license"]
            repo_id = _extract_hf_repo_id(contract["acquisition"]["primary_url"]) or _extract_hf_repo_id(
                contract["acquisition"].get("mirror_url") or ""
            )
        if not repo_id:
            sys.exit(f"Resource '{args.target}' does not map to a HuggingFace datasets/<org>/<repo> endpoint.")

    scheme, host = _resolve_hf_endpoint_host(args.mirror)
    api_url = urllib.parse.urlunparse((scheme, host, f"/api/datasets/{repo_id}", "", "", ""))
    req = urllib.request.Request(api_url, headers={"User-Agent": "TCM-CRC-AI-Hub-CLI/3.2"})
    try:
        with urllib.request.build_opener(type("_R308", (urllib.request.HTTPRedirectHandler,), {"http_error_308": lambda self, req, fp, code, msg, hdrs: self.http_error_307(req, fp, 307, msg, hdrs)})).open(req, timeout=15) as resp:
            meta = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as he:
        out = {
            "target": args.target,
            "hf_repo_id": repo_id,
            "mirror": args.mirror,
            "endpoint_host": host,
            "reachable": False,
            "http_status": he.code,
            "note": "Remote HF repo not yet published or gated; run `python3 etl/export_hf_dataset.py` locally.",
        }
        _print_json(out)
        return

    siblings = meta.get("siblings") or []
    files_info = [
        {"rfilename": s.get("rfilename")}
        for s in siblings
        if isinstance(s, dict) and s.get("rfilename")
    ]
    downloaded: list[dict[str, object]] = []
    if args.download_file:
        dest_dir = Path(args.dest) if args.dest else (ROOT / "data_lake" / "cloud_pulls" / repo_id.replace("/", "__"))
        dest_dir.mkdir(parents=True, exist_ok=True)
        dl_url = urllib.parse.urlunparse(
            (scheme, host, f"/datasets/{repo_id}/resolve/main/{urllib.parse.quote(args.download_file)}", "", "", "")
        )
        dl_req = urllib.request.Request(dl_url, headers={"User-Agent": "TCM-CRC-AI-Hub-CLI/3.2"})
        if args.max_bytes and args.max_bytes > 0:
            dl_req.add_header("Range", f"bytes=0-{args.max_bytes - 1}")
        with urllib.request.build_opener(type("_R308", (urllib.request.HTTPRedirectHandler,), {"http_error_308": lambda self, req, fp, code, msg, hdrs: self.http_error_307(req, fp, 307, msg, hdrs)})).open(dl_req, timeout=25) as dresp:
            data = dresp.read()
        out_f = dest_dir / Path(args.download_file).name
        out_f.write_bytes(data)
        downloaded.append(
            {
                "file": args.download_file,
                "saved_bytes": len(data),
                "sha256_prefix": hashlib.sha256(data).hexdigest()[:16],
            }
        )

    payload = {
        "target": args.target,
        "hf_repo_id": repo_id,
        "mirror": args.mirror,
        "endpoint_host": host,
        "reachable": True,
        "sha_commit": meta.get("sha"),
        "license": license_str,
        "total_remote_files": len(files_info),
        "sample_files": [f["rfilename"] for f in files_info[:15]],
        "downloaded": downloaded,
    }
    _print_json(payload)


def cmd_verify(_: argparse.Namespace) -> None:
    conn = get_conn()
    cat_cnt = conn.execute("SELECT COUNT(*) FROM catalog").fetchone()[0]
    crc_cnt = conn.execute("SELECT COUNT(*) FROM crc_clinical_cases").fetchone()[0]
    dict_cnt = conn.execute("SELECT COUNT(*) FROM data_dictionaries").fetchone()[0]
    pb_cnt = conn.execute("SELECT COUNT(*) FROM research_playbooks").fetchone()[0]
    print(f"[PASS] SQLite v3.0 online: {cat_cnt} resources, {dict_cnt} L0 dictionaries, {pb_cnt} playbooks, {crc_cnt} CRC cases.")
    for manifest in sorted((ROOT / "db" / "packs").glob("*/MANIFEST.sha256")):
        pack_dir = manifest.parent
        lines = [ln.strip() for ln in manifest.read_text(encoding="utf-8").splitlines() if ln.strip()]
        for ln in lines:
            expected, rel = ln.split("  ", 1)
            actual = hashlib.sha256((pack_dir / rel).read_bytes()).hexdigest()
            if actual != expected:
                sys.exit(f"[FAIL] Checksum mismatch: {pack_dir.name}/{rel}")
        print(f"[PASS] Pack '{pack_dir.name}': {len(lines)}/{len(lines)} files verified against MANIFEST.sha256.")


def main() -> None:
    ap = argparse.ArgumentParser(description="TCM-CRC AI Data Hub v3.0 Unified CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_st = sub.add_parser("stats", help="Live database counts by tier, pillar, domain, and built-in tables")
    p_st.add_argument("--json", action="store_true")
    p_st.set_defaults(func=cmd_stats)

    p_se = sub.add_parser("search", help="Filter resources by CRC tier, pillar, AI task, domain, or keyword")
    p_se.add_argument("--tier", help="L0 | L1 | L2 (or full enum L0-CRC-Core / L1-CRC-Adjacent / L2-TCM-Foundation)")
    p_se.add_argument("--pillar", help="clinical-datasets | training-and-models | classics-and-knowledge | guidelines-and-standards | exams-and-benchmarks | pharmacology-and-omics")
    p_se.add_argument("--task", help="CPT | SFT | Model-Backbone | RAG-KG | Agent-EHR | Guideline-Anchor | VLM | Eval")
    p_se.add_argument("--type", help="data_type filter")
    p_se.add_argument("--domain", help="domain filter")
    p_se.add_argument("--hosting", help="Tier-A-InRepo | Tier-B-OpenDownload | Tier-C-WebOrDUA | Tier-D-BrokenOrDemo")
    p_se.add_argument("--keyword", help="keyword filter")
    p_se.add_argument("--limit", type=int, default=30)
    p_se.add_argument("--json", action="store_true")
    p_se.set_defaults(func=cmd_search)

    p_de = sub.add_parser("describe", help="Show full 4-part AI contract (acquisition, inventory, utility, structure) + traps")
    p_de.add_argument("id", help="Resource ID from catalog")
    p_de.add_argument("--json", action="store_true")
    p_de.set_defaults(func=cmd_describe)

    p_sc = sub.add_parser("schema", help="Inspect exact columns, types, join keys, and sample row for a table or dataset")
    p_sc.add_argument("target", nargs="?", help="Dictionary ID, SQLite table name, or dataset ID (omit to list all)")
    p_sc.add_argument("--json", action="store_true")
    p_sc.set_defaults(func=cmd_schema)

    p_dl = sub.add_parser("download-plan", help="Get concrete download commands, mirrors, auth, license, and CRC filter rules")
    p_dl.add_argument("target", help="Resource ID or Playbook ID")
    p_dl.add_argument("--mirror", choices=["cn", "global"], default="cn")
    p_dl.add_argument("--json", action="store_true")
    p_dl.set_defaults(func=cmd_download_plan)

    p_mt = sub.add_parser("match-topic", help="SOP-02 topic-to-data router: match a CRC TCM research question to playbooks, datasets, models, guidelines, and traps")
    p_mt.add_argument("query", help="Research topic or clinical question in Chinese or English")
    p_mt.add_argument("--json", action="store_true")
    p_mt.set_defaults(func=cmd_match_topic)

    p_pb = sub.add_parser("playbooks", help="List all TCM-CRC research playbooks")
    p_pb.add_argument("--json", action="store_true")
    p_pb.set_defaults(func=cmd_playbooks)

    p_tr = sub.add_parser("traps", help="List verified fake-open, dirty-schema, and leakage traps")
    p_tr.add_argument("--dataset", help="Filter traps affecting a specific dataset ID")
    p_tr.add_argument("--json", action="store_true")
    p_tr.set_defaults(func=cmd_traps)

    p_sq = sub.add_parser("sql", help="Read-only SELECT query against db/tcm_ai_hub.sqlite")
    p_sq.add_argument("query")
    p_sq.set_defaults(func=cmd_sql)

    p_pc = sub.add_parser("pull-cloud", help="Probe or pull HuggingFace datasets via cn (hf-mirror.com) or global endpoint")
    p_pc.add_argument("target", help="Catalog dataset ID (e.g., techtcm-tcmqa), open-crc-tcm, or <org>/<repo>")
    p_pc.add_argument("--mirror", choices=["cn", "global"], default="cn")
    p_pc.add_argument("--download-file", help="Optional relative file in the HF dataset repo to pull")
    p_pc.add_argument("--max-bytes", type=int, default=0, help="Optional byte range cap for smoke-test pulling")
    p_pc.add_argument("--dest", help="Destination folder inside data_lake/")
    p_pc.add_argument("--json", action="store_true")
    p_pc.set_defaults(func=cmd_pull_cloud)

    p_ve = sub.add_parser("verify", help="Verify SQLite integrity and pack SHA-256 manifests")
    p_ve.set_defaults(func=cmd_verify)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
