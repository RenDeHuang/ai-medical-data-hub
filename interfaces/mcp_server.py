#!/usr/bin/env python3
"""mcp_server.py — Zero-Dependency Stdio MCP Server (v3.0.0) for TCM-CRC AI Data Hub."""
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
        "description": "Search verified TCM-CRC datasets, open models, classics, guidelines, exams, and pharmacology/microbiome databases by crc_tier (L0-CRC-Core/L1-CRC-Adjacent/L2-TCM-Foundation), resource_pillar, ai_task, domain, or keyword.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "crc_tier": {"type": "string", "enum": ["L0-CRC-Core", "L1-CRC-Adjacent", "L2-TCM-Foundation"]},
                "resource_pillar": {
                    "type": "string",
                    "enum": [
                        "clinical-datasets", "training-and-models", "classics-and-knowledge",
                        "guidelines-and-standards", "exams-and-benchmarks", "pharmacology-and-omics"
                    ],
                },
                "ai_task": {"type": "string", "enum": ["CPT", "SFT", "Model-Backbone", "RAG-KG", "Agent-EHR", "Guideline-Anchor", "VLM", "Eval"]},
                "domain": {"type": "string"},
                "keyword": {"type": "string"},
                "limit": {"type": "integer", "default": 15},
            },
        },
    },
    {
        "name": "describe_dataset",
        "description": "Return the complete 4-part AI contract (acquisition/download, inventory, research_utility, structure), linked data dictionaries, and known traps for any dataset/model/guideline ID.",
        "inputSchema": {
            "type": "object",
            "required": ["id"],
            "properties": {"id": {"type": "string"}},
        },
    },
    {
        "name": "get_dataset_schema",
        "description": "Inspect exact columns, data types, join keys, license, SHA-256, and a verified sample record for a materialized table or dataset ID.",
        "inputSchema": {
            "type": "object",
            "properties": {"target": {"type": "string", "description": "Dictionary ID, SQLite table name, or dataset ID. Omit to list all materialized data dictionaries."}},
        },
    },
    {
        "name": "get_download_plan",
        "description": "Get concrete download commands (CN hf-mirror or global), auth requirements, licenses, and CRC extraction rules for a resource ID or research playbook ID.",
        "inputSchema": {
            "type": "object",
            "required": ["target"],
            "properties": {
                "target": {"type": "string"},
                "mirror": {"type": "string", "enum": ["cn", "global"], "default": "cn"},
            },
        },
    },
    {
        "name": "match_research_topic",
        "description": "SOP-02 router: match a TCM Colorectal Cancer research question to playbooks, ranked L0/L1/L2 datasets, open models, guidelines, join keys, and known traps.",
        "inputSchema": {
            "type": "object",
            "required": ["query"],
            "properties": {"query": {"type": "string"}},
        },
    },
    {
        "name": "list_known_traps",
        "description": "List verified fake-open repositories, dirty schemas, domain outages, copyright red lines, and patient-level data leakage traps.",
        "inputSchema": {
            "type": "object",
            "properties": {"dataset_id": {"type": "string"}},
        },
    },
    {
        "name": "query_crc_cases",
        "description": "Query the 292 materialized de-identified Colorectal Cancer TCM inpatient records (290 unique patients) by syndrome or keyword.",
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
        "name": "query_crc_literature",
        "description": "Search the 3,642 classified PubMed TCM-CRC studies and 727 IF>=10 scientific questions.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "keyword": {"type": "string"},
                "study_type": {"type": "string"},
                "include_if10_questions": {"type": "boolean", "default": True},
                "limit": {"type": "integer", "default": 8},
            },
        },
    },
    {
        "name": "lookup_syndrome",
        "description": "Query the 1,027 standardized TCM syndromes knowledge base by name or clinical manifestations.",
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
        "description": "Map colloquial Chinese patient expressions (e.g., '拉水', '扣不上纽扣') to GB/T 16751 standard TCM four-exam terms.",
        "inputSchema": {
            "type": "object",
            "required": ["text"],
            "properties": {"text": {"type": "string"}},
        },
    },
    {
        "name": "grade_ctcae_toxicity",
        "description": "Retrieve NCI CTCAE v5.0 grading criteria (Grades 1-5) and NCIt/MedDRA codes for CRC chemotherapy toxicities (oipn, cid, hfs, wbc, plt, alt).",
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
        if args.get("crc_tier"):
            clauses.append("crc_tier = ?")
            params.append(args["crc_tier"])
        if args.get("resource_pillar"):
            clauses.append("resource_pillar = ?")
            params.append(args["resource_pillar"])
        if args.get("ai_task"):
            clauses.append("(',' || ai_tasks_csv || ',') LIKE ?")
            params.append(f"%,{args['ai_task']},%")
        if args.get("domain"):
            clauses.append("domain = ?")
            params.append(args["domain"])
        if args.get("keyword"):
            kw = f"%{args['keyword']}%"
            clauses.append("(id LIKE ? OR name LIKE ? OR scale LIKE ? OR notes LIKE ? OR research_tracks_csv LIKE ?)")
            params.extend([kw] * 5)
        params.append(int(args.get("limit", 15)))
        rows = c.execute(
            f"SELECT id, name, crc_tier, resource_pillar, domain, data_type, ai_tasks_csv, hosting_tier, quality_badge, acquisition_method, primary_url, download_cmd, scale, access, license, notes FROM catalog WHERE {' AND '.join(clauses)} ORDER BY crc_tier, hosting_tier, name LIMIT ?",
            params,
        ).fetchall()
        return [dict(r) for r in rows]

    if name == "describe_dataset":
        row = c.execute("SELECT contract_json FROM catalog WHERE id = ?", (args["id"],)).fetchone()
        if not row:
            raise ValueError(f"Unknown dataset ID: {args['id']}")
        contract = json.loads(row["contract_json"])
        dicts = [
            json.loads(r["dictionary_json"])
            for r in c.execute("SELECT dictionary_json FROM data_dictionaries WHERE dataset_id = ?", (args["id"],)).fetchall()
        ]
        traps = []
        for tid in contract["structure"].get("known_trap_ids", []):
            tr = c.execute("SELECT trap_json FROM known_traps WHERE trap_id = ?", (tid,)).fetchone()
            if tr:
                traps.append(json.loads(tr["trap_json"]))
        return {
            "contract": contract,
            "linked_dictionaries": [
                {"dictionary_id": d["dictionary_id"], "file_path": d["file_path"], "row_count": d["row_count"]}
                for d in dicts
            ],
            "known_traps": traps,
        }

    if name == "get_dataset_schema":
        target = args.get("target")
        if not target:
            rows = c.execute(
                "SELECT dictionary_id, dataset_id, title, file_path, sqlite_table, format, row_count, license FROM data_dictionaries ORDER BY dictionary_id"
            ).fetchall()
            return [dict(r) for r in rows]
        row = c.execute(
            "SELECT dictionary_json FROM data_dictionaries WHERE dictionary_id = ? OR sqlite_table = ?",
            (target, target),
        ).fetchone()
        if row:
            return json.loads(row["dictionary_json"])
        ds_dicts = [
            json.loads(r["dictionary_json"])
            for r in c.execute("SELECT dictionary_json FROM data_dictionaries WHERE dataset_id = ?", (target,)).fetchall()
        ]
        if ds_dicts:
            return {"dataset_id": target, "dictionaries": ds_dicts}
        cat = c.execute("SELECT contract_json FROM catalog WHERE id = ?", (target,)).fetchone()
        if cat:
            contract = json.loads(cat["contract_json"])
            return {"dataset_id": target, "structure": contract["structure"]}
        raise ValueError(f"Unknown schema target: {target}")

    if name == "get_download_plan":
        target = args["target"]
        mirror = args.get("mirror", "cn")
        pb_row = c.execute("SELECT playbook_json FROM research_playbooks WHERE id = ?", (target,)).fetchone()
        ids_to_pull = []
        title = None
        if pb_row:
            pb = json.loads(pb_row["playbook_json"])
            title = pb["title_zh"]
            for k in ("primary_datasets_l0", "supporting_datasets_l1_l2", "recommended_models", "recommended_guidelines"):
                for did in pb.get(k, []):
                    if did not in ids_to_pull:
                        ids_to_pull.append(did)
        else:
            ids_to_pull = [target]

        items = []
        for did in ids_to_pull:
            r = c.execute("SELECT contract_json FROM catalog WHERE id = ?", (did,)).fetchone()
            if not r:
                raise ValueError(f"Unknown resource or playbook ID: {target}")
            ct = json.loads(r["contract_json"])
            acq = ct["acquisition"]
            cmd = acq["download_cmd"]
            if mirror == "global" and "HF_ENDPOINT=https://hf-mirror.com " in cmd:
                cmd = cmd.replace("HF_ENDPOINT=https://hf-mirror.com ", "")
            items.append({
                "id": ct["id"],
                "name": ct["name"],
                "crc_tier": ct["crc_tier"],
                "method": acq["method"],
                "primary_url": acq["primary_url"],
                "mirror_url": acq.get("mirror_url"),
                "download_cmd": cmd,
                "auth_required": acq["auth_required"],
                "license": acq["license"],
                "crc_extraction_rule": acq.get("crc_extraction_rule"),
            })
        return {"target": target, "title": title, "mirror": mirror, "resources": items}

    if name == "match_research_topic":
        q_low = args["query"].strip().lower()
        pbs = [json.loads(r["playbook_json"]) for r in c.execute("SELECT playbook_json FROM research_playbooks").fetchall()]
        scored = []
        for pb in pbs:
            sc = sum(3 for kw in pb.get("keywords", []) if kw.lower() in q_low)
            if sc > 0:
                scored.append((sc, pb))
        scored.sort(key=lambda x: x[0], reverse=True)
        if scored:
            top_score = scored[0][0]
            chosen = [pb for sc, pb in scored[:2] if sc >= max(3, top_score * 0.4)]
        else:
            chosen = [pbs[0]]
        rec_ids = []
        for pb in chosen:
            for k in ("primary_datasets_l0", "supporting_datasets_l1_l2", "recommended_models", "recommended_guidelines"):
                for did in pb.get(k, []):
                    if did not in rec_ids:
                        rec_ids.append(did)
        res = []
        for did in rec_ids:
            r = c.execute("SELECT id, name, crc_tier, resource_pillar, hosting_tier, primary_url, download_cmd FROM catalog WHERE id = ? AND hosting_tier != 'Tier-D-BrokenOrDemo'", (did,)).fetchone()
            if r:
                res.append(dict(r))
        return {"query": args["query"], "matched_playbooks": chosen, "recommended_resources": res}

    if name == "list_known_traps":
        rows = [json.loads(r["trap_json"]) for r in c.execute("SELECT trap_json FROM known_traps ORDER BY trap_id").fetchall()]
        if args.get("dataset_id"):
            rows = [t for t in rows if args["dataset_id"] in t.get("dataset_ids", [])]
        return rows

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
        rows = c.execute(f"SELECT * FROM crc_clinical_cases WHERE {' AND '.join(clauses)} LIMIT ?", params).fetchall()
        return [dict(r) for r in rows]

    if name == "query_crc_literature":
        clauses, params = ["1=1"], []
        if args.get("study_type"):
            clauses.append("study_type LIKE ?")
            params.append(f"%{args['study_type']}%")
        if args.get("keyword"):
            kw = f"%{args['keyword']}%"
            clauses.append("(title LIKE ? OR question LIKE ? OR modalities LIKE ? OR mesh LIKE ?)")
            params.extend([kw] * 4)
        lim = int(args.get("limit", 8))
        params.append(lim)
        lit = [dict(r) for r in c.execute(f"SELECT * FROM crc_literature WHERE {' AND '.join(clauses)} LIMIT ?", params).fetchall()]
        out: dict[str, object] = {"pubmed_studies": lit}
        if args.get("include_if10_questions", True):
            if args.get("keyword"):
                kw = f"%{args['keyword']}%"
                qs = [dict(r) for r in c.execute("SELECT * FROM crc_if10_questions WHERE question LIKE ? OR topics_csv LIKE ? LIMIT ?", (kw, kw, lim)).fetchall()]
            else:
                qs = [dict(r) for r in c.execute("SELECT * FROM crc_if10_questions LIMIT ?", (lim,)).fetchall()]
            out["if10_questions"] = qs
        return out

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
                    "serverInfo": {"name": "tcm-crc-ai-data-hub", "version": "3.2.1"},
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
