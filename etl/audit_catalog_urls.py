#!/usr/bin/env python3
"""audit_catalog_urls.py — Concurrent URL Liveness & Content-Length Auditor for registry/catalog_tcm_crc.jsonl."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import ssl
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "registry" / "catalog_tcm_crc.jsonl"


def probe_entry(entry: dict, timeout: int = 8) -> dict:
    cid = entry["id"]
    url = entry["acquisition"]["primary_url"]
    htier = entry["hosting_tier"]
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return {"id": cid, "hosting_tier": htier, "url": url, "status": "IN_REPO", "http_code": 200, "content_length": None}

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    for method in ("HEAD", "GET"):
        try:
            headers = {"User-Agent": "Mozilla/5.0 (TCM-CRC-AI-Hub-Audit/3.1)"}
            req = urllib.request.Request(url, method=method, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                code = resp.getcode() or 200
                clen = resp.headers.get("Content-Length")
                return {"id": cid, "hosting_tier": htier, "url": url, "status": "ALIVE", "http_code": code, "content_length": clen}
        except urllib.error.HTTPError as he:
            if method == "HEAD" and he.code in (403, 404, 405, 406, 501):
                continue
            if he.code in (401, 403, 412, 429):
                return {"id": cid, "hosting_tier": htier, "url": url, "status": "ALIVE_WAF_OR_GATED", "http_code": he.code, "content_length": None}
            return {"id": cid, "hosting_tier": htier, "url": url, "status": "HTTP_ERROR", "http_code": he.code, "content_length": None}
        except Exception as exc:
            if method == "HEAD":
                continue
            return {"id": cid, "hosting_tier": htier, "url": url, "status": "UNREACHABLE", "http_code": 0, "error": str(exc)[:100]}
    return {"id": cid, "hosting_tier": htier, "url": url, "status": "UNKNOWN", "http_code": 0}


def main() -> None:
    ap = argparse.ArgumentParser(description="Audit HTTP liveness across all registered TCM-CRC resources")
    ap.add_argument("--workers", type=int, default=20)
    ap.add_argument("--timeout", type=int, default=8)
    ap.add_argument("--output", type=Path, default=ROOT / "data_lake" / "catalog_url_audit.json")
    args = ap.parse_args()

    items = [json.loads(ln) for ln in CATALOG_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda x: probe_entry(x, args.timeout), items))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    counts = Counter(r["status"] for r in results)
    print(json.dumps({"total": len(results), "by_status": dict(counts), "output": str(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
