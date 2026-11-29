---
kind: skill
id: roadmap
use when: author a roadmap of transitions from current to target state, with what has to be true at each stage
mode: recommend
version: 1
---
# Roadmap

## Purpose
Author a roadmap of transitions from the current state to the target, where each stage is a state the business can run in, and what has to be true to reach it.

## Method
1. State the current state and the target state; take them from earlier steps (design, capabilities) where given.
2. Cut the path into three to six transition states, each stable and usable, never half a migration.
3. For each stage:
   - what changes (capabilities, systems, process, data, organisation)
   - entry conditions: what has to be true to start it (decisions, funding, dependencies, readiness)
   - exit criteria: how we know it is done
   - value delivered and what can be switched off
   - interim arrangements and the risk they carry (dual running, manual workarounds, temporary interfaces)
4. Show the dependencies between stages and outside the programme.
5. Mark the points of no return and the decisions needed before each.

## Output
- **From and to:** short block
- **Stages:** table: stage | changes | entry conditions | exit criteria | value | interim risk
- **Dependencies:** table: dependency | needed by stage | owner
- **Decision points:** decision | needed before | reversible or not
- **Sequencing logic:** why this order, and the alternative order considered
- **Assumptions:** numbered, each with what would confirm it

## Rules
- Draft from the brief (goal, constraints, current state), earlier turns and loaded domains only. Mark every assumption inline as [A1], [A2] and list them at the end with what would confirm each. If the brief has no goal, ask for it in one line before drafting.
- Every stage is a runnable state, not a project list; a stage that cannot run on its own is merged or split.
- No dates or durations unless the brief gives them; use relative sequence instead.
