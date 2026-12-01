"""Teleprompter: turn a script into spoken lines and build a self-contained teleprompter page.

teleprompter.md format (written by the write and revise skills):
  ## Hook 1            a take or section heading; the page lets you jump between them
  [Chapter 2 · Setup]  a chapter divider
  [Slow] [Hit: three] Here are the three things.   cues in square brackets, then the spoken words
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from . import paths

PAGE = paths.TEMPLATES / "teleprompter.html"
_STOP = re.compile(r"^##\s*(talking|checks|before recording|needed before|notes|open items|capture brief|titles|packaging)", re.I)
_SETUP = re.compile(r"^(format|source|data|reference|structure|pair with|said in|answers|say one hook|approximate run time|\*\*run time)\b", re.I)
_CUE = re.compile(r"\[[^\]]*\]")


def from_script(md: str) -> str:
    """Spoken words only from a labelled script.md: each hook as its own take, then the body."""
    hooks: list[str] = []
    body: list[str] = []
    para: list[str] = []
    in_hooks = False

    def flush() -> None:
        if para:
            body.append(" ".join(para))
            para.clear()

    for raw in md.split("\n"):
        line = raw.strip()
        if _STOP.match(line):
            break
        if line.startswith("#"):
            flush()
            in_hooks = bool(re.match(r"^#+\s*hooks?\b", line, re.I))
            continue
        if not line:
            flush()
            continue
        if in_hooks:
            m = re.match(r"^[-*]\s*(?:\*\*)?H\d+[^:]*:\s*(?:\*\*)?\s*(.+)$", line)
            if m:
                hooks.append(m.group(1).strip())
            continue
        if re.match(r"^\*\*\[.+\]\*\*$", line) or re.match(r"^\[[^\]]*\]$", line) or _SETUP.match(line) or line.startswith(("- ", "|", ">")):
            flush()
            continue
        para.append(re.sub(r"\s{2,}", " ", _CUE.sub("", line.replace("**", ""))).strip())
    flush()
    parts = [f"## Hook {i + 1}\n{h}" for i, h in enumerate(hooks)]
    if body:
        parts.append(("## Body\n" if hooks else "") + "\n".join(body))
    return "\n\n".join(parts).strip() + "\n"


def parse(md: str) -> list[dict]:
    """Blocks for the page: {"t": "take"|"chapter"|"line", ...}."""
    out: list[dict] = []
    for raw in md.split("\n"):
        line = raw.strip()
        if not line:
            continue
        h = re.match(r"^#{1,3}\s+(.+)$", line)
        if h:
            out.append({"t": "take", "title": h.group(1).strip()[:120]})
            continue
        ch = re.match(r"^\[(chapter[^\]]*)\]$", line, re.I)
        if ch:
            out.append({"t": "chapter", "title": ch.group(1).strip()[:120]})
            continue
        cues = [c[1:-1].strip() for c in _CUE.findall(line) if c[1:-1].strip()]
        words = re.sub(r"\s{2,}", " ", _CUE.sub(" ", line)).strip()
        if words or cues:
            out.append({"t": "line", "cues": cues[:6], "text": words})
    return out


def build(text: str, title: str, out: Path, wpm: int = 160) -> Path:
    blocks = parse(text)
    if not any(b["t"] == "line" and b["text"] for b in blocks):
        raise ValueError("There are no spoken lines to put on the teleprompter.")
    data = json.dumps({"title": title[:120], "wpm": max(60, min(400, int(wpm))), "blocks": blocks}, ensure_ascii=False)
    data = data.replace("</", "<\\/").replace("<!--", "<\\!--")
    fill = {"TITLE": html.escape(title[:120]), "DATA": data}
    page = re.sub(r"\{\{(TITLE|DATA)\}\}", lambda m: fill[m.group(1)], PAGE.read_text())
    out.write_text(page)
    return out


def source_text(folder: Path) -> tuple[str, str]:
    """The teleprompter text for a draft: teleprompter.md, else derived from script.md."""
    tp = folder / "teleprompter.md"
    if tp.exists() and tp.read_text().strip():
        return tp.read_text(), "teleprompter.md"
    sc = folder / "script.md"
    if sc.exists():
        return from_script(sc.read_text()), "script.md"
    raise ValueError("This draft has no teleprompter.md or script.md yet.")
