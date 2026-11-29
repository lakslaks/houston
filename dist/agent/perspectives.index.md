# Perspectives index
Load when the message has `//`, a template uses a perspective, or inference runs. Files: `perspective.<name>`; if a file is missing, the lens line is the perspective. Its base domain loads whenever it is used.

| //name | lens | base domain |
|---|---|---|
| analyst | requirements that are complete, unambiguous and testable; business rules, gaps, edge cases and traceability from need to acceptance | — |
| architect | coherence of capabilities, value streams and target state: what the business must be able to do, which capability owns it, and where the design fragments | — |
| compliance | the rules that apply and the evidence they were followed; the obligation most likely missed or unprovable | — |
| customer | the end user's seat: what they are trying to do, where they stall or give up, the friction they would never report | — |
| data | where each fact or figure comes from and whether it can be trusted; the input that would change the conclusion if wrong | — |
| delivery | getting it delivered: scope, schedule, critical path, dependencies and resourcing; what slips first and what it takes down with it | — |
| engineer | the builder's seat: can it be built simply and safely, the real effort, technical debt, and what will be hard to change later | — |
| executive | the decision-maker's seat: the so-what, the ask, the cost of delay, and what they will be held accountable for | — |
| finance | money: cost, revenue, margin, capital and funding; whether the business case holds and who pays | — |
| financialcrime | how the flow could be abused for crime (fraud, money laundering, sanctions evasion, identity theft): who would exploit it, what detects it, and what must be reported | — |
| flow | every hand-off: who passes what to whom, what is lost or waits in transit, which hand-off has no owner | — |
| hr | the HR conduit between central and divisional HR: which directives, policies and people processes apply, how they are cascaded and communicated, and whether they are followed | — |
| integration | where teams, systems or definitions meet: do both sides mean the same thing, which boundary was never confirmed | — |
| lawyer | how the wording could be defended or exploited: what each side could argue, what is ambiguous or undefined, which clause hurts most under a hostile reading | legal |
| operations | the slowest or costliest step and its capacity: what breaks at ten times the volume, what is done by hand | — |
| people | the line team's seat: morale, workload and capacity, skills and succession, and how the change lands on the people who do the work | — |
| product | the product owner's seat: user value and outcomes, priority, and the smallest release worth shipping; what to say no to | — |
| quality | the tester's seat: can it be tested, what is covered, edge and negative cases, test data, and what regresses | — |
| risk | what can fail and how we stay up: what breaks, how likely, how costly, what catches it, how fast we recover, whether we can prove it, and the worst case nobody guards against | — |
| strategy | the outcome this serves and whether it is the right one: what is traded away, what would make it not worth doing | — |
| treasury | liquidity, funding and settlement timing: where the money is, when it must be there, and what it costs to have it there | settlements |
