# AGENTS.md — AI Operational Protocol (TCM-CRC AI Data Hub v3.0)

## 1. Positioning & Scope

This repository (`hub-manifest.json`) is a dedicated **AI-First Traditional Chinese Medicine × Colorectal Cancer (中医结直肠癌) Data & Research Hub**.
It indexes and standardizes all six pillars: **clinical datasets**, **training corpora & open TCM/medical models**, **classical texts & KGs**, **clinical guidelines & standards**, **licensing exams & benchmarks**, and **pharmacology/microbiome multi-omics** — strictly layered into `L0-CRC-Core`, `L1-CRC-Adjacent`, and `L2-TCM-Foundation`.

## 2. Compliance, Privacy & Git Audit-Trail Red Lines

- **Full Git & PR Traceability**: Every repository change MUST be made on a feature branch (`feat/*`, `data/*`, `docs/*`, `fix/*`), pass `bash scripts/verify.sh` (6/6 gates), and land via Pull Request with verification evidence (see `CONTRIBUTING.md`).
- **Zero PII / Private Clinical Data**: Never commit patient PII, hospital-internal unpublished cohorts, or personal local paths (`/Users/...`).
- **Zero Copyrighted Full Texts**: Never commit CSCO/NCCN/CACM guideline PDFs, commercial textbooks, or paywalled journal full texts; only public metadata, standard codes, and official links belong here.
- **License Isolation**: Repository code is `MIT`. Data packs preserve upstream licenses (`CC BY-NC-SA 4.0` for TCM-SD derivatives, `Public Domain` for NCI CTCAE v5.0, `CC BY 4.0` for literature/mapping packs).
- **No Hallucinated Fields or Leakage**: Never treat `L2-TCM-Foundation` as CRC clinical samples, never ignore `registry/known_traps.json`, and always group splits by `user_id` on `crc_clinical_cases` (292 records / 290 unique patients).

## 3. SSOT & Authority Order

Do **NOT** scrape Markdown tables in `docs/` or trust prose counts. Read SSOT and compiled SQLite directly in this priority order:
1. User's current research goal.
2. Machine-readable SSOT: `hub-manifest.json`, `contracts/*.json`, `registry/catalog_tcm_crc.jsonl`, `registry/data_dictionaries/*.json`, `registry/known_traps.json`.
3. Live compiled readback: `db/tcm_ai_hub.sqlite` via `interfaces/cli.py --json` or `interfaces/mcp_server.py`.
4. Core governance docs (`docs/README.md`, `project.md`, `architecture.md`, `invariants.md`, `decisions.md`, `status.md`) & SOPs (`docs/sops/`).
5. Auto-generated human views (`docs/generated/*.md` — **never edit manually**).

## 4. Standard Entrypoints & Verification

```bash
# Live counts (what exists right now)
python3 interfaces/cli.py stats --json

# Topic-to-data research router (follow skills/tcm-crc-research/SKILL.md & SOP-02)
python3 interfaces/cli.py match-topic "结直肠癌 化疗 周围神经毒性 中药 减毒增效" --json

# Answer the 4 core questions for any resource ID
python3 interfaces/cli.py describe <id> --json
python3 interfaces/cli.py schema <dictionary_or_table_id> --json
python3 interfaces/cli.py download-plan <id_or_playbook_id> --mirror cn --json
python3 interfaces/cli.py traps --json

# Zero-network SQL readback on materialized L0 CRC tables
python3 interfaces/cli.py sql "SELECT norm_syndrome, COUNT(*) AS n FROM crc_clinical_cases GROUP BY norm_syndrome ORDER BY n DESC LIMIT 10"

# MCP server (11 tools) & mandatory pre-commit deterministic audit gate
python3 interfaces/mcp_server.py
bash scripts/verify.sh
```
