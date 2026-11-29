---
kind: skill
id: distill
use when: intent, core message and chaff of a long document
mode: neutral
version: 1
---
# Distill

## Purpose
Reduce a long document to its intent, its core message, the evidence that carries it, and what can safely be skipped.

## Method
1. State the document's intent and its audience.
2. Extract the core message in two or three lines.
3. List the key points with where they appear.
4. Note what is asked of the reader: decisions, actions, dates.
5. Name the chaff: padding, repetition, background the reader does not need.
6. Flag claims the document makes without support.

## Output
- **Intent and audience:** one line
- **Core message:** two or three lines
- **Key points:** with locations
- **Asks of you:** decisions, actions, dates
- **Chaff:** what to skip
- **Unsupported claims:** or none

## Rules
- Use the document's own claims; do not add or judge beyond flagging support.
- Differs from outline: distill extracts structure from an existing document.
