---
kind: domain
id: payments.cards
aliases: cards, card payments, card scheme, acquiring, issuing, interchange, chargeback, visa, mastercard, amex
version: 1
---
# Payments: cards

Only differences from payments.

## Adds
### Vocabulary
- Four-party model: cardholder, issuer, merchant, acquirer, with the scheme in the middle. Three-party schemes combine issuer and acquirer.
- Interchange: fee paid by the acquirer to the issuer; scheme fees: paid to the scheme; merchant service charge: what the merchant pays the acquirer.
- Authorisation, clearing and settlement are separate messages and events; settlement is usually deferred and net.
- Chargeback: scheme-governed dispute raised by the issuer; reason codes, time limits and evidence rules come from the scheme.
- Tokenisation, 3-D Secure, PCI DSS scope.

### Positions
- Scheme rules bind participants through contract; treat them as fixed unless the scheme says otherwise.
- Dispute timeframes and liability shifts are scheme- and region-specific (verify).

### Signals
- Who carries chargeback and fraud liability; liability shift conditions.
- Authorisation versus capture timing; partial and incremental authorisations; refunds versus reversals.
- PCI scope creep from storing or passing card data.

## Overrides
- Positions, cost stack → card cost stack is interchange + scheme fees + acquirer margin; regulated interchange caps exist in some regions (verify).
