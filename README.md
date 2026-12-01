# Script Lab

A free Claude Code plugin that writes your video scripts in your own voice, then puts them on a
teleprompter.

You don't write. You talk. Script Lab interviews you about the video one question at a time, then
turns your answers into five scored hooks, the script by beat, an honest scorecard, and
teleprompter text with delivery cues. Every line comes from what you said. When you change a line,
it remembers how you said it, so every script after that sounds more like you.

## What's inside

| Command | What it does |
| --- | --- |
| `/script-lab:setup` | Creates your Script Lab folder and fills in your profile with you. |
| `/script-lab:voice` | A story interview that builds your voice bank: your real stories, how you explain things, the facts you've confirmed. |
| `/script-lab:write` | Interviews you about a reel or a YouTube video, then writes the full script package. |
| `/script-lab:revise` | Walks the open items and the lines that don't sound like you, takes your wording, and teaches the voice bank. |
| `/script-lab:style` | Learns a video style from 3 to 5 videos you like: the structure, never their words. |
| `/script-lab:prompter` | Opens the script on a teleprompter that scrolls at your pace or follows your voice. |

It ships with 19 video styles (Hot Take, Story to Lesson, Tool List, Quick How-To, Full Course,
Test & Compare and more), a short-form and a long-form structure, and the tested prompts behind
the hooks, the scorecard and the call to action.

## What you need

- [Claude Code](https://claude.com/claude-code) on a paid Claude plan (Mac, Windows or Linux).
- Python 3.9 or newer (already on most Macs).
- Optional, only for learning styles from video links: `yt-dlp`, `ffmpeg` and a speech-to-text tool.
  Setup offers to install them. You can also paste transcripts instead.

## Install

In Claude Code, run:

```
/plugin marketplace add drleadflow/script-lab
/plugin install script-lab@drleadflow-script-lab
```

Then run `/script-lab:setup`.

## How to use it

1. `/script-lab:setup` once. Pick where your Script Lab folder lives (default `~/Script Lab`).
2. `/script-lab:voice` two or three times, one story each. This is what makes scripts sound like you.
3. `/script-lab:write` whenever you want a video. Say the topic, pick a style or skip it, and answer
   the questions. Typing is fine; talking is better (Mac dictation: press Fn twice).
4. `/script-lab:revise` to fix anything. Every change teaches it.
5. `/script-lab:prompter` and film.

## The teleprompter

A single page that works offline in Chrome, Edge or Safari, on a laptop, iPad or phone.

- Space or tap: start and pause, with a 3 second countdown.
- Up and down arrows: speed, in words per minute. + and -: text size.
- V: follow my voice. It scrolls as you talk and waits when you stop.
- T: jump between takes, so you can film every hook option. R: back to the start of the take.
- M: mirror for a glass teleprompter. F: full screen.
- Delivery cues like [Slow] or [Hit: three] show in gold above the line and are never read out.

To use it on your phone, AirDrop or send yourself the `teleprompter.html` file from the draft folder.

## Where your things live

Everything you make stays on your computer, in your Script Lab folder:

```
Script Lab/
  profile.md          who you are, your audience, your credentials, your call to action
  questions.json      the interview questions (edit them freely)
  Voice Bank/         voice-guide.md, story-bible.md, anti-ai.md, facts.md, calibration.jsonl, sources/
  Scripts/<date-topic>/   interview.md, hooks.md, script.md, grade.md, teleprompter.md, teleprompter.html
  Styles/             styles you've learned (reference transcripts stay private in Styles/_examples)
```

Updating the plugin never touches this folder.

## The rules it follows

- Every spoken line comes from your answers. It never invents a fact, a number, a client or a story.
  Anything missing is marked [CONFIRM] for you to answer.
- Styles borrow structure only, never anyone's words.
- No hype words, no long dashes, no generic AI lines. Every draft gets a separate anti-AI pass.

## Tests

```
python3 -m unittest discover -s tests
```

## License

MIT. Made by Dr. Lead Flow. Want the full system behind it? Join the AI CEO Lab:
https://www.skool.com/aiceolab
