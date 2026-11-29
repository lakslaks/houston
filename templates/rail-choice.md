---
kind: template
id: rail-choice
use when: choose a settlement rail or access model for a flow
expression: @@firstprinciples > @@matrix //treasury:4 //operations:3 > @@secondorder //risk:3
domain: settlements
version: 1
---
# rail-choice

Add [settlements.rtgs, settlements.fast] to compare rails; variants stay separate.
