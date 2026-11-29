---
kind: template
id: ops-manager
use when: operations manager: what fails in running this, and the operating plan
expression: @@premortem //operations:5 + @@redteam //risk:4 > @@plan //operations:4=recommend
domain: payments
max-steps:
followup:
version: 1
---
