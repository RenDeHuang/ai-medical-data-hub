# AGENTS.md — AI Agent Operational Protocol (`ai-medical-data-hub`)

This repository is an **AI-Native Traditional Chinese Medicine (TCM) & Integrative Medical Database** (`v2.1.0`). Do **NOT** scrape the 30+ human Markdown files under `docs/` when querying data; interact directly with `db/tcm_ai_hub.sqlite`, `db/*.jsonl`, `interfaces/cli.py`, or `interfaces/mcp_server.py`.

## 1. What Data Exists in `db/` (Zero-Network Local Access)

- `db/tcm_ai_hub.sqlite`: Single-file SQLite + FTS5 database containing:
  - `catalog` (`478` verified sources: `176` TCM + `302` Western/Benchmarks) + `catalog_fts`
  - `syndromes` (`1,027` standard TCM syndrome definitions & manifestations) + `syndromes_fts`
  - `symptom_mappings` (`68` colloquial Chinese complaints -> `GB/T 16751` standard four-exam terms)
  - `ctcae_grades` (`24` NCI CTCAE v5.0 chemotherapy toxicity grading rules with NCIt/MedDRA codes)
  - `crc_clinical_cases` (`292` real de-identified Colorectal Cancer TCM inpatient cases) + `crc_cases_fts`
  - `crc_literature` (`3,642` classified PubMed TCM x Colorectal Cancer studies) + `crc_lit_fts`
- `db/catalog_tcm.jsonl` & `db/catalog_western.jsonl`: Canonical line-delimited JSON master registries conforming to `schemas/catalog_entry.schema.json`.
- `db/ontology/`: Shared cross-disease TCM syndrome, symptom normalization, and CTCAE safety files.
- `db/packs/crc-tcm/`: Self-hosted Colorectal Cancer TCM benchmark pack (`MANIFEST.sha256` verified; see `LICENSE_DATA.md`).

## 2. Four-Axis Taxonomy for Filtering `catalog`

1. `medical_system`: `tcm` | `western`
2. `ai_tasks` (`ai_tasks_csv`): `CPT` (Continual Pretraining) | `SFT` (Instruction/Dialogue) | `RAG-KG` (Pharmacology/KG/RAG) | `Agent-EHR` (Clinical Case/Rx Agent) | `VLM` (Tongue/Herb/Imaging/Signals) | `Eval` (Benchmarks/Exams)
3. `data_type`: `Structured-Clinical-EHR-Cohort` | `Pharmacology-Omics-Relational` | `Evaluation-Benchmark-QA` | `Instruction-Dialogue-SFT` | `Multimodal-Vision-Signal` | `Unstructured-Text-Corpus` | `Ontology-Terminology-Standard` | `Knowledge-Graph-Triples` | `Portal-Index-Meta`
4. `hosting_tier`: `Tier-A-InRepo` | `Tier-B-OpenDownload` | `Tier-C-WebOrDUA` | `Tier-D-BrokenOrDemo`

## 3. Recommended Agent Commands

```bash
# Machine-readable JSON stats & filtered dataset lookup
python3 interfaces/cli.py stats --json
python3 interfaces/cli.py search --system tcm --task Agent-EHR --keyword 结直肠 --json
python3 interfaces/cli.py search --system all --type Pharmacology-Omics-Relational --limit 15 --json

# Direct read-only SQL / FTS5 queries
python3 interfaces/cli.py sql "SELECT name, definition FROM syndromes WHERE syndromes_fts MATCH '脾虚' LIMIT 5"

# Clean messy raw downloads (e.g. TCM-Symptom-NER '#' pseudo-JSON & swapped row #102)
python3 etl/pull_and_clean.py --dataset tcm-symptom-ner --input raw.csv --output clean.jsonl

# Mount as a standard stdio MCP server in Claude Code / Codex / Cursor
python3 interfaces/mcp_server.py
```
