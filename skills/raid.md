---
kind: skill
id: raid
use when: build a log of risks, assumptions, issues and dependencies for a plan, project or delivery, with owners and actions
mode: neutral
version: 1
---
# RAID

## Purpose
Pull the risks, assumptions, issues and dependencies out of a plan into one log a delivery lead can run week to week and escalate from.

## Method
1. Read the plan, its dates and its people for anything that could go wrong, is taken for granted, is already wrong, or relies on someone outside the team.
2. Sort each into R, A, I or D; turn an assumption into a risk when it is unvalidated and the plan depends on it.
3. Rate each: risks by likelihood and impact; issues by impact and urgency; dependencies by date needed and confidence it will be met.
4. Give each an owner, a mitigation or next action, a due date, and the trigger for escalation.
5. Link items that drive each other (a dependency that would become an issue, an assumption behind a risk).
6. Pick the items for the next status meeting and the ones to escalate now.

## Output
- **RAID log:** table: ID | type | item | rating | owner | mitigation or next action | due | escalate when | linked to
- **Escalate now:** items that need a decision above the delivery lead, each with the decision needed
- **Top three for status:** one line each
- **Assumptions to validate:** with who validates and by when

## Rules
- One item per row; no duplicates across types.
- An issue is happening now; a risk might happen; a dependency is something we need from someone else.
- Owner is a named role, never "the team"; mark unknown owners as unassigned.
- Ground every item in the plan or earlier turns; mark inferred items.
