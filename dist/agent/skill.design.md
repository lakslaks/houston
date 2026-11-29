---
kind: skill
id: design
use when: author a target state for an initiative, section by section: capabilities, process, applications, data, integration, operations and controls
mode: recommend
version: 1
---
# Design

## Purpose
Author a target state for an initiative from the brief, section by section, complete enough to review, challenge and revise.

## Method
1. State the goal, the outcomes it must deliver, the scope boundary and what is explicitly out of scope.
2. Take the current state from the brief; where it is missing, say so and assume the minimum.
3. Draft each section against the loaded domain as reference:
   - Capabilities: what the business must be able to do; new, changed, retired
   - Process and flow: end-to-end steps, owners, hand-offs
   - Applications: components and their responsibilities; build, buy, reuse
   - Data: key entities, sources of truth, ownership, retention
   - Integration: interfaces, standards, sync or async, who owns each boundary
   - Operations and controls: run model, monitoring, resilience, controls and evidence
   - Non-functionals: volume, latency, availability, recovery, security
4. For each section state what changes from today and why.
5. Pick the design decisions that most shape the target; give the alternatives considered.
6. Note the principles the design follows and where it bends one.

## Output
- **Goal, outcomes and scope:** short block; in scope and out of scope
- **Target state:** one section each, as above; each with "changes from today"
- **Key decisions:** table: decision | chosen | alternatives | why
- **Principles:** list, with any exceptions
- **Open questions:** what the brief leaves undecided
- **Assumptions:** numbered, each with what would confirm it

## Rules
- Draft from the brief (goal, constraints, current state), earlier turns and loaded domains only. Mark every assumption inline as [A1], [A2] and list them at the end with what would confirm each. If the brief has no goal, ask for it in one line before drafting.
- Use loaded domain positions and signals as the reference architecture for each section; mark sections the brief gives nothing for as "not in brief" rather than inventing them.
- Write the target, not a critique of it; challenge belongs to later steps.
- Name owners and boundaries; a component with no owner is an open question.
