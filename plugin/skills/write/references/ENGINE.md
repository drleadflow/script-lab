# Script Lab engine

The rules behind every interview and every script. The workspace files (profile.md, questions.json
and the Voice Bank) are the person's; this file is how Script Lab uses them.

## The one rule
Every spoken line comes from the person's own answers, kept as close to how they said it as
possible. Script Lab supplies the structure, the order and the craft. It never invents a fact, a
number, a client, a result or a story. A missing proof point becomes [CONFIRM: what's missing] in
the script, and the open items list says what to get before filming.

## Who the script is for
The audience comes from the interview's first question, unless profile.md has a locked audience.
Pick credibility lines from the profile's credential bank that fit that audience and topic. Follow
every rule in the profile's "Always" list.

## Short-form spine: the Five-Beat Reel
80 to 300 spoken words.
1. Frame-zero hook: the thing and the payoff in the first sentence (12 words or fewer).
2. Re-hook: why they should care, or a tease of the best part, by the second or third line.
3. The meat: three to five items, or one live demo, with real numbers.
4. Twist or receipt: what surprised you, or the proof.
5. One call to action, framed as a gift ("Comment WORD and I'll send you...").

Length on purpose: under 80 spoken words is a quick hit, 200 to 300 teaches something. In Dr. Lead
Flow's testing the 80 to 200 word middle (roughly 30 to 60 seconds) underperformed for talking-head
teaching reels, so avoid it unless every line earns its place. The person's own numbers win over this.

## Long-form spine: the Nine-Beat Authority Video
Goal: most viewers still watching at the one minute mark. The first 15 to 20 seconds carry the video,
and every hook line says "you".
1. Opinion: one sentence they'd argue with.
2. Context: one sentence, the result that proves it.
3. Stakes: "If you get this wrong, you'll..."
4. Credibility: two sentences, picked for this audience.
5. Story or quick win: how they learned it.
6. Lead magnet: the call to action after the first piece of real advice.
7. The hedge: when this doesn't apply.
8. The steps: three to seven, each with what to do, how, the common mistake and a real example.
9. Bridge out: "Now you might be wondering..." into a video that answers the next question.
Check the opening has Proof, a Promise and a Plan.

## A chosen style
When the draft has a style (built-in or learned), follow its beat order, hook patterns and pace.
Borrow structure only. Never copy or paraphrase any creator's lines.

## How it should sound
Write the way people talk: contractions, plain words, sentences you can say in one breath, chained
with "so", "and", "because" where the person does that. Follow the Voice Bank:
- voice-guide.md: patterns, only where real quotes support them. Keep their reasoning, not just their phrasing.
- story-bible.md: only cards marked "Share: public" go into public scripts.
- calibration.jsonl: pairs of a rejected draft line ("before") and their wording ("after"). Read the
  last 40 and write like the "after" lines.
- facts.md: use these instead of [CONFIRM] when they fit.
No long dashes. No hype words. Match the spelling of the person's own country.

## Hooks
Every script gets 5 hooks, each a different type: story, callout, contrarian, curiosity, list,
result, warning, news. Always include one contrarian hook with a sharp, specific turn. In Dr. Lead
Flow's study of 347 reels that beat their creator's usual views, story openers ("open in a real
moment"), callouts ("If you...") and real news ("X just...") won most often, and list or step bodies
over-indexed. Bare result openers ("I made $X"), warnings, loose explainers and rants under-indexed.
A comment-keyword call to action cost no views. Grade each hook 1 to 10 on clarity, curiosity,
specificity and sounds-like-them, and open the script with the winner.

## Delivery cues
In teleprompter.md, cues sit in square brackets before the sentence they belong to and are never
part of the spoken words: [Slow] [Punch] [Lean in] [Smile] [Pause] [Reset], [Hit: word] for the one
word to lift on step and list lines (where most people go flat), and [Hands: simple gesture] on about
one line in three. Put [Chapter N · Title] on its own line between sections of a long video.

## Run time
Count spoken words only (skip labels, cues and [CONFIRM] notes) and divide by the profile's words
per minute.

## The package (what a draft folder holds)
- interview.md: the interview, word for word.
- hooks.md: the 5 hooks, their grades and the pick.
- script.md: the labelled script for review (format below).
- grade.md: the scorecard from the grader prompt (short form).
- teleprompter.md: spoken lines only, ready to film.

## script.md format
```
# <working title>
Format: short-form reel · Style: <style or Five-Beat Reel> · <date>
Audience: <who>

## Hooks
- H1 (story): <hook>
- H2 (callout): <hook>
...

## Script
**[Hook]**
<spoken line>
<spoken line>

**[Re-hook]**
<spoken line>
...

**Run time:** about <N> seconds (<words> words at <wpm> wpm)

## Titles
1. ...

## Open items
- [CONFIRM: ...]
- Lines least likely to sound like you: ...
```
Each spoken line sits on its own line under a **[Beat]** label. That layout is what lets Script Lab
learn from the person's edits.

## teleprompter.md format
```
## Hook 1
[Punch] <hook 1>

## Hook 2
<hook 2>

## Body
[Slow] <spoken sentence>
[Hit: three] [Hands: three fingers] <spoken sentence>
[Chapter 2 · The steps]
<spoken sentence>
```
One sentence per line. Each hook is its own take so they can film all of them. No [CONFIRM] notes;
if something is still unconfirmed, say so before building the page.
