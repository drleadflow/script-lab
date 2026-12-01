---
name: setup
description: "Set up Script Lab on this computer: create the workspace folder (profile, questions, Voice Bank, Scripts, Styles), fill in the profile with the person, and check optional tools. Trigger on /script-lab:setup, 'set up script lab', or when another Script Lab skill finds no workspace."
---

# Script Lab setup

The tool lives in the sibling `write` skill. From this skill's base directory the command is:

```
python3 "<base>/../write/scripts/sl.py" <command>
```

(On Windows use `py -3` instead of `python3`.)

1. Ask where they want their Script Lab folder. Default is `~/Script Lab`. A synced folder (iCloud,
   Dropbox, an Obsidian vault) is a good choice if they want it on more than one computer.
2. Run `sl.py init` (or `sl.py init --home "<their folder>"`). It never overwrites files they
   already have. Show what it created.
3. Fill in `profile.md` with them, one question at a time, in plain words:
   - Their name, what they do in one line, and where they post.
   - Whether every video is for the same audience (then fill `Audience:`) or it changes (leave it empty).
   - Their credential bank: 3 to 5 true facts that make people listen. Only facts they can stand behind.
   - Their main call to action and the free things they can send people who comment.
   - Any "Always" rules (for example "clients stay anonymous").
   Write their answers into the file as they give them. Leave `Words per minute: 160` unless they
   know their pace.
4. Run `sl.py doctor` and explain it in plain words. Only Python and the workspace are required.
   yt-dlp, ffmpeg and a speech-to-text tool are optional and only used by `/script-lab:style` to
   learn from reference videos. If they want that, offer to install them (on a Mac with Homebrew:
   `brew install yt-dlp ffmpeg`, then `pip install mlx-whisper` on Apple Silicon or
   `pip install openai-whisper` elsewhere). Ask before installing anything.
5. Tell them the three next steps:
   - `/script-lab:voice` to teach it how you talk (do this a few times; 15 minutes each).
   - `/script-lab:write` to make a script: it interviews you, then writes it in your voice.
   - `/script-lab:prompter` to read it on a teleprompter.
