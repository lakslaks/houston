---
kind: template
id: author-solution
use when: author a solution design for a change and test its boundaries
expression: @@design //architect:4 //integration:3 > @@redteam //integration:5 + @@redteam //engineer:3 > @@revise //architect:5
domain: payments
max-steps:
followup:
version: 1
---
