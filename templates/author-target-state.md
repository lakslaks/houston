---
kind: template
id: author-target-state
use when: author a target-state architecture: draft, challenge, revise
expression: @@design //architect:5 > @@redteam //operations:4 + @@premortem //risk:3 > @@revise //architect:5
domain: payments
max-steps:
followup:
version: 1
---
