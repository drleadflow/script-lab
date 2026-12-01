"""Draft folders: one per video, under <workspace>/Scripts/<date>-<slug>/."""
from __future__ import annotations

import datetime as dt
import json
import re
import shutil
from pathlib import Path

from . import paths

FORMATS = ("short", "long", "voice")
DRAFT_FILE = re.compile(r"^(script(-[a-z0-9-]{1,60})?|teleprompter|interview|hooks|grade|cta)\.(md|json)$")


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:48].strip("-")
    return s or "untitled"


def today() -> str:
    return dt.date.today().isoformat()


def new_draft(topic: str, fmt: str = "short", styles: list[str] | None = None, base: Path | None = None) -> Path:
    topic = topic.strip()[:200]
    if not topic:
        raise ValueError("Say what the video is about first.")
    if fmt not in FORMATS[:2]:
        raise ValueError("Format must be short or long.")
    root = paths.layout(base)["scripts"]
    root.mkdir(parents=True, exist_ok=True)
    name = f"{today()}-{slugify(topic)}"
    folder = root / name
    n = 2
    while folder.exists():
        folder = root / f"{name}-{n}"
        n += 1
    folder.mkdir()
    meta = {"topic": topic, "format": fmt, "date": today(), "styles": styles or []}
    (folder / "draft.json").write_text(json.dumps(meta, indent=1) + "\n")
    return folder


def resolve(draft: str, base: Path | None = None) -> Path:
    """A draft by folder name or path. It must sit directly inside the Scripts folder."""
    root = paths.layout(base)["scripts"].resolve()
    p = Path(draft).expanduser()
    folder = (p if p.is_absolute() else root / p).resolve()
    if folder.is_file():
        folder = folder.parent
    if folder.parent != root or not folder.is_dir():
        raise ValueError(f"No draft called {draft!r} in {root}.")
    return folder


def list_drafts(base: Path | None = None) -> list[dict]:
    root = paths.layout(base)["scripts"]
    if not root.is_dir():
        return []
    out = []
    for d in root.iterdir():
        if not d.is_dir():
            continue
        files = sorted(f.name for f in d.iterdir() if DRAFT_FILE.match(f.name))
        if not files:
            continue
        mtime = max((d / f).stat().st_mtime for f in files)
        out.append({"name": d.name, "folder": str(d), "files": files, "mtime": mtime})
    return sorted(out, key=lambda x: x["mtime"], reverse=True)


def snapshot(folder: Path) -> str:
    """Copy script.md to the next free script-vN.md so the current version is kept."""
    src = folder / "script.md"
    if not src.exists():
        raise ValueError("This draft has no script.md yet.")
    n = 1
    while (folder / f"script-v{n}.md").exists():
        n += 1
    name = f"script-v{n}.md"
    shutil.copyfile(src, folder / name)
    return name
