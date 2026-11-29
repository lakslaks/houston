---
kind: domain
id: settlements.rtgs
aliases: rtgs, real-time gross settlement, high value, high-value payments, wholesale, chaps, fedwire, target2, t2, meps+, rbi rtgs
version: 1
---
# Settlements: RTGS

Only differences from settlements.

## Adds
### Vocabulary
- Real-time gross settlement: each payment settles individually and immediately in central bank money, during operating hours.
- Liquidity-saving mechanisms: queues and offsetting algorithms some RTGS systems use (verify per system).
- Intraday credit and collateral from the central bank.

### Positions
- Settlement is final on settlement in the RTGS; no settlement risk between participants for settled payments.
- High liquidity need: participants must fund each payment gross; queues build when liquidity is short.
- Used for high-value, time-critical and interbank payments, and often to settle other systems' net positions.
- Operating hours and cut-offs are system-specific and change over time (verify).

### Signals
- Intraday liquidity planning and throughput at peak.
- Gridlock and queue management; payment prioritisation.
- Migration to ISO 20022 and data mapping at the boundary (verify status per system).

## Overrides
- Positions, deferred net settlement trade-off → not applicable: RTGS is gross and real-time by design.
