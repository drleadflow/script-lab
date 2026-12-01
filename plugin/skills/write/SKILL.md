---
name: write
description: "Make a video script in the person's own voice: interview them about the topic, then write five scored hooks, the script by beat, a scorecard and teleprompter text, optionally in a chosen video style. Trigger on /script-lab:write, 'write a script', 'script a reel', 'interview me for a video', 'make a YouTube script'."
---

# Write a script

From this skill's base directory: `SL = python3 "<base>/scripts/sl.py"`.
Read these before you start, and follow them exactly:
- `<base>/references/producer.md` (how to interview, then how to write)
- `<base>/references/ENGINE.md` (the rules, the spines, the file formats)

## 1. Set up the draft
1. Run `SL where`. If `ready` is false, run the `setup` skill first.
2. Get the topic and the format: a short-form reel (default) or a long-form video.
3. Style (optional): run `SL styles`. Suggest the 2 or 3 that fit this topic in one line each and
   let them pick one, or none (then the spine in ENGINE.md is used). Their own learned styles are
   marked "mine".
4. Run `SL new "<topic>" --format <short|long> [--style <slug>]`. It prints the draft folder.
5. Read the workspace: `profile.md`, everything in the `voice` folder, and `SL recent` (the latest
   corrections). If a style was picked, run `SL style <slug> --format <format>`.

## 2. Interview
Run `SL questions --format <format> [--style <slug>]` for the question order. Interview them one
question at a time, following producer.md part 1. Use the style brief to shape follow-ups so their
answers fill every beat that style needs. If the profile has a locked audience, say it once and only
change it if they ask. Skip anything facts.md already answers.

When they're done, write `interview.md` in the draft folder: the whole interview, word for word,
as `**You:** ...` and `**Producer:** ...` paragraphs.

## 3. Write the package (in the draft folder)
1. Hooks: follow `<base>/references/prompts/hooks.md`, with {{notes}} = their answers and
   {{patterns}} = the style's hook patterns (or "none"). Grade each 1 to 10 on clarity, curiosity,
   specificity and sounds-like-them, pick the winner in one line, and save it all to `hooks.md`.
2. Call to action: follow `<base>/references/prompts/cta.md` with the profile's free things and
   "Always" rules. Use its keyword and spoken line as the CTA beat.
3. `script.md`: in the format in ENGINE.md. Open with the winning hook. Follow the style's beats or
   the spine. Every spoken line comes from their answers, close to how they said it. Gaps become
   [CONFIRM: ...]. Then run the anti-AI pass from their `anti-ai.md` as a separate pass, plus a
   facts and privacy check, and rewrite only the lines that fail.
4. Short form only: grade it with `<base>/references/prompts/grader.md` and save the scorecard to
   `grade.md`. If the verdict is REWRITE, apply its fixes once using only their words and facts,
   then grade again. Always show the score, even a low one.
5. `teleprompter.md`: in the format in ENGINE.md, with each hook as its own take and delivery cues.

## 4. Hand it over
Tell them, short:
- The winning hook and the score.
- The run time.
- Open items: anything still [CONFIRM], and the 2 or 3 lines least likely to sound like them.
- Next: answer the open items or change any line with `/script-lab:revise` (it learns from every
  change), or film it with `/script-lab:prompter`.

Never invent a fact, number, client, result or story. Never copy any creator's lines.
