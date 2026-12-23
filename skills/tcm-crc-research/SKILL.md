---
name: tcm-crc-research
description: Use this skill whenever an AI agent inspects this repository to find TCM Colorectal Cancer datasets, open models, classics, clinical guidelines, or exam benchmarks, answer where to download / what data exists / what it is for / what its schema is, or analyze a TCM-CRC research topic end-to-end following SOP-02.
---

# TCM-CRC Research & Data Routing Skill (`tcm-crc-research`)

Follow this deterministic procedure whenever a user asks about data availability, downloads, schemas, or designing/analyzing a Traditional Chinese Medicine × Colorectal Cancer (中医结直肠癌) research topic.

## Guardrails

1. **Never guess or scrape prose docs**: Always read SSOT via `interfaces/cli.py --json` (or MCP tools in `interfaces/mcp_server.py`).
2. **Never conflate tiers**: Keep `L0-CRC-Core` (direct CRC data), `L1-CRC-Adjacent` (oncology/VLM/pharmacology bridges), and `L2-TCM-Foundation` (general TCM pretraining/classics/exams) strictly separated. Never report L2 general TCM sample sizes as CRC clinical cohorts.
3. **Never ignore traps or compliance red lines**: Always check `cli.py traps --json`. Specifically enforce `user_id` grouping on `crc_clinical_cases` (292 records / 290 patients), exclude `Tier-D-BrokenOrDemo` entries (e.g., `tcmbench` demo-only), and respect `CC BY-NC-SA 4.0` / guideline PDF copyright boundaries.

## Workflow (Implements `docs/sops/SOP-02_CRC_TOPIC_ANALYSIS.md`)

### Step 1: Check live inventory & route the topic
Run in parallel:
```bash
python3 interfaces/cli.py stats --json
python3 interfaces/cli.py match-topic "<user_topic_keywords>" --json
```
If the user asks for a specific category (e.g., open models, guidelines, classics, exams), run targeted filters:
```bash
python3 interfaces/cli.py search --pillar training-and-models --json
python3 interfaces/cli.py search --pillar guidelines-and-standards --json
python3 interfaces/cli.py search --pillar classics-and-knowledge --json
python3 interfaces/cli.py search --pillar exams-and-benchmarks --json
python3 interfaces/cli.py search --tier L0 --json
```

### Step 2: Inspect the 4-part contract for top candidate resources
For every resource you plan to recommend, inspect its exact contract and schema:
```bash
python3 interfaces/cli.py describe <resource_id> --json
python3 interfaces/cli.py schema <dictionary_or_table_id> --json
```
This guarantees verified answers to:
- **Where to download?** (`acquisition.method`, `primary_url`, `mirror_url`, `download_cmd`, `auth_required`, `crc_extraction_rule`)
- **What data exists?** (`inventory.scale_summary`, `materialized_in_repo`, `limitations`)
- **What is it for?** (`research_utility.crc_research_tracks`, `recommended_for`, `not_suitable_for`)
- **What is its structure?** (`structure.format`, `dictionary_ref`, `fields`, `primary_key`, `join_keys`, `sample_record`)

### Step 3: Generate concrete download plan
```bash
python3 interfaces/cli.py download-plan <playbook_id_or_resource_id> --mirror cn --json
```
(Switch to `--mirror global` if the user is outside mainland China.)

### Step 4: Run zero-network empirical baseline SQL queries on L0 tables
When relevant to the topic, ground your analysis in live counts from `db/tcm_ai_hub.sqlite`:
```bash
python3 interfaces/cli.py sql "SELECT norm_syndrome, COUNT(*) AS n FROM crc_clinical_cases GROUP BY norm_syndrome ORDER BY n DESC LIMIT 10"
python3 interfaces/cli.py sql "SELECT study_type, COUNT(*) AS n FROM crc_literature GROUP BY study_type ORDER BY n DESC LIMIT 10"
python3 interfaces/cli.py sql "SELECT pmid, topics_csv, question FROM crc_if10_questions WHERE question LIKE '%免疫%' OR question LIKE '%菌群%' LIMIT 8"
```

### Step 5: Deliver the structured Research Data Blueprint
Present a concise, auditable blueprint with 6 sections:
1. **Topic Breakdown & Feasibility Rating** (High / Medium / Needs Private Clinical Cohort)
2. **Tiered Resource Table** (`L0-CRC-Core` vs `L1-CRC-Adjacent` vs `L2-TCM-Foundation`, plus Open Models & Guidelines)
3. **Executable Download & CRC Extraction Plan** (exact commands, auth, licenses)
4. **Schema, Join Keys & Live Baseline Findings** (exact columns, cross-DB bridges, live SQL stats)
5. **Traps, Leakage Guards & Reporting Standards** (applicable `TRAP-xxx`, `user_id` grouping, `TRIPOD+AI` / `CONSORT-AI`)
6. **Next-Step Analysis / Modeling Pipeline** (ready to execute in Python or hand off to `med-autoscience`)
