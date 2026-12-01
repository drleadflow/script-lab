"""Where Script Lab keeps things.

The plugin ships the engine (rules, prompts, built-in styles, templates). Everything the person
makes lives in their own workspace folder, by default ~/Script Lab, so it survives plugin updates
and can sit inside a synced folder (Obsidian, iCloud, Dropbox) if they want.
"""
from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]  # .../skills/write
TEMPLATES = SKILL_DIR / "templates"
BUILTIN_STYLES = SKILL_DIR / "styles"
REFERENCES = SKILL_DIR / "references"
CONFIG = Path(os.environ.get("SCRIPT_LAB_CONFIG") or Path.home() / ".script-lab" / "config.json")
DEFAULT_HOME = Path.home() / "Script Lab"

VOICE_FILES = ("voice-guide.md", "story-bible.md", "anti-ai.md", "facts.md")


def home() -> Path:
    """The workspace: SCRIPT_LAB_HOME, then the saved config, then ~/Script Lab."""
    env = os.environ.get("SCRIPT_LAB_HOME")
    if env:
        return Path(env).expanduser()
    try:
        saved = json.loads(CONFIG.read_text()).get("home")
        if saved:
            return Path(saved).expanduser()
    except (OSError, ValueError):
        pass
    return DEFAULT_HOME


def layout(base: Path | None = None) -> dict[str, Path]:
    h = base or home()
    return {
        "home": h,
        "scripts": h / "Scripts",
        "voice": h / "Voice Bank",
        "sources": h / "Voice Bank" / "sources",
        "styles": h / "Styles",
        "examples": h / "Styles" / "_examples",
        "profile": h / "profile.md",
        "questions": h / "questions.json",
        "producer": REFERENCES / "producer.md",
        "engine": REFERENCES / "ENGINE.md",
        "prompts": REFERENCES / "prompts",
        "builtin_styles": BUILTIN_STYLES,
    }


def init(base: Path | None = None) -> dict[str, list[str]]:
    """Create the workspace. Never overwrites a file the person already has."""
    h = (base or home()).expanduser().resolve()
    paths = layout(h)
    made: list[str] = []
    kept: list[str] = []
    for key in ("scripts", "voice", "sources", "styles", "examples"):
        paths[key].mkdir(parents=True, exist_ok=True)
    copies = [(TEMPLATES / "profile.md", paths["profile"]), (TEMPLATES / "questions.json", paths["questions"])]
    copies += [(TEMPLATES / "voice-bank" / name, paths["voice"] / name) for name in VOICE_FILES]
    for src, dst in copies:
        if dst.exists():
            kept.append(str(dst))
        else:
            shutil.copyfile(src, dst)
            made.append(str(dst))
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    CONFIG.write_text(json.dumps({"home": str(h)}, indent=1) + "\n")
    return {"home": [str(h)], "created": made, "kept": kept}


def is_ready(base: Path | None = None) -> bool:
    p = layout(base)
    return p["profile"].exists() and p["voice"].is_dir() and p["scripts"].is_dir()
