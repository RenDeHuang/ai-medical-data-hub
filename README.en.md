# TCM-CRC AI Data Hub (`ai-medical-data-hub` · v3.0)

[中文](README.md) | [English](README.en.md)

> **An AI-First Single-Source-of-Truth (SSOT) Research & Data Hub for Traditional Chinese Medicine in Colorectal Cancer (CRC).**
>
> Designed so any AI agent or researcher inspecting this repository can deterministically answer five core questions without scraping prose docs or hallucinating schemas:
> 1. **Where to download?** (Official endpoints, China `hf-mirror` acceleration, runnable commands, auth/license flags, and CRC subset extraction rules)
> 2. **What data exists?** (Structured concentric tiers: `L0-CRC-Core`, `L1-CRC-Adjacent`, `L2-TCM-Foundation`)
> 3. **What is it useful for?** (Six unified pillars — **clinical datasets, training corpora & open TCM/medical models, classical texts & KGs, clinical guidelines & standards, licensing exams & benchmarks, and pharmacology/microbiome multi-omics** — mapped to 7 CRC research playbooks)
> 4. **What is its exact structure?** (SHA-256-verified JSON Data Dictionaries with column definitions, primary/join keys, and real sample records)
> 5. **How to analyze a CRC research topic?** (Actionable `SOP-02`, `skills/tcm-crc-research/SKILL.md`, zero-dependency CLI, and an 11-tool Stdio MCP Server)

![TCM-CRC AI Data Hub Architecture](assets/fig1_architecture.jpg)

---

## Navigation (Single-Owner Documentation Architecture)

All dynamic counts and catalogs are compiled deterministically from SSOT by `python3 etl/compile_db.py` into [`docs/generated/`](docs/generated/) — never hand-duplicated in prose:

- **AI Agent Protocol**: [`AGENTS.md`](AGENTS.md) & [`skills/tcm-crc-research/SKILL.md`](skills/tcm-crc-research/SKILL.md)
- **Whitepaper (v1.0, Chinese)**: [`docs/whitepapers/tcm-crc-ai-hub-whitepaper.md`](docs/whitepapers/tcm-crc-ai-hub-whitepaper.md)
- **Live Compiled Views**:
  - [`docs/generated/CATALOG_SUMMARY.md`](docs/generated/CATALOG_SUMMARY.md) — Live counts by CRC tier, pillar, hosting tier, and built-in SQLite tables
  - [`docs/generated/CRC_CORE_DATASETS.md`](docs/generated/CRC_CORE_DATASETS.md) — `L0-CRC-Core` dedicated colorectal cancer assets
  - [`docs/generated/OPEN_MODELS_AND_GUIDELINES.md`](docs/generated/OPEN_MODELS_AND_GUIDELINES.md) — Open TCM/medical LLMs & CRC clinical practice guideline anchors
  - [`docs/generated/DATA_DICTIONARIES_INDEX.md`](docs/generated/DATA_DICTIONARIES_INDEX.md) — Verified L0 Data Dictionaries
  - [`docs/generated/KNOWN_TRAPS_BLACKLIST.md`](docs/generated/KNOWN_TRAPS_BLACKLIST.md) — Fake-open repos, dirty schemas, leakage guards & red lines
- **Governance & SOPs**: [`docs/README.md`](docs/README.md), [`docs/sops/`](docs/sops/), [`contracts/`](contracts/), [`hub-manifest.json`](hub-manifest.json)

---

## 30-Second Quickstart (Zero External Dependencies — Python 3 Stdlib Only)

```bash
git clone https://github.com/RenDeHuang/ai-medical-data-hub.git
cd ai-medical-data-hub

# Live SSOT inventory
python3 interfaces/cli.py stats --json

# Match a TCM-CRC research topic to playbooks, L0/L1/L2 datasets, open models, guidelines & traps
python3 interfaces/cli.py match-topic "oxaliplatin peripheral neuropathy TCM integrative mechanism" --json

# Answer all 4 core questions for any dataset / model / guideline ID
python3 interfaces/cli.py describe tcm-crc-ai --json
python3 interfaces/cli.py schema tcm_sd_crc_292 --json
python3 interfaces/cli.py download-plan crc_pharmacology_microbiome_mechanism --mirror global --json

# Query materialized L0 tables directly via read-only SQL
python3 interfaces/cli.py sql "SELECT norm_syndrome, COUNT(*) AS n FROM crc_clinical_cases GROUP BY norm_syndrome ORDER BY n DESC LIMIT 10"

# Launch the 11-tool Stdio MCP server
python3 interfaces/mcp_server.py

# Run the deterministic verification & privacy-leak audit gate
bash scripts/verify.sh
```

---

## Licensing & Compliance

- **Code, Contracts, CLI, MCP & Verification Scripts**: [`MIT License`](LICENSE) (see [`NOTICE`](NOTICE)).
- **Data Packs (Strict Upstream License Isolation)**: Materialized datasets under `db/packs/crc-tcm/` preserve upstream licenses (`CC BY-NC-SA 4.0` for TCM-SD derived CRC cases/syndrome knowledge, `Public Domain` for NCI CTCAE v5.0, `CC BY 4.0` for classified PubMed metadata & symptom mappings). See [`db/packs/crc-tcm/LICENSE_DATA.md`](db/packs/crc-tcm/LICENSE_DATA.md) and [`SECURITY.md`](SECURITY.md).
- **Zero-Tolerance Red Lines**: No patient PII, no hospital-private cohorts, no personal filesystem paths, and no copyrighted clinical guideline PDFs (CSCO/NCCN/CACM entries store official metadata and retrieval links only).
