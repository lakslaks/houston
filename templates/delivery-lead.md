---
kind: template
id: delivery-lead
use when: delivery lead: plan the delivery, find what slips, and log the RAID
expression: @@plan //delivery:5 > @@premortem //delivery:4 //risk:3 > @@raid
domain: 
max-steps:
followup:
version: 1
---
