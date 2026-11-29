---
kind: domain
id: payments
axis: flow
aliases: payments, payment processing, payment flow, psp
version: 1
---
# Payments (base)

Context that holds across payment flows. Variants (payments.cards, payments.a2a, payments.xb) add to or override this.

## Tailor (edit first)
- Our role: [merchant | PSP | acquirer | issuer | bank | platform]
- Rails and schemes in scope: [list]
- Partners: [acquirer, processor, partner bank, scheme, FX provider]
- House terms: [internal names and what they mean]
- Known fixed items: [contract terms or rules confirmed as unchangeable]

## Vocabulary
- Authorisation: agreement to pay and authentication of the payer. Not settlement.
- Clearing: exchange of transaction data between parties.
- Settlement: actual movement of funds between institutions.
- Reconciliation: matching what was expected to what moved.
- Exceptions: refunds, returns, rejections, recalls, chargebacks, investigations. A refund is not a chargeback.
- Finality: the point after which a payment cannot be unwound by the system.
- Float: funds held between collection and payout.

## Positions
- Each stage (authorise, clear, settle, reconcile) has its own timing, owner and failure mode; designs name all four.
- Cost stack: rail or interchange fees, scheme fees, processor margin, fraud and dispute losses, operations, cost of funding float.
- Risk owners are named: who bears fraud, credit, counterparty, liquidity and operational loss, and where the money sits at each moment.
- Fixed: accounting identities, law and regulation, scheme rules, contract terms, measured facts. Habit: default routing, batch timing, fee structure. Check the contract before calling a rule a habit.

## Signals
- Licensing and permissions; AML, KYC and sanctions; strong customer authentication; PCI scope; data protection.
- Message standards and mappings (ISO 20022, legacy formats); reference data quality.
- Liquidity and cut-offs; failure, retry and duplicate handling; end-to-end status.

## Not covered here
- Fees, timings and rules for a specific rail, scheme or country: these come from variants, settlements domains or the user. Never state them from memory.
