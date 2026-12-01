"""The interview question flow: the person's questions.json, reshaped by a style, audience first."""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import paths, styles

TEMPLATE = paths.TEMPLATES / "questions.json"


def _valid(flow: object) -> bool:
    return isinstance(flow, list) and 0 < len(flow) <= 30 and all(
        isinstance(b, dict) and isinstance(b.get("beat"), str) and isinstance(b.get("ask"), str) and b["ask"].strip()
        for b in flow
    )


def load(base: Path | None = None) -> dict[str, list[dict]]:
    default = json.loads(TEMPLATE.read_text())
    try:
        mine = json.loads(paths.layout(base)["questions"].read_text())
    except (OSError, ValueError):
        return default
    return {fmt: mine[fmt] if _valid(mine.get(fmt)) else default[fmt] for fmt in default}


def locked_audience(base: Path | None = None) -> str:
    try:
        text = paths.layout(base)["profile"].read_text()
    except OSError:
        return ""
    m = re.search(r"^Audience:[ \t]*(.*)$", text, re.M)
    return m.group(1).strip()[:300] if m else ""


def flow(fmt: str, style: str | None = None, base: Path | None = None) -> list[dict]:
    flows = load(base)
    if fmt not in flows:
        raise ValueError(f"Unknown format {fmt!r}.")
    out = flows[fmt]
    card = styles.load(style, base) if style else None
    styled = ((card or {}).get("questions") or {}).get(fmt) or []
    styled = [b for b in styled if isinstance(b, dict) and str(b.get("ask", "")).strip()]
    if styled:
        out = [b for b in out if b["beat"] == "audience"] + [b for b in styled if b.get("beat", "").lower() != "audience"]
    if locked_audience(base):
        out = [b for b in out if b["beat"].lower() != "audience"]
    return out
