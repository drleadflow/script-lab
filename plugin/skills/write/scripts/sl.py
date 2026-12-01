#!/usr/bin/env python3
"""Script Lab command line. Python 3.9+ standard library only.

  sl.py doctor                         check this computer
  sl.py init [--home PATH]             create the workspace (never overwrites)
  sl.py where                          print every path as JSON
  sl.py new "TOPIC" [--format short|long] [--style SLUG]   start a draft folder
  sl.py questions [--format F] [--style SLUG]               the interview questions, in order
  sl.py styles                         list styles
  sl.py style SLUG [--format F]        a style's brief for the interviewer and writer
  sl.py check-style FILE               check a learned style card
  sl.py drafts                         list drafts, newest first
  sl.py snapshot DRAFT                 keep script.md as script-vN.md before revising
  sl.py learn DRAFT OLD_FILE           record corrections and facts from an edit
  sl.py recent [--limit N]             the latest corrections, for prompts
  sl.py source "TOPIC"                 a new file path for a voice-bank interview
  sl.py prompter DRAFT [--no-open] [--wpm N]   build and open the teleprompter page
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import webbrowser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sllib import drafts, paths, prompter, questions, styles, voice  # noqa: E402

DEFAULT_WPM = 160


def _print(obj: object) -> None:
    print(obj if isinstance(obj, str) else json.dumps(obj, indent=1, ensure_ascii=False, default=str))


def _wpm() -> int:
    try:
        m = re.search(r"^Words per minute:[ \t]*(\d{2,3})", paths.layout()["profile"].read_text(), re.M)
        return int(m.group(1)) if m else DEFAULT_WPM
    except OSError:
        return DEFAULT_WPM


def cmd_doctor(_: argparse.Namespace) -> int:
    ok = sys.version_info >= (3, 9)
    rows = [("OK" if ok else "FIX", f"Python {sys.version.split()[0]}" + ("" if ok else ": install Python 3.9 or newer"))]
    ready = paths.is_ready()
    rows.append(("OK" if ready else "FIX", f"Workspace {paths.home()}" + ("" if ready else ": run /script-lab:setup")))
    for tool, why in (("yt-dlp", "download reference videos for /script-lab:style"),
                      ("ffmpeg", "audio for transcription"),):
        rows.append(("OK" if shutil.which(tool) else "OPTIONAL", f"{tool}: {why}"))
    whisper = next((w for w in ("mlx_whisper", "whisper") if shutil.which(w)), None)
    rows.append(("OK" if whisper else "OPTIONAL", f"speech-to-text ({whisper or 'none'}): transcribe videos with no captions"))
    for status, text in rows:
        print(f"{status:9} {text}")
    return 0 if ok and ready else 1


def cmd_init(a: argparse.Namespace) -> int:
    _print(paths.init(Path(a.home).expanduser() if a.home else None))
    return 0


def cmd_where(_: argparse.Namespace) -> int:
    _print({k: str(v) for k, v in paths.layout().items()} | {"ready": paths.is_ready(), "wpm": _wpm()})
    return 0


def cmd_new(a: argparse.Namespace) -> int:
    style = a.style if a.style and styles.load(a.style) else None
    if a.style and not style:
        print(f"No style called {a.style!r}; starting without one.", file=sys.stderr)
    folder = drafts.new_draft(a.topic, a.format, [style] if style else [])
    _print({"folder": str(folder), "format": a.format, "style": style})
    return 0


def cmd_questions(a: argparse.Namespace) -> int:
    _print({"locked_audience": questions.locked_audience(), "questions": questions.flow(a.format, a.style)})
    return 0


def cmd_styles(_: argparse.Namespace) -> int:
    for s in styles.list_styles():
        tag = "mine" if s["mine"] else "built-in"
        print(f"{s['slug']:26} {'/'.join(s['formats']):11} {tag:9} {s['name']}: {s['summary'][:90]}")
    return 0


def cmd_style(a: argparse.Namespace) -> int:
    card = styles.load(a.slug)
    if not card:
        print(f"No style called {a.slug!r}. Run: sl.py styles", file=sys.stderr)
        return 1
    print(styles.brief(card, a.format))
    return 0


def cmd_check_style(a: argparse.Namespace) -> int:
    try:
        card = json.loads(Path(a.file).read_text())
    except (OSError, ValueError) as e:
        print(f"FIX  can't read {a.file}: {e}")
        return 1
    problems = styles.check(card)
    for p in problems:
        print(f"FIX  {p}")
    if not problems:
        print("OK   style card looks good")
    return 1 if problems else 0


def cmd_drafts(_: argparse.Namespace) -> int:
    for d in drafts.list_drafts():
        print(f"{d['name']:56} {', '.join(d['files'])}")
    return 0


def cmd_snapshot(a: argparse.Namespace) -> int:
    print(drafts.snapshot(drafts.resolve(a.draft)))
    return 0


def cmd_learn(a: argparse.Namespace) -> int:
    folder = drafts.resolve(a.draft)
    old = folder / Path(a.old_file).name
    if not old.exists() or not (folder / "script.md").exists():
        print("Need both the old file and script.md in the draft folder.", file=sys.stderr)
        return 1
    _print(voice.learn(folder.name, old.read_text(), (folder / "script.md").read_text()))
    return 0


def cmd_recent(a: argparse.Namespace) -> int:
    print(voice.recent(a.limit) or "No corrections recorded yet.")
    return 0


def cmd_source(a: argparse.Namespace) -> int:
    print(voice.new_source(a.topic))
    return 0


def _open(page: Path) -> None:
    try:
        if sys.platform == "darwin":
            subprocess.run(["open", str(page)], check=False)
        else:
            webbrowser.open(page.as_uri())
    except OSError:
        pass


def cmd_prompter(a: argparse.Namespace) -> int:
    folder = drafts.resolve(a.draft)
    text, used = prompter.source_text(folder)
    title = folder.name
    try:
        title = json.loads((folder / "draft.json").read_text()).get("topic") or title
    except (OSError, ValueError):
        pass
    page = prompter.build(text, title, folder / "teleprompter.html", a.wpm or _wpm())
    if not a.no_open:
        _open(page)
    _print({"page": str(page), "from": used})
    return 0


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="sl.py", description="Script Lab")
    sub = p.add_subparsers(dest="cmd", required=True)
    fmt = {"choices": ["short", "long"], "default": "short"}
    sub.add_parser("doctor").set_defaults(fn=cmd_doctor)
    s = sub.add_parser("init"); s.add_argument("--home"); s.set_defaults(fn=cmd_init)
    sub.add_parser("where").set_defaults(fn=cmd_where)
    s = sub.add_parser("new"); s.add_argument("topic"); s.add_argument("--format", **fmt); s.add_argument("--style"); s.set_defaults(fn=cmd_new)
    s = sub.add_parser("questions"); s.add_argument("--format", choices=["short", "long", "voice"], default="short"); s.add_argument("--style"); s.set_defaults(fn=cmd_questions)
    sub.add_parser("styles").set_defaults(fn=cmd_styles)
    s = sub.add_parser("style"); s.add_argument("slug"); s.add_argument("--format", **fmt); s.set_defaults(fn=cmd_style)
    s = sub.add_parser("check-style"); s.add_argument("file"); s.set_defaults(fn=cmd_check_style)
    sub.add_parser("drafts").set_defaults(fn=cmd_drafts)
    s = sub.add_parser("snapshot"); s.add_argument("draft"); s.set_defaults(fn=cmd_snapshot)
    s = sub.add_parser("learn"); s.add_argument("draft"); s.add_argument("old_file"); s.set_defaults(fn=cmd_learn)
    s = sub.add_parser("recent"); s.add_argument("--limit", type=int, default=25); s.set_defaults(fn=cmd_recent)
    s = sub.add_parser("source"); s.add_argument("topic"); s.set_defaults(fn=cmd_source)
    s = sub.add_parser("prompter"); s.add_argument("draft"); s.add_argument("--no-open", action="store_true"); s.add_argument("--wpm", type=int); s.set_defaults(fn=cmd_prompter)
    return p


def main(argv: list[str] | None = None) -> int:
    a = parser().parse_args(argv)
    try:
        return a.fn(a)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
