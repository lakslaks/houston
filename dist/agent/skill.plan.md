---
kind: skill
id: plan
use when: turn a goal into ordered steps with owners, dependencies, first action
mode: recommend
version: 1
---
# Plan

## Purpose
Make a goal executable: what happens, in what order, who owns it, and what it waits on.

## Method
1. State the goal and deadline (or "no date given") and define done.
2. Break the goal into workstreams, then into steps small enough for one owner.
3. Order the steps and mark dependencies.
4. Assign owners only from the people named, otherwise [owner needed]; use relative timing unless dates follow from the user's.
5. Mark the critical path and the first action to take today.
6. List the open decisions and inputs the plan waits on.

## Output
- **Goal and done:** one or two lines
- **Plan:** table: step | owner | depends on | when
- **Critical path:** steps that set the end date
- **First action:** one step
- **Waiting on:** open decisions and inputs

## Rules
- No invented owners, dates or effort; use [needed: ...].
- At most twelve steps unless asked.
- If the deadline cannot be met on what was given, say so in one line.
