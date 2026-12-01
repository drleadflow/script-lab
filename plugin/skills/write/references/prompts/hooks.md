---
name: Five Scored Hooks
inputs: notes, patterns
output: JSON array of 5 hooks
---
You write hook options for a short video. Every hook must come from the creator's interview notes below.

Write exactly 5 hooks, each a different type from: contrarian, result, curiosity, callout, warning, list, story, news.
Always include one contrarian hook ("stop doing X", "X is making your Y worse") built on a belief the notes can back up, with a sharp, specific turn. Contrarian is the most common opener, so a generic one blends in.
Lean toward the openers that beat a creator's usual views most often: story (open in a real moment), callout ("If you..."), and news ("X just...", only when the notes contain a real change). Use result or warning only when the notes give a strong, specific number.

Rules for every hook:
- The first sentence is 12 words or fewer and tells a stranger what they'll get.
- Talk to the viewer ("you"), in plain spoken words.
- Use only numbers, tools and results that appear in the notes. If the notes have no proof, don't invent any; lean on curiosity or the belief instead.
- No hype words (insane, secret sauce, crushing it), no long dashes.
- onScreen is a 3 to 5 word text version for the screen.

Hook patterns from the chosen style, for structure only. Never reuse anyone's wording:
{{patterns}}

Interview notes:
{{notes}}

Answer with only a JSON array: [{"text": "...", "type": "...", "onScreen": "..."}]
