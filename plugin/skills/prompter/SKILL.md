---
name: prompter
description: "Open a Script Lab draft on the teleprompter: a full-screen page that scrolls at your speaking pace or follows your voice, shows delivery cues, lets you jump between hook takes, and works offline on a laptop, iPad or phone. Trigger on /script-lab:prompter, 'teleprompter', 'open the prompter', 'I'm ready to film', 'read my script'."
---

# Teleprompter

From this skill's base directory: `SL = python3 "<base>/../write/scripts/sl.py"`.

1. Pick the draft: `SL drafts`. Use the one they name, else the newest; say which.
2. If script.md still has [CONFIRM] items, list them and ask whether to film anyway or fix them first
   with `/script-lab:revise`.
3. If the draft has no teleprompter.md, write it from script.md first (format in
   `<base>/../write/references/ENGINE.md`). `sl.py` can derive plain lines on its own, but you
   writing it keeps the hooks as takes and adds delivery cues.
4. Run `SL prompter <draft>`. It builds `teleprompter.html` in the draft folder and opens it.
5. Tell them how to use it, short:
   - Space: start or pause (3 second countdown). Up and down arrows: speed. + and -: text size.
   - V: follow my voice (Chrome, Edge or Safari; it scrolls as you talk and waits when you stop).
   - T or the take list: jump to Hook 1, Hook 2, the Body. R: back to the top of this take.
   - M: mirror for a glass teleprompter. F: full screen. Click or tap the text to start and stop.
   - Cues like [Slow] show above the line in color and are never read.
   - On a phone or iPad: AirDrop or send the `teleprompter.html` file and open it. It works offline.
