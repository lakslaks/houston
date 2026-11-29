---
kind: template
id: solution-architect
use when: solution architect or designer: review a solution design for integration, data and buildability, then the design decision
expression: @@assumptions //architect:4 > @@redteam //integration:5 //data:3 + @@premortem //engineer:4 > @@memo //architect:4=recommend
domain: payments
max-steps:
followup:
version: 1
---
