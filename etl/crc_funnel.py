#!/usr/bin/env python3
"""crc_funnel.py — Deterministic 3-Layer Colorectal Cancer (CRC) × TCM Semantic Funnel.

Implements the repository's constitutional CRC extraction & normalization pipeline:
  - Layer 1 (L1-Direct-CRC):
      Modern Chinese/English CRC diagnoses (guarding against duodenal/small-intestine
      false positives like 十二指肠癌/回肠癌), ICD-10 (C18-C20), ICD-11 (2B90-2B92),
      MeSH (D015179/D003110/D012004), UMLS (C0009402/C0009375/C0034885), 12 standard
      CRC cell lines, and classical TCM equivalents (锁肛痔/盘肛痈/肛门岩/肠蕈/肠覃/脏毒)
      guarded by benign anorectal (simple hemorrhoids/fissure/acute dysentery) and pure
      gynecological exclusions.
  - Layer 2 (L2-Peri-Treatment-CRC):
      Standard CRC chemotherapy/targeted regimens (FOLFOX/FOLFIRI/CAPEOX/XELOX,
      oxaliplatin, irinotecan, capecitabine, regorafenib, fruquintinib, cetuximab, LARS)
      co-occurring with intestinal/GI cancer or core CTCAE toxicities (OIPN/CID/HFS),
      excluding records explicitly anchored only to non-CRC primaries (e.g. breast/lung).
  - Layer 3 (L3 Normalization & Provenance):
      Maps colloquial complaints -> GB/T 16751 standard four-exam terms, aligns TCM
      syndromes against the 148/1,027 ontology tables, tags CTCAE v5.0 toxicity keys,
      and injects mandatory provenance (`source_dataset`, `source_id`, `source_license`,
      `funnel_tier`, `matched_anchors`, `record_sha256`).
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

# Explicit modern Chinese CRC terms (negative lookbehind prevents 十二指肠癌 / 小肠癌 / 空肠癌 / 回肠癌)
MODERN_CRC_ZH_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("zh:结直肠癌", re.compile(r"(?:结直肠|結直腸)(?:癌|恶性肿瘤|惡性腫瘤|腺癌|腺瘤癌变|腺瘤癌變)")),
    ("zh:结肠癌", re.compile(r"(?:升|降|横|橫|乙状|乙狀)?(?:结肠|結腸)(?:癌|恶性肿瘤|惡性腫瘤|腺癌|肿瘤伴恶变)")),
    ("zh:直肠癌", re.compile(r"(?:直肠|直腸)(?:癌|恶性肿瘤|惡性腫瘤|腺癌|类癌|類癌)")),
    ("zh:大肠癌", re.compile(r"(?:大肠|大腸)(?:癌|恶性肿瘤|惡性腫瘤|腺癌)")),
    ("zh:盲肠或肛管癌", re.compile(r"(?:盲肠|盲腸|肛管|肛门|肛門)(?:癌|恶性肿瘤|惡性腫瘤|鳞癌|鱗癌|腺癌)")),
    ("zh:肠癌", re.compile(r"(?<!十二指)(?<!小)(?<!空)(?<!回)(?:肠癌|腸癌)")),
]

NON_CRC_GI_FALSE_POSITIVES_RE = re.compile(r"(?:十二指[肠腸]癌|小[肠腸]癌|空[肠腸]癌|回[肠腸]癌)")

MODERN_CRC_EN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "en:colorectal_cancer",
        re.compile(
            r"\b(?:colorectal|colon|rectal|cecal|sigmoid|anal)\s+"
            r"(?:neoplasms?|cancers?|adenocarcinomas?|carcinomas?|tumou?rs?)\b",
            re.IGNORECASE,
        ),
    ),
    # Case-sensitive CRC acronym bounded and guarded against CRC32 / checksum noise
    ("en:CRC", re.compile(r"(?<![A-Za-z0-9_-])CRC(?![A-Za-z0-9_-])")),
]

CRC_CHECKSUM_NOISE_RE = re.compile(r"\b(?:checksum|cyclic\s+redundancy|crc16|crc32)\b", re.IGNORECASE)

STANDARD_CODE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("icd10:C18-C20", re.compile(r"\bC(?:18|19|20)(?:\.[0-9A-Za-z]+)?\b")),
    ("icd11:2B90-2B92", re.compile(r"\b2B9[012](?:\.[0-9A-Za-z]+)?\b")),
    ("mesh:CRC", re.compile(r"\bD0(?:15179|03110|12004)\b")),
    ("umls:CRC", re.compile(r"\bC00(?:09402|09375|34885)\b")),
]

CELL_LINE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("cell:HCT116", re.compile(r"\bHCT-?116\b", re.IGNORECASE)),
    ("cell:HT-29", re.compile(r"\bHT-?29\b", re.IGNORECASE)),
    ("cell:SW480", re.compile(r"\bSW-?480\b", re.IGNORECASE)),
    ("cell:SW620", re.compile(r"\bSW-?620\b", re.IGNORECASE)),
    ("cell:LoVo", re.compile(r"\bLoVo\b")),
    ("cell:Caco-2", re.compile(r"\bCaco-?2\b", re.IGNORECASE)),
    ("cell:DLD-1", re.compile(r"\bDLD-?1\b", re.IGNORECASE)),
    ("cell:RKO", re.compile(r"\bRKO\b")),
    ("cell:HCT-8", re.compile(r"\bHCT-?8\b", re.IGNORECASE)),
    ("cell:LS174T", re.compile(r"\bLS-?174T\b", re.IGNORECASE)),
    ("cell:CT26", re.compile(r"\bCT-?26\b")),
    ("cell:MC38", re.compile(r"\bMC-?38\b")),
]

# Classical TCM synonyms split by specificity
HIGH_SPEC_CLASSICAL_TERMS: list[tuple[str, re.Pattern[str]]] = [
    ("tcm_classic:锁肛痔", re.compile(r"(?:锁肛痔|鎖肛痔)")),
    ("tcm_classic:盘肛痈", re.compile(r"(?:盘肛痈|盤肛癰)")),
    ("tcm_classic:肛门岩", re.compile(r"(?:肛门|肛門)(?:岩|癌)")),
]

CONTEXTUAL_CLASSICAL_TERMS: list[tuple[str, re.Pattern[str]]] = [
    ("tcm_classic:肠蕈", re.compile(r"(?:肠蕈|腸蕈)")),
    ("tcm_classic:肠覃", re.compile(r"(?:肠覃|腸覃)")),
    # Guard against 脾脏毒热 / 肝脏毒 / 五脏毒邪 lexical collisions
    ("tcm_classic:脏毒", re.compile(r"(?<![脾肝心肺肾腎五六腑])(?:脏毒|臟毒)")),
]

NEOPLASTIC_MASS_CONTEXT_RE = re.compile(
    r"(?:息肉|恶气|恶肉|癖而内著|积聚|癥瘕|症瘕|肿块|硬块|坚硬|锁紧|狭窄|细而带扁|翻花|"
    r"癌|瘤|岩|久治不愈|日渐消瘦|形销骨立|肠外|肠内|肛门内外)"
)

BENIGN_ANORECTAL_ONLY_RE = re.compile(
    r"(?:单纯(?:内痔|外痔|混合痔|肛裂)|血栓性外痔|急性细菌性痢疾|阿米巴痢疾|小儿水泻|小儿脓血痢|目内生疮|眼内生疮|金疮)"
)

PURE_GYNECOLOGY_ONLY_RE = re.compile(
    r"(?:卵巢囊肿|子宫肌瘤|附件囊肿)"
)

# Layer 2: Peri-treatment CRC regimens & post-op syndromes
CRC_REGIMEN_RE = re.compile(
    r"(?:\bFOLFOX(?:IRI|4|6)?\b|\bFOLFIRI\b|\bCAPEOX\b|\bXELOX\b|\bTAS-?102\b|"
    r"奥沙利铂|oxaliplatin|伊立替康|irinotecan|卡培他滨|capecitabine|"
    r"瑞戈非尼|regorafenib|呋喹替尼|fruquintinib|西妥昔单抗|cetuximab|"
    r"低位前切除综合征|\bLARS\b|直肠保肛术后)",
    re.IGNORECASE,
)

CRC_PERI_CONTEXT_RE = re.compile(
    r"(?:肠道|大肠|结肠|直肠|肛门|造口|消化道恶性肿瘤|周围神经毒性|周围神经病变|手足麻木|"
    r"迟发性腹泻|手足综合征|\bOIPN\b|\bCID\b|\bHFS\b)",
    re.IGNORECASE,
)

OTHER_PRIMARY_CANCER_RE = re.compile(
    r"(?:乳腺癌|肺癌|非小细胞肺癌|小细胞肺癌|胃癌|食管癌|肝细胞癌|原发性肝癌|胰腺癌|"
    r"卵巢癌|宫颈癌|前列腺癌|白血病|淋巴瘤|鼻咽癌|胶质瘤)"
)

CTCAE_RULES: dict[str, re.Pattern[str]] = {
    "oipn": re.compile(
        r"(?:周围神经|手足麻木|手脚发麻|手脚麻木|四肢麻木|肢端麻木|指端麻木|手指发麻|感觉异常|遇冷加重|奥沙利铂.*麻|\bOIPN\b)",
        re.IGNORECASE,
    ),
    "cid": re.compile(
        r"(?:化疗相关性腹泻|迟发性腹泻|伊立替康.*泻|水样便|腹泻不止|化疗后.*(?:腹泻|拉水|水泻)|\bCID\b)",
        re.IGNORECASE,
    ),
    "hfs": re.compile(r"(?:手足综合征|手足皮肤反应|掌跖红斑|手脚脱皮开裂|卡培他滨.*手足|\bHFS\b)", re.IGNORECASE),
    "wbc": re.compile(r"(?:白细胞减少|中性粒细胞减少|粒缺|骨髓抑制|\bleukopenia\b|\bneutropenia\b)", re.IGNORECASE),
    "plt": re.compile(r"(?:血小板减少|\bthrombocytopenia\b)", re.IGNORECASE),
    "alt": re.compile(r"(?:转氨酶升高|肝功能损伤|药物性肝损伤|\bALT\s*升高)", re.IGNORECASE),
}


@dataclass
class FunnelMatch:
    matched: bool
    funnel_tier: str | None = None
    matched_anchors: list[str] = field(default_factory=list)
    exclusion_reason: str | None = None
    norm_syndromes: list[str] = field(default_factory=list)
    standard_tcm_symptoms: list[str] = field(default_factory=list)
    ctcae_keys: list[str] = field(default_factory=list)


class CRCSemanticFunnel:
    """Deterministic 3-layer CRC × TCM filter, normalizer, and provenance injector."""

    def __init__(self, repo_root: Path = ROOT) -> None:
        self.repo_root = repo_root
        self.syndrome_vocab: list[str] = self._load_syndrome_vocab()
        self.colloquial_map: list[tuple[str, str]] = self._load_colloquial_map()

    def _load_syndrome_vocab(self) -> list[str]:
        terms: set[str] = set()
        vocab_148 = self.repo_root / "db" / "ontology" / "syndrome_vocab_148.txt"
        if vocab_148.exists():
            for ln in vocab_148.read_text(encoding="utf-8").splitlines():
                s = ln.strip()
                if len(s) >= 2:
                    terms.add(s)
        syn_1027 = self.repo_root / "db" / "ontology" / "syndromes_1027.jsonl"
        if syn_1027.exists():
            for ln in syn_1027.read_text(encoding="utf-8").splitlines():
                if not ln.strip():
                    continue
                obj = json.loads(ln)
                name = str(obj.get("Name", "")).strip()
                if len(name) >= 2:
                    terms.add(name)
        return sorted(terms, key=len, reverse=True)

    def _load_colloquial_map(self) -> list[tuple[str, str]]:
        pairs: list[tuple[str, str]] = []
        tsv_path = self.repo_root / "db" / "ontology" / "symptom_mapping_gbt.tsv"
        if tsv_path.exists():
            with tsv_path.open("r", encoding="utf-8") as f:
                for row in csv.DictReader(f, delimiter="\t"):
                    c_term = row.get("colloquial_expression", "").strip()
                    s_term = row.get("standard_tcm_symptom", "").strip()
                    if c_term and s_term:
                        pairs.append((c_term, s_term))
        pairs.sort(key=lambda x: len(x[0]), reverse=True)
        return pairs

    def evaluate(self, text: str, allow_l2_peri_treatment: bool = True) -> FunnelMatch:
        """Evaluates free or structured text through L1 -> L2 -> L3 CRC semantic gates."""
        if not text or not text.strip():
            return FunnelMatch(matched=False, exclusion_reason="empty_text")

        l1_anchors: list[str] = []

        # 1. Modern Chinese CRC diagnoses
        for label, pat in MODERN_CRC_ZH_PATTERNS:
            if pat.search(text):
                l1_anchors.append(label)

        # Guard: if ONLY matched duodenal/small-intestine cancer and no colorectal anchor
        if not l1_anchors and NON_CRC_GI_FALSE_POSITIVES_RE.search(text):
            return FunnelMatch(matched=False, exclusion_reason="non_crc_small_intestine_cancer")

        # 2. Modern English CRC diagnoses
        for label, pat in MODERN_CRC_EN_PATTERNS:
            if pat.search(text):
                if label == "en:CRC" and CRC_CHECKSUM_NOISE_RE.search(text):
                    continue
                l1_anchors.append(label)

        # 3. Standard ICD / MeSH / UMLS codes & 12 CRC cell lines
        for label, pat in STANDARD_CODE_PATTERNS:
            if pat.search(text):
                l1_anchors.append(label)
        for label, pat in CELL_LINE_PATTERNS:
            if pat.search(text):
                l1_anchors.append(label)

        # 4. Classical TCM disease equivalents with benign/gynecological exclusion gates
        for label, pat in HIGH_SPEC_CLASSICAL_TERMS:
            if pat.search(text):
                l1_anchors.append(label)

        for label, pat in CONTEXTUAL_CLASSICAL_TERMS:
            if not pat.search(text):
                continue
            if BENIGN_ANORECTAL_ONLY_RE.search(text) and not l1_anchors:
                return FunnelMatch(matched=False, exclusion_reason=f"benign_anorectal_exclusion:{label}")
            if label in ("tcm_classic:肠覃", "tcm_classic:肠蕈") and PURE_GYNECOLOGY_ONLY_RE.search(text) and not l1_anchors:
                return FunnelMatch(matched=False, exclusion_reason=f"pure_gynecology_exclusion:{label}")
            if label == "tcm_classic:脏毒":
                if NEOPLASTIC_MASS_CONTEXT_RE.search(text):
                    l1_anchors.append(label)
                elif not l1_anchors:
                    return FunnelMatch(matched=False, exclusion_reason="ambiguous_zangdu_without_neoplastic_context")
            else:
                # 肠蕈 / 肠覃 in classical texts or mass context
                if NEOPLASTIC_MASS_CONTEXT_RE.search(text) or "灵枢" in text or "水胀" in text:
                    l1_anchors.append(label)

        if l1_anchors:
            return self._enrich_l3(text, "L1-Direct-CRC", sorted(set(l1_anchors)))

        # Layer 2: Peri-treatment regimen + GI/CTCAE toxicity co-occurrence
        if allow_l2_peri_treatment and CRC_REGIMEN_RE.search(text):
            if OTHER_PRIMARY_CANCER_RE.search(text):
                return FunnelMatch(matched=False, exclusion_reason="other_primary_cancer_regimen")
            if CRC_PERI_CONTEXT_RE.search(text):
                reg_hits = sorted({f"regimen:{m.group(0)}" for m in CRC_REGIMEN_RE.finditer(text)})
                return self._enrich_l3(text, "L2-Peri-Treatment-CRC", reg_hits)

        return FunnelMatch(matched=False, exclusion_reason="no_crc_anchor")

    def _enrich_l3(self, text: str, tier: str, anchors: list[str]) -> FunnelMatch:
        syndromes: list[str] = []
        seen_syn: set[str] = set()
        for syn in self.syndrome_vocab:
            if syn in text and syn not in seen_syn:
                syndromes.append(syn)
                seen_syn.add(syn)
                if len(syndromes) >= 6:
                    break

        std_symptoms: list[str] = []
        seen_sym: set[str] = set()
        for col, std in self.colloquial_map:
            if col in text and std not in seen_sym:
                std_symptoms.append(std)
                seen_sym.add(std)

        ctcae_hits = [key for key, pat in CTCAE_RULES.items() if pat.search(text)]

        return FunnelMatch(
            matched=True,
            funnel_tier=tier,
            matched_anchors=anchors,
            norm_syndromes=syndromes,
            standard_tcm_symptoms=std_symptoms,
            ctcae_keys=ctcae_hits,
        )

    @staticmethod
    def compute_record_sha256(payload: dict[str, Any]) -> str:
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def inject_provenance(
        self,
        record: dict[str, Any],
        *,
        source_dataset: str,
        source_id: str,
        source_license: str,
        match: FunnelMatch,
    ) -> dict[str, Any]:
        """Injects mandatory audit provenance fields into a normalized L0 record."""
        if not source_dataset or not source_id or not source_license:
            raise ValueError("source_dataset, source_id, and source_license must all be non-empty")
        enriched = dict(record)
        base_hash = self.compute_record_sha256(enriched)
        enriched["source_dataset"] = source_dataset
        enriched["source_id"] = str(source_id)
        enriched["source_license"] = source_license
        enriched["funnel_tier"] = match.funnel_tier or "L1-Direct-CRC"
        enriched["matched_anchors"] = list(match.matched_anchors)
        if match.norm_syndromes and "norm_syndromes" not in enriched:
            enriched["norm_syndromes"] = list(match.norm_syndromes)
        if match.ctcae_keys and "ctcae_keys" not in enriched:
            enriched["ctcae_keys"] = list(match.ctcae_keys)
        enriched["record_sha256"] = base_hash
        return enriched
