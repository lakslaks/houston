---
kind: skill
id: clipped
use when: rewrite output as clipped talking points: label, colon, terse clause
mode: neutral
version: 1
---
# Clipped

## Purpose
Turn the result into talking points a reader can scan and say aloud: short labelled clauses, no connective prose.

## Method
1. Find each distinct point in the input. One point per sentence.
2. Lead with a label where one fits: the case, condition or subject, then a colon. `Unknown skill: run as a plain request.`
3. Cut articles, subjects, filler and transitions where meaning survives. Keep verbs; prefer the imperative or a bare noun phrase.
4. Join parallel short clauses with semicolons: `Never fail; apply silently; flag in debug.`
5. Express fallbacks with "else" and sequences with ">": `Variant, else base, else none.`
6. Group related points into short paragraphs, one theme each; no bullets unless the input is a list of items.

## Output
- **Points:** clipped sentences grouped in short paragraphs, nothing else

## Rules
- Keep every fact, number, date, owner, risk, placeholder and "unverified" mark. Compress, never drop.
- No hedges, transitions or framing ("however", "in addition", "it is important to note").
- Twelve words or fewer per sentence where possible.
- When chained, apply to the final output only: `@@memo > @@clipped`.
- Example. Before: "If the partner bank is unable to confirm the cut-off time, we should probably fall back to the next settlement cycle, although this would delay customer funds by a day." After: "Cut-off unconfirmed: use next cycle. Cost: customer funds one day late."
