---
kind: domain
id: settlements.ach
aliases: ach, automated clearing house, batch payments, bulk payments, bacs, nacha, giro, sepa credit transfer, nach, deferred net settlement
version: 1
---
# Settlements: ACH

Only differences from settlements.

## Adds
### Vocabulary
- Automated clearing house: batch clearing of low-value credits and debits, settled on a deferred net basis in cycles.
- Files, batches, cycles, settlement date versus processing date.
- Returns and their reason codes and windows; prenotes; same-day options where offered.

### Positions
- Low cost per item and low liquidity need; payments are not final until the cycle settles, and some can be returned after that within scheme windows (verify).
- Suited to payroll, bills, bulk payouts and collections, not urgent payments.
- Cycle times, return windows and same-day availability are scheme-specific (verify).

### Signals
- Exposure between crediting customers and cycle settlement.
- Return and reversal handling; debit authorisation and dispute evidence.
- File format, validation failures and duplicate submission.

## Overrides
- Vocabulary, finality → in ACH, settlement finality for the cycle can coexist with item-level return rights; treat both.
