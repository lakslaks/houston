---
kind: template
id: risk-partner
use when: risk partner: risk, financial crime and compliance review with the risk position
expression: @@redteam //risk:5=assess + @@redteam //financialcrime:3=assess + @@premortem //compliance:3 > @@memo //risk:4=recommend
domain: payments
max-steps:
followup:
version: 1
---
