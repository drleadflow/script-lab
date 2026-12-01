---
name: revise
description: "Revise a Script Lab draft with the person: walk the open items and the lines that don't sound like them, take their wording, keep the old version, and teach the voice bank what changed so the next script is closer. Trigger on /script-lab:revise, 'revise my script', 'that line doesn't sound like me', 'fix the draft', or after the person edits script.md by hand."
---

# Revise a draft

From this skill's base directory: `SL = python3 "<base>/../write/scripts/sl.py"`.
Rules: `<base>/../write/references/ENGINE.md`.

1. Pick the draft: `SL drafts` (newest first). Use the one they name, else the newest; say which.
2. Keep the current version first: `SL snapshot <draft>`. It prints the saved name (script-vN.md).
   Remember N.
3. If they already edited script.md by hand, skip to step 5 with the version before their edit.
4. Walk it with them, one short question at a time:
   - Each [CONFIRM] item in script.md. Skip any that facts.md already answers (say it will be filled
     in).
   - Then: which lines don't sound like you, or what's missing or wrong? When they point at a line,
     ask them to say it the way they'd say it on camera, and let them talk. If it isn't obvious, ask
     in a few words what was off about the old line.
   You may read one short line aloud to point at it. Never read whole sections, never defend the
   draft and never rewrite it out loud.
   Then update script.md: fill every answered [CONFIRM], replace each line they re-said with their
   wording, and apply the pattern behind each correction to similar lines. Keep everything they
   didn't touch. Update the run time and open items. Never invent facts.
5. Teach the voice bank: `SL learn <draft> script-vN.md`. It records each changed spoken line as a
   correction and each answered [CONFIRM] as a fact. If they said why a line was off, add that reason
   as a short pattern (with their line as the example) to `voice-guide.md`.
6. Rewrite `teleprompter.md` from the new script (format in ENGINE.md).
7. Tell them what changed in a short list, and what the voice bank learned (the numbers `learn`
   printed). Offer `/script-lab:prompter` to film it.
