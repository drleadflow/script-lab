"""Video styles: how a kind of video is built (beats, hook patterns, pace, questions to ask).

Built-in styles ship with the plugin. Styles the person learns from their own reference videos live
in <workspace>/Styles and win over a built-in style with the same slug.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import paths

SLUG = re.compile(r"^[a-z0-9-]{1,60}$")
FORMATS = ("short", "long")


def _dirs(base: Path | None = None) -> list[Path]:
    p = paths.layout(base)
    return [p["styles"], p["builtin_styles"]]


def load(slug: str, base: Path | None = None) -> dict | None:
    if not SLUG.match(slug):
        return None
    for d in _dirs(base):
        f = d / f"{slug}.json"
        if f.exists():
            try:
                card = json.loads(f.read_text())
            except ValueError:
                continue
            if isinstance(card, dict) and isinstance(card.get("name"), str):
                card.setdefault("slug", slug)
                card["_mine"] = d == paths.layout(base)["styles"]
                return card
    return None


def list_styles(base: Path | None = None) -> list[dict]:
    seen: dict[str, dict] = {}
    for d in _dirs(base):
        if not d.is_dir():
            continue
        for f in sorted(d.glob("*.json")):
            if f.stem in seen:
                continue
            card = load(f.stem, base)
            if card:
                seen[f.stem] = {"slug": f.stem, "name": card["name"], "formats": card.get("formats", []),
                                "mine": card["_mine"], "summary": card.get("summary", "")}
    return sorted(seen.values(), key=lambda s: (not s["mine"], s["slug"]))


def brief(card: dict, fmt: str) -> str:
    structure = card.get("structure", {})
    beats = structure.get(fmt) or structure.get("short") or structure.get("long") or []
    parts = [f"Style: {card['name']}. {card.get('summary', '')}".strip()]
    if card.get("best_for"):
        parts.append(f"Best for: {card['best_for']}")
    if card.get("hooks"):
        parts.append("Hook patterns: " + "; ".join(h.get("pattern", "") for h in card["hooks"][:6]))
    if beats:
        parts.append("Beat order: " + " > ".join(f"{b.get('beat')} ({b.get('share', '')})" for b in beats))
    pace = card.get("pace") or {}
    if pace:
        parts.append(f"Pace: {pace.get('typical_length', '')}. {pace.get('sentence_style', '')}".strip())
    if card.get("framing"):
        parts.append("Principles: " + "; ".join(card["framing"][:8]))
    if card.get("cta"):
        parts.append("Close: " + "; ".join(card["cta"][:3]))
    return "\n".join(parts)


def check(card: object) -> list[str]:
    """Problems with a style card, in plain words. Empty means it is fine."""
    if not isinstance(card, dict):
        return ["The card must be a JSON object."]
    bad = []
    for key in ("name", "slug", "summary"):
        if not isinstance(card.get(key), str) or not card[key].strip():
            bad.append(f'Missing "{key}".')
    if isinstance(card.get("slug"), str) and not SLUG.match(card["slug"]):
        bad.append('"slug" must be lowercase letters, numbers and dashes.')
    fmts = card.get("formats")
    if not isinstance(fmts, list) or not fmts or any(f not in FORMATS for f in fmts):
        bad.append('"formats" must list "short" and/or "long".')
        fmts = []
    for f in fmts:
        beats = (card.get("structure") or {}).get(f)
        if not isinstance(beats, list) or len(beats) < 3:
            bad.append(f'"structure.{f}" needs at least 3 beats.')
        qs = (card.get("questions") or {}).get(f)
        if not isinstance(qs, list) or not qs or any(not isinstance(q, dict) or not q.get("ask") for q in qs):
            bad.append(f'"questions.{f}" needs questions with an "ask".')
    for h in card.get("hooks") or []:
        snippet = h.get("snippet", "") if isinstance(h, dict) else ""
        if len(snippet.split()) > 7:
            bad.append("Hook snippets must stay under 8 words (structure only, never a creator's lines).")
    text = json.dumps(card, ensure_ascii=False)
    if chr(0x2014) in text:
        bad.append("Remove the long dashes.")
    return bad
