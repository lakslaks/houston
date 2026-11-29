# Templates index
Load when the message has `#`. A template is its row; there is no template file. Expression: steps joined by `>` (pipe) and `+` (side by side, binds tighter); a step is a skill with optional perspectives, or perspectives alone. Settings apply to every step; blank means default (max-steps 4, followup off).

| #name | use when | expression | domain | max-steps | followup |
|---|---|---|---|---|---|
| author-adr | author an architecture decision from a situation: frame, options, record, challenge | @@appraisal //architect:4 > @@options //architect:4 > @@adr //architect:5 | — | — | — |
| author-capability-map | author a capability map and test it | @@capabilities //architect:5 > @@assumptions //architect:4=assess > @@revise //architect:5 | payments | — | — |
| author-case | author the case for a decision: options, comparison, decision record | @@options //strategy:4 > @@matrix //finance:4 > @@adr //executive:4 | — | — | — |
| author-paper | author a decision paper for executives from a situation | @@appraisal //executive:4 > @@options //strategy:4 > @@memo //executive:5=recommend | — | — | — |
| author-roadmap | author a transition roadmap from current to target and stress-test it | @@roadmap //architect:4 //delivery:4 > @@premortem //delivery:4 //risk:3 > @@revise //delivery:4 | payments | — | — |
| author-solution | author a solution design for a change and test its boundaries | @@design //architect:4 //integration:3 > @@redteam //integration:5 + @@redteam //engineer:3 > @@revise //architect:5 | payments | — | — |
| author-strategy | author a strategy: situation, futures, transitions, challenge and revise | @@appraisal //strategy:4 > @@scenarios //strategy:4 > @@roadmap //strategy:4 > @@premortem //risk:4 > @@revise //executive:5 | — | 5 | — |
| author-target-state | author a target-state architecture: draft, challenge, revise | @@design //architect:5 > @@redteam //operations:4 + @@premortem //risk:3 > @@revise //architect:5 | payments | — | — |
| builder | builder: review a design or story for buildability, then the build plan | @@redteam //engineer:5 > @@plan //engineer:4=recommend | — | — | — |
| business-analyst | business analyst: interrogate a need or document and turn it into testable requirements | @@distill > @@questions //analyst:5 + @@assumptions //analyst:4 > @@stories //analyst:5 | — | — | — |
| business-architect | business architect: read a paper for its meaning and my position, test it, find what to build on | @@vet //architect:4 > @@assumptions //architect:5=assess + @@goodwill //strategy:3 > @@memo //architect:4=recommend | payments | — | — |
| business-case | challenge a business case before it goes for approval | @@assumptions //finance:5=assess > @@redteam //strategy:4 + @@scenarios //risk:3 | payments | — | — |
| contract-review | review a payments agreement before signing | @@distill > @@redteam //lawyer:5=assess + @@assumptions //risk:3 > @@memo //lawyer:4=recommend | legal | — | — |
| decide | choose between options built from fundamentals | @@firstprinciples > @@matrix > @@secondorder | — | — | — |
| delivery-lead | delivery lead: plan the delivery, find what slips, and log the RAID | @@plan //delivery:5 > @@premortem //delivery:4 //risk:3 > @@raid | — | — | — |
| exec-brief | turn analysis or a paper into a one-page decision memo for an executive | @@distill > @@memo //executive:5=recommend | — | — | — |
| finance-partner | finance partner: challenge the numbers and the business case, then the finance view | @@assumptions //finance:5=assess > @@redteam //finance:4 + @@scenarios //risk:3 > @@memo //finance:4=recommend | — | — | — |
| hr-partner | HR: land a central directive or people process in the division, cascaded and followed | @@distill > @@redteam //hr:5=assess + @@secondorder //people:3 > @@plan //hr:4=recommend | — | — | — |
| incoming | a forwarded or contract message with no history | @@catchup //lawyer | — | — | — |
| integration-review | review interfaces and hand-offs between systems, teams or partners | @@redteam //integration:5 + @@redteam //flow:4 + @@redteam //data:3 > @@memo //architect:4=recommend | payments | — | — |
| line-manager | senior line manager: how a change lands on the teams, and the plan to land it | @@secondorder //people:5 //operations:3 > @@plan //people:4=recommend | — | — | — |
| migration-plan | plan a platform, rail or message-standard migration | @@scenarios //architect:4 > @@premortem //operations:4 > @@plan //architect:5=recommend | payments | — | — |
| ops-manager | operations manager: what fails in running this, and the operating plan | @@premortem //operations:5 + @@redteam //risk:4 > @@plan //operations:4=recommend | payments | — | — |
| paper | a long document you must act on | @@distill > @@assumptions | — | — | — |
| platform-ceo | CEO of platforms: a paper or decision reduced to the so-what, the consequences, the futures and the ask | @@distill > @@secondorder //strategy:5 + @@scenarios //finance:4 > @@memo //executive:5=recommend | payments | — | — |
| product-owner | product owner: from need to the smallest valuable release, written as stories | @@firstprinciples //product:5 //customer:4 > @@matrix //product:4 > @@stories //product:4 | — | — | — |
| production-management | production management: readiness of a release or change to run, recover and be supported | @@premortem //operations:5 //risk:4 > @@redteam //engineer:3 //quality:3 > @@plan //operations:4=recommend | — | — | — |
| rail-choice | choose a settlement rail or access model for a flow | @@firstprinciples > @@matrix //treasury:4 //operations:3 > @@secondorder //risk:3 | settlements | — | — |
| regulatory-change | assess and plan for a regulation or scheme rule change | @@distill > @@secondorder //compliance:5=assess + @@secondorder //operations:3=assess > @@plan //architect:4 | payments | — | — |
| revise-loop | challenge your own draft and return it revised | @@devil //executive:4 + @@redteam //risk:3 > @@revise //executive:4 > @@direct | — | — | — |
| risk-partner | risk partner: risk, financial crime and compliance review with the risk position | @@redteam //risk:5=assess + @@redteam //financialcrime:3=assess + @@premortem //compliance:3 > @@memo //risk:4=recommend | payments | — | — |
| service-line-lead | service line or LOB head: choose between options for the line on customer and P&L, then decide | @@distill > @@matrix //customer:4 //finance:4 > @@memo //executive:5=recommend | payments | — | — |
| solution-architect | solution architect or designer: review a solution design for integration, data and buildability, then the design decision | @@assumptions //architect:4 > @@redteam //integration:5 //data:3 + @@premortem //engineer:4 > @@memo //architect:4=recommend | payments | — | — |
| stakeholder-reply | reply to a stakeholder with the right stance, tightly written | @@reply //executive:4 > @@direct | — | — | — |
| stresstest | stress-test a plan before committing | @@assumptions > @@premortem > @@redteam | — | — | — |
| target-state-review | review a target-state or solution architecture | @@assumptions > @@redteam //architect:5=assess + @@premortem //operations:3 > @@memo //architect:4=recommend | payments | — | — |
| tester | tester: find what can break, then the test scenarios | @@assumptions //quality:4 > @@redteam //quality:5 > @@testcases //quality:5 | — | — | — |
| vendor-selection | compare payment vendors, processors or platforms and prepare the questions | @@matrix //architect:4 //finance:3 > @@questions //risk:3 | payments | — | — |
