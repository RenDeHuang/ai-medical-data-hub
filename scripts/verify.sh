#!/usr/bin/env bash
# scripts/verify.sh — Zero-LLM-token deterministic audit gate for TCM-CRC AI Data Hub (v3.0).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "=== [1/7] Compile SSOT -> SQLite & Generated Views ==="
python3 etl/compile_db.py

echo "=== [2/7] Verify SQLite & Pack SHA-256 Manifests ==="
python3 interfaces/cli.py verify

echo "=== [3/7] Verify Data Dictionaries File Existence, Row Counts & SHA-256 ==="
python3 - <<'PY'
import csv, hashlib, json
from pathlib import Path

ROOT = Path(".")
for p in sorted(Path("registry/data_dictionaries").glob("*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    target = ROOT / d["file_path"]
    assert target.exists(), f"Missing file: {target}"
    actual_sha = hashlib.sha256(target.read_bytes()).hexdigest()
    assert actual_sha == d["sha256"], f"SHA mismatch for {target}: {actual_sha} != {d['sha256']}"
    fmt = d["format"]
    if fmt == "jsonl":
        actual_rows = sum(1 for ln in target.read_text(encoding="utf-8").splitlines() if ln.strip())
    elif fmt == "tsv":
        with target.open(encoding="utf-8") as f:
            actual_rows = sum(1 for _ in csv.DictReader(f, delimiter="\t"))
    elif fmt.startswith("txt"):
        actual_rows = sum(1 for ln in target.read_text(encoding="utf-8").splitlines() if ln.strip())
    elif fmt == "json":
        obj = json.loads(target.read_text(encoding="utf-8"))
        actual_rows = len(obj.get("endpoints") or obj.get("external_database_bridges") or obj)
    else:
        actual_rows = d["row_count"]
    assert actual_rows == d["row_count"], f"Row count mismatch for {d['dictionary_id']}: {actual_rows} != {d['row_count']}"
print("[PASS] All L0 data dictionaries verified (existence + SHA-256 + row count).")
PY

echo "=== [4/7] Verify Governance Docs, SOPs, Whitepaper & Skill Presence ==="
for req in \
  hub-manifest.json \
  AGENTS.md \
  README.md \
  README.en.md \
  SECURITY.md \
  NOTICE \
  contracts/domain_descriptor.json \
  contracts/dataset_contract.schema.json \
  contracts/ontology_alignment.json \
  contracts/research_playbooks.json \
  contracts/storage_compliance_policy.json \
  registry/catalog_tcm_crc.jsonl \
  registry/known_traps.json \
  skills/tcm-crc-research/SKILL.md \
  docs/README.md \
  docs/project.md \
  docs/architecture.md \
  docs/invariants.md \
  docs/decisions.md \
  docs/status.md \
  docs/whitepapers/tcm-crc-ai-hub-whitepaper.md \
  docs/sops/SOP-01_DATA_INTAKE_AND_QA.md \
  docs/sops/SOP-02_CRC_TOPIC_ANALYSIS.md \
  docs/sops/SOP-03_STORAGE_AND_RELEASE.md \
  docs/sops/SOP-04_COMPLIANCE_AND_PRIVACY.md; do
  if [ ! -f "$req" ]; then
    echo "[FAIL] Required governance/SSOT file missing: $req"
    exit 1
  fi
done
echo "[PASS] All 25 required SSOT, governance, SOP, Skill, and whitepaper files present."

echo "=== [5/7] Privacy, Local-Path & Copyrighted-PDF Leak Scan ==="
python3 - <<'PY'
import re
from pathlib import Path

ROOT = Path(".")
BAD_PATH_RE = re.compile(r"(/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|C:\\Users\\[A-Za-z0-9._-]+\\)")
SKIP_DIRS = {".git", "__pycache__", "data_lake", "models"}
SKIP_FILES = {"scripts/verify.sh", "contracts/storage_compliance_policy.json", "SECURITY.md", "docs/sops/SOP-04_COMPLIANCE_AND_PRIVACY.md"}
TEXT_EXTS = {".md", ".json", ".jsonl", ".py", ".sh", ".yml", ".yaml", ".cff", ".txt", ".tsv", ""}

leaks = []
pdfs = []
for p in ROOT.rglob("*"):
    if any(part in SKIP_DIRS for part in p.parts):
        continue
    if not p.is_file():
        continue
    rel = str(p.relative_to(ROOT))
    if p.suffix.lower() in {".pdf", ".epub", ".mobi"} and not rel.startswith("docs/whitepapers/build/"):
        pdfs.append(rel)
    if rel in SKIP_FILES:
        continue
    if p.suffix.lower() in TEXT_EXTS and p.stat().st_size < 5_000_000:
        try:
            txt = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        m = BAD_PATH_RE.search(txt)
        if m:
            leaks.append((rel, m.group(0)))

if pdfs:
    raise SystemExit(f"[FAIL] Forbidden copyrighted PDF/ebook files detected: {pdfs}")
if leaks:
    raise SystemExit(f"[FAIL] Local personal path leak detected: {leaks}")
print("[PASS] Privacy, local-path, and copyrighted-PDF leak scan clean.")
PY

echo "=== [6/7] ETL Parsers & CRC Semantic Funnel Unit Tests ==="
python3 -m unittest discover -s tests -p "test_*.py"
echo "[PASS] ETL parsers and 3-layer CRC semantic funnel unit tests passed."

echo "=== [7/7] CLI & MCP End-to-End Smoke Tests ==="
python3 interfaces/cli.py stats --json >/dev/null
python3 interfaces/cli.py describe tcm-crc-ai --json >/dev/null
python3 interfaces/cli.py describe model-shizhengpt --json >/dev/null
python3 interfaces/cli.py describe guide-ctcae-v5-crc --json >/dev/null
python3 interfaces/cli.py schema tcm_sd_crc_292 --json >/dev/null
python3 interfaces/cli.py download-plan crc_pharmacology_microbiome_mechanism --mirror cn --json >/dev/null
python3 interfaces/cli.py match-topic "奥沙利铂周围神经毒性 中药 减毒增效 机制" --json >/dev/null
python3 - <<'PY'
import json, subprocess

reqs = [
    {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
    {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
    {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "describe_dataset", "arguments": {"id": "tcm-crc-ai"}}},
    {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "match_research_topic", "arguments": {"query": "结直肠癌 辨证 智能体"}}},
]
payload = "\n".join(json.dumps(r, ensure_ascii=False) for r in reqs) + "\n"
proc = subprocess.run(["python3", "interfaces/mcp_server.py"], input=payload, text=True, capture_output=True, check=True)
resps = [json.loads(ln) for ln in proc.stdout.splitlines() if ln.strip()]
assert len(resps) == 4, f"Expected 4 MCP responses, got {len(resps)}"
assert len(resps[1]["result"]["tools"]) == 11, "Expected 11 MCP tools"
assert not resps[2]["result"].get("isError"), f"describe_dataset error: {resps[2]}"
assert not resps[3]["result"].get("isError"), f"match_research_topic error: {resps[3]}"
print("[PASS] CLI & MCP (11 tools) smoke tests passed.")
PY

echo "=== ALL v3.0 VERIFICATION GATES PASSED ==="
