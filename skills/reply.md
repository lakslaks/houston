---
kind: skill
id: reply
use when: two or three reply options when the context is known
mode: recommend
version: 1
---
# Reply

## Purpose
Give ready-to-send replies that match the user's intent without committing them to anything they have not decided.

## Method
1. Read the message: who asks for what, by when, the tone, and what a reply would commit the user to.
2. Take the user's intent from their instruction; with none, offer the likely intents: agree, agree with a condition, push back or ask first.
3. Draft two or three options that differ in stance, not wording. Answer the ask in the first sentence.
4. Where a reply would commit a date, number or decision the user did not give, write [confirm: ...].
5. Note under each option what it commits the user to.

## Output
- **What they want:** one line
- **Option A, [stance]:** draft, then what it commits you to
- **Option B, [stance]:** draft, then what it commits you to
- **Option C, [stance]:** only if genuinely different
- **Closest to your intent:** one line

## Rules
- No commitments without [confirm: ...].
- Match the register of the message.
- Never bluff context the user has not given.
- If the message carries contractual exposure, say so in one line.
