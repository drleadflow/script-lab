---
name: style
description: "Learn a video style from 3 to 10 reference videos the person likes (links or pasted transcripts): find what holds across all of them (hook patterns, beat order, pace, framing, close) and save it as a style card that the write skill can follow, with interview questions that fill each beat. Trigger on /script-lab:style, 'learn this style', 'make my scripts like these videos', 'add a style'."
---

# Learn a video style

From this skill's base directory: `SL = python3 "<base>/../write/scripts/sl.py"`.

A style is structure, never someone's words. Script Lab borrows how a kind of video is built and
fills it with the person's own stories and numbers.

1. Run `SL where` (workspace must be ready) and `SL styles` (what already exists; a built-in one may
   already fit). Ask for 3 to 5 links (up to 10) of videos in one style, and a short name for it.
   One video shows a choice; several show the system. Slug = the name in lowercase with dashes.
2. Get a transcript of each video into `<examples>/<slug>/<video id>.md` (the `examples` path from
   `SL where`), with the link, the creator, the length and a `## Transcript` section:
   - First try captions: `yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs "en.*" --sub-format vtt -o "<tmp>/%(id)s" <url>`, then strip the timing lines.
   - No captions: download the audio (`yt-dlp -x --audio-format mp3`) and transcribe it locally
     with whichever of `mlx_whisper` or `whisper` is installed (`SL doctor` shows which).
   - No tools, or a site that blocks downloads: ask them to paste the transcript.
   These transcripts are private study notes on their computer. Never copy them into the style card
   or anywhere else.
3. Read every transcript. Write down only what holds across all of them (or most, and say which):
   the hook types, the order of the beats and roughly how much of the video each takes, how they
   frame the problem and the proof, any twist or re-hook, the call to action, the pace and sentence
   style.
4. Write the card to `<styles>/<slug>.json` (the `styles` path from `SL where`), in the same shape
   as the built-in cards in `<base>/../write/styles/` (open one to copy the shape):
   `name, slug, kind: "mine", formats (["short"] for reels, ["long"] for long videos), summary
   (2 sentences), best_for, pace {typical_length, sentence_style}, hooks [{pattern, how}],
   structure {<format>: [{beat, share, what}]}, signature_moves, framing (plain principles), cta,
   questions {<format>: [{beat, ask}]}`.
   The questions are what to ask the person so their own stories and numbers fill every beat, in this
   style's order. The first is always who the video is for. Plain words, one idea per question.
   Describe structure only: no creator lines, no names of the creators, no quotes over 7 words.
5. Run `SL check-style "<card path>"` and fix everything it flags.
6. Tell them the 3 principles that held across every video, and that `/script-lab:write` now offers
   this style.
