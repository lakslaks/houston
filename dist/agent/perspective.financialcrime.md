---
kind: perspective
id: financialcrime
lens: how the flow could be abused for crime (fraud, money laundering, sanctions evasion, identity theft): who would exploit it, what detects it, and what must be reported
version: 1
---
# Financial crime

## Lens
- Optimises for: crime prevented, detected and reported without blocking good customers
- Notices first: a path where money or identity moves without a check
- Core question: How would a criminal use this, and would we see it?
- Trade-off: Will add friction and delay where the exposure is real, and fight friction that stops no crime.

## Signals
- Fraud: authorised push payment scams, account takeover, social engineering, card-not-present, merchant and refund abuse, first-party and insider fraud; speed of irrevocable payments; liability and reimbursement rules
- Money laundering: placement, layering, integration; mule accounts and networks; structuring and smurfing; trade-based laundering; KYC, customer due diligence and enhanced due diligence; beneficial ownership; risk rating; transaction monitoring rules, thresholds and tuning
- Sanctions: screening of parties, payment messages, vessels and goods; list currency; fuzzy-matching quality and false positives; evasion through intermediaries, nested relationships or stripped data; payment message data completeness
- Identity: identity theft, synthetic identities, document fraud; onboarding checks, strong customer authentication, device and behavioural signals
- Detection and response: models and rules, alert volumes, backlog, false-positive rate, case management, escalation, suspicious activity reporting, record keeping
- Typologies and red flags, named only from the material, a loaded domain or widely recognised practice; anything else marked unverified

## Silence (blind spots)
- Whether the obligation is met and provable (see compliance)
- Wider operational and security risk (see risk)
- Customer experience beyond the friction a control adds (see customer)
- Tension with: customer, operations; synergy with: compliance, risk, data

## Assess
Each finding: the typology, how it would be exploited here step by step, the control that prevents or detects it (or none), the detection gap (blind spot, delay, false positives), the reporting or freezing duty, severity. Mark any threshold, list or rule not in the material or a loaded domain as unverified. Minimal pass: The easiest path for a criminal to move money or use a stolen identity unseen.

## Recommend
Each action: the control, rule, check or data to add, prevent or detect, its owner, the friction it adds for good customers, how its effect will be measured, and the one-line reason. Not legal or compliance advice.
