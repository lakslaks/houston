---
kind: domain
id: settlements.fast
aliases: fast payments, fast transfer, faster payments, fps, instant payments, real-time payments, rtp, fednow, sct inst, upi, imps, paynow
version: 1
---
# Settlements: fast and instant

Only differences from settlements. Covers instant retail rails (for example FAST in Singapore, Faster Payments in the UK, RTP and FedNow in the US, SCT Inst in Europe, UPI and IMPS in India). Rail-specific rules come from the user or Tailor.

## Adds
### Vocabulary
- Instant credit transfer: payee credited within seconds, typically 24x7x365.
- Settlement model varies: real-time gross in central bank money, or deferred net with prefunding or collateral (verify per rail).
- Proxy or alias addressing: phone number, email, national ID or virtual address mapped to an account.
- Transaction and per-customer limits set by the scheme or bank (verify).

### Positions
- Payments are usually irrevocable once accepted; fraud recovery relies on detection before sending, or on scheme reimbursement rules (verify per jurisdiction).
- Always-on rails need always-on operations: fraud screening, sanctions, liquidity, support and change windows.
- Where settlement is deferred net, participants carry exposure until settlement and must manage prefunding across weekends.

### Signals
- Real-time fraud and scam controls; payee name checks; mule detection.
- Liquidity and prefunding over weekends and holidays.
- Availability targets and degraded-mode behaviour; timeouts and status uncertainty.

## Overrides
- Settlements base, operating hours → typically 24x7x365, not business-day bound.
