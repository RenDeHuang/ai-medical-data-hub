#!/usr/bin/env python3
"""mcp_server.py — Zero-Dependency Stdio MCP Server for ai-medical-data-hub."""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQLITE_PATH = ROOT / "db" / "tcm_ai_hub.sqlite"

TOOLS = [
    {
        "name": "search_datasets",
        "description": "Search verified TCM and Western medical AI datasets by system (tcm/western/all), AI task (CPT/SFT/RAG-KG/Agent-EHR/VLM/Eval), data_type, or keyword.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "system": {"type": "string", "enum": ["tcm", "western", "all"], "default": "tcm"},
                "ai_task": {"type": "string", "enum": ["CPT", "SFT", "RAG-KG", "Agent-EHR", "VLM", "Eval"]},
                "data_type": {"type": "string"},
                "keyword": {"type": "string"},
                "limit": {"type": "integer", "default": 10},
            },
        },
    },
    {
        "name": "lookup_syndrome",
        "description": "Query the 1,027 standardized TCM syndromes knowledge base by syndrome name or clinical symptoms.",
        "inputSchema": {
            "type": "object",
            "required": ["query"],
            "properties": {
                "query": {"type": "string"},
                "limit": {"type": "integer", "default": 5},
            },
        },
    },
    {
        "name": "normalize_tcm_symptom",
        "description": "Map colloquial Chinese patient expressions (e.g. '拉水', '扣不上纽扣') to GB/T 16751 standardized TCM symptom terminology.",
        "inputSchema": {
            "type": "object",
            "required": ["text"],
            "properties": {"text": {"type": "string"}},
        },
    },
    {
        "name": "query_crc_cases",
        "description": "Search the 292 real de-identified Colorectal Cancer (CRC) TCM inpatient medical cases by syndrome, pathology, or four-exam symptoms.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "keyword": {"type": "string"},
                "syndrome": {"type": "string"},
                "limit": {"type": "integer", "default": 5},
            },
        },
    },
    {
        "name": "grade_ctcae_toxicity",
        "description": "Retrieve NCI CTCAE v5.0 grading criteria (Grades 1-5) and NCIt/MedDRA codes for oncology chemotherapy toxicities (oipn, cid, hfs, wbc, plt, alt).",
        "inputSchema": {
            "type": "object",
            "properties": {"toxicity_key": {"type": "string"}},
        },
    },
]


def conn_db() -> sqlite3.Connection:
    c = sqlite3.connect(SQLITE_PATH)
    c.row_factory = sqlite3.Row
    return c


def call_tool(name: str, args: dict) -> object:
    c = conn_db()
    if name == "search_datasets":
        clauses, params = ["1=1"], []
        sys_val = args.get("system", "tcm")
        if sys_val and sys_val != "all":
            clauses.append("medical_system = ?")
            params.append(sys_val)
        if args.get("ai_task"):
            clauses.append("(',' || ai_tasks_csv || ',') LIKE ?")
            params.append(f"%,{args['ai_task']},%")
        if args.get("data_type"):
            clauses.append("data_type = ?")
            params.append(args["data_type"])
        if args.get("keyword"):
            kw = f"%{args['keyword']}%"
            clauses.append("(name LIKE ? OR scale LIKE ? OR notes LIKE ? OR domain LIKE ?)")
            params.extend([kw, kw, kw, kw])
        params.append(int(args.get("limit", 10)))
        rows = c.execute(
            f"SELECT id, medical_system, name, domain, data_type, ai_tasks_csv, hosting_tier, quality_badge, scale, access, license, primary_url, notes FROM catalog WHERE {' AND '.join(clauses)} ORDER BY hosting_tier, name LIMIT ?",
            params,
        ).fetchall()
        return [dict(r) for r in rows]

    if name == "lookup_syndrome":
        q = f"%{args['query']}%"
        rows = c.execute(
            "SELECT name, definition, typical_manifestations FROM syndromes WHERE name LIKE ? OR definition LIKE ? OR typical_manifestations LIKE ? LIMIT ?",
            (q, q, q, int(args.get("limit", 5))),
        ).fetchall()
        return [dict(r) for r in rows]

    if name == "normalize_tcm_symptom":
        text = args["text"]
        all_maps = c.execute("SELECT colloquial_term, standard_tcm_symptom FROM symptom_mappings").fetchall()
        hits = [dict(r) for r in all_maps if r["colloquial_term"] in text or text in r["colloquial_term"]]
        return {"input": text, "matched_standard_terms": hits}

    if name == "query_crc_cases":
        clauses, params = ["1=1"], []
        if args.get("syndrome"):
            clauses.append("norm_syndrome LIKE ?")
            params.append(f"%{args['syndrome']}%")
        if args.get("keyword"):
            kw = f"%{args['keyword']}%"
            clauses.append("(chief_complaint LIKE ? OR description LIKE ? OR detection LIKE ?)")
            params.extend([kw, kw, kw])
        params.append(int(args.get("limit", 5)))
        rows = c.execute(
            f"SELECT * FROM crc_clinical_cases WHERE {' AND '.join(clauses)} LIMIT ?",
            params,
        ).fetchall()
        return [dict(r) for r in rows]

    if name == "grade_ctcae_toxicity":
        if args.get("toxicity_key"):
            rows = c.execute(
                "SELECT * FROM ctcae_grades WHERE toxicity_key = ? ORDER BY grade",
                (args["toxicity_key"].lower(),),
            ).fetchall()
        else:
            rows = c.execute("SELECT * FROM ctcae_grades ORDER BY toxicity_key, grade").fetchall()
        return [dict(r) for r in rows]

    raise ValueError(f"Unknown tool: {name}")


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        req = json.loads(line)
        req_id = req.get("id")
        method = req.get("method", "")
        if method == "initialize":
            resp = {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "ai-medical-data-hub", "version": "2.1.0"},
                },
            }
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            resp = {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
        elif method == "tools/call":
            p = req.get("params") or {}
            try:
                out = call_tool(p.get("name", ""), p.get("arguments") or {})
                resp = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False, indent=2)}]
                    },
                }
            except Exception as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"isError": True, "content": [{"type": "text", "text": str(exc)}]},
                }
        else:
            resp = {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            }
        sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
