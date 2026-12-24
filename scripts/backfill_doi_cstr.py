#!/usr/bin/env python3
"""backfill_doi_cstr.py — Deterministically backfills minted Zenodo DOI & ScienceDB CSTR into SSOT & CITATION.cff.

Usage:
  python3 scripts/backfill_doi_cstr.py --doi "10.5281/zenodo.12345678" --cstr "31253.11.sciencedb.12345"
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def backfill_identifiers(repo_root: Path, doi: str | None = None, cstr: str | None = None) -> dict[str, str]:
    manifest_p = repo_root / "hub-manifest.json"
    manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    arch = manifest.setdefault("archival_identifiers", {})
    if doi:
        arch["zenodo_doi"] = doi.strip()
    if cstr:
        arch["sciencedb_cstr"] = cstr.strip()
    manifest_p.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    cff_p = repo_root / "CITATION.cff"
    cff_txt = cff_p.read_text(encoding="utf-8")
    if doi:
        clean_doi = doi.strip()
        if re.search(r"^doi:\s*", cff_txt, flags=re.MULTILINE):
            cff_txt = re.sub(r"^doi:.*$", f'doi: "{clean_doi}"', cff_txt, flags=re.MULTILINE)
        else:
            cff_txt = cff_txt.rstrip() + f'\ndoi: "{clean_doi}"\n'
    if cstr:
        clean_cstr = cstr.strip()
        if "value: " in cff_txt and "CSTR" in cff_txt:
            cff_txt = re.sub(r'value:\s*"CSTR:[^"]*"', f'value: "CSTR:{clean_cstr}"', cff_txt)
        else:
            cff_txt = (
                cff_txt.rstrip()
                + '\nidentifiers:\n'
                + '  - type: other\n'
                + '    description: "China Science and Technology Resource Identifier (ScienceDB CSTR)"\n'
                + f'    value: "CSTR:{clean_cstr}"\n'
            )
    cff_p.write_text(cff_txt, encoding="utf-8")
    return {
        "zenodo_doi": arch.get("zenodo_doi", ""),
        "sciencedb_cstr": arch.get("sciencedb_cstr", ""),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Backfill minted Zenodo DOI and ScienceDB CSTR into hub-manifest.json & CITATION.cff")
    ap.add_argument("--doi", help="Official Zenodo DOI (e.g. 10.5281/zenodo.12345678)")
    ap.add_argument("--cstr", help="Official ScienceDB CSTR (e.g. 31253.11.sciencedb.12345)")
    args = ap.parse_args()
    if not args.doi and not args.cstr:
        ap.error("Provide at least one of --doi or --cstr")
    res = backfill_identifiers(ROOT, doi=args.doi, cstr=args.cstr)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
