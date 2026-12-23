#!/usr/bin/env python3
"""pharmacology.py — Relational Joiner & Validator for CRC Pharmacology / Microbiome KG Triples."""
from __future__ import annotations

import csv
from collections.abc import Iterable
from pathlib import Path
from typing import Any

REQUIRED_KG_FIELDS = ("head", "head_type", "relation", "tail", "tail_type", "source")
KG_TSV_COLUMNS = (
    "triple_id",
    "head",
    "head_type",
    "relation",
    "tail",
    "tail_type",
    "evidence",
    "crc_anchor",
    "source",
    "source_id",
    "source_license",
)


def build_kg_triple(
    *,
    head: str,
    head_type: str,
    relation: str,
    tail: str,
    tail_type: str,
    source: str,
    source_id: str,
    source_license: str,
    evidence: str = "",
    crc_anchor: str = "MeSH:D015179",
    triple_id: str = "",
) -> dict[str, str]:
    """Constructs and validates a single kg_triple.v1 record with provenance."""
    triple = {
        "triple_id": triple_id.strip(),
        "head": head.strip(),
        "head_type": head_type.strip(),
        "relation": relation.strip(),
        "tail": tail.strip(),
        "tail_type": tail_type.strip(),
        "evidence": evidence.strip(),
        "crc_anchor": crc_anchor.strip(),
        "source": source.strip(),
        "source_id": source_id.strip(),
        "source_license": source_license.strip(),
    }
    validate_kg_triple(triple)
    return triple


def validate_kg_triple(triple: dict[str, Any]) -> None:
    """Validates required keys under schemas/kg_triple.schema.json plus provenance."""
    for req in REQUIRED_KG_FIELDS:
        val = str(triple.get(req, "")).strip()
        if not val:
            raise ValueError(f"KG triple missing required field '{req}': {triple}")
    for prov in ("source_id", "source_license"):
        if not str(triple.get(prov, "")).strip():
            raise ValueError(f"KG triple missing provenance field '{prov}': {triple}")


def deduplicate_kg_triples(
    triples: Iterable[dict[str, str]],
    *,
    id_prefix: str = "kg",
) -> list[dict[str, str]]:
    """Deduplicates triples deterministically and assigns sequential `triple_id`s."""
    seen: dict[tuple[str, str, str, str, str, str], dict[str, str]] = {}
    for tr in triples:
        validate_kg_triple(tr)
        key = (
            tr["head"],
            tr["head_type"],
            tr["relation"],
            tr["tail"],
            tr["tail_type"],
            tr["source"],
        )
        if key not in seen:
            seen[key] = dict(tr)
        else:
            # Merge richer evidence string if duplicate encountered
            if len(tr.get("evidence", "")) > len(seen[key].get("evidence", "")):
                seen[key]["evidence"] = tr["evidence"]

    ordered = sorted(
        seen.values(),
        key=lambda x: (x["head_type"], x["head"], x["relation"], x["tail_type"], x["tail"], x["source"]),
    )
    for idx, item in enumerate(ordered, start=1):
        item["triple_id"] = f"{id_prefix}_{idx:05d}"
    return ordered


def write_kg_tsv(triples: list[dict[str, str]], out_path: Path) -> int:
    """Writes normalized KG triples to a deterministic UTF-8 LF TSV file."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="\n") as f:
        writer = csv.DictWriter(f, fieldnames=list(KG_TSV_COLUMNS), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for tr in triples:
            validate_kg_triple(tr)
            writer.writerow({col: tr.get(col, "") for col in KG_TSV_COLUMNS})
    return len(triples)
