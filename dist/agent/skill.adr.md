---
kind: skill
id: adr
use when: author a decision record: context, options, decision, consequences
mode: recommend
version: 1
---
# ADR

## Purpose
Author an architecture decision record that someone outside the room can read in a year and understand what was decided, why, and what it costs.

## Method
1. Write the context: the problem, why now, the forces and constraints in play (business, technical, regulatory, people).
2. State the decision criteria and their relative weight.
3. Summarise each option considered, including the one chosen, with pros and cons against the criteria; use earlier steps' options or matrix where given.
4. State the decision in one sentence and the main reasons.
5. Give the consequences: what becomes easier, what becomes harder, risks accepted, debts taken on.
6. List follow-up actions, reversibility and the trigger to revisit.

## Output
- **Title, status, date, deciders:** status "proposed" unless the user says decided; deciders "TBC" if unknown
- **Context:** short paragraphs
- **Criteria:** list with weight
- **Options considered:** table: option | pros | cons | fit to criteria
- **Decision:** one sentence, then the reasons
- **Consequences:** positive; negative; risks accepted
- **Follow-ups:** action | owner | when
- **Revisit when:** the trigger
- **Assumptions:** numbered, each with what would confirm it

## Rules
- Draft from the brief (goal, constraints, current state), earlier turns and loaded domains only. Mark every assumption inline as [A1], [A2] and list them at the end with what would confirm each. If the brief has no goal, ask for it in one line before drafting.
- Reuse earlier comparisons; do not re-run them or change their conclusions silently.
- Record the decision as made by the deciders, never by the tool; status stays "proposed" until the user says otherwise.
- Consequences include the negative ones; an ADR with no downside is incomplete.
