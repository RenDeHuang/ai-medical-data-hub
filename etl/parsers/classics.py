#!/usr/bin/env python3
"""classics.py — Structured Chapter & Passage Chunker for Classical TCM Corpora (MCM 81 Books)."""
from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

BOOK_ID_TITLE_RE = re.compile(r"^(\d+)[-_](.+)$")
META_LINE_RE = re.compile(r"^(书名|作者|朝代|年份)[：:]\s*(.+)$")


@dataclass
class ClassicalPassage:
    passage_id: str
    book_code: str
    book_title: str
    author: str
    dynasty: str
    year: str
    chapter: str
    section: str
    content: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def parse_mcm_book_text(text: str, file_stem: str = "000-未知古籍") -> list[ClassicalPassage]:
    """Parses an MCM classical TCM book text file into atomic chapter/section RAG passages."""
    m_stem = BOOK_ID_TITLE_RE.match(file_stem)
    book_code = m_stem.group(1) if m_stem else "000"
    book_title = m_stem.group(2).strip() if m_stem else file_stem.strip()
    author = ""
    dynasty = ""
    year = ""

    chapter = "正文"
    section = ""
    buf: list[str] = []
    passages: list[ClassicalPassage] = []
    seq = 0

    def flush() -> None:
        nonlocal seq, buf
        body = "\n".join(ln for ln in buf if ln.strip()).strip()
        buf = []
        if not body:
            return
        if body.startswith("内容：") or body.startswith("内容:"):
            body = body[3:].strip()
        if not body:
            return
        seq += 1
        passages.append(
            ClassicalPassage(
                passage_id=f"mcm_{book_code}_{seq:04d}",
                book_code=book_code,
                book_title=book_title,
                author=author or "佚名",
                dynasty=dynasty or "未详",
                year=year or "未详",
                chapter=chapter,
                section=section or chapter,
                content=body,
            )
        )

    for raw_ln in text.splitlines():
        ln = raw_ln.strip()
        if not ln:
            continue
        m_meta = META_LINE_RE.match(ln)
        if m_meta and seq == 0 and not buf:
            key, val = m_meta.group(1), m_meta.group(2).strip()
            if key == "书名":
                book_title = val
            elif key == "作者":
                author = val
            elif key == "朝代":
                dynasty = val
            elif key == "年份":
                year = val
            continue
        if ln.startswith("<目录>"):
            flush()
            chapter = ln[len("<目录>"):].strip() or chapter
            section = ""
            continue
        if ln.startswith("<篇名>"):
            flush()
            tag_val = ln[len("<篇名>"):].strip()
            if tag_val and tag_val != book_title:
                section = tag_val
            continue
        buf.append(ln)

    flush()
    return passages


def iter_mcm_directory(dir_path: Path) -> Iterator[ClassicalPassage]:
    """Iterates deterministically across all classical `.txt` files in an MCM directory."""
    for txt_file in sorted(dir_path.rglob("*.txt")):
        raw = txt_file.read_bytes()
        for enc in ("utf-8-sig", "utf-8", "gb18030"):
            try:
                content = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        else:
            content = raw.decode("utf-8", errors="replace")
        yield from parse_mcm_book_text(content, file_stem=txt_file.stem)
