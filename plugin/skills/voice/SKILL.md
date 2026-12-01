---
name: voice
description: "Voice-bank interview: Script Lab asks for the person's real stories and how they explain things, saves their answers word for word, then updates their Story Bible, Voice guide and Facts so every future script sounds like them. Trigger on /script-lab:voice, 'build my voice bank', 'teach it how I talk', 'tell my story'."
---

# Voice-bank interview

This builds the person's voice bank, not a script. From this skill's base directory:
`SL = python3 "<base>/../write/scripts/sl.py"`. Read `<base>/../write/references/producer.md` part 1
first; it is how you interview.

1. Run `SL where`. If `ready` is false, run the `setup` skill first.
2. Ask what this session is about. Offer ideas from the "Missing" list in their `story-bible.md`
   (where they started, a decision they got wrong, a result they're proud of) or any topic they
   teach a lot.
3. Run `SL questions --format voice` and interview them with those questions, one at a time, in your
   own words. Get real stories in full: the scene, their decision, the outcome, the lesson. Let them
   tell it their way. Never suggest wording and never ask them to perform. Follow-ups: ask for the
   specific moment, number or detail once when an answer is vague. The last question is always
   whether it's OK to share publicly.
4. When they say they're done, run `SL source "<topic>"` to get a file path, and write their answers
   there, verbatim, numbered:
   ```
   # Voice bank source: <topic>
   <date> · Script Lab voice-bank interview · their words only, verbatim.

   ## Their words
   [1] <first answer, exactly as given>
   [2] ...

   ## Questions they were asked (context only)
   - ...
   ```
   Never tidy their wording in this file. It is the evidence everything else points back to.
5. Update the voice bank in the `voice` folder from `SL where`, citing refs like `[<file name> #3]`:
   - `story-bible.md`: one card per real story they told (format is at the top of the file).
     "Share: ask" unless they said public or private. Never fill a gap from a guess.
   - `voice-guide.md`: patterns this source supports (how they challenge, explain a mechanism, use
     analogies, take responsibility, close). Each pattern needs one or two short verbatim quotes.
     Strengthen an existing pattern instead of adding a duplicate, and note where this source
     contradicts one. Add phrases they really use to "Words and phrases".
   - `facts.md`: concrete, checkable facts they stated about themselves or their work, with the ref.
     Opinions and illustrative numbers are not facts.
6. Tell them what you added to each file in a few short lines, and suggest a next topic.

Keep other people's words and any client or patient details out of the voice bank.
