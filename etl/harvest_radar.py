#!/usr/bin/env python3
"""harvest_sources.py — Concurrent Multi-Platform TCM AI Dataset Discovery Radar.

Polls public APIs concurrently (zero API keys required) across:
  1. HuggingFace Hub Datasets API (keywords + watched TCM AI research orgs, with hf-mirror support)
  2. GitHub Repositories Search API (TCM dataset / benchmark / tongue / syndrome topics)
  3. Zenodo Records REST API (peer-reviewed TCM / Chinese herbal / tongue / syndrome datasets)
  4. Europe PMC REST API (2024-2027 TCM database, dataset, and benchmark publications)

Diffs all discovered URLs/repos against registry/tcm_datasets.json and writes
newly discovered candidates to registry/candidates_inbox.json for human audit.

Usage:
  python3 scripts/harvest_sources.py [--use-hf-mirror] [--limit 15]
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "db" / "catalog_tcm.jsonl"
INBOX_PATH = ROOT / "db" / "candidates_inbox.json"

HF_ORGS = [
    "FreedomIntelligence",
    "TCMLLM",
    "TechTCM",
    "ZJUFanLab",
    "DigitalIntelligenceCenter-of-ICMM",
    "SylvanL",
    "CMLM",
    "fudanxai",
]
HF_KEYWORDS = ["Traditional Chinese Medicine", "中医", "中医药", "舌诊", "方剂"]
GH_QUERIES = [
    "TCM dataset",
    "TCM benchmark",
    "中医 数据集",
    "舌诊 数据集",
    "colorectal cancer traditional chinese medicine",
]
ZENODO_QUERIES = [
    "Traditional Chinese Medicine dataset",
    "TCM syndrome benchmark",
    "tongue diagnosis dataset",
]

TCM_POSITIVE_HINTS = (
    "tcm", "chinese-medicine", "chinese_medicine", "chinese medicine",
    "herb", "tongue", "syndrome", "acupuncture", "acupoint", "kampo",
    "中医", "中药", "中医药", "舌", "方剂", "古籍", "辨证", "针灸", "穴位",
    "shizhen", "shennong", "zhongjing", "biancang", "baize", "linglan",
)
SPAM_OR_COLLISION_PATTERNS = re.compile(
    r"(^qq\d+/|^vx-|sponsor to obtain|stm32|cortex-m|tightly.coupled.memory|compressai|lic-tcm|drone text|baseband)",
    re.IGNORECASE,
)

EPMC_QUERY = (
    '(TITLE:"Traditional Chinese Medicine" OR TITLE:"Chinese herbal" OR TITLE:"TCM") '
    'AND (TITLE:"database" OR TITLE:"dataset" OR TITLE:"benchmark") '
    'AND (PUB_YEAR:[2024 TO 2027])'
)


def fetch_json(url: str, timeout: int = 8) -> object:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "ai-medical-data-hub-harvester/2.0",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def normalize_url(u: str) -> str:
    u = re.sub(r"^https?://", "", u.strip().lower().rstrip("/"))
    u = u.replace("hf-mirror.com/", "huggingface.co/")
    return u


def load_known_urls() -> set[str]:
    if not REGISTRY_PATH.exists():
        return set()
    known: set[str] = set()
    for ln in REGISTRY_PATH.read_text(encoding="utf-8").splitlines():
        if not ln.strip(): continue
        it = json.loads(ln)
        for u in [it.get("primary_url", "")] + it.get("all_urls", []):
            if u:
                known.add(normalize_url(u))
    return known


def task_hf_org(base_host: str, org: str, limit: int) -> list[dict]:
    url = f"{base_host}/api/datasets?author={urllib.parse.quote(org)}&limit={limit}&sort=lastModified&direction=-1"
    data = fetch_json(url)
    out = []
    if isinstance(data, list):
        for d in data:
            ds_id = d.get("id", "")
            if ds_id:
                out.append({
                    "source": "huggingface",
                    "title": ds_id,
                    "url": f"https://huggingface.co/datasets/{ds_id}",
                    "downloads": d.get("downloads", 0),
                    "likes": d.get("likes", 0),
                    "updated": d.get("lastModified", ""),
                })
    return out


def task_hf_kw(base_host: str, kw: str, limit: int) -> list[dict]:
    url = f"{base_host}/api/datasets?search={urllib.parse.quote(kw)}&limit={limit}&sort=downloads&direction=-1"
    data = fetch_json(url)
    out = []
    if isinstance(data, list):
        for d in data:
            ds_id = d.get("id", "")
            if ds_id:
                out.append({
                    "source": "huggingface",
                    "title": ds_id,
                    "url": f"https://huggingface.co/datasets/{ds_id}",
                    "downloads": d.get("downloads", 0),
                    "likes": d.get("likes", 0),
                    "updated": d.get("lastModified", ""),
                })
    return out


def task_github(q: str, limit: int) -> list[dict]:
    url = f"https://api.github.com/search/repositories?q={urllib.parse.quote(q)}&sort=updated&per_page={min(limit, 20)}"
    data = fetch_json(url)
    out = []
    for item in data.get("items", []) if isinstance(data, dict) else []:
        out.append({
            "source": "github",
            "title": item.get("full_name", ""),
            "url": item.get("html_url", ""),
            "description": item.get("description") or "",
            "stars": item.get("stargazers_count", 0),
            "updated": item.get("pushed_at", ""),
            "license": (item.get("license") or {}).get("spdx_id", ""),
        })
    return out


def task_zenodo(q: str, limit: int) -> list[dict]:
    url = f"https://zenodo.org/api/records?q={urllib.parse.quote(q)}&type=dataset&size={min(limit, 15)}&sort=mostrecent"
    data = fetch_json(url)
    out = []
    hits = (data.get("hits") or {}).get("hits", []) if isinstance(data, dict) else []
    for h in hits:
        meta = h.get("metadata") or {}
        doi_url = h.get("doi_url") or (h.get("links") or {}).get("html", "")
        out.append({
            "source": "zenodo",
            "title": meta.get("title", ""),
            "url": doi_url,
            "updated": meta.get("publication_date", ""),
            "license": (meta.get("license") or {}).get("id", ""),
        })
    return out


def task_epmc(limit: int) -> list[dict]:
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
        f"query={urllib.parse.quote(EPMC_QUERY)}&format=json&pageSize={min(limit, 30)}"
    )
    data = fetch_json(url)
    out = []
    results = ((data.get("resultList") or {}).get("result", [])) if isinstance(data, dict) else []
    for r in results:
        pmid = r.get("pmid", "")
        doi = r.get("doi", "")
        link = f"https://doi.org/{doi}" if doi else f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        out.append({
            "source": "europe_pmc",
            "title": r.get("title", ""),
            "journal": r.get("journalTitle", ""),
            "year": r.get("pubYear", ""),
            "url": link,
            "pmid": pmid,
        })
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Concurrent multi-platform TCM AI dataset discovery radar")
    ap.add_argument("--use-hf-mirror", action="store_true", help="Use hf-mirror endpoint for HuggingFace API")
    ap.add_argument("--limit", type=int, default=15, help="Max results per query")
    args = ap.parse_args()

    known = load_known_urls()
    hf_scheme = "https://" + ("hf-mirror.com" if args.use_hf_mirror else "huggingface.co")

    raw_candidates: list[dict] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        futures = []
        for org in HF_ORGS:
            futures.append((f"hf:{org}", pool.submit(task_hf_org, hf_scheme, org, args.limit)))
        for kw in HF_KEYWORDS:
            futures.append((f"hf_kw:{kw}", pool.submit(task_hf_kw, hf_scheme, kw, args.limit)))
        for q in GH_QUERIES:
            futures.append((f"gh:{q}", pool.submit(task_github, q, args.limit)))
        for q in ZENODO_QUERIES:
            futures.append((f"zenodo:{q}", pool.submit(task_zenodo, q, args.limit)))
        futures.append(("europe_pmc", pool.submit(task_epmc, args.limit * 2)))

        for tag, fut in futures:
            try:
                raw_candidates.extend(fut.result())
            except Exception as exc:
                print(f"[WARN] {tag}: {exc}")

    dedup: dict[str, dict] = {}
    for c in raw_candidates:
        blob = f"{c.get('title', '')} {c.get('description', '')}"
        if SPAM_OR_COLLISION_PATTERNS.search(blob):
            continue
        if not any(h in blob.lower() for h in TCM_POSITIVE_HINTS):
            continue
        nu = normalize_url(c.get("url", ""))
        if not nu or nu in known:
            continue
        if any(nu.startswith(k + "/") or k.startswith(nu + "/") for k in known if "github.com" in k or "huggingface.co" in k):
            continue
        dedup.setdefault(nu, c)

    payload = {
        "harvested_at": datetime.now(timezone.utc).isoformat(),
        "known_registry_urls": len(known),
        "new_candidate_count": len(dedup),
        "candidates": list(dedup.values()),
    }
    INBOX_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Concurrent harvest complete: {len(dedup)} new candidate(s) written to {INBOX_PATH}")


if __name__ == "__main__":
    main()
