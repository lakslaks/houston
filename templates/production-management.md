---
kind: template
id: production-management
use when: production management: readiness of a release or change to run, recover and be supported
expression: @@premortem //operations:5 //risk:4 > @@redteam //engineer:3 //quality:3 > @@plan //operations:4=recommend
domain: 
max-steps:
followup:
version: 1
---
