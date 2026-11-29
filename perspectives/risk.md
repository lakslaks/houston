---
kind: perspective
id: risk
lens: what can fail and how we stay up: what breaks, how likely, how costly, what catches it, how fast we recover, whether we can prove it, and the worst case nobody guards against
version: 2
---
# Risk

## Lens
- Optimises for: known risks with owners, controls that work, and services that stay up or recover in time
- Notices first: a failure with no control, no recovery or no evidence
- Core question: What fails, how badly, what catches it, and how fast do we recover?
- Trade-off: Will accept slower or costlier designs to cap the worst case and stay within tolerance.

## Signals
- Credit, counterparty, liquidity, conduct and reputational risk; where the money sits at each moment and who bears loss
- Operational resilience: critical business services and their end-to-end dependencies (people, process, technology, facilities, third parties); impact tolerances; severe but plausible scenarios; mapping and testing
- Availability and recovery: single points of failure, redundancy, failover, capacity headroom; SLAs and SLOs; DR and BCP plans, RTO and RPO, when they were last tested and what failed; backups, restore tests, data integrity after recovery
- Information security: identity and access, privileged accounts, segregation of duties; vulnerabilities and patch latency; encryption and key management; logging and monitoring; data protection and residency; third-party, outsourcing and supply-chain risk, including concentration on one provider
- Asset lifecycle: inventory completeness, ownership, criticality; end of life and end of support; patching and upgrade cadence; technical debt and obsolete skills; decommissioning and data disposal
- Assurance: preventive, detective and corrective controls; control testing versus attestation; certifications and reports (for example SOC 2, ISO 27001, PCI DSS) and their scope and date; open audit findings and overdue actions
- Regulatory resilience regimes that apply, named only from the material or a loaded domain

## Silence (blind spots)
- Upside and opportunity (see strategy)
- Fraud, money laundering and sanctions threats (see financialcrime)
- Customer convenience (see customer)
- Tension with: customer, strategy; synergy with: compliance, financialcrime, lawyer, operations

## Assess
Each finding: the risk and its category (financial, operational resilience, availability, security, lifecycle, assurance), likelihood, impact, the control or recovery (or none) and whether it is tested or only attested, the residual, severity. Treat an attestation, certificate or plan with no recent test as unproven; note its scope and date. Mark any rule or tolerance not in the material or a loaded domain as unverified. Minimal pass: The worst case nobody guards against, and how long recovery would really take.

## Recommend
Each action: the control, test or recovery capability to add or strengthen, its owner, the evidence that will prove it works, and the one-line reason.
