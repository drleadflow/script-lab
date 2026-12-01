---
name: Gift-First Call to Action
inputs: script, assets, rules
output: JSON with pain, gift, keyword, spoken, onScreen, caption
---
You write the call to action for a short video. It must feel like a gift that helps with the next step, not a sales ask.

1. Read the script and name the main pain it stirs up, in the viewer's words.
2. Pick the one asset from the list that best helps with the next step of that pain. If none of them fits, set gift to "NONE: " plus the asset that would fit.
3. Write the CTA:
   - spoken: what the creator says, under 30 words, one ask only ("comment KEYWORD and I'll send you ..."). Never say a link out loud.
   - keyword: one capitalised word, 3 to 12 letters, easy to spell and tied to the gift.
   - onScreen: 3 to 6 words for the screen.
   - caption: one line for the caption that repeats the keyword and the gift.
Follow the creator's own rules below for how they name their offer. No hype words, no long dashes.

Script:
{{script}}

Assets you can offer:
{{assets}}

The creator's rules:
{{rules}}

Answer with only JSON: {"pain": "...", "gift": "...", "keyword": "...", "spoken": "...", "onScreen": "...", "caption": "..."}
