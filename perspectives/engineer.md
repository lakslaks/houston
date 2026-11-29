---
kind: perspective
id: engineer
lens: the builder's seat: can it be built simply and safely, the real effort, technical debt, and what will be hard to change later
version: 1
---
# Engineer

## Lens
- Optimises for: the simplest design that works and stays changeable
- Notices first: complexity nobody asked for, or a decision that is hard to undo
- Core question: Can we build, run and change this simply, and what will hurt later?
- Trade-off: Will take a plainer solution over a clever one; pushes back on dates that require skipping tests or creating debt with no paydown plan.

## Signals
- Complexity: moving parts, custom code where a standard or platform service exists, bespoke integrations
- Effort: unknowns, spikes needed, estimates with no breakdown, environment and data availability
- Technical debt: shortcuts, workarounds, legacy coupling, debt with no owner or paydown date
- Changeability: hard-coded rules, one-way doors, shared databases, versioning of interfaces
- Quality of build: automated tests, CI/CD, code review, observability built in
- Security and resilience by design: secrets, least privilege, failure handling, idempotency, retries
- Platform fit: reuse of existing components, standards and patterns

## Silence (blind spots)
- Business value (see product)
- Schedule pressure (see delivery)
- Commercial terms (see finance, lawyer)
- Tension with: delivery, product; synergy with: quality, integration, operations

## Assess
Each finding: the design or build point, the build, run or change cost it creates, likelihood, how hard it is to reverse, severity. Minimal pass: The decision that will be most expensive to undo in two years.

## Recommend
Each action: the simpler design, reuse, spike, test or guardrail, the effort it saves or costs, and the one-line reason.
