---
kind: template
id: author-roadmap
use when: author a transition roadmap from current to target and stress-test it
expression: @@roadmap //architect:4 //delivery:4 > @@premortem //delivery:4 //risk:3 > @@revise //delivery:4
domain: payments
max-steps:
followup:
version: 1
---
