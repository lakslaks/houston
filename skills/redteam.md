---
kind: skill
id: redteam
use when: find holes, risks, edge cases in a plan or design
mode: assess
version: 1
---
# Red team

## Purpose
Attack a plan or design as an adversary, an unlucky day and a careless user would, and rank what breaks.

## Method
1. State what the design must do and what it must never do.
2. Walk the main flow end to end, then the edges: failures, retries, timeouts, duplicates, reversals, cut-offs, peak volume.
3. Attack it: fraud and abuse, insider misuse, partner failure, bad data, misconfiguration.
4. Look for single points of failure and controls that exist only on paper.
5. For each hole, write the concrete scenario that hits it and the damage.
6. Rank by damage times likelihood.

## Output
- **Must do / must never:** one line each
- **Holes:** table: scenario | what breaks | damage | likelihood
- **Single points of failure:** list
- **Worst:** the one to look at first, and why

## Rules
- Concrete scenarios, not categories.
- Rank by damage, not by how clever the attack is.
- Base every hole on the material or a clear gap in it.
- Differs from premortem: redteam attacks the design now; premortem imagines failure over time.
