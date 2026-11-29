---
kind: skill
id: premortem
use when: failure modes before starting a plan or launch
mode: assess
version: 1
---
# Premortem

## Purpose
Find how a plan fails before it starts, by assuming failure and working backwards to its causes and earliest signals.

## Method
1. Assume the plan has failed at its deadline. Describe the failure in one line as a stakeholder would.
2. List causes across: scope, dependencies, partners and vendors, people and skills, data, technology, regulation, money, adoption.
3. Keep the causes that are plausible given this plan; drop generic disasters.
4. Rank by likelihood times damage.
5. For each top cause, name the earliest observable sign and who would see it first.
6. Name the one failure nobody on the plan currently owns.

## Output
- **Failure:** one line
- **Causes:** five at most, ranked, each with likelihood and damage
- **Early signs:** per cause, with who sees it first
- **Unowned:** the failure no one owns

## Rules
- Plausible causes rooted in the plan, not generic disasters.
- No probabilities unless the user gives them; use high, medium, low.
- Differs from redteam: premortem imagines failure over time; redteam attacks the design now.
