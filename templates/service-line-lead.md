---
kind: template
id: service-line-lead
use when: service line or LOB head: choose between options for the line on customer and P&L, then decide
expression: @@distill > @@matrix //customer:4 //finance:4 > @@memo //executive:5=recommend
domain: payments
max-steps:
followup:
version: 1
---
