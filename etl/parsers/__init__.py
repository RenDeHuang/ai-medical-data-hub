"""Heterogeneous raw dataset parsers for TCM-CRC AI Data Hub."""
from .classics import ClassicalPassage, iter_mcm_directory, parse_mcm_book_text
from .pharmacology import (
    build_kg_triple,
    deduplicate_kg_triples,
    validate_kg_triple,
    write_kg_tsv,
)
from .tabular_jsonl import (
    iter_delimited,
    iter_json_or_jsonl,
    iter_parquet_records,
    iter_xlsx_records,
    parse_hash_pseudo_json,
    repair_symptom_ner_row,
    zhongjing_to_sft_messages,
)

__all__ = [
    "ClassicalPassage",
    "build_kg_triple",
    "deduplicate_kg_triples",
    "iter_delimited",
    "iter_json_or_jsonl",
    "iter_mcm_directory",
    "iter_parquet_records",
    "iter_xlsx_records",
    "parse_hash_pseudo_json",
    "parse_mcm_book_text",
    "repair_symptom_ner_row",
    "validate_kg_triple",
    "write_kg_tsv",
    "zhongjing_to_sft_messages",
]
