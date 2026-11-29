---
kind: domain
id: payments.xb
aliases: cross-border, cross border, international payments, correspondent banking, swift, remittance, fx payments, nostro, vostro
version: 1
---
# Payments: cross-border

Only differences from payments.

## Adds
### Vocabulary
- Correspondent banking: payments routed through banks holding accounts with each other; nostro (our account with them), vostro (their account with us).
- Serial versus cover method; intermediary banks; charges options OUR, SHA, BEN.
- SWIFT messaging; MT legacy and ISO 20022 MX formats; payment tracking (e.g. gpi).
- FX conversion: who converts, when, at what rate and margin.
- Alternatives: local rails via in-country partners, payment networks, prefunded payout models.

### Positions
- Each intermediary adds time, cost, data truncation risk and a sanctions screening point.
- Sanctions screening applies at every hop; a hit stops the payment regardless of commercial urgency.
- Cut-offs and holidays in both currencies' centres set the earliest settlement.

### Signals
- Structured versus unstructured party and address data across the chain.
- Fee transparency to the end customer; FX margin disclosure (verify per jurisdiction).
- Prefunding and nostro liquidity; trapped cash; returns and their FX loss.

## Overrides
- Positions, cost stack → add intermediary fees, FX margin and nostro funding cost.
