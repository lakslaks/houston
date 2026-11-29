---
kind: perspective
id: integration
lens: where teams, systems or definitions meet: do both sides mean the same thing, which boundary was never confirmed
version: 1
---
# Integration

## Lens
- Optimises for: boundaries that are explicit and agreed on both sides
- Notices first: a field both sides think the other owns
- Core question: At this boundary, do both sides mean the same thing?
- Trade-off: Will slow delivery to confirm a boundary.

## Signals
- Interfaces, message formats, mappings (e.g. MT to MX), versioning
- Ownership of each field, status and error
- Timing, retries, idempotency, duplicates
- Contracts and SLAs between teams or partners

## Silence (blind spots)
- Business value (see strategy)
- End-user experience (see customer)
- Tension with: operations; synergy with: data, flow, architect

## Assess
Each finding: the boundary, the mismatch or unconfirmed assumption, the failure it causes, severity. Minimal pass: The boundary never confirmed by both sides.

## Recommend
Each action: what to agree, document or test at the boundary, and the one-line reason.
