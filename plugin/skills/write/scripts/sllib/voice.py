"""The voice bank learns from every edit.

When the person rewrites a draft line, the old line and their wording become a correction pair in
calibration.jsonl. When they answer a [CONFIRM] item, the answer becomes a fact in facts.md, so later
drafts stop asking. The next draft reads both.
"""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from . import paths

CORRECTIONS = "calibration.jsonl"
FACTS = "facts.md"
MIN_SIMILARITY = 0.3
MAX_LINE = 400

_WORD = re.compile(r"[a-z0-9$%']+(?:[.,][0-9]+)*")
_CONFIRM = re.compile(r"\[CONFIRM:?\s*([^\]]*)\]")


def _words(t: str) -> set[str]:
    return set(_WORD.findall(re.sub(r"\[confirm[^\]]*\]", "", t.lower())))


def _label(t: str) -> str:
    m = re.match(r"^[-*\s]*\*\*([^*]{1,60}):\*\*", t)
    return m.group(1).lower() if m else ""


def _clean(t: str) -> str:
    t = re.sub(r"\s*\[CONFIRM[^\]]*\]", "", t)
    t = re.sub(r"^[-*\d.\s]+", "", t).replace("**", "")
    return t.strip()[:MAX_LINE]


def similarity(a: str, b: str) -> float:
    x, y = _words(a), _words(b)
    if not x or not y:
        return 0.0
    both = len(x & y)
    same_label = _label(a) != "" and _label(a) == _label(b)
    return both / (len(x) + len(y) - both) + (0.5 if same_label else 0.0)


def _rows(md: str) -> list[dict]:
    """Non-empty lines; spoken when they sit under a **[Beat]** label inside a Script section."""
    out, in_script, beat = [], False, ""
    for raw in md.split("\n"):
        line = raw.strip()
        if not line:
            continue
        if re.match(r"^#{1,3}\s", line):
            in_script, beat = bool(re.search(r"script", line, re.I)), ""
            continue
        m = re.match(r"^\*\*\[(.+?)\]\*\*$", line)
        if m:
            beat = m.group(1)
            continue
        if re.match(r"^\*\*(Approximate )?run time", line, re.I):
            in_script = False
            continue
        out.append({"text": line, "spoken": in_script and bool(beat), "beat": beat})
    return out


def diff_drafts(before: str, after: str) -> dict[str, list[dict]]:
    a, b = _rows(before), _rows(after)
    kept = {r["text"] for r in b}
    had = {r["text"] for r in a}
    removed = [r for r in a if r["text"] not in kept]
    added = [r for r in b if r["text"] not in had]
    pairs = [(similarity(f["text"], t["text"]), i, j) for i, f in enumerate(removed) for j, t in enumerate(added)]
    pairs = sorted((p for p in pairs if p[0] >= MIN_SIMILARITY), key=lambda p: -p[0])
    used_f: set[int] = set()
    used_t: set[int] = set()
    corrections: list[dict] = []
    facts: list[dict] = []
    for _, i, j in pairs:
        if i in used_f or j in used_t:
            continue
        used_f.add(i)
        used_t.add(j)
        f, t = removed[i], added[j]
        tag = _CONFIRM.search(f["text"])
        if tag and "[CONFIRM" not in t["text"]:
            facts.append({"topic": (tag.group(1) or f["beat"] or "fact").strip()[:80], "value": _clean(t["text"])})
        if f["spoken"] and t["spoken"] and _clean(f["text"]) != _clean(t["text"]):
            corrections.append({"beat": t["beat"], "before": _clean(f["text"]), "after": _clean(t["text"])})
    # A full rephrase shares few words: inside one beat, pair leftover lines in order when counts match.
    left_f = [r for i, r in enumerate(removed) if r["spoken"] and i not in used_f]
    left_t = [r for j, r in enumerate(added) if r["spoken"] and j not in used_t]
    for beat in dict.fromkeys(r["beat"] for r in left_f):
        fs = [r for r in left_f if r["beat"] == beat]
        ts = [r for r in left_t if r["beat"] == beat]
        if len(fs) == len(ts):
            corrections += [{"beat": beat, "before": _clean(x["text"]), "after": _clean(y["text"])} for x, y in zip(fs, ts)]
    return {"corrections": corrections, "facts": facts}


def read_corrections(voice_dir: Path) -> list[dict]:
    f = voice_dir / CORRECTIONS
    if not f.exists():
        return []
    out = []
    for line in f.read_text().splitlines():
        try:
            if line.strip():
                out.append(json.loads(line))
        except ValueError:
            continue
    return out


def learn(draft_name: str, before: str, after: str, voice_dir: Path | None = None) -> dict[str, int]:
    """Record what changed between two versions of a draft. Skips anything already recorded."""
    vd = voice_dir or paths.layout()["voice"]
    vd.mkdir(parents=True, exist_ok=True)
    found = diff_drafts(before, after)
    seen = {c.get("before", "") + "\0" + c.get("after", "") for c in read_corrections(vd)}
    at = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    fresh = [c for c in found["corrections"] if c["before"] + "\0" + c["after"] not in seen]
    if fresh:
        with (vd / CORRECTIONS).open("a") as fh:
            for c in fresh:
                fh.write(json.dumps({"at": at, "draft": draft_name, **c}, ensure_ascii=False) + "\n")
    fact_file = vd / FACTS
    known = fact_file.read_text() if fact_file.exists() else "# Confirmed facts\n"
    new = [f for f in found["facts"] if f["value"] and f["value"] not in known]
    if new:
        day = at[:10]
        lines = "\n".join(f"- **{f['topic']}:** {f['value']} _(from {draft_name}, {day})_" for f in new)
        fact_file.write_text(known.rstrip("\n") + "\n" + lines + "\n")
    return {"corrections": len(fresh), "facts": len(new)}


def recent(limit: int = 25, voice_dir: Path | None = None) -> str:
    vd = voice_dir or paths.layout()["voice"]
    return "\n".join(f"- Draft: {c.get('before', '')}\n  You said: {c.get('after', '')}" for c in read_corrections(vd)[-limit:])


def new_source(topic: str, voice_dir: Path | None = None) -> Path:
    """A fresh file name for one voice-bank interview's verbatim answers."""
    topic = topic.strip()[:200]
    if not topic:
        raise ValueError("Say what this voice-bank session is about first.")
    vd = voice_dir or paths.layout()["voice"]
    src = vd / "sources"
    src.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:48] or "session"
    base = f"{dt.date.today().isoformat()}-{slug}"
    f, n = src / f"{base}.md", 2
    while f.exists():
        f, n = src / f"{base}-{n}.md", n + 1
    return f
