# AGENTS.md — AI Agent Operational Protocol (`ai-medical-data-hub`)

This repository is a **Pure Traditional Chinese Medicine (TCM) AI Database** (`v2.2.0`) covering **LLM Pretraining/SFT, TCM Clinical EHR, Licensing Exams & Benchmarks, Classical Texts, Herbal Pharmacology/Microbiome, Four-Exam Multimodal Vision, and a Flagship Colorectal Cancer (`crc-tcm`) Open Data Pack**.

Do **NOT** scrape the human Markdown files in `docs/`; query `db/tcm_ai_hub.sqlite`, `db/catalog_tcm.jsonl`, `interfaces/cli.py`, or `interfaces/mcp_server.py` directly.

## 1. Local Zero-Network Tables in `db/tcm_ai_hub.sqlite`

- `catalog` (`176` deduplicated verified TCM datasets/databases/standards) + `catalog_fts`
- `crc_clinical_cases` (`292` real de-identified Colorectal Cancer TCM inpatient records across `290` patients) + `crc_cases_fts`
- `crc_literature` (`3,642` classified PubMed TCM x Colorectal Cancer studies) + `crc_lit_fts`
- `syndromes` (`1,027` standard TCM syndrome definitions & manifestations; `148` core vocab in `db/ontology/syndrome_vocab_148.txt`) + `syndromes_fts`
- `symptom_mappings` (`68` colloquial Chinese complaints -> `GB/T 16751` standard four-exam symptom terms)
- `ctcae_grades` (`24` CRC chemotherapy toxicity grading rules in `db/ontology/ctcae_v5_oncology.tsv`)

## 2. Multi-Axis Filtering Keys on `catalog`

- `ai_tasks` (`ai_tasks_csv`): `CPT` (Pretraining & Classics) | `SFT` (Instruction & Consultation) | `RAG-KG` (Pharmacology, Microbiome & KG) | `Agent-EHR` (Clinical EHR, Prescriptions & CRC Agent) | `VLM` (Tongue, Herb & 3D Acupoints) | `Eval` (Exams & Benchmarks)
- `domain`: `crc-oncology` | `clinical-ehr` | `benchmarks-exam` | `classics` | `nlp-llm-kg` | `formulas` | `herb-targets` | `tongue-pulse-vlm` | `syndrome-ontology` | `metabolism-tox` | `acupuncture` | `pharmacopoeia` | `masters-cases` | `east-asia` | `meta-registry`
- `data_type`: `Structured-Clinical-EHR-Cohort` | `Instruction-Dialogue-SFT` | `Evaluation-Benchmark-QA` | `Unstructured-Text-Corpus` | `Pharmacology-Omics-Relational` | `Multimodal-Vision-Signal` | `Knowledge-Graph-Triples` | `Ontology-Terminology-Standard` | `Portal-Index-Meta`
- `hosting_tier`: `Tier-A-InRepo` | `Tier-B-OpenDownload` | `Tier-C-WebOrDUA` | `Tier-D-BrokenOrDemo`

## 3. Standard CLI & MCP Invocation

```bash
python3 interfaces/cli.py stats --json
python3 interfaces/cli.py search --domain crc-oncology --json
python3 interfaces/cli.py search --task Eval --type Evaluation-Benchmark-QA --json
python3 interfaces/cli.py sql "SELECT user_id, chief_complaint, norm_syndrome FROM crc_clinical_cases WHERE norm_syndrome='气虚血瘀证' LIMIT 5"
python3 interfaces/mcp_server.py
```
