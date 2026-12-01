"""Script Lab tests. Run: python3 -m unittest discover -s tests"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "plugin" / "skills" / "write" / "scripts"
SL = SCRIPTS / "sl.py"
sys.path.insert(0, str(SCRIPTS))

from sllib import drafts, paths, prompter, questions, styles, voice  # noqa: E402

SCRIPT_V1 = """# Why your reels stall
Format: short-form reel · Style: Hot Take · 2026-11-30

## Hooks
- H1 (story): Last week a clinic owner showed me her reels.
- H2 (contrarian): Posting every day is making your reels worse.

## Script
**[Hook]**
Posting every day is making your reels worse.

**[Proof]**
We cut posting to three a week and views went up [CONFIRM: by how much].
It's going to feel wrong at first, so stick with it.

**Run time:** about 20 seconds

## Open items
- [CONFIRM: by how much]
"""

SCRIPT_V2 = SCRIPT_V1.replace(
    "We cut posting to three a week and views went up [CONFIRM: by how much].",
    "We cut posting to three a week and views went up 40 percent.",
).replace("It's going to feel wrong at first, so stick with it.", "It'll feel wrong for two weeks, so stay with it.")


class Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "Script Lab"
        os.environ["SCRIPT_LAB_HOME"] = str(self.home)
        os.environ["SCRIPT_LAB_CONFIG"] = str(Path(self.tmp.name) / "config.json")
        paths.CONFIG = Path(os.environ["SCRIPT_LAB_CONFIG"])

    def tearDown(self):
        os.environ.pop("SCRIPT_LAB_HOME", None)
        os.environ.pop("SCRIPT_LAB_CONFIG", None)
        self.tmp.cleanup()

    def run_cli(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(SL), *args], capture_output=True, text=True, env=os.environ.copy())


class TestInit(Workspace):
    def test_init_creates_and_never_overwrites(self):
        first = paths.init(self.home)
        self.assertTrue(paths.is_ready(self.home))
        self.assertEqual(len(first["created"]), 6)
        profile = self.home / "profile.md"
        profile.write_text("mine")
        second = paths.init(self.home)
        self.assertEqual(second["created"], [])
        self.assertEqual(profile.read_text(), "mine")

    def test_cli_where_and_doctor(self):
        self.assertEqual(self.run_cli("init").returncode, 0)
        where = json.loads(self.run_cli("where").stdout)
        self.assertTrue(where["ready"])
        self.assertEqual(where["wpm"], 160)
        self.assertIn("OK", self.run_cli("doctor").stdout)


class TestDrafts(Workspace):
    def test_new_draft_slug_and_unique(self):
        paths.init(self.home)
        a = drafts.new_draft("Why Reels Stall!", "short")
        b = drafts.new_draft("Why Reels Stall!", "short")
        self.assertTrue(a.name.endswith("why-reels-stall"))
        self.assertNotEqual(a, b)
        self.assertEqual(json.loads((a / "draft.json").read_text())["format"], "short")

    def test_resolve_rejects_outside_paths(self):
        paths.init(self.home)
        d = drafts.new_draft("topic", "short")
        self.assertEqual(drafts.resolve(d.name), d.resolve())
        for bad in ("../..", "/etc", "nope", str(self.home)):
            with self.assertRaises(ValueError):
                drafts.resolve(bad)

    def test_snapshot_numbers(self):
        paths.init(self.home)
        d = drafts.new_draft("topic", "short")
        (d / "script.md").write_text("x")
        self.assertEqual(drafts.snapshot(d), "script-v1.md")
        self.assertEqual(drafts.snapshot(d), "script-v2.md")

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            drafts.new_draft("   ", "short")
        with self.assertRaises(ValueError):
            drafts.new_draft("x", "voice")


class TestVoiceLearning(Workspace):
    def test_diff_finds_correction_and_fact(self):
        found = voice.diff_drafts(SCRIPT_V1, SCRIPT_V2)
        self.assertEqual(found["facts"], [{"topic": "by how much", "value": "We cut posting to three a week and views went up 40 percent."}])
        befores = [c["before"] for c in found["corrections"]]
        self.assertIn("It's going to feel wrong at first, so stick with it.", befores)

    def test_learn_writes_once(self):
        paths.init(self.home)
        vd = self.home / "Voice Bank"
        first = voice.learn("d1", SCRIPT_V1, SCRIPT_V2, vd)
        self.assertGreaterEqual(first["corrections"], 1)
        self.assertEqual(first["facts"], 1)
        self.assertIn("40 percent", (vd / "facts.md").read_text())
        again = voice.learn("d1", SCRIPT_V1, SCRIPT_V2, vd)
        self.assertEqual(again, {"corrections": 0, "facts": 0})
        self.assertIn("You said:", voice.recent(5, vd))

    def test_cli_snapshot_then_learn(self):
        self.run_cli("init")
        d = drafts.new_draft("reels", "short")
        (d / "script.md").write_text(SCRIPT_V1)
        self.assertEqual(self.run_cli("snapshot", d.name).stdout.strip(), "script-v1.md")
        (d / "script.md").write_text(SCRIPT_V2)
        out = json.loads(self.run_cli("learn", d.name, "script-v1.md").stdout)
        self.assertEqual(out["facts"], 1)

    def test_source_paths_unique(self):
        paths.init(self.home)
        a = voice.new_source("My origin story")
        a.write_text("x")
        b = voice.new_source("My origin story")
        self.assertNotEqual(a, b)
        self.assertTrue(a.name.endswith("my-origin-story.md"))


class TestStylesAndQuestions(Workspace):
    def test_every_builtin_card_passes_check(self):
        for f in sorted(paths.BUILTIN_STYLES.glob("*.json")):
            with self.subTest(card=f.name):
                card = json.loads(f.read_text())
                self.assertEqual(styles.check(card), [])
                self.assertEqual(card["slug"], f.stem)

    def test_builtin_cards_name_no_one(self):
        banned = re.compile(r"@\w|https?://|instagram\.com|youtube\.com|—", re.I)
        for f in paths.BUILTIN_STYLES.glob("*.json"):
            self.assertIsNone(banned.search(f.read_text()), f.name)

    def test_my_style_wins_and_check_flags(self):
        paths.init(self.home)
        card = json.loads((paths.BUILTIN_STYLES / "hot-take.json").read_text())
        card["name"] = "My Hot Take"
        (self.home / "Styles" / "hot-take.json").write_text(json.dumps(card))
        self.assertEqual(styles.load("hot-take")["name"], "My Hot Take")
        self.assertTrue(styles.check({"name": "x"}))
        self.assertIsNone(styles.load("../etc"))

    def test_questions_audience_first_and_locked(self):
        paths.init(self.home)
        flow = questions.flow("short", "hot-take")
        self.assertEqual(flow[0]["beat"], "audience")
        profile = self.home / "profile.md"
        profile.write_text(profile.read_text().replace("Audience:\n", "Audience: clinic owners\n"))
        self.assertEqual(questions.locked_audience(), "clinic owners")
        self.assertNotIn("audience", [b["beat"] for b in questions.flow("short")])
        self.assertEqual(len(questions.flow("voice")), 8)


class TestPrompter(Workspace):
    def test_from_script_keeps_takes_and_drops_labels(self):
        text = prompter.from_script(SCRIPT_V2)
        self.assertTrue(text.startswith("## Hook 1\nLast week a clinic owner"))
        self.assertIn("## Body\nPosting every day", text)
        self.assertNotIn("Run time", text)
        self.assertNotIn("CONFIRM", text)

    def test_parse_cues_and_chapters(self):
        blocks = prompter.parse("## Hook 1\n[Punch] Stop posting daily.\n[Chapter 2 · Steps]\n[Slow] [Hit: three] Three things.")
        self.assertEqual([b["t"] for b in blocks], ["take", "line", "chapter", "line"])
        self.assertEqual(blocks[3]["cues"], ["Slow", "Hit: three"])
        self.assertEqual(blocks[3]["text"], "Three things.")

    def test_build_escapes_script_tags(self):
        out = Path(self.tmp.name) / "p.html"
        prompter.build("Say </script><b>hi</b> {{TITLE}}", "A <title> {{DATA}}", out, 999)
        page = out.read_text()
        self.assertEqual(page.count("</script>"), 2)
        data = re.search(r'<script id="data" type="application/json">(.*?)</script>', page, re.S).group(1)
        parsed = json.loads(data)
        self.assertEqual(parsed["wpm"], 400)
        self.assertIn("</script><b>hi</b> {{TITLE}}", parsed["blocks"][0]["text"])
        self.assertIn("A &lt;title&gt; {{DATA}} · Script Lab", page)

    def test_build_refuses_empty(self):
        with self.assertRaises(ValueError):
            prompter.build("## Hook 1\n[Slow]", "x", Path(self.tmp.name) / "p.html")

    def test_cli_prompter_falls_back_to_script(self):
        self.run_cli("init")
        d = drafts.new_draft("reels", "short")
        (d / "script.md").write_text(SCRIPT_V2)
        res = self.run_cli("prompter", d.name, "--no-open")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(json.loads(res.stdout)["from"], "script.md")
        self.assertTrue((d / "teleprompter.html").exists())


class TestShippedText(unittest.TestCase):
    def test_no_long_dashes_or_personal_details(self):
        banned = re.compile(r"—|Emeka|Dr\. Blade|physiatrist|AI CEO Lab|Matt Gray|Kallaway|Hormozi|Nate Herk|Saraev|Eyeline|Atlas", re.I)
        for f in (ROOT / "plugin").rglob("*"):
            if f.is_file() and f.suffix in {".md", ".json", ".py", ".html"}:
                self.assertIsNone(banned.search(f.read_text()), f.relative_to(ROOT))


if __name__ == "__main__":
    unittest.main()
