# Security, Privacy & Data Compliance Policy

## Scope

This repository (`ai-medical-data-hub` / 中医结直肠癌专属 AI 数据库) distributes **code, machine-readable contracts, verified public metadata registries, clinical terminology ontologies, and strictly de-identified open-license research packs**.

## Zero-Tolerance Red Lines

1. **No Patient Identifiable Information (PII / PHI)**: Never commit names, medical record numbers, ID numbers, phone numbers, home addresses, private doctor emails, hospital-internal patient cohorts, or non-de-identified clinical notes.
2. **No Copyrighted Full Texts**: Never commit copyrighted clinical guideline PDFs (e.g., CSCO, NCCN, CACM paid monographs), commercial textbooks, or paywalled journal full-text PDFs/abstracts. Only public bibliographic metadata, standard codes, and official acquisition links are allowed.
3. **No Personal Machine Leakage**: Never commit absolute local filesystem paths (e.g., `/Users/<name>/...`, `C:\Users\...`), API keys, tokens, or internal cluster credentials.
4. **Strict License Isolation**: Code and scripts are licensed under `MIT` (`LICENSE`). Data files under `db/packs/` and `db/ontology/` strictly preserve their upstream licenses (e.g., `CC BY-NC-SA 4.0`, `CC BY 4.0`, `Public Domain`) as declared in `db/packs/crc-tcm/LICENSE_DATA.md` and `contracts/storage_compliance_policy.json`.

## Reporting an Issue

If you discover any privacy risk, licensing conflict, broken attribution, or security issue:

1. Do **not** republish sensitive data publicly.
2. Open a minimal issue or contact the repository maintainer via GitHub (`RenDeHuang/ai-medical-data-hub`) referencing the exact file path and line number.
3. Maintainers will audit, scrub git history if required, and issue a remediation commit verified by `bash scripts/verify.sh`.
