#!/usr/bin/env python3
"""cli.py — Unified AI & Human Query CLI for ai-medical-data-hub (backed by db/tcm_ai_hub.sqlite)."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQLITE_PATH = ROOT / "db" / "tcm_ai_hub.sqlite"


def get_conn() -> sqlite3.Connection:
    if not SQLITE_PATH.exists():
        sys.exit(f"Database missing: {SQLITE_PATH}. Run: python3 etl/compile_db.py")
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def cmd_stats(args: argparse.Namespace) -> None:
    conn = get_conn()
    summary = {
        "catalog_by_system": dict(conn.execute("SELECT medical_system, COUNT(*) FROM catalog GROUP BY medical_system").fetchall()),
        "tcm_by_data_type": dict(conn.execute("SELECT data_type, COUNT(*) FROM catalog WHERE medical_system='tcm' GROUP BY data_type ORDER BY COUNT(*) DESC").fetchall()),
        "all_by_data_type": dict(conn.execute("SELECT data_type, COUNT(*) FROM catalog GROUP BY data_type ORDER BY COUNT(*) DESC").fetchall()),
        "tcm_by_tier": dict(conn.execute("SELECT hosting_tier, COUNT(*) FROM catalog WHERE medical_system='tcm' GROUP BY hosting_tier ORDER BY hosting_tier").fetchall()),
        "builtin_tables": {
            "syndromes_kb": conn.execute("SELECT COUNT(*) FROM syndromes").fetchone()[0],
            "symptom_mappings_gbt": conn.execute("SELECT COUNT(*) FROM symptom_mappings").fetchone()[0],
            "ctcae_v5_grades": conn.execute("SELECT COUNT(*) FROM ctcae_grades").fetchone()[0],
            "crc_inpatient_cases": conn.execute("SELECT COUNT(*) FROM crc_clinical_cases").fetchone()[0],
            "crc_pubmed_classified": conn.execute("SELECT COUNT(*) FROM crc_literature").fetchone()[0],
        },
    }
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return
    print("=== AI Medical & TCM Data Hub — Live SQLite Database Stats ===")
    print(f"Catalog Sources : TCM = {summary['catalog_by_system'].get('tcm', 0)} | Western = {summary['catalog_by_system'].get('western', 0)} | Total = {sum(summary['catalog_by_system'].values())}")
    print("Built-in Tables :", json.dumps(summary["builtin_tables"], ensure_ascii=False))
    print("\n[TCM Resources by Data Type]")
    for k, v in summary["tcm_by_data_type"].items():
        print(f"  {k:<34} {v:>4}")
    print("\n[All Resources (TCM + Western) by Data Type]")
    for k, v in summary["all_by_data_type"].items():
        print(f"  {k:<34} {v:>4}")
    print("\n[TCM Resources by Hosting Tier]")
    for k, v in summary["tcm_by_tier"].items():
        print(f"  {k:<24} {v:>4}")


def cmd_search(args: argparse.Namespace) -> None:
    conn = get_conn()
    clauses = ["1=1"]
    params: list[object] = []
    if args.system and args.system != "all":
        clauses.append("medical_system = ?")
        params.append(args.system)
    if args.task:
        clauses.append("(',' || ai_tasks_csv || ',') LIKE ?")
        params.append(f"%,{args.task},%")
    if args.type:
        clauses.append("data_type = ?")
        params.append(args.type)
    if args.domain:
        clauses.append("domain = ?")
        params.append(args.domain)
    if args.keyword:
        kw = f"%{args.keyword}%"
        clauses.append("(name LIKE ? OR scale LIKE ? OR notes LIKE ? OR domain LIKE ?)")
        params.extend([kw, kw, kw, kw])

    sql = f"SELECT * FROM catalog WHERE {' AND '.join(clauses)} ORDER BY hosting_tier, name LIMIT ?"
    params.append(args.limit)
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    print(f"Matched {len(rows)} record(s):")
    for r in rows:
        print(f"- [{r['quality_badge']}] {r['name']} ({r['id']})")
        print(f"    System: {r['medical_system']} | Domain: {r['domain']} | Type: {r['data_type']} | Tasks: {r['ai_tasks_csv']}")
        print(f"    Scale : {r['scale']} | Access: {r['access']} | License: {r['license']}")
        print(f"    URL   : {r['primary_url']}")


def cmd_sql(args: argparse.Namespace) -> None:
    if not args.query.strip().upper().startswith("SELECT"):
        sys.exit("Only read-only SELECT queries are permitted via CLI.")
    conn = get_conn()
    rows = [dict(r) for r in conn.execute(args.query).fetchall()]
    print(json.dumps(rows, ensure_ascii=False, indent=2))


def cmd_verify(_: argparse.Namespace) -> None:
    conn = get_conn()
    cat_cnt = conn.execute("SELECT COUNT(*) FROM catalog").fetchone()[0]
    crc_cnt = conn.execute("SELECT COUNT(*) FROM crc_clinical_cases").fetchone()[0]
    print(f"[PASS] SQLite DB online: {cat_cnt} catalog entries, {crc_cnt} CRC inpatient cases.")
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
    ap = argparse.ArgumentParser(description="AI Medical Data Hub Unified Database CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_st = sub.add_parser("stats")
    p_st.add_argument("--json", action="store_true")
    p_st.set_defaults(func=cmd_stats)

    p_se = sub.add_parser("search")
    p_se.add_argument("--system", choices=["tcm", "western", "all"], default="tcm")
    p_se.add_argument("--task", help="CPT | SFT | RAG-KG | Agent-EHR | VLM | Eval")
    p_se.add_argument("--type", help="data_type filter")
    p_se.add_argument("--domain", help="domain filter")
    p_se.add_argument("--keyword", help="keyword filter")
    p_se.add_argument("--limit", type=int, default=30)
    p_se.add_argument("--json", action="store_true")
    p_se.set_defaults(func=cmd_search)

    p_sq = sub.add_parser("sql")
    p_sq.add_argument("query", help="Read-only SELECT query against db/tcm_ai_hub.sqlite")
    p_sq.set_defaults(func=cmd_sql)

    p_ve = sub.add_parser("verify")
    p_ve.set_defaults(func=cmd_verify)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
