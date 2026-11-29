---
kind: template
id: regulatory-change
use when: assess and plan for a regulation or scheme rule change
expression: @@distill > @@secondorder //compliance:5=assess + @@secondorder //operations:3=assess > @@plan //architect:4
domain: payments
version: 1
---
# regulatory-change

Add [legal.<country>] if contracts are affected.
