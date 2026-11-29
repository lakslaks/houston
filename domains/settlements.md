---
kind: domain
id: settlements
axis: rail
aliases: settlement, settlements, clearing, rail, payment rail, payment system
version: 1
---
# Settlements (base)

Context that holds across settlement rails. Variants (settlements.rtgs, settlements.ach, settlements.fast) add to or override this.

## Tailor (edit first)
- Rails we use, directly or via a sponsor: [list]
- Our access model: [direct participant | indirect via sponsor bank | via PSP]
- Settlement accounts and currencies: [list]

## Vocabulary
- Gross settlement: each payment settled individually. Net settlement: obligations offset and settled as a net position at set times.
- Real-time versus deferred: when the settlement asset actually moves.
- Settlement asset: central bank money or commercial bank money.
- Finality: the point the system defines as irrevocable and unconditional.
- Direct versus indirect participation; sponsor or settlement bank.
- Cut-off, settlement cycle, operating hours, business-day calendar.
- Prefunding, collateral, intraday liquidity, settlement limits.

## Positions
- Every rail trades speed, cost, liquidity need and risk; no rail wins on all four.
- Gross real-time settlement removes settlement risk and needs more liquidity; deferred net settlement saves liquidity and leaves exposure until settlement.
- Finality rules decide when a payment can be relied on and when funds can be released.
- Indirect participants inherit the sponsor's cut-offs, availability and limits.

## Signals
- Where funds sit between payer debit and payee credit, and who is exposed.
- Cut-offs versus customer promises; weekend and holiday behaviour.
- Liquidity at peak; failure of a participant or the rail itself; contingency route.
- Message standard on the rail and data truncation at boundaries.

## Not covered here
- Rail-specific limits, hours, cycles and fees: from variants or the user, never from memory.
