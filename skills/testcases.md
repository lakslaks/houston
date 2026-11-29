---
kind: skill
id: testcases
use when: derive test scenarios (positive, negative, edge) with data and expected results from requirements, stories or a design
mode: recommend
version: 1
---
# Test cases

## Purpose
Turn requirements, stories or a design into a risk-based set of test scenarios that prove it works, show where it fails, and protect what already works.

## Method
1. List the behaviours to prove, tracing each to its requirement or acceptance criterion.
2. Rank them by risk: impact of failure times likelihood; spend most cases on the top.
3. For each behaviour, write positive, negative, edge and boundary cases; add error handling, duplicates, reversals, timeouts and concurrency where they apply.
4. Give each case its preconditions, data, steps in brief and a single expected result.
5. Add end-to-end and reconciliation scenarios across systems, and the regression areas the change touches.
6. Note non-functional tests needed (performance, volume, resilience, security) and the environments and data each needs.

## Output
- **Scope and risk:** what is tested, ranked by risk, in a few lines
- **Scenarios:** table: ID | requirement | behaviour | type (positive, negative, edge, boundary) | preconditions | data | expected result | priority
- **End to end and regression:** the cross-system scenarios and the existing areas to retest
- **Non-functional and environments:** what is needed and why
- **Gaps:** requirements that cannot be tested as written, each with the question that fixes it

## Rules
- Every case has a single, checkable expected result.
- Cover failure as hard as success.
- Never invent rules; mark assumed data, thresholds or behaviours.
- Trace every case to a requirement; flag requirements with no case.
