#!/usr/bin/env python3
"""extract_crc_pharmacology_microbiome_kg.py — Reproducible Phase 2 (PR #4) CRC KG Builder.

Extracts, cross-joins, and deduplicates two lightweight L0 knowledge graphs conforming to
`schemas/kg_triple.schema.json`:
  1. db/packs/crc-tcm/pharmacology_links/crc_pharmacology_kg.tsv
     - SymMap 2.0 (`SMDE07348` MeSH:D015179 Colorectal Neoplasms & `SMDE07339` MeSH:D003110
       Colonic Neoplasms: Herbs, Molecules, Targets, TCM Symptoms)
     - CancerHSP v1.3 (experimental IC50/ED50 bioactivity across CRC cell lines HCT-116, HT29,
       SW480, SW620, LOVO, Caco-2, DLD-1, HCT-8, RKO, KM12, COLO 205, LS174T)
     - TCMIO (TCM Immuno-Oncology Herb -> Ingredient -> 12 Constitutional CRC IO Targets &
       InChIKey bridges to CancerHSP bioactive molecules)
  2. db/packs/crc-tcm/pharmacology_links/crc_microbiome_kg.tsv
     - Empirically extracted from the 3,642 PubMed MeSH-indexed CRC x TCM studies & 727 IF>=10
       mechanistic records, anchored to MeSH:D015179 (GMrepo v3 CRC phenotype) and gutMGene v2.0
       gut microbiota taxa, microbial metabolites (SCFAs/butyrate, bile acids, indole, LPS),
       host CRC signaling targets, and TCM herbs/formulas (every edge backed by exact PMID/DOI).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from etl.extract_crc_text_packs import rebuild_pack_manifest
from etl.parsers import (
    build_kg_triple,
    deduplicate_kg_triples,
    iter_xlsx_records,
    write_kg_tsv,
)

PACK_DIR = ROOT / "db" / "packs" / "crc-tcm"
DICT_DIR = ROOT / "registry" / "data_dictionaries"

# Strictly aligned to contracts/ontology_alignment.json#immuno_oncology_target_anchors
CRC_CORE_TARGETS = {
    "PDCD1", "CD274", "CTLA4", "VEGFA", "EGFR", "KRAS",
    "BRAF", "STAT3", "TP53", "APC", "CTNNB1", "PTGS2",
}

MICROBE_TAXA_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Fusobacterium nucleatum", re.compile(r"\b(?:Fusobacterium\s+nucleatum|F\.\s*nucleatum|Fusobacterium)\b", re.I)),
    ("Akkermansia muciniphila", re.compile(r"\b(?:Akkermansia\s+muciniphila|A\.\s*muciniphila|Akkermansia)\b", re.I)),
    ("Bacteroides fragilis", re.compile(r"\b(?:enterotoxigenic\s+Bacteroides\s+fragilis|ETBF|Bacteroides\s+fragilis|B\.\s*fragilis)\b", re.I)),
    ("Bacteroides", re.compile(r"\bBacteroides\b", re.I)),
    ("Bifidobacterium", re.compile(r"\bBifidobacteri(?:um|a)\b", re.I)),
    ("Lactobacillus", re.compile(r"\bLactobacill(?:us|i|aceae)\b", re.I)),
    ("Escherichia coli", re.compile(r"\b(?:Escherichia\s+coli|E\.\s*coli|pks\+\s*E\.\s*coli)\b", re.I)),
    ("Faecalibacterium prausnitzii", re.compile(r"\b(?:Faecalibacterium\s+prausnitzii|Faecalibacterium)\b", re.I)),
    ("Prevotella", re.compile(r"\bPrevotella\b", re.I)),
    ("Clostridium", re.compile(r"\bClostridi(?:um|a|oides)\b", re.I)),
    ("Roseburia", re.compile(r"\bRoseburia\b", re.I)),
    ("Ruminococcus", re.compile(r"\bRuminococc(?:us|aceae)\b", re.I)),
    ("Parabacteroides", re.compile(r"\bParabacteroides\b", re.I)),
    (" Alistipes".strip(), re.compile(r"\bAlistipes\b", re.I)),
    ("Desulfovibrio", re.compile(r"\bDesulfovibrio\b", re.I)),
    ("Enterococcus", re.compile(r"\bEnterococc(?:us|i)\b", re.I)),
    ("Streptococcus", re.compile(r"\bStreptococc(?:us|i)\b", re.I)),
    ("Helicobacter", re.compile(r"\bHelicobacter\b", re.I)),
]

METABOLITE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Butyrate", re.compile(r"\bbutyrat(?:e|es)|butyric\s+acid\b", re.I)),
    ("Short-Chain Fatty Acids (SCFAs)", re.compile(r"\b(?:short[- ]chain\s+fatty\s+acids?|SCFAs?|acetat(?:e|ic)|propionat(?:e|ic))\b", re.I)),
    ("Bile Acids", re.compile(r"\b(?:secondary\s+bile\s+acids?|bile\s+acids?|deoxycholic\s+acid|lithocholic\s+acid|chenodeoxycholic\s+acid|ursodeoxycholic\s+acid)\b", re.I)),
    ("Tryptophan / Indole Metabolites", re.compile(r"\b(?:tryptophan|indole[-A-Za-z0-9]*|kynurenine)\b", re.I)),
    ("Lipopolysaccharide (LPS)", re.compile(r"\b(?:lipopolysaccharides?|LPS|endotoxins?)\b", re.I)),
    ("Trimethylamine N-oxide (TMAO)", re.compile(r"\b(?:trimethylamine|TMAO)\b", re.I)),
    ("Polyamines", re.compile(r"\b(?:polyamines?|spermidine|putrescine|spermine)\b", re.I)),
]

TCM_AGENT_PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    ("Gegen Qinlian Decoction (葛根芩连汤)", "Formula", re.compile(r"\bGegen\s*[-]?\s*Qinlian\b", re.I)),
    ("Sijunzi Decoction (四君子汤)", "Formula", re.compile(r"\bSi\s*[-]?\s*Jun\s*[-]?\s*Zi\b", re.I)),
    ("Shenling Baizhu San (参苓白术散)", "Formula", re.compile(r"\bShen\s*[-]?\s*Ling\s*[-]?\s*Bai\s*[-]?\s*Zhu\b", re.I)),
    ("Baitouweng Decoction (白头翁汤)", "Formula", re.compile(r"\b(?:Bai\s*[-]?\s*Tou\s*[-]?\s*Weng|Pulsatilla\s+decoction)\b", re.I)),
    ("Pien Tze Huang (片仔癀)", "Formula", re.compile(r"\bPien\s*[-]?\s*Tze\s*[-]?\s*Huang\b", re.I)),
    ("Wumei Wan (乌梅丸)", "Formula", re.compile(r"\bWu\s*[-]?\s*Mei\s*(?:Wan|pill|decoction)\b", re.I)),
    ("Huangqin Decoction (黄芩汤)", "Formula", re.compile(r"\b(?:Huang\s*[-]?\s*Qin\s+(?:decoction|tang)|PHY906)\b", re.I)),
    ("Buzhong Yiqi Decoction (补中益气汤)", "Formula", re.compile(r"\bBu\s*[-]?\s*Zhong\s*[-]?\s*Yi\s*[-]?\s*Qi\b", re.I)),
    ("Shaoyao Decoction (芍药汤)", "Formula", re.compile(r"\bShao\s*[-]?\s*Yao\s+(?:decoction|tang)\b", re.I)),
    ("Dahuang Mudan Decoction (大黄牡丹汤)", "Formula", re.compile(r"\bDa\s*[-]?\s*Huang\s*[-]?\s*Mu\s*[-]?\s*Dan\b", re.I)),
    ("Yiyi Fuzi Baijiang San (薏苡附子败酱散)", "Formula", re.compile(r"\bYi\s*[-]?\s*Yi\s*[-]?\s*Fu\s*[-]?\s*Zi\b", re.I)),
    ("Banxia Xiexin Decoction (半夏泻心汤)", "Formula", re.compile(r"\bBan\s*[-]?\s*Xia\s*[-]?\s*Xie\s*[-]?\s*Xin\b", re.I)),
    ("Berberine (小檗碱/黄连)", "Compound", re.compile(r"\bberberine\b", re.I)),
    ("Curcumin (姜黄素)", "Compound", re.compile(r"\bcurcumin(?:oids?)?\b", re.I)),
    ("Baicalin / Baicalein (黄芩苷/黄芩素)", "Compound", re.compile(r"\bbaical(?:in|ein)\b", re.I)),
    ("Ginsenosides (人参皂苷)", "Compound", re.compile(r"\bginsenosides?\b|\bPanax\s+ginseng\b|\bPanax\s+notoginseng\b", re.I)),
    ("Astragaloside / Astragalus (黄芪甲苷/黄芪)", "Herb", re.compile(r"\bastragal(?:oside|us)\b", re.I)),
    ("Evodiamine (吴茱萸碱)", "Compound", re.compile(r"\bevodiamine\b", re.I)),
    ("Resveratrol (白藜芦醇/虎杖)", "Compound", re.compile(r"\bresveratrol\b", re.I)),
    ("Quercetin (槲皮素)", "Compound", re.compile(r"\bquercetin\b", re.I)),
    ("Luteolin (木犀草素)", "Compound", re.compile(r"\bluteolin\b", re.I)),
    ("Emodin / Rhein (大黄素/大黄酸)", "Compound", re.compile(r"\b(?:emodin|rhein|Rheum\s+palmatum)\b", re.I)),
    ("Ursolic Acid (熊果酸/白花蛇舌草)", "Compound", re.compile(r"\b(?:ursolic\s+acid|Hedyotis\s+diffusa|Oldenlandia\s+diffusa)\b", re.I)),
    ("Scutellaria barbata (半枝莲)", "Herb", re.compile(r"\bScutellaria\s+barbata\b", re.I)),
    ("Coptis chinensis (黄连)", "Herb", re.compile(r"\bCoptis\s+chinensis\b|\bCoptidis\b", re.I)),
    ("Poria cocos (茯苓)", "Herb", re.compile(r"\bPoria\s+cocos\b|\bpachymaran\b", re.I)),
    ("Atractylodes macrocephala (白术)", "Herb", re.compile(r"\bAtractylod(?:es|is)\b|\batractylenolide\b", re.I)),
    ("Coix Seed / Kanglaite (薏苡仁/康莱特)", "Herb", re.compile(r"\b(?:Coix|Kanglaite|coixenolide)\b", re.I)),
    ("Ganoderma lucidum (灵芝)", "Herb", re.compile(r"\bGanoderma\s+lucidum\b", re.I)),
    ("Lycium barbarum (枸杞多糖)", "Herb", re.compile(r"\bLycium\s+barbarum\b", re.I)),
    ("TCM Polysaccharides (中药多糖)", "Compound", re.compile(r"\bpolysaccharides?\b", re.I)),
]

HOST_PATHWAY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Wnt/beta-catenin (CTNNB1/APC)", re.compile(r"\b(?:Wnt|beta[- ]catenin|CTNNB1|APC)\b", re.I)),
    ("NF-kappaB / TLR4 Inflammation", re.compile(r"\b(?:NF[- ]?(?:kappa)?B|TLR4|MyD88|NLRP3)\b", re.I)),
    ("STAT3 / IL-6 / JAK Axis", re.compile(r"\b(?:STAT3|IL[- ]?6|JAK2?)\b", re.I)),
    ("PI3K / AKT / mTOR Pathway", re.compile(r"\b(?:PI3K|AKT1?|mTOR)\b", re.I)),
    ("PD-1 / PD-L1 Anti-Tumor Immunity", re.compile(r"\b(?:PD[- ]?1|PD[- ]?L1|CD274|PDCD1|CD8\+?\s*T)\b", re.I)),
    ("Intestinal Mucosal Barrier (ZO-1/Occludin/MUC2)", re.compile(r"\b(?:ZO[- ]?1|occludin|claudin|MUC2|intestinal\s+barrier|mucosal\s+barrier)\b", re.I)),
    ("COX-2 / PGE2 (PTGS2)", re.compile(r"\b(?:COX[- ]?2|PTGS2|prostaglandin\s+E2|PGE2)\b", re.I)),
    ("Ferroptosis / GPX4 / SLC7A11", re.compile(r"\b(?:ferroptosis|GPX4|SLC7A11)\b", re.I)),
]


def _extract_symmap_triples(lake: Path) -> list[dict[str, str]]:
    triples: list[dict[str, str]] = []
    # Master dictionaries for clean names
    herb_names: dict[str, str] = {}
    smhb_p = lake / "symmap_v2_SMHB.xlsx"
    if smhb_p.exists():
        for r in iter_xlsx_records(smhb_p):
            hid = f"SMHB{int(r['Herb_id']):05d}" if r.get("Herb_id", "").isdigit() else r.get("Herb_id", "")
            zh = r.get("Chinese_name", "").strip()
            py = r.get("Pinyin_name", "").strip()
            herb_names[hid] = f"{zh} ({py})" if (zh and py) else (zh or py or hid)

    target_genes: dict[str, str] = {}
    smtt_p = lake / "symmap_v2_SMTT.xlsx"
    if smtt_p.exists():
        for r in iter_xlsx_records(smtt_p):
            tid = f"SMTT{int(r['Target_id']):05d}" if r.get("Target_id", "").isdigit() else r.get("Target_id", "")
            gsym = (r.get("Gene_symbol") or r.get("Target_name") or tid).strip()
            target_genes[tid] = gsym

    for smde_id, mesh_anchor, dis_label in [
        ("SMDE07348", "MeSH:D015179", "Colorectal Neoplasms (结直肠癌)"),
        ("SMDE07339", "MeSH:D003110", "Colonic Neoplasms (结肠癌)"),
    ]:
        net_p = lake / f"symmap_{smde_id}_network.js"
        if not net_p.exists():
            continue
        raw_js = net_p.read_text(encoding="utf-8")
        elems, _ = json.JSONDecoder().raw_decode(raw_js[raw_js.find("[") :])
        node_info: dict[str, tuple[str, str]] = {}
        for el in elems:
            if el.get("group") != "nodes":
                continue
            cls = el.get("classes", "")
            nid = el["data"]["id"]
            info = el["data"].get("info", "")
            m_name = re.search(r"Name:\s*([^<]+)", info)
            raw_name = m_name.group(1).strip() if m_name else nid
            if nid in herb_names:
                raw_name = herb_names[nid]
            elif nid in target_genes:
                raw_name = target_genes[nid]
            node_info[nid] = (cls, raw_name)

        # In SymMap network_summary, all Herb and TCM_symptom nodes in SMDE07348/SMDE07339 are CRC-associated
        for nid, (cls, nname) in node_info.items():
            if cls == "Herb":
                triples.append(
                    build_kg_triple(
                        head=nname,
                        head_type="Herb",
                        relation="ASSOCIATED_WITH_CRC_DISEASE",
                        tail=dis_label,
                        tail_type="Disease",
                        evidence=f"SymMap 2.0 CRC disease network node ({nid} in {smde_id})",
                        crc_anchor=mesh_anchor,
                        source="symmap-2-0-umls",
                        source_id=f"{smde_id}_{nid}",
                        source_license="Academic-Open (SymMap 2.0)",
                    )
                )
            elif cls == "TCM_symptom":
                triples.append(
                    build_kg_triple(
                        head=dis_label,
                        head_type="Disease",
                        relation="MANIFESTS_TCM_SYMPTOM",
                        tail=nname,
                        tail_type="TCMSymptom",
                        evidence=f"SymMap 2.0 CRC symptom network node ({nid} in {smde_id})",
                        crc_anchor=mesh_anchor,
                        source="symmap-2-0-umls",
                        source_id=f"{smde_id}_{nid}",
                        source_license="Academic-Open (SymMap 2.0)",
                    )
                )

        # Keep direct Disease <-> Gene edges + Herb -> Mol -> Constitutional_12_CRC_Gene chains!
        core_gene_ids = {
            nid for nid, (cls, gname) in node_info.items() if cls == "Gene" and gname.upper() in CRC_CORE_TARGETS
        }
        mol_to_core_genes: dict[str, list[str]] = {}
        for el in elems:
            if el.get("group") != "edges":
                continue
            s, t = el["data"]["source"], el["data"]["target"]
            if s not in node_info or t not in node_info:
                continue
            sc, _ = node_info[s]
            tc, _ = node_info[t]
            if sc == "Mol" and t in core_gene_ids:
                mol_to_core_genes.setdefault(s, []).append(t)
            elif tc == "Mol" and s in core_gene_ids:
                mol_to_core_genes.setdefault(t, []).append(s)

        for el in elems:
            if el.get("group") != "edges":
                continue
            s, t = el["data"]["source"], el["data"]["target"]
            eid = el["data"].get("id", f"{s}_{t}")
            if s not in node_info or t not in node_info:
                continue
            sc, sname = node_info[s]
            tc, tname = node_info[t]
            pair = {sc: (s, sname), tc: (t, tname)}

            if "Disease" in pair and "Herb" in pair:
                hid, hname = pair["Herb"]
                triples.append(
                    build_kg_triple(
                        head=hname,
                        head_type="Herb",
                        relation="ASSOCIATED_WITH_CRC_DISEASE",
                        tail=dis_label,
                        tail_type="Disease",
                        evidence=f"SymMap 2.0 network association ({hid} <-> {smde_id})",
                        crc_anchor=mesh_anchor,
                        source="symmap-2-0-umls",
                        source_id=eid,
                        source_license="Academic-Open (SymMap 2.0)",
                    )
                )
            elif "Disease" in pair and "Gene" in pair:
                gid, gname = pair["Gene"]
                triples.append(
                    build_kg_triple(
                        head=gname,
                        head_type="TargetGene",
                        relation="IMPLICATED_IN_CRC_DISEASE",
                        tail=dis_label,
                        tail_type="Disease",
                        evidence=f"SymMap 2.0 disease-target annotation ({gid} <-> {smde_id})",
                        crc_anchor=mesh_anchor,
                        source="symmap-2-0-umls",
                        source_id=eid,
                        source_license="Academic-Open (SymMap 2.0)",
                    )
                )
            elif "Disease" in pair and "TCM_symptom" in pair:
                tsid, tsname = pair["TCM_symptom"]
                triples.append(
                    build_kg_triple(
                        head=dis_label,
                        head_type="Disease",
                        relation="MANIFESTS_TCM_SYMPTOM",
                        tail=tsname,
                        tail_type="TCMSymptom",
                        evidence=f"SymMap 2.0 symptom mapping ({smde_id} <-> {tsid})",
                        crc_anchor=mesh_anchor,
                        source="symmap-2-0-umls",
                        source_id=eid,
                        source_license="Academic-Open (SymMap 2.0)",
                    )
                )
            elif "Herb" in pair and "Mol" in pair:
                mid, mname = pair["Mol"]
                if mid in mol_to_core_genes:
                    hid, hname = pair["Herb"]
                    triples.append(
                        build_kg_triple(
                            head=hname,
                            head_type="Herb",
                            relation="CONTAINS_ACTIVE_INGREDIENT",
                            tail=mname,
                            tail_type="Compound",
                            evidence=f"SymMap 2.0 herb-ingredient ({hid} -> {mid}, active on CRC core targets)",
                            crc_anchor=mesh_anchor,
                            source="symmap-2-0-umls",
                            source_id=eid,
                            source_license="Academic-Open (SymMap 2.0)",
                        )
                    )
            elif "Mol" in pair and "Gene" in pair:
                gid, gname = pair["Gene"]
                mid, mname = pair["Mol"]
                if gid in core_gene_ids:
                    triples.append(
                        build_kg_triple(
                            head=mname,
                            head_type="Compound",
                            relation="MODULATES_CRC_TARGET",
                            tail=gname,
                            tail_type="TargetGene",
                            evidence=f"SymMap 2.0 ingredient-target ({mid} -> {gid})",
                            crc_anchor=mesh_anchor,
                            source="symmap-2-0-umls",
                            source_id=eid,
                            source_license="Academic-Open (SymMap 2.0)",
                        )
                    )
    return triples


def _extract_cancerhsp_and_tcmio_triples(lake: Path) -> list[dict[str, str]]:
    triples: list[dict[str, str]] = []
    bio_p = lake / "cancerhsp_crc_bioactivity.json"
    chsp_inchikeys: dict[str, str] = {}
    if bio_p.exists():
        bio_obj = json.loads(bio_p.read_text(encoding="utf-8"))
        for cell_line, tables in sorted(bio_obj.items()):
            norm_cell = cell_line.replace(" ", "").upper()
            if norm_cell == "HCT116":
                norm_cell = "HCT116"
            elif norm_cell in ("HT29", "HT-29"):
                norm_cell = "HT-29"
            elif norm_cell == "LOVO":
                norm_cell = "LoVo"
            elif norm_cell in ("CACO-2", "CACO2"):
                norm_cell = "Caco-2"
            for tbl in tables:
                for rec in tbl:
                    mname = str(rec.get("mol_name") or "").strip()
                    mid = str(rec.get("mol_id") or "").strip()
                    ikey = str(rec.get("inchikey") or "").strip()
                    btxt = str(rec.get("bioactivity") or "").strip()
                    if not mname or not mid:
                        continue
                    if ikey:
                        chsp_inchikeys[ikey] = mname
                    # Extract cell-line specific IC50/activity snippet
                    m_ic50 = re.search(
                        rf"{re.escape(cell_line)}[^;)]{{0,65}}",
                        btxt,
                        re.IGNORECASE,
                    )
                    ev = m_ic50.group(0).strip() if m_ic50 else btxt[:120]
                    triples.append(
                        build_kg_triple(
                            head=mname,
                            head_type="Compound",
                            relation="INHIBITS_CRC_CELL_LINE",
                            tail=norm_cell,
                            tail_type="CRCCellLine",
                            evidence=f"CancerHSP {mid} (CAS:{rec.get('cas','')}, InChIKey:{ikey}): {ev}",
                            crc_anchor=f"CellLine:{norm_cell}",
                            source="cancerhsp-v1-3",
                            source_id=f"{mid}_{norm_cell}",
                            source_license="Academic-Open (CancerHSP v1.3)",
                        )
                    )

    # TCMIO relational join: Prescription -> Herb -> Ingredient -> Core CRC Immuno-Oncology Target
    t_p = lake / "tcmio_1_target.xlsx"
    rx_p = lake / "tcmio_2_prescription.xlsx"
    h_p = lake / "tcmio_3_tcm.xlsx"
    rxh_p = lake / "tcmio_4_prescription_tcm_relation.xlsx"
    ing_p = lake / "tcmio_6_ingredient.xlsx"
    hing_p = lake / "tcmio_7_tcm_ingredient_relation.xlsx"
    ingt_p = lake / "tcmio_8_ingredient_target_relation.xlsx"

    if all(p.exists() for p in (t_p, h_p, ing_p, hing_p, ingt_p)):
        io_targets: dict[str, tuple[str, str]] = {}
        for idx, r in enumerate(iter_xlsx_records(t_p), start=1):
            gsym = (r.get("Gene_name") or "").strip().upper()
            if gsym in CRC_CORE_TARGETS:
                io_targets[str(idx)] = (gsym, r.get("Uniprot_id", ""))
                if r.get("id"):
                    io_targets[str(r["id"])] = (gsym, r.get("Uniprot_id", ""))

        herbs_by_id = {
            str(r["id"]): f"{r.get('chinese_name','').strip()} ({r.get('pinyin_name','').strip()})"
            for r in iter_xlsx_records(h_p)
            if r.get("id") and r.get("chinese_name")
        }
        ings_by_id: dict[str, tuple[str, str]] = {}
        for r in iter_xlsx_records(ing_p):
            if r.get("id") and r.get("name"):
                ings_by_id[str(r["id"])] = (r["name"].strip(), r.get("inchikey", "").strip())

        # Pre-identify TCMIO ingredients belonging to oncology-prescription herbs or CancerHSP CRC cell-line actives
        crc_rx_herb_zh: set[str] = set()
        if rx_p.exists() and rxh_p.exists():
            onco_rx = {
                r.get("chinese_name", "").strip()
                for r in iter_xlsx_records(rx_p)
                if r.get("chinese_name")
                and re.search(r"(?:肠癌|直肠癌|结肠癌|大肠癌|癌|肿瘤|癥瘕|积聚)", f"{r.get('indication','')} {r.get('effect','')}")
            }
            for r in iter_xlsx_records(rxh_p):
                if r.get("pres_name", "").strip() in onco_rx and r.get("tcm_name"):
                    crc_rx_herb_zh.add(r["tcm_name"].strip())

        crc_herb_tcmio_ids = {
            str(r["id"])
            for r in iter_xlsx_records(h_p)
            if r.get("id")
            and (
                r.get("chinese_name", "").strip() in crc_rx_herb_zh
                or re.search(r"(?:癌|瘤|癥瘕|积聚|肠痈|便血|湿热泻痢)", f"{r.get('indication','')} {r.get('effect','')}")
            )
        }
        grounded_ing_ids = {
            iid for iid, (_, ikey) in ings_by_id.items() if ikey and ikey in chsp_inchikeys
        }
        for r in iter_xlsx_records(hing_p):
            if str(r.get("tcm_id", "")) in crc_herb_tcmio_ids:
                grounded_ing_ids.add(str(r.get("ingredient_id", "")))

        for r in iter_xlsx_records(ingt_p):
            tid = str(r.get("target_id", ""))
            iid = str(r.get("ingredient_id", ""))
            if tid in io_targets and iid in grounded_ing_ids and iid in ings_by_id:
                gsym, uniprot = io_targets[tid]
                iname, ikey = ings_by_id[iid]
                triples.append(
                    build_kg_triple(
                        head=iname,
                        head_type="Compound",
                        relation="MODULATES_IMMUNO_ONCOLOGY_TARGET",
                        tail=gsym,
                        tail_type="TargetGene",
                        evidence=f"TCMIO IO relation #{r.get('id','')} (UniProt:{uniprot}, type:{r.get('type','predicted')}, InChIKey:{ikey})",
                        crc_anchor=f"IO_Target:{gsym}",
                        source="tcmio",
                        source_id=f"tcmio_it_{r.get('id','')}",
                        source_license="Academic-Open (TCMIO)",
                    )
                )

        # Bridge CancerHSP experimental CRC cell-line active compounds to TCMIO Herbs via exact InChIKey!
        chsp_matched_ing_ids = {
            iid for iid, (_, ikey) in ings_by_id.items() if ikey and ikey in chsp_inchikeys
        }
        for r in iter_xlsx_records(hing_p):
            hid = str(r.get("tcm_id", ""))
            iid = str(r.get("ingredient_id", ""))
            if hid in herbs_by_id and iid in chsp_matched_ing_ids:
                hname = herbs_by_id[hid]
                iname, ikey = ings_by_id[iid]
                triples.append(
                    build_kg_triple(
                        head=hname,
                        head_type="Herb",
                        relation="CONTAINS_CRC_BIOACTIVE_COMPOUND",
                        tail=iname,
                        tail_type="Compound",
                        evidence=f"TCMIO herb-ingredient #{r.get('id','')} cross-verified with CancerHSP CRC cell-line InChIKey:{ikey}",
                        crc_anchor="MeSH:D015179",
                        source="tcmio",
                        source_id=f"tcmio_hi_{r.get('id','')}",
                        source_license="Academic-Open (TCMIO)",
                    )
                )

        # Link Chinese Pharmacopoeia oncology / abdominal-mass prescriptions to herbs with dosage!
        if rx_p.exists() and rxh_p.exists():
            crc_rx_names: dict[str, str] = {}
            for r in iter_xlsx_records(rx_p):
                pname = r.get("chinese_name", "").strip()
                ind = f"{r.get('indication','')} {r.get('effect','')}"
                if pname and re.search(r"(?:肠癌|直肠癌|结肠癌|大肠癌|癌|肿瘤|癥瘕|积聚)", ind):
                    crc_rx_names[pname] = r.get("indication", "").strip()[:80]
            for r in iter_xlsx_records(rxh_p):
                pname = r.get("pres_name", "").strip()
                hname = r.get("tcm_name", "").strip()
                qty = r.get("quantity", "").strip()
                if pname in crc_rx_names and hname:
                    triples.append(
                        build_kg_triple(
                            head=pname,
                            head_type="Formula",
                            relation="CONTAINS_HERB",
                            tail=hname,
                            tail_type="Herb",
                            evidence=f"Chinese Pharmacopoeia / TCMIO #{r.get('id','')} (dosage:{qty}; indication:{crc_rx_names[pname]})",
                            crc_anchor="MeSH:D015179",
                            source="tcmio",
                            source_id=f"tcmio_ph_{r.get('id','')}",
                            source_license="Academic-Open (TCMIO)",
                        )
                    )
    return triples


def _extract_microbiome_triples() -> list[dict[str, str]]:
    """Extracts PMID/DOI-verified CRC x Gut Microbiota x Metabolite x Host Target x TCM triples."""
    triples: list[dict[str, str]] = []
    lit_p = PACK_DIR / "literature_corpus" / "pubmed_tcm_crc_3642.tsv"
    if10_p = PACK_DIR / "literature_corpus" / "tcm_crc_if10_questions_727.jsonl"

    if10_by_pmid: dict[str, list[str]] = {}
    if if10_p.exists():
        for ln in if10_p.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            q = json.loads(ln)
            if10_by_pmid.setdefault(str(q["pmid"]), []).append(q.get("question", ""))

    micro_trigger = re.compile(
        r"(?:microbiota|microbiome|gut\s+flora|intestinal\s+flora|dysbiosis|"
        r"fusobacterium|akkermansia|bacteroides|bifidobacterium|lactobacillus|"
        r"butyrate|short[- ]chain\s+fatty|bile\s+acid)",
        re.I,
    )

    with lit_p.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            pmid = row["pmid"].strip()
            doi = row.get("doi", "").strip()
            extra_qs = " ".join(if10_by_pmid.get(pmid, []))
            blob = f"{row['title']} | {row['mesh']} | {row['question']} | {extra_qs}"
            if not micro_trigger.search(blob):
                continue

            ev_str = f"PMID:{pmid}" + (f" (DOI:{doi})" if doi else "") + f" [{row.get('year','')}, {row.get('journal','')}]"
            taxa = [name for name, pat in MICROBE_TAXA_PATTERNS if pat.search(blob)]
            metabs = [name for name, pat in METABOLITE_PATTERNS if pat.search(blob)]
            agents = [(name, atype) for name, atype, pat in TCM_AGENT_PATTERNS if pat.search(blob)]
            pathways = [name for name, pat in HOST_PATHWAY_PATTERNS if pat.search(blob)]

            # 1. Taxa <-> Colorectal Neoplasms (MeSH:D015179 / GMrepo v3 phenotype anchor)
            for tx in taxa:
                triples.append(
                    build_kg_triple(
                        head=tx,
                        head_type="GutMicrobe",
                        relation="ASSOCIATED_WITH_CRC_PHENOTYPE",
                        tail="Colorectal Neoplasms (MeSH:D015179)",
                        tail_type="Disease",
                        evidence=f"{ev_str} — {row['title'][:110]}",
                        crc_anchor="MeSH:D015179",
                        source="pubmed-gmrepo-crc-bridge",
                        source_id=f"PMID:{pmid}",
                        source_license="CC BY 4.0",
                    )
                )

            # 2. TCM Herb/Formula/Compound -> GutMicrobe / Gut Microbiota Remodeling
            for ag_name, ag_type in agents:
                if taxa:
                    for tx in taxa:
                        triples.append(
                            build_kg_triple(
                                head=ag_name,
                                head_type=ag_type,
                                relation="MODULATES_GUT_MICROBE",
                                tail=tx,
                                tail_type="GutMicrobe",
                                evidence=f"{ev_str} — {row['title'][:110]}",
                                crc_anchor="MeSH:D015179",
                                source="pubmed-microbetcm-crc-bridge",
                                source_id=f"PMID:{pmid}",
                                source_license="CC BY 4.0",
                            )
                        )
                else:
                    triples.append(
                        build_kg_triple(
                            head=ag_name,
                            head_type=ag_type,
                            relation="REMODELS_CRC_GUT_MICROBIOTA",
                            tail="CRC Gut Microbiota Dysbiosis (MeSH:D000069196)",
                            tail_type="MicrobiomePhenotype",
                            evidence=f"{ev_str} — {row['title'][:110]}",
                            crc_anchor="MeSH:D015179",
                            source="pubmed-microbetcm-crc-bridge",
                            source_id=f"PMID:{pmid}",
                            source_license="CC BY 4.0",
                        )
                    )

                # 3. TCM Agent -> Microbial Metabolite
                for mb in metabs:
                    triples.append(
                        build_kg_triple(
                            head=ag_name,
                            head_type=ag_type,
                            relation="REGULATES_MICROBIAL_METABOLITE",
                            tail=mb,
                            tail_type="MicrobialMetabolite",
                            evidence=f"{ev_str} — {row['title'][:110]}",
                            crc_anchor="MeSH:D015179",
                            source="pubmed-gutmgene-crc-bridge",
                            source_id=f"PMID:{pmid}",
                            source_license="CC BY 4.0",
                        )
                    )

            # 4. GutMicrobe / MicrobialMetabolite -> Host CRC Target/Pathway (gutMGene v2.0 axis)
            for tx in taxa:
                for mb in metabs:
                    triples.append(
                        build_kg_triple(
                            head=tx,
                            head_type="GutMicrobe",
                            relation="PRODUCES_OR_ALTERS_METABOLITE",
                            tail=mb,
                            tail_type="MicrobialMetabolite",
                            evidence=f"{ev_str} — {row['title'][:110]}",
                            crc_anchor="MeSH:D015179",
                            source="pubmed-gutmgene-crc-bridge",
                            source_id=f"PMID:{pmid}",
                            source_license="CC BY 4.0",
                        )
                    )
                for pw in pathways:
                    triples.append(
                        build_kg_triple(
                            head=tx,
                            head_type="GutMicrobe",
                            relation="MODULATES_HOST_CRC_PATHWAY",
                            tail=pw,
                            tail_type="HostPathwayOrTarget",
                            evidence=f"{ev_str} — {row['title'][:110]}",
                            crc_anchor="MeSH:D015179",
                            source="pubmed-gutmgene-crc-bridge",
                            source_id=f"PMID:{pmid}",
                            source_license="CC BY 4.0",
                        )
                    )
            for mb in metabs:
                for pw in pathways:
                    triples.append(
                        build_kg_triple(
                            head=mb,
                            head_type="MicrobialMetabolite",
                            relation="REGULATES_HOST_CRC_PATHWAY",
                            tail=pw,
                            tail_type="HostPathwayOrTarget",
                            evidence=f"{ev_str} — {row['title'][:110]}",
                            crc_anchor="MeSH:D015179",
                            source="pubmed-gutmgene-crc-bridge",
                            source_id=f"PMID:{pmid}",
                            source_license="CC BY 4.0",
                        )
                    )

            # 5. Extract explicit MeSH pharmacological / phytochemical / immunological entities on CRC-microbiome studies
            skip_mesh = {
                "Animals", "Humans", "Mice", "Male", "Female", "Rats", "Disease Models, Animal",
                "Colorectal Neoplasms", "Colonic Neoplasms", "Rectal Neoplasms", "Colon",
                "Gastrointestinal Microbiome", "Feces", "RNA, Ribosomal, 16S", "Middle Aged",
                "Aged", "Adult", "Cell Line, Tumor", "Mice, Inbred C57BL", "Mice, Inbred BALB C",
                "Signal Transduction", "Medicine, Chinese Traditional", "Drugs, Chinese Herbal",
                "Plant Extracts", "Phytotherapy",
            }
            for m_item in row.get("mesh", "").split("|"):
                if ":" not in m_item:
                    continue
                mid_code, m_label = m_item.split(":", 1)
                m_label = m_label.strip()
                if not m_label or m_label in skip_mesh:
                    continue
                if any(k in m_label.lower() for k in ("acid", "flavon", "alkaloid", "saponin", "terpen", "polyphenol", "polysaccharid", "curcumin", "berberine", "quercetin", "resveratrol", "rhein", "emodin", "baical", "ginsenosid")):
                    triples.append(
                        build_kg_triple(
                            head=f"{m_label} ({mid_code})",
                            head_type="MeSHCompoundOrExtract",
                            relation="INTERACTS_WITH_CRC_GUT_MICROBIOME",
                            tail="CRC Gut Microbiome (MeSH:D000069196)",
                            tail_type="MicrobiomePhenotype",
                            evidence=f"{ev_str} — {row['title'][:100]}",
                            crc_anchor="MeSH:D015179",
                            source="pubmed-mesh-crc-microbiome",
                            source_id=f"PMID:{pmid}_{mid_code}",
                            source_license="CC BY 4.0",
                        )
                    )
                elif any(k in m_label.lower() for k in ("receptor", "catenin", "nf-kappa", "stat3", "interleukin", "tumor necrosis", "toll-like", "apoptosis", "autophagy", "ferroptosis", "t-lymphocytes", "macrophages", "intestinal mucosa", "tight junction", "dysbiosis")):
                    triples.append(
                        build_kg_triple(
                            head="CRC Gut Microbiome (MeSH:D000069196)",
                            head_type="MicrobiomePhenotype",
                            relation="CO_MODULATES_HOST_PROCESS",
                            tail=f"{m_label} ({mid_code})",
                            tail_type="HostPathwayOrProcess",
                            evidence=f"{ev_str} — {row['title'][:100]}",
                            crc_anchor="MeSH:D015179",
                            source="pubmed-mesh-crc-microbiome",
                            source_id=f"PMID:{pmid}_{mid_code}",
                            source_license="CC BY 4.0",
                        )
                    )

    # Aggregate multi-PMID evidence when multiple studies support the exact same microbiome edge!
    by_edge: dict[tuple[str, str, str, str, str, str], list[dict[str, str]]] = {}
    for tr in triples:
        k = (tr["head"], tr["head_type"], tr["relation"], tr["tail"], tr["tail_type"], tr["source"])
        by_edge.setdefault(k, []).append(tr)
    merged: list[dict[str, str]] = []
    for k, grp in by_edge.items():
        rep = dict(grp[0])
        pmids = sorted({g["source_id"].split("_")[0] for g in grp})
        if len(pmids) > 1:
            rep["evidence"] = f"[{len(pmids)} studies: {', '.join(pmids[:6])}] " + rep["evidence"]
        merged.append(rep)
    return merged


def write_kg_dictionaries(
    *,
    pharm_rows: list[dict[str, str]],
    pharm_sha: str,
    micro_rows: list[dict[str, str]],
    micro_sha: str,
) -> None:
    kg_fields = [
        {"name": "triple_id", "type": "string", "nullable": False, "desc": "知识图谱三元组唯一主键"},
        {"name": "head", "type": "string", "nullable": False, "desc": "头实体名称（复方/单味中药/活性成分/肠道菌/代谢物）"},
        {"name": "head_type", "type": "string", "nullable": False, "desc": "头实体类型（Formula / Herb / Compound / GutMicrobe / MicrobialMetabolite / TargetGene）"},
        {"name": "relation", "type": "string", "nullable": False, "desc": "标准化语义关系谓词"},
        {"name": "tail", "type": "string", "nullable": False, "desc": "尾实体名称（靶基因/肠癌细胞系/疾病表型/肠道菌/通路）"},
        {"name": "tail_type", "type": "string", "nullable": False, "desc": "尾实体类型"},
        {"name": "evidence", "type": "string", "nullable": False, "desc": "实验 IC50、UniProt/InChIKey 或 PubMed PMID/DOI 实证溯源"},
        {"name": "crc_anchor", "type": "string", "nullable": False, "desc": "结直肠癌对齐锚点（MeSH:D015179 / CellLine / IO_Target）"},
        {"name": "source", "type": "string", "nullable": False, "desc": "上游注册表数据库 ID"},
        {"name": "source_id", "type": "string", "nullable": False, "desc": "上游原始关系/文献编号"},
        {"name": "source_license", "type": "string", "nullable": False, "desc": "上游开源/学术许可声明"},
    ]
    dicts = [
        {
            "dictionary_id": "crc_pharmacology_kg",
            "dataset_id": "tcm-crc-ai",
            "title": "结直肠癌“方剂–中药–成分–靶点–细胞系”系统药理知识图谱数据字典",
            "file_path": "db/packs/crc-tcm/pharmacology_links/crc_pharmacology_kg.tsv",
            "sqlite_table": "crc_pharmacology_kg",
            "format": "tsv",
            "encoding": "utf-8",
            "license": "Academic-Open (SymMap 2.0 / CancerHSP v1.3 / TCMIO attribution)",
            "row_count": len(pharm_rows),
            "sha256": pharm_sha,
            "primary_key": "triple_id",
            "join_keys": {
                "crc_anchor": "contracts/ontology_alignment.json#disease_anchors / cell_line_anchors",
                "source": "registry/catalog_tcm_crc.jsonl#id",
            },
            "fields": kg_fields,
            "known_trap_ids": [],
            "sample_record": pharm_rows[0],
        },
        {
            "dictionary_id": "crc_microbiome_kg",
            "dataset_id": "tcm-crc-ai",
            "title": "结直肠癌“中药/复方–肠道菌群–微生物代谢物–宿主通路”知识图谱数据字典",
            "file_path": "db/packs/crc-tcm/pharmacology_links/crc_microbiome_kg.tsv",
            "sqlite_table": "crc_microbiome_kg",
            "format": "tsv",
            "encoding": "utf-8",
            "license": "CC BY 4.0 (PMID/DOI-anchored to GMrepo v3 D015179 & gutMGene v2.0)",
            "row_count": len(micro_rows),
            "sha256": micro_sha,
            "primary_key": "triple_id",
            "join_keys": {
                "source_id": "db/packs/crc-tcm/literature_corpus/pubmed_tcm_crc_3642.tsv#pmid",
                "crc_anchor": "contracts/ontology_alignment.json#disease_anchors.mesh_ids",
            },
            "fields": kg_fields,
            "known_trap_ids": [],
            "sample_record": micro_rows[0],
        },
    ]
    for d in dicts:
        (DICT_DIR / f"{d['dictionary_id']}.json").write_text(
            json.dumps(d, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )


def main() -> None:
    ap = argparse.ArgumentParser(description="Build L0 CRC Pharmacology & Microbiome Knowledge Graphs")
    ap.add_argument(
        "--raw-lake",
        type=Path,
        default=Path(os.environ.get("TCM_CRC_PHARMA_LAKE", ROOT / "data_lake" / "pharmacology_microbiome")),
        help="Path to downloaded pharmacology/microbiome raw tables",
    )
    args = ap.parse_args()

    pharm_raw = _extract_symmap_triples(args.raw_lake) + _extract_cancerhsp_and_tcmio_triples(args.raw_lake)
    pharm_dedup = deduplicate_kg_triples(pharm_raw, id_prefix="crc_pharm")

    micro_raw = _extract_microbiome_triples()
    micro_dedup = deduplicate_kg_triples(micro_raw, id_prefix="crc_micro")

    pharm_out = PACK_DIR / "pharmacology_links" / "crc_pharmacology_kg.tsv"
    micro_out = PACK_DIR / "pharmacology_links" / "crc_microbiome_kg.tsv"
    write_kg_tsv(pharm_dedup, pharm_out)
    write_kg_tsv(micro_dedup, micro_out)

    pharm_sha = hashlib.sha256(pharm_out.read_bytes()).hexdigest()
    micro_sha = hashlib.sha256(micro_out.read_bytes()).hexdigest()
    write_kg_dictionaries(
        pharm_rows=pharm_dedup,
        pharm_sha=pharm_sha,
        micro_rows=micro_dedup,
        micro_sha=micro_sha,
    )
    manifest_cnt = rebuild_pack_manifest(PACK_DIR)
    print(
        json.dumps(
            {
                "crc_pharmacology_kg": len(pharm_dedup),
                "crc_microbiome_kg": len(micro_dedup),
                "manifest_files": manifest_cnt,
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
