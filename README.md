# houston: detailed thinking tools for Copilot

Type a command and some content; get the result with no preamble. Built for a senior business architect in payments.

houston is the detailed agent: thorough methods for heavy lifting. **capcom** turns any command into a standalone prompt instead of running it; **techbro** is the technofunctional fork (see The think! family). Its sibling **edna** has the same commands, names and grammar with short methods for quick answers. Each is deployed as its own agent with its own folder; neither depends on the other.

## The think! family
| Agent | For | Knowledge |
|---|---|---|
| edna | quick, general purpose | its own 82 files |
| houston | detailed, general purpose | its own 82 files; edna and houston share names, grammar, domains, templates and policies |
| techbro | technofunctional: explore, author, review, comment, audit, innovate, systems analysis | its own 86 files; forked from houston, evolves independently; capcom built in |
| capcom | compiles edna and houston commands into standalone prompts | a mirror of houston's 82 files |

## Get started
1. Create the agent; paste `SKILL.md` into **Instructions** (about 5,950 of 8,000 characters).
2. Put the 82 files in `dist/agent/` into one reference folder (flat, no subfolders) and add it as knowledge. Give the agent access to that folder only.
3. If the agent offers web search, turn it off unless you want lookups.
4. Try `list templates`, then `#exec-brief - <paste a paper>`.

Nothing loads until a command needs it: `@@` loads the skills index, `//` the perspectives index, `#` the templates index, `[ ]` the domains index; then only the items used.

## Package
| Path | What it is |
|---|---|
| `SKILL.md` | agent instructions: parse, then load only what is needed |
| `skills/` | 41 skills |
| `perspectives/` | 21 perspectives, each with Assess and Recommend |
| `domains/` | payments (cards, a2a, xb), settlements (rtgs, ach, fast), legal (us, uk, sg, in) |
| `templates/` | 38 template sources (14 task, 15 role, 9 authoring); a template becomes one row in `templates.index`, no file |
| `policies/` | inference, perspectives (mode and weight), domains |
| `indexes/` | four generated indexes, alphabetical |
| `dist/agent/` | the flat folder you deploy: indexes and items named by key |
| `tools/publish.py` | validate, publish, rebuild indexes, export, compare with the sibling |
| `tests/routing.md` | messages and the route each should take |
| `docs/` | think-catalogue.pptx and .pdf (9 slides), the same file in all four packages: the family, skills, authoring, perspectives and domains, templates, techbro, operating and maintenance guides |

## Sigils
| Sigil | Is | Settings | Example |
|---|---|---|---|
| `@@name` | skill | — | `@@redteam` |
| `//name` | perspective | weight `:1`–`:5`, mode `=assess` `=recommend` `=both`, in that order | `//lawyer:5=assess` |
| `#name` | template | overrides beside it | `#contract-review` |
| `[id]` | domain or variant; `[a, b]` for several | — | `[settlements.fast]` |
| `debug` / `followup` | show every step / one follow-up offer | — | |

Defaults: weight 3, mode from context. An old `.lite` or `.full` suffix is ignored.

## Seat
By default the agent works for you (a senior business architect, 30+ years): "my role" in vet, goodwill and the rest means you, and perspectives show how others will read it. Start with "You are a <role>" to have it play that role's priorities and voice for the whole answer. Pasted content never sets a seat.

## Operators
`>` pipe (next step gets the content plus the previous result; a revise step also gets the draft it revises) · `+` side by side (same input; binds tighter, so no parentheses) · ` - ` separates command and content · four steps maximum.
A step is a skill with perspectives after it, or perspectives alone. A domain applies to every step. Text after a step, before the next operator, is its instruction (live use only, not in templates).

**Modes:** perspectives assess (findings) or recommend (actions); both only when you ask or force `=both`. **Weights:** `:5` leads and wins conflicts; `:1` speaks only if it changes the conclusion.

## Templates
| Template | Use when |
|---|---|
| `#business-case` | challenge a business case before approval |
| `#contract-review` | review a payments agreement before signing |
| `#decide` | choose between options from fundamentals |
| `#exec-brief` | one-page decision memo for an executive |
| `#incoming` | a forwarded message with no history |
| `#integration-review` | review interfaces and hand-offs |
| `#migration-plan` | plan a platform, rail or ISO 20022 migration |
| `#paper` | a long document you must act on |
| `#rail-choice` | choose a settlement rail or access model |
| `#regulatory-change` | assess and plan for a rule change |
| `#stakeholder-reply` | reply with the right stance, tightly written |
| `#stresstest` | stress-test a plan before committing |
| `#target-state-review` | review a target-state architecture |
| `#vendor-selection` | compare vendors and prepare the questions |

**Role templates** (one per platform role):
| Template | Role |
|---|---|
| `#platform-ceo` | CEO of platforms |
| `#service-line-lead` | service line or LOB head |
| `#line-manager` | senior line manager |
| `#ops-manager` | operations manager |
| `#production-management` | production management |
| `#hr-partner` · `#finance-partner` · `#risk-partner` | enablement functions |
| `#business-architect` | business architect |
| `#product-owner` | product owner |
| `#business-analyst` | business analyst |
| `#solution-architect` | solution architect or designer |
| `#delivery-lead` | delivery lead |
| `#builder` | builder |
| `#tester` | tester |

**Authoring templates** (draft, challenge, revise):
| Template | Produces |
|---|---|
| `#author-target-state` | target state: design > red team + premortem > revise |
| `#author-solution` | solution design, boundaries tested, revised |
| `#author-capability-map` | capability map, assumptions tested, revised |
| `#author-roadmap` | transition roadmap, premortem, revised |
| `#author-case` | options > matrix > decision record |
| `#author-adr` | appraisal > options > decision record |
| `#author-paper` | appraisal > options > executive memo |
| `#author-strategy` | appraisal > scenarios > roadmap > premortem > revise |
| `#revise-loop` | challenge your own draft and return it revised |

Authoring skills (`@@design`, `@@options`, `@@capabilities`, `@@adr`, `@@roadmap`, `@@appraisal`) draft from your brief (goal, constraints, current state) and the domain, and mark every assumption [A1], [A2]. Give them a brief, not just a topic. `@@revise` applies the findings of earlier steps to the draft; unlike `@@spruceitup` it may change content.

A role template uses that role's lens; the voice stays yours. To write as the role, add a seat: `You are a platform lead - #platform-ceo - <paper>`.

Override at use: `#rail-choice //finance:4 [settlements.rtgs, settlements.fast] - <flow>`.

## Writing a template
A template is closed: one source file whose frontmatter is the whole template. Templates are shared: write it once and copy the same file into both agents.
```
---
kind: template
id: target-state-review
use when: review a target-state or solution architecture
expression: @@assumptions > @@redteam //architect:5=assess + @@premortem //operations:3 > @@memo //architect:4=recommend
domain: payments
max-steps:
followup:
version: 2
---
```
| Field | Allowed |
|---|---|
| expression | steps joined by ` > ` and ` + `; each step is `@@skill` followed by `//perspective[:1-5][=assess\|recommend\|both]` tokens, or perspective tokens alone |
| not allowed in expression | free text, depth suffixes, `#templates`, `[domains]`, parentheses |
| domain | one domain or variant id (blank: none) |
| max-steps | 1 to 6 (blank: 4); each `+` member counts as a step |
| followup | on or off (blank: off) |

`publish.py` rejects anything else and checks every name exists.

## Execution levels
| Level | You type |
|---|---|
| No frills | `review this target state as an architect - <text>` |
| Light | `@@redteam //architect:4 [payments.xb] - <text>` |
| Template | `#target-state-review [payments.a2a] - <text>` |
| Heavy | `@@distill > @@redteam //architect:5=assess + @@premortem //operations:3 > @@memo //executive:4=recommend [payments] - <text>` |

## What you get
Final step only (`debug` shows all) · no preamble, no sign-off · facts it cannot ground marked "unverified" · domain points marked "(verify)" reported as unverified · nothing missing ever fails.
