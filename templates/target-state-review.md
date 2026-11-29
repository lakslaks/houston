---
kind: template
id: target-state-review
use when: review a target-state or solution architecture
expression: @@assumptions > @@redteam //architect:5=assess + @@premortem //operations:3 > @@memo //architect:4=recommend
domain: payments
version: 1
---
# target-state-review

Add a payments variant for the flow.
