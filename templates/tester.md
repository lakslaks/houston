---
kind: template
id: tester
use when: tester: find what can break, then the test scenarios
expression: @@assumptions //quality:4 > @@redteam //quality:5 > @@testcases //quality:5
domain: 
max-steps:
followup:
version: 1
---
