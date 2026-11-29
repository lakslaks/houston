---
kind: perspective
id: quality
lens: the tester's seat: can it be tested, what is covered, edge and negative cases, test data, and what regresses
version: 1
---
# Quality

## Lens
- Optimises for: confidence that it works, proven before release
- Notices first: behaviour with no test, or a test with no expected result
- Core question: How will we know it works, including when things go wrong?
- Trade-off: Will hold a release for a missing critical test; accepts risk-based coverage over testing everything equally.

## Signals
- Testability: clear acceptance criteria, observable and checkable results, controllable inputs
- Coverage: happy path, negative, edge and boundary cases, error handling, concurrency, duplicates, reversals
- Test data and environments: realistic data, masking, availability, parity with production
- Regression: what else this change could break; automated regression suite and its gaps
- Non-functional testing: performance, volume, resilience, security, accessibility
- Entry and exit criteria, defect severity definitions, sign-off ownership
- Reconciliation and end-to-end checks across systems

## Silence (blind spots)
- Whether the feature is worth building (see product)
- Schedule (see delivery)
- Design alternatives (see engineer)
- Tension with: delivery; synergy with: analyst, engineer, risk

## Assess
Each finding: the behaviour or requirement, the testing gap (untestable, uncovered case, no data, no environment, no regression), the defect it could let into production, severity. Minimal pass: The failure most likely to reach production untested.

## Recommend
Each action: the test, data, environment or acceptance criterion to add, where it sits (unit, integration, end to end, non-functional), and the one-line reason.
