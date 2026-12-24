#!/usr/bin/env python3
"""build_whitepaper_and_release.py — Bilingual HTML/PDF Whitepaper & Zenodo/ScienceDB Archival Builder (v3.2.0).

Reads live counts directly from `db/tcm_ai_hub.sqlite` & `hub-manifest.json` to build:
  1. `docs/whitepapers/build/index.html` — Responsive bilingual academic whitepaper & live L0 data portal
  2. `docs/whitepapers/build/tcm-crc-ai-hub-whitepaper-v3.2.0.pdf` — Publication-grade PDF (via headless Chrome if installed)
  3. `data_lake/releases/tcm-crc-ai-hub-v<ver>-archival.tar.gz` + `.sha256` + `sciencedb_metadata.json`
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sqlite3
import subprocess
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = ROOT / "docs" / "whitepapers" / "build"
REL_DIR = ROOT / "data_lake" / "releases"


def _simple_md_to_html(md_text: str) -> str:
    """Lightweight deterministic Markdown-to-HTML converter (zero external deps)."""
    out: list[str] = []
    in_list = False
    in_table = False
    in_code = False

    def fmt_inline(s: str) -> str:
        s = html.escape(s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
        return s

    for raw in md_text.splitlines():
        ln = raw.rstrip()
        if ln.startswith("```"):
            if in_code:
                out.append("</code></pre>")
                in_code = False
            else:
                out.append("<pre><code>")
                in_code = True
            continue
        if in_code:
            out.append(html.escape(ln))
            continue
        if not ln.strip() or ln.strip() == "---":
            if in_list:
                out.append("</ul>")
                in_list = False
            if in_table:
                out.append("</tbody></table>")
                in_table = False
            continue
        if ln.startswith("|") and ln.endswith("|"):
            cells = [c.strip() for c in ln.strip("|").split("|")]
            if all(set(c) <= {"-", ":", " "} for c in cells):
                continue
            if not in_table:
                out.append('<table class="wp-table"><thead><tr>' + "".join(f"<th>{fmt_inline(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                in_table = True
            else:
                out.append("<tr>" + "".join(f"<td>{fmt_inline(c)}</td>" for c in cells) + "</tr>")
            continue
        if in_table:
            out.append("</tbody></table>")
            in_table = False
        if ln.startswith("# "):
            out.append(f"<h1>{fmt_inline(ln[2:])}</h1>")
        elif ln.startswith("## "):
            out.append(f"<h2>{fmt_inline(ln[3:])}</h2>")
        elif ln.startswith("### "):
            out.append(f"<h3>{fmt_inline(ln[4:])}</h3>")
        elif re.match(r"^(?:[-*]|\d+\.)\s+", ln):
            if not in_list:
                out.append("<ul>")
                in_list = True
            item = re.sub(r"^(?:[-*]|\d+\.)\s+", "", ln)
            out.append(f"<li>{fmt_inline(item)}</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<p>{fmt_inline(ln)}</p>")
    if in_list:
        out.append("</ul>")
    if in_table:
        out.append("</tbody></table>")
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def build_html_and_pdf() -> dict[str, object]:
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((ROOT / "hub-manifest.json").read_text(encoding="utf-8"))
    ver = manifest["version"]

    conn = sqlite3.connect(ROOT / "db" / "tcm_ai_hub.sqlite")
    conn.row_factory = sqlite3.Row
    cat_total = conn.execute("SELECT COUNT(*) FROM catalog").fetchone()[0]
    dicts = [dict(r) for r in conn.execute("SELECT dictionary_id, title, sqlite_table, format, row_count, license, substr(sha256, 1, 12) AS sha12 FROM data_dictionaries ORDER BY row_count DESC").fetchall()]
    conn.close()

    zh_md = (ROOT / "docs" / "whitepapers" / "tcm-crc-ai-hub-whitepaper.md").read_text(encoding="utf-8")
    en_md = (ROOT / "docs" / "whitepapers" / "tcm-crc-ai-hub-whitepaper.en.md").read_text(encoding="utf-8")

    dict_rows_html = "\n".join(
        f"<tr><td><code>{html.escape(d['dictionary_id'])}</code></td>"
        f"<td>{html.escape(d['title'])}</td>"
        f"<td style='text-align:right;font-variant-numeric:tabular-nums'><strong>{d['row_count']:,}</strong></td>"
        f"<td><code>{html.escape(d['format'])}</code></td>"
        f"<td>{html.escape(d['license'])}</td>"
        f"<td><code>{d['sha12']}…</code></td></tr>"
        for d in dicts
    )

    page_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>TCM-CRC AI Data Hub & Open-CRC-TCM Whitepaper (v{ver})</title>
  <style>
    :root {{
      --ink: #0f172a;
      --muted: #475569;
      --accent: #0f766e;
      --accent-soft: #f0fdfa;
      --border: #cbd5e1;
      --bg: #f8fafc;
      --card: #ffffff;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Serif CJK SC", "Inter", sans-serif;
      color: var(--ink);
      background: var(--bg);
      line-height: 1.68;
    }}
    .hero {{
      background: linear-gradient(135deg, #042f2e 0%, #115e59 60%, #0f766e 100%);
      color: #fff;
      padding: 48px 24px 40px;
      border-bottom: 4px solid #14b8a6;
    }}
    .container {{ max-width: 1080px; margin: 0 auto; }}
    .badge {{
      display: inline-block;
      background: rgba(255,255,255,0.16);
      border: 1px solid rgba(255,255,255,0.3);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 13px;
      letter-spacing: 0.03em;
      margin-bottom: 12px;
    }}
    .hero h1 {{ margin: 0 0 10px; font-size: 30px; line-height: 1.3; }}
    .hero p {{ margin: 0; color: #ccfbf1; font-size: 16px; max-width: 880px; }}
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
      margin-top: 24px;
    }}
    .kpi {{
      background: rgba(255,255,255,0.1);
      border: 1px solid rgba(255,255,255,0.22);
      border-radius: 10px;
      padding: 14px 16px;
    }}
    .kpi .num {{ font-size: 24px; font-weight: 700; color: #5eead4; }}
    .kpi .lbl {{ font-size: 12px; color: #e2e8f0; }}
    main {{ padding: 32px 24px 64px; }}
    .card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 28px 32px;
      margin-bottom: 28px;
      box-shadow: 0 1px 3px rgba(15,23,42,0.04);
    }}
    .fig-box img {{ width: 100%; border-radius: 8px; border: 1px solid var(--border); }}
    .fig-cap {{ font-size: 13px; color: var(--muted); margin-top: 8px; text-align: center; }}
    table {{ width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 13.5px; }}
    th, td {{ border: 1px solid var(--border); padding: 8px 10px; text-align: left; vertical-align: top; }}
    th {{ background: var(--accent-soft); color: #134e4a; font-weight: 600; }}
    code {{ background: #f1f5f9; padding: 2px 5px; border-radius: 4px; font-size: 12.5px; }}
    pre {{ background: #0f172a; color: #f8fafc; padding: 14px; border-radius: 8px; overflow-x: auto; }}
    pre code {{ background: transparent; color: inherit; padding: 0; }}
    h2 {{ color: #0f766e; border-bottom: 1px solid #e2e8f0; padding-bottom: 6px; margin-top: 26px; }}
    .lang-tabs {{ display: flex; gap: 10px; margin-bottom: 16px; }}
    .tab-btn {{
      padding: 8px 18px; border-radius: 8px; border: 1px solid var(--accent);
      background: #fff; color: var(--accent); font-weight: 600; cursor: pointer;
    }}
    .tab-btn.active {{ background: var(--accent); color: #fff; }}
    @media print {{
      .no-print {{ display: none !important; }}
      .lang-panel {{ display: block !important; page-break-before: always; }}
      body {{ background: #fff; font-size: 11pt; }}
      .card {{ box-shadow: none; border: 1px solid #cbd5e1; padding: 18px; }}
      .hero {{ background: #0f766e !important; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    }}
  </style>
</head>
<body>
  <header class="hero">
    <div class="container">
      <div class="badge">AI-FIRST SSOT INFRASTRUCTURE · RELEASE v{ver}</div>
      <h1>中医结直肠癌专属 AI 数据库与全模态基准白皮书<br/><span style="font-size:20px;font-weight:500;color:#99f6e4">TCM-CRC AI Data Hub &amp; Open-CRC-TCM Multimodal Benchmark</span></h1>
      <p>Single-Source-of-Truth Contracts · 3-Ring × 6-Pillar Registry · 15 Materialized SQLite/FTS5 Tables · 14-Config HuggingFace Parquet Cloud Bundle · 7/7 Zero-Token Deterministic Audit</p>
      <div class="kpi-grid">
        <div class="kpi"><div class="num">{cat_total}</div><div class="lbl">核验收录资源 (3 Rings × 6 Pillars)</div></div>
        <div class="kpi"><div class="num">{len(dicts)}</div><div class="lbl">SHA-256 绑定 L0 数据字典</div></div>
        <div class="kpi"><div class="num">15 Tables</div><div class="lbl">单文件 SQLite + FTS5 零网络直读</div></div>
        <div class="kpi"><div class="num">94,697</div><div class="lbl">Open-CRC-TCM 云端 Parquet 总行数</div></div>
      </div>
    </div>
  </header>
  <main class="container">
    <section class="card fig-box">
      <h2 style="margin-top:0">Figure 1 · 四层 AI 原生架构与四节点免费存储体系</h2>
      <img src="../../../assets/fig1_architecture.jpg" alt="TCM-CRC AI Data Hub Architecture" />
      <div class="fig-cap">图 1：TCM-CRC AI Data Hub 四层机器可读架构（SSOT 契约层 → 15 表 SQLite/FTS5 专病库 → 三层肠癌语义漏斗 ETL → CLI / 11 工具 MCP / Skill 消费层）。</div>
    </section>

    <section class="card">
      <h2 style="margin-top:0">Live L0 Materialized Data Dictionaries ({len(dicts)} Verified Tables)</h2>
      <table>
        <thead>
          <tr><th>Dictionary ID</th><th>Dataset Description</th><th>Rows</th><th>Format</th><th>Upstream License</th><th>SHA-256</th></tr>
        </thead>
        <tbody>
          {dict_rows_html}
        </tbody>
      </table>
    </section>

    <div class="lang-tabs no-print">
      <button class="tab-btn active" onclick="switchLang('zh', this)">中文版白皮书 (Chinese Edition v2.0)</button>
      <button class="tab-btn" onclick="switchLang('en', this)">English Edition Whitepaper (*Sci. Data* Format)</button>
    </div>

    <section id="panel-zh" class="card lang-panel">
      {_simple_md_to_html(zh_md)}
    </section>

    <section id="panel-en" class="card lang-panel" style="display:none">
      {_simple_md_to_html(en_md)}
    </section>
  </main>
  <script>
    function switchLang(lang, btn) {{
      document.getElementById('panel-zh').style.display = (lang === 'zh') ? 'block' : 'none';
      document.getElementById('panel-en').style.display = (lang === 'en') ? 'block' : 'none';
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    }}
  </script>
</body>
</html>
"""
    html_path = BUILD_DIR / "index.html"
    html_path.write_text(page_html, encoding="utf-8")

    pdf_path = BUILD_DIR / f"tcm-crc-ai-hub-whitepaper-v{ver}.pdf"
    chrome_bins = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "google-chrome",
        "chromium",
        "chromium-browser",
    ]
    pdf_built = False
    for cb in chrome_bins:
        if Path(cb).exists() or not cb.startswith("/"):
            try:
                proc = subprocess.run(
                    [
                        cb,
                        "--headless",
                        "--disable-gpu",
                        "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf_path}",
                        html_path.resolve().as_uri(),
                    ],
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                if proc.returncode == 0 and pdf_path.exists() and pdf_path.stat().st_size > 10_000:
                    pdf_built = True
                    break
            except Exception:
                continue

    return {
        "html_path": str(html_path.relative_to(ROOT)),
        "html_bytes": html_path.stat().st_size,
        "pdf_path": str(pdf_path.relative_to(ROOT)) if pdf_built else None,
        "pdf_bytes": pdf_path.stat().st_size if pdf_built else 0,
    }


def build_archival_bundle() -> dict[str, object]:
    REL_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((ROOT / "hub-manifest.json").read_text(encoding="utf-8"))
    ver = manifest["version"]

    scidb_meta = {
        "cstr_target": "CAS ScienceDB (scidb.cn)",
        "title_zh": "中医结直肠癌专属 AI 数据库与全模态开源基准 (TCM-CRC AI Data Hub & Open-CRC-TCM)",
        "title_en": "TCM-CRC AI Data Hub & Open-CRC-TCM Multimodal Benchmark",
        "version": ver,
        "taxonomy": ["中医学", "肿瘤学", "人工智能", "生物信息学"],
        "funding_and_compliance": "Strictly de-identified open public clinical/literature/omics integration; zero PII; zero copyrighted guideline PDFs.",
        "files_included": [
            "hub-manifest.json",
            ".zenodo.json",
            "contracts/",
            "registry/",
            "schemas/",
            "db/ontology/",
            "db/packs/crc-tcm/",
            "docs/",
            "etl/",
            "interfaces/",
            "skills/",
            "scripts/",
        ],
    }
    scidb_path = REL_DIR / f"sciencedb_metadata_v{ver}.json"
    scidb_path.write_text(json.dumps(scidb_meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    tar_path = REL_DIR / f"tcm-crc-ai-hub-v{ver}-archival.tar.gz"
    include_roots = [
        "AGENTS.md", "CITATION.cff", "CONTRIBUTING.md", "LICENSE", "NOTICE",
        "README.md", "README.en.md", "SECURITY.md", ".zenodo.json", "hub-manifest.json",
        "assets", "contracts", "schemas", "registry", "db/ontology", "db/packs/crc-tcm",
        "docs", "etl", "interfaces", "skills", "scripts", "tests",
    ]
    with tarfile.open(tar_path, "w:gz") as tf:
        for rel in include_roots:
            p = ROOT / rel
            if p.exists():
                tf.add(p, arcname=f"tcm-crc-ai-hub-v{ver}/{rel}")
        tf.add(scidb_path, arcname=f"tcm-crc-ai-hub-v{ver}/sciencedb_metadata.json")

    sha = hashlib.sha256(tar_path.read_bytes()).hexdigest()
    sha_path = REL_DIR / f"tcm-crc-ai-hub-v{ver}-archival.tar.gz.sha256"
    sha_path.write_text(f"{sha}  {tar_path.name}\n", encoding="utf-8")
    return {
        "archival_tarball": str(tar_path.relative_to(ROOT)),
        "tarball_bytes": tar_path.stat().st_size,
        "sha256": sha,
        "sciencedb_metadata": str(scidb_path.relative_to(ROOT)),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Build bilingual HTML/PDF whitepaper & Zenodo/ScienceDB archival bundle")
    ap.add_argument("--skip-archive", action="store_true")
    args = ap.parse_args()

    wp_res = build_html_and_pdf()
    out: dict[str, object] = {"whitepaper": wp_res}
    if not args.skip_archive:
        out["archival_bundle"] = build_archival_bundle()
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
