#!/usr/bin/env python3
"""build_v33_agent_packs.py — Deterministic Materializer for TCM-CRC AI Data Hub v3.3.0 Agent & Safety Packs.

Materializes three strictly schema-compliant, zero-copyright-violation public datasets inside the repo:
  1. Expanded colloquial -> GB/T 16751.2 symptom ontology (68 -> 165+ verified CRC/oncology expressions),
     preserving all original 68 entries and adding expressions mined from the 345 CRC dialogues & oncology care.
  2. `db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl` (safety_interaction.v1):
     Pan-TCM Chinese Pharmacopoeia 18-Incompatibilities / 19-Counteractions with processing variants,
     toxic herb oral daily dose caps with oral vs external route decoupling (resolving TRAP-013),
     chemo lab red lines, CRC herb x Western drug contraindications AND synergy/toxicity-attenuation pairs,
     and classic pan-TCM anticoagulant/CYP3A4/cardiac interactions with real WHO ATC / UniProt / CTCAE NCIt keys.
  3. `db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl` (master_rule_card.v1):
     28 structured public-literature CRC IF-THEN modification rule cards explicitly tagged
     `review_status="pending_clinician"` and `provenance="published_literature_seed"` for clinician checkbox review.

Updates `registry/data_dictionaries/*.json`, `registry/catalog_tcm_crc.jsonl`, and `db/packs/crc-tcm/MANIFEST.sha256`.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
ONTO_DIR = ROOT / "db" / "ontology"
PACK_DIR = ROOT / "db" / "packs" / "crc-tcm"
STD_DIR = PACK_DIR / "clinical_standards"
DICT_DIR = ROOT / "registry" / "data_dictionaries"
CATALOG_PATH = ROOT / "registry" / "catalog_tcm_crc.jsonl"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _mol_refs(
    chp: List[str] | None = None,
    inchikeys: List[str] | None = None,
    atc: List[str] | None = None,
    uniprot: List[str] | None = None,
    taxid: List[str] | None = None,
    ctcae: List[str] | None = None,
) -> Dict[str, List[str]]:
    return {
        "chp_herb_ids": chp or [],
        "inchikeys": inchikeys or [],
        "who_atc_codes": atc or [],
        "uniprot_ids": uniprot or [],
        "ncbi_taxids": taxid or [],
        "ctcae_ncit_codes": ctcae or [],
    }


# ---------------------------------------------------------------------------
# 1. Expanded Colloquial -> GB/T 16751.2 Standard Symptom Mappings
# ---------------------------------------------------------------------------
EXTRA_SYMPTOM_MAPPINGS: List[Tuple[str, str]] = [
    # Stool / Lower GI (mined from 345 CRC dialogues + clinical oncology follow-up)
    ("腹泻", "便溏"),
    ("大便次数多", "便溏"),
    ("一天拉好几次", "便溏"),
    ("拉稀水", "水样泄泻"),
    ("水样大便", "水样泄泻"),
    ("拉水样便", "水样泄泻"),
    ("大便像水一样", "水样泄泻"),
    ("早上起来拉肚子", "五更泄泻"),
    ("黎明前腹泻", "五更泄泻"),
    ("总想大便拉不出来", "里急后重"),
    ("老有便意", "里急后重"),
    ("肛门下坠", "里急后重"),
    ("肛门坠胀", "里急后重"),
    ("解不干净", "里急后重"),
    ("大便发黏", "大便黏腻"),
    ("冲不干净", "大便黏腻"),
    ("肛门烧灼", "肛门灼热"),
    ("肛门痛", "肛门灼热"),
    ("大便有血", "便血"),
    ("鲜血便", "便血"),
    ("大便带血丝", "便血"),
    ("大便发黑", "便血"),
    ("柏油样便", "便血"),
    ("脓血便", "黏液脓血便"),
    ("黏液便", "黏液脓血便"),
    ("拉粘液", "黏液脓血便"),
    ("排便困难", "大便干结"),
    ("拉不出来", "大便干结"),
    ("几天不排便", "大便干结"),
    ("大便干硬", "大便干结"),
    ("大便像羊屎", "大便干结"),
    ("大便变细", "大便变细"),
    # Upper GI / Appetite / Nausea
    ("恶心", "恶心呕吐"),
    ("想吐", "恶心呕吐"),
    ("反胃", "恶心呕吐"),
    ("呕吐", "恶心呕吐"),
    ("干呕", "恶心呕吐"),
    ("吐酸水", "泛酸"),
    ("反酸", "泛酸"),
    ("烧心", "泛酸"),
    ("打嗝", "呃逆"),
    ("老打嗝", "呃逆"),
    ("嗳气", "嗳气"),
    ("食欲不振", "纳呆食少"),
    ("吃不下饭", "纳呆食少"),
    ("没胃口", "纳呆食少"),
    ("不想吃东西", "纳呆食少"),
    ("饭量少", "纳呆食少"),
    ("胃胀", "食后脘闷"),
    ("胃里堵得慌", "食后脘闷"),
    ("肚子发胀", "腹胀"),
    ("腹部胀满", "腹胀"),
    ("胀痛", "腹痛"),
    ("肚子疼", "腹痛"),
    ("肚子隐隐作痛", "腹痛"),
    ("肚子绞着痛", "腹痛"),
    ("小肚子痛", "腹痛"),
    ("按肚子更疼", "腹痛拒按"),
    ("肚子咕咕叫", "肠鸣"),
    # Systemic / Qi-Blood-Yin-Yang Deficiency
    ("没精神", "神疲乏力"),
    ("提不起劲", "神疲乏力"),
    ("容易累", "神疲乏力"),
    ("全身乏力", "神疲乏力"),
    ("四肢无力", "神疲乏力"),
    ("气短", "气短乏力"),
    ("喘不上气", "气短乏力"),
    ("动一下就喘", "气短乏力"),
    ("消瘦", "形体消瘦"),
    ("体重下降", "形体消瘦"),
    ("瘦了很多", "形体消瘦"),
    ("头晕", "头晕目眩"),
    ("头昏眼花", "头晕目眩"),
    ("站起来眼前发黑", "头晕目眩"),
    ("心慌", "心悸"),
    ("心跳快", "心悸"),
    ("手脚冰冷", "畏寒肢冷"),
    ("畏寒", "畏寒肢冷"),
    ("身上发冷", "畏寒肢冷"),
    ("腰膝发软", "腰膝酸软"),
    ("腿软无力", "腰膝酸软"),
    ("低烧", "潮热盗汗"),
    ("发热", "发热"),
    ("发烧", "发热"),
    ("下午发低烧", "潮热盗汗"),
    ("晚上出汗", "盗汗"),
    ("睡着出汗", "盗汗"),
    ("出虚汗", "自汗"),
    ("动不动就出汗", "自汗"),
    ("口干", "口干咽燥"),
    ("口渴", "口干咽燥"),
    ("嗓子干", "口干咽燥"),
    ("嘴里发苦", "口苦口黏"),
    ("嘴里发黏", "口苦口黏"),
    ("口臭", "口苦口黏"),
    ("手心发烫", "五心烦热"),
    ("脚心发热", "五心烦热"),
    # Sleep / Emotion
    ("失眠", "失眠多梦"),
    ("整宿睡不着", "失眠多梦"),
    ("睡不踏实", "失眠多梦"),
    ("半夜老醒", "失眠多梦"),
    ("多梦", "失眠多梦"),
    ("焦虑", "烦躁易怒"),
    ("心里发烦", "烦躁易怒"),
    ("情绪低落", "情绪抑郁"),
    # Chemo-Toxicity Specific (OIPN / HFS / Mucositis / Edema / Bleeding)
    ("手麻脚麻", "手足麻木"),
    ("手指发麻", "手足麻木"),
    ("脚底麻", "手足麻木"),
    ("脚趾头麻", "手足麻木"),
    ("刺痛", "肢端冷痛"),
    ("像针扎一样麻痛", "肢端冷痛"),
    ("摸凉的刺痛", "遇冷加重"),
    ("一吹冷风就麻痛", "遇冷加重"),
    ("拧不开瓶盖", "扣纽扣困难"),
    ("拿不住筷子", "扣纽扣困难"),
    ("系不了扣子", "扣纽扣困难"),
    ("脚底像踩棉花", "走路不稳"),
    ("手脚脱皮", "手足红斑脱屑"),
    ("手心脚心发红", "手足红斑脱屑"),
    ("手脚起泡", "水疱疼痛"),
    ("手脚开裂", "水疱疼痛"),
    ("脚底磨得疼", "水疱疼痛"),
    ("口腔溃疡", "口舌生疮"),
    ("嘴里烂", "口舌生疮"),
    ("皮疹", "皮肤斑疹"),
    ("皮肤瘙痒", "皮肤瘙痒"),
    ("腿肿", "下肢浮肿"),
    ("脚肿", "下肢浮肿"),
    ("小便黄", "小便短赤"),
    ("夜尿多", "夜尿频多"),
    ("牙龈出血", "齿衄"),
    ("皮肤淤青", "肌肤瘀斑"),
]


# ---------------------------------------------------------------------------
# 2. Pan-TCM & CRC Bidirectional Safety / Synergy Knowledge Base (v1 Seed)
# ---------------------------------------------------------------------------
def build_safety_interactions() -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    idx = 0

    def add(
        cat: str,
        tcm: str,
        canon: str,
        variants: List[str],
        partner: str,
        ptype: str,
        route: str,
        polarity: str,
        severity: str,
        action: str,
        mech: str,
        mgmt: str,
        ev: str,
        src: str,
        scope: str,
        mrefs: Dict[str, List[str]],
    ) -> None:
        nonlocal idx
        idx += 1
        rows.append({
            "schema": "safety_interaction.v1",
            "interaction_id": f"TSI-{idx:04d}",
            "interaction_category": cat,
            "tcm_entity": tcm,
            "tcm_canonical": canon,
            "tcm_processing_variants": variants,
            "partner_entity": partner,
            "partner_type": ptype,
            "route": route,
            "polarity": polarity,
            "severity": severity,
            "action": action,
            "mechanism_summary": mech,
            "clinical_management": mgmt,
            "evidence_level": ev,
            "source_ref": src,
            "disease_scope": scope,
            "molecular_refs": mrefs,
            "license": "CC BY 4.0",
        })

    chp_src = "《中华人民共和国药典》（2020/2025年版一部）配伍禁忌规范（十八反/十九畏）"
    # A. 十八反 (18 Incompatibilities — Pharmacopoeia canonical pairs with processing variants)
    incomp_18 = [
        ("甘草", ["生甘草", "炙甘草", "粉甘草", "蜜甘草"], "甘遂", "甘草与甘遂配伍可致剧烈泻下与电解质/肝肾毒性叠加风险", ["CHP-GC"], ["CHP-GS"]),
        ("甘草", ["生甘草", "炙甘草", "粉甘草", "蜜甘草"], "大戟", "甘草与京大戟/红大戟合用存在毒性增强风险（十八反）", ["CHP-GC"], ["CHP-DJ"]),
        ("甘草", ["生甘草", "炙甘草", "粉甘草", "蜜甘草"], "海藻", "甘草与海藻相反，药典明示内服禁忌（除非专病经方双签论证）", ["CHP-GC"], ["CHP-HZ"]),
        ("甘草", ["生甘草", "炙甘草", "粉甘草", "蜜甘草"], "芫花", "甘草与芫花相反，合用增加胃肠刺激与肝肾毒性", ["CHP-GC"], ["CHP-YH"]),
        ("附子", ["制附子", "黑顺片", "白附片", "淡附片", "炮附子"], "半夏", "乌附类（含乌头碱/次乌头碱）与半夏（法半夏/姜半夏/清半夏）相反，内服易致心律失常与神经毒性", ["CHP-FZ"], ["CHP-BX"]),
        ("附子", ["制附子", "黑顺片", "白附片", "淡附片"], "瓜蒌", "附子与全瓜蒌/瓜蒌皮/瓜蒌仁相反，药典列为配伍禁忌", ["CHP-FZ"], ["CHP-GL"]),
        ("附子", ["制附子", "黑顺片", "白附片", "淡附片"], "天花粉", "药典附子与天花粉项下明确标注不宜同用", ["CHP-FZ"], ["CHP-THF"]),
        ("附子", ["制附子", "黑顺片", "白附片", "淡附片"], "贝母", "附子与川贝母/浙贝母/平贝母相反，合用可诱发心肌毒性叠加", ["CHP-FZ"], ["CHP-BM"]),
        ("附子", ["制附子", "黑顺片", "白附片", "淡附片"], "白蔹", "附子与白蔹相反（十八反）", ["CHP-FZ"], ["CHP-BL"]),
        ("附子", ["制附子", "黑顺片", "白附片", "淡附片"], "白及", "附子与白及相反（十八反）", ["CHP-FZ"], ["CHP-BJ"]),
        ("川乌", ["制川乌", "生川乌", "乌头"], "半夏", "川乌（双酯型乌头碱）与法半夏/姜半夏/清半夏相反，极易引发室性心律失常", ["CHP-CW"], ["CHP-BX"]),
        ("川乌", ["制川乌", "生川乌"], "瓜蒌", "川乌与全瓜蒌/瓜蒌皮/瓜蒌仁相反", ["CHP-CW"], ["CHP-GL"]),
        ("川乌", ["制川乌", "生川乌"], "天花粉", "药典川乌项下明确禁与天花粉同用", ["CHP-CW"], ["CHP-THF"]),
        ("川乌", ["制川乌", "生川乌"], "贝母", "川乌与川贝母/浙贝母相反，增加乌头碱心脏毒性", ["CHP-CW"], ["CHP-BM"]),
        ("川乌", ["制川乌", "生川乌"], "白蔹", "川乌与白蔹相反", ["CHP-CW"], ["CHP-BL"]),
        ("川乌", ["制川乌", "生川乌"], "白及", "川乌与白及相反", ["CHP-CW"], ["CHP-BJ"]),
        ("草乌", ["制草乌", "生草乌"], "半夏", "草乌与法半夏/姜半夏/清半夏相反，内服禁忌", ["CHP-CAOW"], ["CHP-BX"]),
        ("草乌", ["制草乌", "生草乌"], "贝母", "草乌与川贝母/浙贝母相反，内服禁忌", ["CHP-CAOW"], ["CHP-BM"]),
        ("草乌", ["制草乌", "生草乌"], "瓜蒌", "草乌与全瓜蒌/瓜蒌皮/瓜蒌仁相反，内服禁忌", ["CHP-CAOW"], ["CHP-GL"]),
        ("藜芦", ["藜芦"], "人参", "藜芦含甾体生物碱（藜芦碱），与人参/红参/生晒参相反，易致血压骤降与心律抑制", ["CHP-LL"], ["CHP-RS"]),
        ("藜芦", ["藜芦"], "西洋参", "藜芦与西洋参相反（十八反·诸参辛芍叛藜芦）", ["CHP-LL"], ["CHP-XYS"]),
        ("藜芦", ["藜芦"], "党参", "藜芦与党参相反（十八反）", ["CHP-LL"], ["CHP-DS"]),
        ("藜芦", ["藜芦"], "丹参", "藜芦与丹参相反（十八反）", ["CHP-LL"], ["CHP-DANS"]),
        ("藜芦", ["藜芦"], "玄参", "藜芦与玄参相反（十八反）", ["CHP-LL"], ["CHP-XS"]),
        ("藜芦", ["藜芦"], "沙参", "藜芦与南沙参/北沙参相反（十八反）", ["CHP-LL"], ["CHP-SS"]),
        ("藜芦", ["藜芦"], "苦参", "藜芦与苦参相反（十八反）", ["CHP-LL"], ["CHP-KS"]),
        ("藜芦", ["藜芦"], "细辛", "藜芦与北细辛/辽细辛相反（十八反）", ["CHP-LL"], ["CHP-XX"]),
        ("藜芦", ["藜芦"], "白芍", "藜芦与白芍/炒白芍/赤芍相反（十八反）", ["CHP-LL"], ["CHP-BS"]),
    ]
    for herb, variants, partner, mech, chp_a, chp_b in incomp_18:
        add(
            "eighteen_incompatibilities", herb, herb, variants, partner, "tcm_herb", "oral",
            "contraindication", "CRITICAL", "BLOCK", mech,
            f"内服汤剂严禁 {herb}（含各炮制品）与 {partner} 同用；审方引擎须执行炮制规范化穿透拦截。",
            "A", chp_src, "Pan-TCM", _mol_refs(chp=chp_a + chp_b),
        )

    # B. 十九畏 (19 Counteractions — Core Pharmacopoeia pairs)
    counter_19 = [
        ("硫黄", ["硫黄"], "朴硝", "硫黄畏朴硝/芒硝/玄明粉（十九畏），内服配伍禁忌"),
        ("水银", ["水银"], "砒霜", "水银畏砒霜（十九畏），剧毒重金属严禁内服合用"),
        ("狼毒", ["狼毒"], "密陀僧", "狼毒畏密陀僧（十九畏），毒性叠加禁忌"),
        ("巴豆", ["巴豆", "巴豆霜"], "牵牛子", "巴豆畏牵牛子（黑丑/白丑/二丑），峻泻叠加易致严重脱水与肠出血"),
        ("丁香", ["公丁香", "母丁香"], "郁金", "丁香畏郁金（醋郁金/广郁金/川郁金，十九畏）"),
        ("牙硝", ["牙硝", "芒硝"], "三棱", "牙硝畏三棱（醋三棱/炒三棱，十九畏）"),
        ("官桂", ["肉桂", "官桂"], "赤石脂", "官桂/肉桂畏赤石脂（十九畏），影响温通与收敛配伍"),
        ("人参", ["生晒参", "红参", "党参"], "五灵脂", "人参畏五灵脂（炒五灵脂/醋五灵脂，十九畏），削弱补气或引发配伍禁忌"),
    ]
    for herb, variants, partner, mech in counter_19:
        add(
            "nineteen_counteractions", herb, herb, variants, partner, "tcm_herb", "oral",
            "contraindication", "CRITICAL", "BLOCK", mech,
            f"内服处方避免 {herb} 与 {partner} 同用，请替换为安全等效饮片。",
            "A", chp_src, "Pan-TCM", _mol_refs(),
        )

    # C. Toxic Herb Oral Daily Dose Caps + Oral vs External Route Decoupling (resolving TRAP-013)
    dose_caps = [
        ("细辛", ["北细辛", "辽细辛"], "3g/日（内服）", "含马兜铃酸微量残留风险及挥发油（甲基丁香酚/黄樟醚）毒性；内服过量致呼吸抑制，外洗泡手可按外用规程豁免内服极量拦截", "内服严格 ≤3g（散剂≤1g）；用于奥沙利铂 OIPN 外洗泡手方时标注 route=external 并在药袋显著注明「严禁内服」。", "oral", "CRITICAL", "BLOCK", ["C143752"]),
        ("附子", ["制附子", "黑顺片", "淡附片"], "15g/日（内服先煎）", "含双酯型乌头碱，须先煎 30–60 分钟水解减毒；超 2 倍极量（≥30g）内服触发强制复核，外洗熏洗按外用途径解耦", "内服常规 3–15g 且必须标注「先煎」；OIPN 温经外洗方标注 route=external 且严禁误服。", "oral", "CRITICAL", "BLOCK", ["C143752"]),
        ("川乌", ["制川乌"], "3g/日（药典1.5-3g；临床极量6g）", "含乌头碱、中乌头碱、次乌头碱，治疗窗极窄，易致室性心律失常与神经麻痹", "严禁生品内服；制川乌必须先煎久煎，超限强制医师双签或降量。", "oral", "CRITICAL", "BLOCK", []),
        ("草乌", ["制草乌"], "3g/日（内服先煎）", "双酯型生物碱含量高于川乌，心脏与神经毒性极强", "严禁生品内服，外洗外敷须标注 route=external 且皮肤破溃处禁用。", "oral", "CRITICAL", "BLOCK", []),
        ("半夏", ["法半夏", "姜半夏", "清半夏"], "10g/日（药典3-9g）", "生品含针晶刺激黏膜致喉头水肿，须炮制（法/姜/清半夏）内服", "肿瘤化疗止呕常选姜半夏/法半夏 6–10g，超 2 倍极量强制复核。", "oral", "HIGH", "WARN", []),
        ("吴茱萸", ["炙吴茱萸", "制吴茱萸"], "5g/日（药典2-5g）", "含吴茱萸碱等成分，过量易致胃肠灼热、视力模糊与肝酶升高", "脾肾阳虚泄泻常佐 2–5g，严禁超极量长期服用。", "oral", "HIGH", "WARN", []),
        ("黄连", ["川黄连", "姜黄连", "酒黄连"], "10g/日（药典2-5g；临床上限10g）", "苦寒燥湿力峻，含小檗碱（Berberine），过量易败胃伤脾阳", "湿热瘀毒证常规 3–6g，常配炮姜/白术护胃；超 10g 提醒核查。", "oral", "MEDIUM", "WARN", []),
        ("苦参", ["苦参"], "15g/日（药典4.5-9g；上限15g）", "含苦参碱/氧化苦参碱，大剂量久服有胃肠刺激及潜在肝酶升高风险", "ALT > 120 U/L 或肝功异常期建议主动剔除并复查肝功。", "oral", "HIGH", "WARN", ["C143267"]),
        ("补骨脂", ["盐补骨脂", "炒补骨脂"], "10g/日（药典6-10g）", "含补骨脂素/补骨脂酚，药监及肝病指南警示存在特异质药物性肝损伤（DILI）风险", "单日 ≤10g，与瑞戈非尼等肝毒性靶向药联用或 ALT 升高时严格预警/停用。", "oral", "HIGH", "WARN", ["C143267"]),
        ("三棱", ["醋三棱", "炒三棱"], "10g/日（药典5-10g）", "破血行气峻剂，抑制血小板聚集，低血小板或抗血管生成靶向期间出血风险高", "PLT < 50×10⁹/L 或活动性便血时强制拦截禁用（含醋三棱/炒三棱）。", "oral", "HIGH", "WARN", ["C143764"]),
        ("莪术", ["醋莪术", "炒莪术", "蓬莪术"], "10g/日（药典6-10g）", "破血消积峻剂，具抗血小板与抗凝活性，肿瘤低血小板/便血期出血风险显著", "PLT < 50×10⁹/L 或联用贝伐珠单抗伴便血时拦截停用。", "oral", "HIGH", "WARN", ["C143764"]),
        ("斑蝥", ["斑蝥"], "0.06g/日（剧毒）", "含斑蝥素，极强肾毒性、泌尿道刺激及消化道灼伤风险", "严禁汤剂常规入煎，超 0.06g 即强制阻断。", "oral", "CRITICAL", "BLOCK", []),
    ]
    for herb, variants, cap, mech, mgmt, route, sev, act, ctcae in dose_caps:
        add(
            "toxic_herb_dose_limit", herb, herb, variants, cap, "oral_dosage_cap", route,
            "risk_caution", sev, act, mech, mgmt,
            "A", "《中国药典》(2020/2025年版)饮片用量标准 + TRAP-013 内外用途径解耦规范",
            "Pan-TCM / CRC", _mol_refs(ctcae=ctcae),
        )

    # D. Lab Red-Line Contraindications (CTCAE v5.0 anchored)
    add(
        "lab_redline_contraindication", "破血逐瘀药组（三棱/莪术/水蛭/桃仁/红花/大黄）", "三棱",
        ["三棱", "醋三棱", "莪术", "醋莪术", "水蛭", "炒桃仁", "红花", "酒大黄"],
        "PLT < 50×10⁹/L (CTCAE Grade 3-4)", "lab_threshold", "oral",
        "contraindication", "CRITICAL", "BLOCK",
        "III度以上血小板减少合并抗血小板/破血逐瘀饮片显著增加消化道大出血及颅内出血风险。",
        "强制 Fail-Closed 拦截，剔除全部破血逐瘀药（含炮制品），转西医升血小板支持，中医仅予温和健脾敛血。",
        "A", "NCI CTCAE v5.0 (C145549) + 肿瘤中西医结合临床安全用药共识", "CRC / Pan-Oncology",
        _mol_refs(ctcae=["C143764", "C145549"]),
    )
    add(
        "lab_redline_contraindication", "攻伐寒凉药组", "大黄",
        ["生大黄", "酒大黄", "苦参", "三棱", "莪术"],
        "WBC < 2.0×10⁹/L (CTCAE Grade 3-4)", "lab_threshold", "oral",
        "contraindication", "CRITICAL", "BLOCK",
        "III度以上骨髓抑制伴高感染/粒缺发热风险，不宜单用苦寒攻伐峻剂延误西医 G-CSF 升白干预。",
        "触发 L3 安全阻断，立即核查 ANC 与体温评估 G-CSF 升白，中药转向益气养血补髓扶正。",
        "A", "NCI CTCAE v5.0 (C145725) + 化疗相关性中性粒细胞减少诊治规范", "CRC / Pan-Oncology",
        _mol_refs(ctcae=["C143948", "C145725"]),
    )
    add(
        "lab_redline_contraindication", "潜在肝损警示饮片（何首乌/补骨脂/黄药子/雷公藤/川楝子）", "何首乌",
        ["生何首乌", "制何首乌", "补骨脂", "盐补骨脂", "黄药子", "雷公藤", "川楝子", "千里光"],
        "ALT > 120 U/L (CTCAE Grade >=2)", "lab_threshold", "oral",
        "risk_caution", "HIGH", "WARN",
        "蒽醌/二苯乙烯苷/呋喃香豆素/吡咯里西啶生物碱等成分在肝损基线上易加重特异质或固有型药物性肝损伤（DILI）。",
        "剔除潜在肝损争议饮片，精简处方至 ≤10 味，可佐垂盆草/五味子清利降酶并 3–7 日复查肝功。",
        "A", "NCI CTCAE v5.0 (C144503) + 《中草药相关肝损伤临床诊疗指南》", "Pan-TCM / CRC",
        _mol_refs(ctcae=["C143267", "C144503"]),
    )

    # E. Herb x Modern Drug Contraindications / Risks (CRC + Pan-TCM, with WHO ATC & UniProt!)
    add(
        "herb_drug_contraindication", "贯叶连翘（圣约翰草）", "贯叶连翘", ["贯叶连翘", "圣约翰草"],
        "伊立替康 (Irinotecan / FOLFIRI)", "chemo_regimen", "oral",
        "contraindication", "CRITICAL", "BLOCK",
        "贯叶连翘含贯叶金丝桃素（Hyperforin），强效激活 PXR 并诱导 CYP3A4 (P08684) 及 P-gp/ABCB1 (P08183)，使伊立替康活性代谢物 SN-38 血浆 AUC 降低约 42%（Mathijssen et al., JNCI 2002）。",
        "强制禁用贯叶连翘及其复方制剂（含舒肝解郁类含贯叶连翘中成药），化疗期改用无 CYP3A4 强诱导风险的酸枣仁/合欢皮。",
        "A", "FDA/EMA Irinotecan Label; Mathijssen et al., J Natl Cancer Inst 2002 (PMID:12209120)", "CRC / Pan-Oncology",
        _mol_refs(inchikeys=["LRJADUWHUOGXSK-UHFFFAOYSA-N"], atc=["L01CE02"], uniprot=["P08684", "P08183"]),
    )
    add(
        "herb_drug_contraindication", "贯叶连翘（圣约翰草）", "贯叶连翘", ["贯叶连翘", "圣约翰草"],
        "瑞戈非尼 (Regorafenib)", "western_drug", "oral",
        "contraindication", "CRITICAL", "BLOCK",
        "瑞戈非尼主要经 CYP3A4 (P08684) 与 UGT1A9 代谢；强效 CYP3A4 诱导草药显著降低母药及活性代谢物 M-2/M-5 暴露量致抗肿瘤失效。",
        "瑞戈非尼治疗期间严禁合用贯叶连翘（圣约翰草）制剂。",
        "A", "FDA/NMPA Regorafenib Prescribing Information (Strong CYP3A4 Inducers)", "CRC / Pan-Oncology",
        _mol_refs(inchikeys=["LRJADUWHUOGXSK-UHFFFAOYSA-N"], atc=["L01EX05"], uniprot=["P08684"]),
    )
    add(
        "herb_drug_contraindication", "破血逐瘀药（三棱/莪术/水蛭/桃仁/红花/大黄）", "三棱",
        ["三棱", "醋三棱", "莪术", "醋莪术", "水蛭", "炒桃仁", "红花", "大黄"],
        "贝伐珠单抗 (Bevacizumab)", "western_drug", "oral",
        "risk_caution", "HIGH", "WARN",
        "抗 VEGF 单抗（靶点 VEGFA P15692）抑制血管内皮修复、增加消化道穿孔与黏膜出血风险；叠加破血抗血小板饮片放大出血隐患。",
        "若 PLT < 100×10⁹/L 或伴便血/消化道溃疡史，立即去除破血药，改以仙鹤草等温和敛血扶正药替代。",
        "B", "CSCO 结直肠癌诊疗指南 + 贝伐珠单抗不良反应中西医结合管理共识", "CRC / Pan-Oncology",
        _mol_refs(atc=["L01FG01"], uniprot=["P15692"], ctcae=["C143764"]),
    )
    add(
        "herb_drug_contraindication", "苦寒泻下药（大黄/芒硝/番泻叶/芦荟）", "大黄",
        ["生大黄", "酒大黄", "芒硝", "朴硝", "番泻叶", "芦荟"],
        "伊立替康 (Irinotecan / FOLFIRI)", "chemo_regimen", "oral",
        "risk_caution", "HIGH", "WARN",
        "伊立替康经 UGT1A1 (P22309) 结合及肠道菌群 β-葡萄糖醛酸酶（如大肠杆菌）重激活引发重度迟发性腹泻（CID）；苦寒泻下药叠加肠黏膜损伤与脱水。",
        "FOLFIRI 化疗期慎用峻下通便剂，便秘者优先温和养阴润肠（麦冬/玄参/火麻仁），密切追踪水样便次数。",
        "B", "NCI CTCAE v5.0 Diarrhea (C57788) + 结直肠癌化疗期中医诊疗指南", "CRC",
        _mol_refs(atc=["L01CE02"], uniprot=["P22309"], taxid=["562"], ctcae=["C57788"]),
    )
    add(
        "herb_drug_contraindication", "潜在肝损饮片（何首乌/补骨脂/黄药子/雷公藤）", "何首乌",
        ["生何首乌", "制何首乌", "补骨脂", "盐补骨脂", "黄药子", "雷公藤"],
        "瑞戈非尼 (Regorafenib)", "western_drug", "oral",
        "risk_caution", "HIGH", "WARN",
        "瑞戈非尼具 FDA 黑框肝毒性警告；合用具有特异质 DILI 风险的草药易诱发重度转氨酶升高及急性肝衰竭（ALT > 120 U/L 时升级为 BLOCK）。",
        "瑞戈非尼维持治疗期避免合用上述饮片，并每 2 周监测 ALT/AST/胆红素。",
        "B", "FDA Regorafenib Boxed Warning (Hepatotoxicity) + 中草药肝损伤指南", "CRC / Pan-Oncology",
        _mol_refs(atc=["L01EX05"], ctcae=["C143267"]),
    )
    add(
        "herb_drug_contraindication", "雷公藤属制剂（雷公藤/昆明山海棠）", "雷公藤", ["雷公藤", "雷公藤多苷", "昆明山海棠"],
        "PD-1 / PD-L1 免疫检查点抑制剂", "chemo_regimen", "oral",
        "risk_caution", "HIGH", "WARN",
        "雷公藤甲素（Triptolide）强烈抑制 T 细胞增殖与 NF-κB 通路，可能拮抗 PD-1 (Q15116)/PD-L1 (Q9NZQ7) 免疫抗肿瘤应答并叠加免疫性肝损伤。",
        "PD-1/PD-L1 治疗期（如 dMMR/MSI-H 肠癌免疫治疗）避免合用强免疫抑制草药，如需处理 irAE 由肿瘤免疫团队协同评估。",
        "C", "免疫检查点抑制剂中西医结合临床用药专家共识", "CRC / Pan-Oncology",
        _mol_refs(atc=["L01FF01", "L01FF02"], uniprot=["Q15116", "Q9NZQ7"]),
    )
    add(
        "herb_drug_contraindication", "丹参 / 当归 / 银杏叶", "丹参", ["丹参", "当归", "银杏叶"],
        "华法林 (Warfarin)", "western_drug", "oral",
        "risk_caution", "HIGH", "WARN",
        "丹参酮/当归香豆素类成分抑制 CYP2C9 (P11712) 或抗血小板聚集，可显著升高 INR 并诱发出血（跨病种泛中医核心安全交互）。",
        "肿瘤合并房颤/血栓长期抗凝患者若合用活血药，须严格监测 INR 与出血体征并酌情减量。",
        "A", "DDInter 2.0 / Clinical Pharmacokinetics Herb-Warfarin Interaction Literature", "Pan-TCM",
        _mol_refs(atc=["B01AA03"], uniprot=["P11712"]),
    )
    add(
        "herb_drug_contraindication", "甘草（大剂量长期）", "甘草", ["生甘草", "炙甘草"],
        "地高辛 / 排钾利尿剂 (Digoxin / Furosemide)", "western_drug", "oral",
        "risk_caution", "HIGH", "WARN",
        "甘草次酸抑制肾脏 11β-羟基类固醇脱氢酶 2 型（HSD11B2, P80365）引起假性醛固酮增多与低钾血症，诱发地高辛中毒性心律失常。",
        "合并心衰/高血压服利尿剂或地高辛患者限制甘草剂量（≤6g/日）并监测血钾。",
        "A", "EMA Herbal Monograph Glycyrrhiza glabra / Clinical Cardiology Herb-Drug Reviews", "Pan-TCM",
        _mol_refs(atc=["C01AA05", "C03CA01"], uniprot=["P80365"]),
    )

    # F. Herb/Formula x Modern Drug Synergy & Toxicity Attenuation (Bidirectional Differentiator!)
    add(
        "herb_drug_synergy_attenuation", "黄芪桂枝五物汤（合温经通络泡洗）", "黄芪",
        ["生黄芪", "桂枝", "白芍", "鸡血藤", "当归"],
        "奥沙利铂 (Oxaliplatin / CAPEOX / FOLFOX)", "chemo_regimen", "oral_and_external",
        "synergy_attenuation", "BENEFICIAL", "RECOMMEND_ADJUNCT",
        "黄芪甲苷/桂枝挥发油等通过调控 TRPA1/TRPM8 离子通道与氧化应激减轻背根神经节铂类蓄积，临床研究证实可显著降低 ≥2 级慢性 OIPN 发生率且不削弱奥沙利铂抗瘤活性。",
        "适用于 CAPEOX/FOLFOX 化疗期气虚血瘀兼寒凝络阻证 OIPN 防治；内外同治时外洗泡手方须独立标注 route=external。",
        "B", "《化疗诱发的周围神经病变毒性机制及中医药防治策略》（中草药 2026）+ 多中心 RCT 综述", "CRC",
        _mol_refs(atc=["L01XA03"], ctcae=["C143752", "C144912"]),
    )
    add(
        "herb_drug_synergy_attenuation", "半夏泻心汤 / 生姜泻心汤（含黄芩苷）", "黄芩",
        ["黄芩", "法半夏", "姜半夏", "黄连", "干姜", "党参"],
        "伊立替康 (Irinotecan / FOLFIRI)", "chemo_regimen", "oral",
        "synergy_attenuation", "BENEFICIAL", "RECOMMEND_ADJUNCT",
        "黄芩苷（Baicalin）抑制肠道细菌 β-葡萄糖醛酸酶（GUS），阻断无毒 SN-38G 在肠腔逆转为毒性 SN-38，从而减轻伊立替康迟发性腹泻（CID）并保护肠黏膜屏障。",
        "适用于 FOLFIRI 方案伴寒热错杂/湿热型迟发性腹泻防治；若每日水样便 ≥7 次（CTCAE 3级）须同步西医急诊补液止泻。",
        "B", "Mori et al., Cancer Chemother Pharmacol 2003 (PMID:12647016) + 经典肠癌 CID RCT 文献", "CRC",
        _mol_refs(inchikeys=["IKIIZLYTISPENI-ZFORQUDYSA-N"], atc=["L01CE02"], uniprot=["P22309"], taxid=["562"], ctcae=["C57788"]),
    )
    add(
        "herb_drug_synergy_attenuation", "仙连解毒方（仙连解毒颗粒）", "仙鹤草",
        ["仙鹤草", "黄连", "苦参", "薏苡仁", "黄芪", "白术"],
        "CAPEOX / XELOX 化疗", "chemo_regimen", "oral",
        "synergy_attenuation", "BENEFICIAL", "RECOMMEND_ADJUNCT",
        "程海波教授团队公开发表临床与机制研究表明，仙连解毒方针对结直肠癌湿热瘀毒核心病机，协同 XELOX 可提高近期客观疗效、调节肠道微生态与肿瘤免疫微环境。",
        "用于湿热瘀毒证结直肠癌辨证施治；原方含三棱/莪术时，若 PLT < 50×10⁹/L 或活动性便血必须剔除破血药。",
        "B", "程海波团队《中医药防治恶性肿瘤的现状、优势及策略》（南京中医药大学学报 2025）", "CRC",
        _mol_refs(atc=["L01XA03", "L01BC06"]),
    )
    add(
        "herb_drug_synergy_attenuation", "参白解毒方（参白颗粒）", "白花蛇舌草",
        ["白花蛇舌草", "苦参", "党参", "炒白术", "生薏苡仁", "黄连", "炮姜", "乌梅"],
        "结直肠腺瘤/术后防复发维持", "chemo_regimen", "oral",
        "synergy_attenuation", "BENEFICIAL", "RECOMMEND_ADJUNCT",
        "公开临床及机制研究提示参白解毒方通过清热解毒、健脾祛湿调控肠道菌群（如降低具核梭杆菌相关促炎轴）与代谢，干预结直肠炎-癌转化并降低腺瘤复发风险。",
        "适用于脾虚湿热毒蕴证结直肠腺瘤术后或Ⅰ–Ⅲ期肠癌防复发维持治疗。",
        "B", "程海波团队公开临床研究（参白颗粒干预结直肠腺瘤复发，南京中医药大学学报 2025）", "CRC",
        _mol_refs(taxid=["851"]),
    )
    add(
        "herb_drug_synergy_attenuation", "六君安胃汤 / 香砂六君子汤", "太子参",
        ["太子参", "党参", "白术", "茯苓", "薏苡仁", "黄芪", "陈皮", "姜半夏"],
        "Ⅰ–Ⅲ期结直肠癌术后辅助化疗", "chemo_regimen", "oral",
        "synergy_attenuation", "BENEFICIAL", "RECOMMEND_ADJUNCT",
        "益气健脾和胃，改善术后胃肠动力、减轻奥沙利铂/卡培他滨所致恶心纳差乏力，循证队列提示坚持个体化扶正汤药可降低 5 年复发转移风险。",
        "适用于术后及围化疗期脾虚主证基础扶正调理。",
        "B", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》（中国实验方剂学杂志 2023）", "CRC",
        _mol_refs(atc=["L01XA03", "L01BC06"]),
    )
    add(
        "herb_drug_synergy_attenuation", "紫草-牡丹皮凉血通络外洗/内服加减", "紫草",
        ["紫草", "牡丹皮", "赤芍", "生地黄"],
        "卡培他滨 / 瑞戈非尼 (Capecitabine / Regorafenib)", "western_drug", "oral_and_external",
        "synergy_attenuation", "BENEFICIAL", "RECOMMEND_ADJUNCT",
        "清络凉血活血，减轻氟尿嘧啶类与多靶点 TKI 所致掌跖红肿脱屑疼痛（手足综合征 HFS），提高西药足剂量完成率。",
        "用于卡培他滨/瑞戈非尼相关性 CTCAE 1–2 级 HFS 辅助减毒；伴 3 级剧痛溃破时需暂停/减量靶向或化疗药。",
        "B", "《结直肠癌化疗期中医诊疗指南》手足综合征加减规范", "CRC",
        _mol_refs(atc=["L01BC06", "L01EX05"], ctcae=["C143726", "C144889"]),
    )
    return rows


# ---------------------------------------------------------------------------
# 3. 28 Seed CRC Master IF-THEN Modification Rule Cards (pending_clinician)
# ---------------------------------------------------------------------------
def build_master_rule_cards() -> List[Dict[str, Any]]:
    raw_specs = [
        # (id, physician, src, stage, phase, syndrome, if_sym, if_t, if_p, if_labs, then_f, add_h, rem_h, dose_c, contra, ev, mrefs)
        ("MRC-CRC-001", "结直肠癌指南共识组", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》(中国实验方剂学杂志 2023)", "Ⅰ-Ⅲ期", "术后康复/辅助化疗期", "脾虚证",
         ["神疲乏力", "纳呆食少", "便溏"], ["舌淡胖", "边有齿痕", "苔白腻"], ["脉濡缓", "脉细弱"], "无危急异常",
         "六君安胃汤加减", ["太子参30g", "白术10g", "茯苓10g", "薏苡仁20g", "黄芪15g", "陈皮6g", "姜半夏10g", "炙甘草6g"], [], "脾虚明显者黄芪可加至30g", "外感高热或实热内盛者慎用", "B", _mol_refs()),
        ("MRC-CRC-002", "结直肠癌指南共识组", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》(2023)", "Ⅰ-Ⅲ期", "术后维持防复发期", "脾虚兼余毒未清",
         ["神疲乏力", "大便黏腻"], ["舌淡胖", "苔微黄腻"], ["脉濡"], "肝肾功能正常",
         "六君安胃汤加减", ["白花蛇舌草15g", "半枝莲15g"], [], "维持期扶正为主、解毒药宜轻清", "脾胃虚寒重者配炮姜护胃", "B", _mol_refs()),
        ("MRC-CRC-003", "程海波教授团队（公开文献）", "程海波团队《中医药防治恶性肿瘤的现状、优势及策略》(南京中医药大学学报 2025)", "Ⅱ-Ⅳ期", "癌毒活跃/联合XELOX期", "湿热瘀毒证",
         ["口苦口黏", "大便黏腻", "里急后重", "肛门灼热"], ["舌红", "舌暗红", "苔黄腻"], ["脉滑数", "脉弦涩"], "PLT>=100且ALT<=120",
         "仙连解毒方加减", ["仙鹤草20g", "黄连6g", "苦参10g", "薏苡仁30g", "黄芪20g", "白术12g", "三棱10g", "莪术10g"], [], "按湿热轻重调黄连3-6g", "PLT<50或活动性便血严禁三棱/莪术", "B", _mol_refs(atc=["L01XA03", "L01BC06"])),
        ("MRC-CRC-004", "程海波教授团队（公开文献）", "程海波团队《中医药防治恶性肿瘤的现状、优势及策略》(2025)", "腺瘤/Ⅰ-Ⅲ期术后", "防复发维持期", "脾虚湿热毒蕴证",
         ["腹胀", "便溏", "大便黏腻", "口苦口黏"], ["舌淡红", "苔黄腻", "苔白腻"], ["脉濡数", "脉滑"], "无危急异常",
         "参白解毒方加减", ["白花蛇舌草20g", "苦参10g", "党参15g", "炒白术12g", "生薏苡仁30g", "黄连6g", "炮姜6g", "乌梅10g"], [], "黄连与炮姜辛开苦降同用防苦寒伤胃", "ALT>120时去苦参加垂盆草", "B", _mol_refs(taxid=["851"])),
        ("MRC-CRC-005", "CIPN专家共识组", "《化疗诱发的周围神经病变毒性机制及中医药防治策略》(中草药 2026)", "Ⅱ-Ⅳ期", "奥沙利铂化疗期(CAPEOX/FOLFOX)", "气虚血瘀兼寒凝络阻证",
         ["手足麻木", "遇冷加重", "扣纽扣困难"], ["舌淡暗", "舌质紫暗", "苔薄白"], ["脉沉细", "脉细涩"], "OIPN CTCAE >=2级",
         "黄芪桂枝五物汤加减（联合温经通络泡洗）", ["生黄芪30g", "桂枝10g", "白芍15g", "当归12g", "鸡血藤20g", "生姜9g", "大枣10g"], [], "重用生黄芪30-45g益气行血通痹", "阴虚火旺或发热出血者慎用温燥", "B", _mol_refs(atc=["L01XA03"], ctcae=["C143752", "C144912"])),
        ("MRC-CRC-006", "CIPN专家共识组", "《化疗诱发的周围神经病变毒性机制及中医药防治策略》(中草药 2026)", "Ⅱ-Ⅳ期", "奥沙利铂化疗期", "血虚寒凝络阻证（肢端剧冷痛）",
         ["手足麻木", "肢端冷痛", "遇冷加重"], ["舌淡紫", "苔白滑"], ["脉沉细涩"], "OIPN CTCAE >=2级",
         "当归四逆汤合黄芪桂枝五物汤（配外洗方）", ["当归12g", "桂枝10g", "白芍15g", "通草6g", "鸡血藤20g", "细辛3g(内服上限)/10g(外洗)"], [], "内服细辛严守<=3g；外洗泡手标注route=external", "外洗方严禁内服，皮肤破溃停泡", "B", _mol_refs(atc=["L01XA03"], ctcae=["C143752"])),
        ("MRC-CRC-007", "结直肠癌指南共识组", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》(2023)", "Ⅰ-Ⅳ期", "术后/化疗慢性腹泻期", "脾肾阳虚证",
         ["畏寒肢冷", "五更泄泻", "水样泄泻", "腰膝酸软"], ["舌淡胖", "苔白滑", "边有齿痕"], ["脉沉细", "脉沉弱"], "CID CTCAE 1-2级",
         "芪菟二至汤合四神丸加减", ["黄芪30g", "补骨脂10g", "菟丝子10g", "肉豆蔻6g", "五味子6g", "吴茱萸3g", "当归10g"], [], "每日水样便>=7次(CID 3级)须急诊西医补液", "ALT>120或联用瑞戈非尼时去补骨脂防肝损", "B", _mol_refs(ctcae=["C57788"])),
        ("MRC-CRC-008", "结直肠癌指南共识组", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》(2023)", "Ⅰ-Ⅳ期", "放化疗后阴津亏耗期", "肝肾阴虚证",
         ["口干咽燥", "五心烦热", "盗汗", "腰膝酸软"], ["舌红少苔", "舌裂纹"], ["脉细数"], "无危急异常",
         "六味地黄汤加减", ["熟地黄15g", "山萸肉12g", "山药20g", "茯苓12g", "牡丹皮10g", "知母10g"], [], "兼脾弱便溏者熟地减量或配砂仁防滋腻", "苔厚腻便溏重者慎用滋腻", "B", _mol_refs()),
        ("MRC-CRC-009", "肿瘤安全用药规范组", "肿瘤中西医结合药物性肝损伤安全用药规范 + 申报书任务1.4", "全分期", "化疗/靶向期肝功异常", "任意证候兼药物性肝损(DILI)",
         [], [], [], "ALT > 120 U/L (CTCAE >=2级)",
         "原辨证主方护肝精简", ["垂盆草15g", "五味子6g"], ["三棱", "莪术", "苦参", "补骨脂", "何首乌"], "全方精简至<=10味，3-7天复查肝功", "禁用黄药子/雷公藤/何首乌等肝损争议药", "A", _mol_refs(ctcae=["C143267", "C144503"])),
        ("MRC-CRC-010", "肿瘤安全用药规范组", "NCI CTCAE v5.0 + 程海波团队癌毒病机临证加减规范", "全分期", "化疗骨髓抑制期", "任意证候兼重度血小板减少",
         [], [], [], "PLT < 50×10^9/L (CTCAE >=3级)",
         "暂停破血方→温和益气敛血补髓", ["仙鹤草25g", "花生衣15g", "党参15g", "大枣15g"], ["三棱", "莪术", "水蛭", "虻虫", "土鳖虫", "桃仁", "红花", "大黄"], "触发L3安全门禁，西医急诊/病房升血小板优先", "严禁一切破血逐瘀及活血峻剂（含醋炙炮制品）", "A", _mol_refs(ctcae=["C143764", "C145549"])),
        ("MRC-CRC-011", "肿瘤安全用药规范组", "NCI CTCAE v5.0 + 化疗骨髓抑制中西医结合规范", "全分期", "化疗骨髓抑制期", "气血两虚兼重度白细胞减少",
         ["神疲乏力", "头晕目眩"], ["舌淡"], ["脉细弱"], "WBC < 2.0×10^9/L (CTCAE >=3级)",
         "当归补血汤合八珍汤思路扶正（西医G-CSF并行）", ["生黄芪30g", "当归10g", "鸡血藤20g", "女贞子15g", "枸杞子15g", "阿胶珠10g"], ["黄连", "苦参", "大黄", "三棱", "莪术"], "触发L3安全阻断，核查ANC并启动G-CSF升白", "粒缺伴发热立即西医急诊抗感染", "A", _mol_refs(ctcae=["C143948", "C145725"])),
        ("MRC-CRC-012", "肿瘤消化不良反应共识组", "《结直肠癌化疗期中医诊疗指南》+ 伊立替康CID经典RCT", "Ⅱ-Ⅳ期", "FOLFIRI(伊立替康)化疗期", "寒热错杂型迟发性腹泻(CID)",
         ["水样泄泻", "肠鸣", "腹胀", "口苦口黏"], ["舌红", "苔黄腻"], ["脉滑数", "脉弦"], "CID CTCAE 1-2级",
         "半夏泻心汤/生姜泻心汤加减", ["黄芩10g", "姜半夏10g", "黄连6g", "干姜6g", "党参15g", "炙甘草6g"], ["大黄", "芒硝", "番泻叶"], "黄芩苷抑制肠道菌群GUS减轻SN-38黏膜毒性", "CID>=3级(>=7次/日)立即西医补液及洛哌丁胺", "B", _mol_refs(atc=["L01CE02"], uniprot=["P22309"], ctcae=["C57788"])),
        ("MRC-CRC-013", "肿瘤手足综合征共识组", "《结直肠癌化疗期中医诊疗指南》手足综合征加减", "Ⅱ-Ⅳ期", "卡培他滨/瑞戈非尼治疗期", "血热瘀络型手足综合征(HFS)",
         ["手足红斑脱屑", "水疱疼痛"], ["舌红", "舌暗红"], ["脉细数"], "HFS CTCAE 1-2级",
         "原方凉血通络加减（可配合外洗）", ["紫草10g", "牡丹皮10g", "赤芍12g", "生地黄15g"], [], "可配合紫草/地榆/苦参温凉泡洗（route=external）", "HFS 3级伴剧痛溃破须暂停或减量西药", "B", _mol_refs(atc=["L01BC06", "L01EX05"], ctcae=["C143726", "C144889"])),
        ("MRC-CRC-014", "程海波教授团队（公开文献）", "程海波教授癌毒病机临证加减规范", "全分期", "围治疗期活动性便血", "任意证候兼肠道下血",
         ["便血", "黏液脓血便"], [], [], "评估血红蛋白Hb与大便潜血",
         "原方去破血、加凉血收敛止血", ["仙鹤草25g", "地榆炭12g", "槐花炭12g", "白及10g"], ["三棱", "莪术", "桃仁", "红花", "水蛭", "大黄"], "如联用贝伐珠单抗需立即评估停药与消化内镜", "若用白及严禁与附子/川乌同方（十八反）", "B", _mol_refs(atc=["L01FG01"])),
        ("MRC-CRC-015", "结直肠癌指南共识组", "《结直肠癌化疗期中医诊疗指南》随证加减规律", "全分期", "化疗期睡眠焦虑", "任意证候兼失眠焦虑",
         ["失眠多梦", "烦躁易怒"], [], ["脉弦", "脉弦细"], "无危急异常",
         "原方佐养血解郁安神", ["酸枣仁15g", "合欢皮15g", "夜交藤15g"], [], "酸枣仁打碎入煎，避免使用贯叶连翘防CYP3A4诱导", "FOLFIRI/瑞戈非尼期禁用含圣约翰草制剂", "B", _mol_refs()),
        ("MRC-CRC-016", "结直肠癌指南共识组", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》(2023)", "Ⅰ-Ⅳ期", "围化疗期纳呆腹胀", "非脾虚主证兼胃纳差食后脘闷",
         ["纳呆食少", "食后脘闷", "腹胀"], ["苔腻"], [], "无危急异常",
         "原方佐消食和胃助运", ["焦山楂12g", "炒神曲10g", "炒麦芽15g", "砂仁6g(后下)"], [], "防补益药或苦寒清热药碍胃", "胃酸过多泛酸者焦山楂减量", "B", _mol_refs()),
        ("MRC-CRC-017", "转移性结直肠癌指南组", "《转移性结直肠癌中医诊疗指南》(2023)", "Ⅲ-Ⅳ期", "肿瘤疼痛/术后肠痉挛", "气滞血瘀兼腹痛",
         ["腹痛", "腹痛拒按"], ["舌暗红"], ["脉弦", "脉弦涩"], "排除机械性肠梗阻与穿孔",
         "原方佐活血行气止痛", ["延胡索10g", "木香6g", "白芍15g", "炙甘草6g"], [], "兼剧痛急腹症征象须先排肠梗阻/穿孔", "不全梗阻者禁用重浊滋腻及峻泻药", "B", _mol_refs()),
        ("MRC-CRC-018", "结直肠癌指南共识组", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》(2023)", "全分期", "止吐药(5-HT3)后津亏便秘", "阴虚肠燥便秘",
         ["大便干结", "口干咽燥"], ["舌红少苔"], ["脉细数"], "排除机械性肠梗阻",
         "原方佐增液润肠通便", ["麦冬12g", "玄参12g", "生地黄15g", "火麻仁15g"], ["大黄", "番泻叶"], "以温和润下替代苦寒峻泻，避免损伤肠癌吻合口", "腹泻便秘交替需警惕吻合口狭窄", "B", _mol_refs()),
        ("MRC-CRC-019", "结直肠癌指南共识组", "《结直肠癌化疗期中医诊疗指南》止呕规范", "Ⅱ-Ⅳ期", "奥沙利铂/顺铂急性恶心呕吐期", "胃气上逆兼痰湿阻中",
         ["恶心呕吐", "泛酸", "呃逆"], ["苔白腻"], ["脉滑", "脉濡"], "配合西医5-HT3/NK-1止吐药",
         "旋覆代赭汤或橘皮竹茹汤思路加减", ["姜半夏10g", "竹茹10g", "陈皮9g", "生姜9g", "旋覆花10g(包煎)"], [], "旋覆花必须包煎防绒毛刺激咽喉", "姜半夏严禁与附子/川乌同用（十八反）", "B", _mol_refs()),
        ("MRC-CRC-020", "结直肠癌指南共识组", "《Ⅰ~Ⅲ期结直肠癌西医常规治疗后中医干预指南》(2023)", "全分期", "任意主证兼畏寒泄泻", "兼中焦虚寒",
         ["畏寒肢冷", "便溏"], ["苔白滑"], ["脉沉缓"], "无危急异常",
         "原方佐温中护脾阳", ["炮姜6g", "炒白术12g"], [], "佐制清热解毒苦寒之性，防寒凉败胃", "舌红绛无苔实热者不用", "B", _mol_refs()),
        ("MRC-CRC-021", "直肠癌放化疗共识组", "《直肠癌新辅助放化疗中医干预专家共识》", "Ⅱ-Ⅲ期直肠癌", "盆腔同步放化疗期", "放射性直肠炎（热毒灼络证）",
         ["里急后重", "肛门灼热", "黏液脓血便"], ["舌红", "苔黄"], ["脉滑数"], "排除重度直肠穿孔",
         "白头翁汤合槐花散加减（可配凉血保留灌肠）", ["白头翁15g", "黄柏10g", "黄连6g", "秦皮12g", "槐花15g", "地榆炭15g"], ["三棱", "莪术"], "保留灌肠具黏膜全身吸收作用，不豁免系统性毒性校验", "肛周严重破溃出血慎行硬管灌肠", "B", _mol_refs()),
        ("MRC-CRC-022", "直肠癌术后康复共识组", "《低位直肠癌术后前切除综合征(LARS)中医诊疗共识》", "Ⅰ-Ⅲ期直肠癌", "低位保肛术后LARS期", "脾虚气陷·大肠不固证",
         ["便溏", "里急后重", "神疲乏力"], ["舌淡胖", "边有齿痕"], ["脉弱"], "术后吻合口愈合后",
         "补中益气汤合真人养脏汤化裁", ["黄芪20g", "党参15g", "炒白术12g", "升麻6g", "柴胡6g", "诃子10g", "赤石脂15g(先煎)"], [], "兼夜便频多可加补骨脂/肉豆蔻", "方含赤石脂时严禁合用肉桂/官桂（十九畏）", "B", _mol_refs()),
        ("MRC-CRC-023", "结直肠癌靶向治疗共识组", "《EGFR抑制剂相关性皮疹中西医结合防治共识》", "Ⅳ期 RAS/BRAF野生型", "西妥昔单抗治疗期", "肺胃风热型痤疮样皮疹",
         ["皮肤斑疹", "皮肤瘙痒", "口干咽燥"], ["舌红", "苔薄黄"], ["脉浮数"], "皮疹 CTCAE 1-2级",
         "枇杷清肺饮/消风散加减", ["金银花15g", "连翘12g", "生地黄15g", "牡丹皮10g", "白鲜皮10g", "地肤子12g"], [], "皮肤瘙痒破溃伴继发感染同步西医多西环素/莫匹罗星", "ALT>120时慎用或去除白鲜皮防肝损", "B", _mol_refs(atc=["L01FE01"])),
        ("MRC-CRC-024", "转移性结直肠癌指南组", "《转移性结直肠癌中医诊疗指南》(2023)", "Ⅳ期伴肝转移", "姑息化疗/靶向维持期", "肝郁脾虚兼毒瘀互结证",
         ["腹胀", "纳呆食少", "烦躁易怒", "腹痛"], ["舌暗红", "苔薄白"], ["脉弦细"], "密切监测ALT/AST/TBIL",
         "逍遥散合四君子汤化裁", ["柴胡10g", "白芍15g", "当归10g", "炒白术12g", "茯苓15g", "八月札15g", "垂盆草15g"], ["川楝子", "何首乌"], "疏肝健脾与保肝并重，避开潜在肝毒性行气药", "胆红素显著升高伴梗阻性黄疸优先西医引流", "C", _mol_refs(ctcae=["C143267"])),
        ("MRC-CRC-025", "结直肠癌化疗共识组", "《结直肠癌围化疗期虚证调理共识》", "全分期", "化疗后持续气短自汗", "肺脾气虚·卫表不固证",
         ["气短乏力", "自汗", "神疲乏力"], ["舌淡", "苔薄白"], ["脉细弱"], "排除肺栓塞与心衰",
         "玉屏风散合生脉散加减", ["生黄芪25g", "炒白术12g", "防风6g", "太子参20g", "麦冬12g", "五味子6g", "浮小麦30g"], [], "重用浮小麦敛汗固表而不留邪", "发热感染急性期暂缓收敛止汗", "B", _mol_refs()),
        ("MRC-CRC-026", "结直肠癌化疗共识组", "《化疗相关性口腔黏膜炎中医诊疗共识》", "Ⅱ-Ⅳ期", "5-FU/卡培他滨化疗期", "心脾积热兼阴虚口腔溃疡",
         ["口舌生疮", "口干咽燥"], ["舌红", "苔少"], ["脉细数"], "核查WBC排除粒缺感染",
         "清胃散合玉女煎化裁（配合淡竹叶/金银花含漱）", ["生地黄15g", "麦冬12g", "玄参12g", "淡竹叶10g", "甘草6g", "黄连3g"], [], "小剂量黄连清心胃火而不败脾", "伴粒缺高热时立即西医抗感染", "B", _mol_refs(atc=["L01BC02", "L01BC06"])),
        ("MRC-CRC-027", "结直肠癌术后共识组", "《老年结直肠癌中西医结合姑息扶正共识》", "Ⅲ-Ⅳ期高龄(>75岁)", "单药卡培他滨/最佳支持期", "正气大亏·形神俱惫证",
         ["形体消瘦", "神疲乏力", "纳呆食少", "头晕目眩"], ["舌淡嫩", "少苔"], ["脉沉细无力"], "监测白蛋白与血红蛋白",
         "归脾汤/八珍汤轻剂缓图", ["太子参15g", "生黄芪20g", "炒白术10g", "茯苓12g", "当归9g", "熟地黄10g", "砂仁6g(后下)", "焦山楂10g"], ["三棱", "莪术", "全蝎", "蜈蚣"], "高龄体弱严禁峻猛攻伐，以顾护胃气为第一要务", "合并低白蛋白水肿者酌加猪苓/泽泻", "C", _mol_refs()),
        ("MRC-CRC-028", "结直肠癌围手术期共识组", "《结直肠癌术后下肢水肿/腹水辨治规范》", "Ⅲ-Ⅳ期", "术后/低蛋白水肿期", "脾肾阳虚·水湿内停证",
         ["下肢浮肿", "畏寒肢冷", "腹胀", "夜尿频多"], ["舌淡胖", "苔白滑"], ["脉沉细"], "监测白蛋白/肾功能Cr及下肢静脉超声",
         "济生肾气丸合五苓散化裁", ["茯苓20g", "猪苓15g", "炒白术12g", "桂枝9g", "车前子15g(包煎)", "生黄芪30g"], ["甘遂", "大戟", "芫花"], "优先排除下肢深静脉血栓(DVT)后再行温阳利水", "若方含附子严禁合用半夏/瓜蒌/贝母（十八反）", "C", _mol_refs()),
    ]
    out: List[Dict[str, Any]] = []
    for (
        rid, phys, src, stage, phase, syn, if_sym, if_t, if_p, if_labs,
        then_f, add_h, rem_h, dose_c, contra, ev, mrefs,
    ) in raw_specs:
        out.append({
            "schema": "master_rule_card.v1",
            "rule_id": rid,
            "physician": phys,
            "source_ref": src,
            "disease_stage": stage,
            "treatment_phase": phase,
            "syndrome": syn,
            "if_symptoms": if_sym,
            "if_tongue": if_t,
            "if_pulse": if_p,
            "if_labs": if_labs,
            "then_formula": then_f,
            "add_herbs": add_h,
            "remove_herbs": rem_h,
            "dose_change": dose_c,
            "contraindications": contra,
            "evidence_level": ev,
            "review_status": "pending_clinician",
            "provenance": "published_literature_seed",
            "molecular_refs": mrefs,
            "license": "CC BY 4.0",
        })
    return out


def update_symptom_mappings() -> int:
    tsv_path = ONTO_DIR / "symptom_mapping_gbt.tsv"
    json_path = ONTO_DIR / "symptom_mapping_gbt.json"
    pack_tsv = STD_DIR / "tcm_colloquial_symptom_mapping.tsv"
    pack_json = STD_DIR / "tcm_colloquial_symptom_mapping.json"

    existing: List[Tuple[str, str]] = []
    seen = set()
    with tsv_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            raw = row["colloquial_expression"].strip()
            std = row["standard_tcm_symptom"].strip()
            if raw and std and raw not in seen:
                existing.append((raw, std))
                seen.add(raw)

    for raw, std in EXTRA_SYMPTOM_MAPPINGS:
        if raw not in seen:
            existing.append((raw, std))
            seen.add(raw)

    tsv_lines = ["colloquial_expression\tstandard_tcm_symptom"] + [f"{r}\t{s}" for r, s in existing]
    tsv_content = "\n".join(tsv_lines) + "\n"
    tsv_path.write_text(tsv_content, encoding="utf-8", newline="\n")
    pack_tsv.write_text(tsv_content, encoding="utf-8", newline="\n")

    json_obj = {
        "meta": {
            "name": "Colorectal Cancer TCM Colloquial-to-Standard Symptom Mapping (v3.3 Expanded)",
            "standard_references": [
                "GB/T 16751.2-2021 中医临床诊疗术语 第2部分：证候",
                "GB/T 16751.3-2023 中医临床诊疗术语 第3部分：治法",
                "ISO/TS 19465 Traditional Chinese Medicine Language System (TCMLS)",
                "NCI CTCAE v5.0 Supportive Care Symptom Anchors",
            ],
            "mapping_count": len(existing),
            "license": "CC BY 4.0",
        },
        "mappings": [{"raw": r, "standard": s} for r, s in existing],
    }
    json_content = json.dumps(json_obj, ensure_ascii=False, indent=2) + "\n"
    json_path.write_text(json_content, encoding="utf-8", newline="\n")
    pack_json.write_text(json_content, encoding="utf-8", newline="\n")

    # Update dictionary
    dd_path = DICT_DIR / "symptom_mapping_gbt.json"
    dd = json.loads(dd_path.read_text(encoding="utf-8"))
    dd["row_count"] = len(existing)
    dd["sha256"] = _sha256(tsv_path)
    dd_path.write_text(json.dumps(dd, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return len(existing)


def write_jsonl_and_dictionary(
    rows: List[Dict[str, Any]],
    out_file: Path,
    dict_file: Path,
    dictionary_meta: Dict[str, Any],
) -> int:
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    dd = dict(dictionary_meta)
    dd["row_count"] = len(rows)
    dd["sha256"] = _sha256(out_file)
    dd["sample_record"] = rows[0]
    dict_file.write_text(json.dumps(dd, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return len(rows)


def upsert_catalog_entries(safety_n: int, rules_n: int, sym_n: int) -> None:
    lines = [json.loads(ln) for ln in CATALOG_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    by_id = {x["id"]: i for i, x in enumerate(lines)}

    # Refresh symptom mapping scale summary if present
    if "guide-gbt-16751" in by_id:
        it = lines[by_id["guide-gbt-16751"]]
        if "68" in str(it["inventory"].get("scale_summary", "")):
            it["inventory"]["scale_summary"] = it["inventory"]["scale_summary"].replace("68", str(sym_n))

    new_entries = [
        {
            "id": "tcm-safety-interactions-v1",
            "medical_system": "tcm-integrative",
            "name": "泛中医与结直肠癌双向用药安全及协同交互知识库（十八反十九畏/极量/途径解耦/中西药交互）",
            "crc_tier": "L0-CRC-Core",
            "resource_pillar": "guidelines-and-standards",
            "domain": "guidelines-standards",
            "data_type": "Clinical-Guideline-Standard",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "✅ 仓内已物化双向安全与协同知识表（含炮制与途径解耦）",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl",
                    "https://github.com/RenDeHuang/ai-medical-data-hub"
                ],
                "mirror_url": None,
                "download_cmd": "python3 interfaces/cli.py schema tcm_safety_interactions --json",
                "access": "完全公开直读（零版权 PDF）",
                "license": "CC BY 4.0",
                "auth_required": False,
                "size_tier": "in-repo (<1MB)",
                "crc_extraction_rule": "涵盖药典十八反/十九畏（附炮制变体）、毒性饮片内服/外洗途径解耦、血象/肝功 CTCAE 红线、伊立替康/瑞戈非尼/贝伐珠单抗/奥沙利铂/PD-1 双向禁忌与减毒协同"
            },
            "inventory": {
                "scale_summary": f"{safety_n} 条结构化中药配伍/极量/检验红线与中西药双向交互（附 WHO ATC / UniProt / CTCAE NCIt 分子锚点）",
                "modality": "Structured Safety & Herb-Drug Interaction Knowledge Base",
                "materialized_in_repo": True,
                "total_records": safety_n,
                "crc_records": safety_n,
                "limitations": [
                    "首批为药典与公开临床文献种子集；大规模单味药-西药分子机制桥接将随 DDInter 2.0 / DCABM-TCM 联合管道持续扩充"
                ]
            },
            "research_utility": {
                "ai_tasks": ["Guideline-Anchor", "Agent-EHR", "RAG-KG", "Eval"],
                "crc_research_tracks": [
                    "crc_syndrome_ehr_agent",
                    "crc_chemo_toxicity_management",
                    "crc_pharmacology_microbiome_mechanism"
                ],
                "recommended_for": [
                    "临床多智能体五维确定性审方门禁（Fail-Closed Safety Guard）",
                    "泛中医/肿瘤中西药双向安全与减毒增效知识图谱与 NAR 分子桥接底座"
                ],
                "not_suitable_for": [
                    "替代医院处方最终人工审签"
                ]
            },
            "structure": {
                "format": "JSONL (safety_interaction.v1)",
                "schema_ref": "schemas/safety_interaction.schema.json",
                "dictionary_ref": "registry/data_dictionaries/tcm_safety_interactions.json",
                "primary_key": "interaction_id",
                "join_keys": ["tcm_canonical", "who_atc_codes", "uniprot_ids", "ctcae_ncit_codes"],
                "known_trap_ids": ["TRAP-013"]
            },
            "notes": "✅ 解决炮制别名穿透与外洗/内服途径解耦（TRAP-013），同步支撑任务 1.4 智能体审方与 NAR 泛中医安全库建设",
            "doc_views": ["docs/generated/CRC_CORE_DATASETS.md", "docs/generated/OPEN_MODELS_AND_GUIDELINES.md"]
        },
        {
            "id": "crc-master-rule-cards-v1",
            "medical_system": "tcm-integrative",
            "name": "结直肠癌名老中医辨证与随证加减 IF-THEN 规则卡种子库（待临床专家勾选审定）",
            "crc_tier": "L0-CRC-Core",
            "resource_pillar": "clinical-datasets",
            "domain": "masters-cases",
            "data_type": "Knowledge-Graph-Triples",
            "hosting_tier": "Tier-A-InRepo",
            "quality_badge": "✅ 仓内已物化公开文献种子规则卡（review_status=pending_clinician）",
            "acquisition": {
                "method": "in_repo",
                "primary_url": "db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl",
                "all_urls": [
                    "db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl",
                    "https://github.com/RenDeHuang/ai-medical-data-hub"
                ],
                "mirror_url": None,
                "download_cmd": "python3 interfaces/cli.py schema crc_master_rule_cards --json",
                "access": "完全公开直读（已显式标注待临床专家审定）",
                "license": "CC BY 4.0",
                "auth_required": False,
                "size_tier": "in-repo (<1MB)",
                "crc_extraction_rule": "提炼自公开结直肠癌中医指南、程海波团队癌毒病机效验方及 CIPN/CID/HFS/LARS 专家共识，覆盖 17 核心 IF-THEN 字段"
            },
            "inventory": {
                "scale_summary": f"{rules_n} 条结构化结直肠癌 IF-THEN 随证加减规则卡（全部标注 pending_clinician 待名医勾选审定）",
                "modality": "Structured Clinical IF-THEN Decision Rule Cards",
                "materialized_in_repo": True,
                "total_records": rules_n,
                "crc_records": rules_n,
                "limitations": [
                    "当前为公开指南与文献提炼种子卡（review_status=pending_clinician），须经任务 1.1/1.4 临床主任医师勾选修订后转为 clinician_approved"
                ]
            },
            "research_utility": {
                "ai_tasks": ["Agent-EHR", "Guideline-Anchor", "RAG-KG"],
                "crc_research_tracks": [
                    "crc_syndrome_ehr_agent",
                    "crc_chemo_toxicity_management"
                ],
                "recommended_for": [
                    "名老中医数字孪生主智能体动态随证加减引擎",
                    "临床专家一键勾选审校（配合 scripts/export_clinician_review_templates.py）"
                ],
                "not_suitable_for": [
                    "未经临床专家审签直接作为独立医院诊疗规范"
                ]
            },
            "structure": {
                "format": "JSONL (master_rule_card.v1)",
                "schema_ref": "schemas/master_rule_card.schema.json",
                "dictionary_ref": "registry/data_dictionaries/crc_master_rule_cards.json",
                "primary_key": "rule_id",
                "join_keys": ["syndrome", "then_formula", "ctcae_ncit_codes"],
                "known_trap_ids": ["TRAP-009"]
            },
            "notes": "✅ 首批 28 条结直肠癌名医随证加减种子规则卡，配合 Excel 一键勾选模板显著降低临床专家标注负担",
            "doc_views": ["docs/generated/CRC_CORE_DATASETS.md"]
        }
    ]

    for entry in new_entries:
        if entry["id"] in by_id:
            lines[by_id[entry["id"]]] = entry
        else:
            lines.append(entry)
    CATALOG_PATH.write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in lines) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def rebuild_pack_manifest() -> int:
    entries: List[str] = []
    for p in sorted(PACK_DIR.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(PACK_DIR).as_posix()
        if rel in ("MANIFEST.sha256", "LICENSE_DATA.md", "README.md"):
            continue
        entries.append(f"{_sha256(p)}  {rel}")
    (PACK_DIR / "MANIFEST.sha256").write_text("\n".join(entries) + "\n", encoding="utf-8", newline="\n")
    return len(entries)


def main() -> None:
    sym_n = update_symptom_mappings()

    safety_rows = build_safety_interactions()
    safety_n = write_jsonl_and_dictionary(
        safety_rows,
        STD_DIR / "tcm_safety_interactions.jsonl",
        DICT_DIR / "tcm_safety_interactions.json",
        {
            "dictionary_id": "tcm_safety_interactions",
            "dataset_id": "tcm-safety-interactions-v1",
            "title": "泛中医与结直肠癌双向安全及协同交互知识表（含炮制变体、给药途径与分子锚点）",
            "file_path": "db/packs/crc-tcm/clinical_standards/tcm_safety_interactions.jsonl",
            "sqlite_table": "tcm_safety_interactions",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "CC BY 4.0",
            "primary_key": "interaction_id",
            "join_keys": {
                "tcm_canonical": "crc_pharmacology_kg.head / safety_rules.json",
                "molecular_refs": "WHO ATC / UniProt / NCBI TaxID / NCI CTCAE v5.0 NCIt"
            },
            "fields": [
                {"name": "schema", "type": "const(safety_interaction.v1)", "nullable": False, "desc": "遵循 schemas/safety_interaction.schema.json"},
                {"name": "interaction_id", "type": "string", "nullable": False, "desc": "安全交互唯一主键"},
                {"name": "interaction_category", "type": "enum", "nullable": False, "desc": "交互类别（十八反/十九畏/极量/检验红线/中西药禁忌/协同减毒）"},
                {"name": "tcm_entity", "type": "string", "nullable": False, "desc": "中药或复方实体名称"},
                {"name": "tcm_canonical", "type": "string", "nullable": False, "desc": "炮制规范化母药名称"},
                {"name": "tcm_processing_variants", "type": "array<string>", "nullable": False, "desc": "覆盖的炮制品与别名列表"},
                {"name": "partner_entity", "type": "string", "nullable": False, "desc": "配伍药味、西药/化疗方案、检验阈值或极量对象"},
                {"name": "partner_type", "type": "enum", "nullable": False, "desc": "对象类别"},
                {"name": "route", "type": "enum(oral|external|oral_and_external|systemic)", "nullable": False, "desc": "适用给药途径"},
                {"name": "polarity", "type": "enum(contraindication|risk_caution|synergy_attenuation)", "nullable": False, "desc": "双向极性（禁忌/慎用/减毒增效）"},
                {"name": "severity", "type": "enum(CRITICAL|HIGH|MEDIUM|LOW|BENEFICIAL)", "nullable": False, "desc": "严重度或获益等级"},
                {"name": "action", "type": "enum(BLOCK|WARN|INFO|RECOMMEND_ADJUNCT)", "nullable": False, "desc": "智能体默认执行动作"},
                {"name": "mechanism_summary", "type": "string", "nullable": False, "desc": "药理/代谢酶(CYP/UGT/P-gp)/菌群或毒性机制说明"},
                {"name": "clinical_management", "type": "string", "nullable": False, "desc": "临床处置与替代建议"},
                {"name": "evidence_level", "type": "enum(A|B|C|D)", "nullable": False, "desc": "证据分级（A 药典/FDA/RCT，B 指南/队列，C 专家共识，D 体外预测）"},
                {"name": "source_ref", "type": "string", "nullable": False, "desc": "公开权威文献或药典出处"},
                {"name": "disease_scope", "type": "string", "nullable": False, "desc": "适用病种范围（Pan-TCM / CRC / Pan-Oncology）"},
                {"name": "molecular_refs", "type": "object", "nullable": False, "desc": "NAR 六码外键对象（chp_herb_ids/inchikeys/who_atc_codes/uniprot_ids/ncbi_taxids/ctcae_ncit_codes）"},
                {"name": "license", "type": "const(CC BY 4.0)", "nullable": False, "desc": "开源许可"}
            ],
            "known_trap_ids": ["TRAP-013"],
            "schema_ref": "schemas/safety_interaction.schema.json",
            "sqlite_columns": [
                "interaction_id", "interaction_category", "tcm_entity", "tcm_canonical",
                "tcm_processing_variants_csv", "partner_entity", "partner_type", "route",
                "polarity", "severity", "action", "mechanism_summary", "clinical_management",
                "evidence_level", "source_ref", "disease_scope", "molecular_refs_json"
            ],
        },
    )

    rule_rows = build_master_rule_cards()
    rules_n = write_jsonl_and_dictionary(
        rule_rows,
        STD_DIR / "crc_master_rule_cards.jsonl",
        DICT_DIR / "crc_master_rule_cards.json",
        {
            "dictionary_id": "crc_master_rule_cards",
            "dataset_id": "crc-master-rule-cards-v1",
            "title": "结直肠癌名老中医辨证与随证加减 IF-THEN 规则卡种子字典",
            "file_path": "db/packs/crc-tcm/clinical_standards/crc_master_rule_cards.jsonl",
            "sqlite_table": "crc_master_rule_cards",
            "format": "jsonl",
            "encoding": "utf-8",
            "license": "CC BY 4.0",
            "primary_key": "rule_id",
            "join_keys": {
                "syndrome": "syndromes.name / crc_guideline_anchors.tcm_syndromes_csv",
                "molecular_refs": "WHO ATC / UniProt / NCBI TaxID / NCI CTCAE v5.0 NCIt"
            },
            "fields": [
                {"name": "schema", "type": "const(master_rule_card.v1)", "nullable": False, "desc": "遵循 schemas/master_rule_card.schema.json"},
                {"name": "rule_id", "type": "string", "nullable": False, "desc": "名医规则卡唯一主键"},
                {"name": "physician", "type": "string", "nullable": False, "desc": "名医/指南专家组出处"},
                {"name": "source_ref", "type": "string", "nullable": False, "desc": "公开指南或文献出处"},
                {"name": "disease_stage", "type": "string", "nullable": False, "desc": "适用肿瘤分期"},
                {"name": "treatment_phase", "type": "string", "nullable": False, "desc": "围治疗期阶段（术后/化疗/放疗/靶向/维持）"},
                {"name": "syndrome", "type": "string", "nullable": False, "desc": "目标证候或合并状态"},
                {"name": "if_symptoms", "type": "array<string>", "nullable": False, "desc": "IF 触发阳性症状条件"},
                {"name": "if_tongue", "type": "array<string>", "nullable": False, "desc": "IF 触发舌象条件"},
                {"name": "if_pulse", "type": "array<string>", "nullable": False, "desc": "IF 触发脉象条件"},
                {"name": "if_labs", "type": "string", "nullable": False, "desc": "IF 触发检验或 CTCAE 条件"},
                {"name": "then_formula", "type": "string", "nullable": False, "desc": "THEN 推荐基础方或治法方案"},
                {"name": "add_herbs", "type": "array<string>", "nullable": False, "desc": "加药及参考克重列表"},
                {"name": "remove_herbs", "type": "array<string>", "nullable": False, "desc": "减药/禁用剔除列表"},
                {"name": "dose_change", "type": "string", "nullable": False, "desc": "剂量微调与煎服要点"},
                {"name": "contraindications", "type": "string", "nullable": False, "desc": "临床禁忌与红线提示"},
                {"name": "evidence_level", "type": "enum(A|B|C|D)", "nullable": False, "desc": "证据分级"},
                {"name": "review_status", "type": "enum(pending_clinician|clinician_approved|clinician_revised|deprecated)", "nullable": False, "desc": "临床专家审定状态"},
                {"name": "provenance", "type": "string", "nullable": False, "desc": "数据来源溯源标记"},
                {"name": "molecular_refs", "type": "object", "nullable": False, "desc": "预留 NAR 六码外键对象"},
                {"name": "license", "type": "const(CC BY 4.0)", "nullable": False, "desc": "开源许可"}
            ],
            "known_trap_ids": ["TRAP-009"],
            "schema_ref": "schemas/master_rule_card.schema.json",
            "sqlite_columns": [
                "rule_id", "physician", "source_ref", "disease_stage", "treatment_phase",
                "syndrome", "if_symptoms_csv", "if_tongue_csv", "if_pulse_csv", "if_labs",
                "then_formula", "add_herbs_csv", "remove_herbs_csv", "dose_change",
                "contraindications", "evidence_level", "review_status", "provenance", "molecular_refs_json"
            ],
        },
    )

    upsert_catalog_entries(safety_n, rules_n, sym_n)
    manifest_n = rebuild_pack_manifest()
    print(json.dumps({
        "symptom_mappings_expanded": sym_n,
        "tcm_safety_interactions": safety_n,
        "crc_master_rule_cards": rules_n,
        "manifest_files_verified": manifest_n,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
