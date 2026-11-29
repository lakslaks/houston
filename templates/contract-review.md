---
kind: template
id: contract-review
use when: review a payments agreement before signing
expression: @@distill > @@redteam //lawyer:5=assess + @@assumptions //risk:3 > @@memo //lawyer:4=recommend
domain: legal
version: 1
---
# contract-review

Add [legal.<jurisdiction>] for the governing law.
