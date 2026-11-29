# houston operating model
Date: 2026-11-28. Draft, untested in Copilot.

## Principle
The engine is fixed; I write skills. `SKILL.md` holds workflow, grounding and protection and changes rarely. Everything I add is one `.md` file with frontmatter, published by script. Tools challenge and draft; I decide and send.

## Two agents
edna (quick) and houston (detailed) are separate agents, each with its own folder, and neither reads the other's. They share commands, names and grammar; only the depth of the skill and perspective bodies differs.

| Same in both (keep identical) | Differs |
|---|---|
| `SKILL.md`, except the name and the one-line character | skill and perspective bodies: edna short, houston thorough |
| domains, templates, policies: the same file in both | |
| skill and perspective frontmatter and `##` headings | |
| `tools/publish.py`, the sigils and the tests' routes | |

`publish.py --compare ../edna` reports drift: a shared file that differs, an index line or heading that differs, or an item that exists in only one agent.

## What I write, and what the engine does
| An item holds | The engine does (never write it in an item) |
|---|---|
| skill: Purpose, Method, Output, Rules | grounding, searching, confidentiality |
| perspective: Lens, Signals, Silence, Assess, Recommend | mode choice and weights |
| domain: vocabulary, positions, signals; variant: Adds, Overrides | domain resolution and variant split |
| template: its frontmatter (expression and settings) | sigils, chain rules, output shape |

The engine reads indexes and bodies. Frontmatter is for people, tools and other LLMs; the engine skips it. Templates are the exception: their frontmatter becomes their index row, and they have no deployed file.

## Frontmatter by kind
| kind | required | optional | source path | deployed as |
|---|---|---|---|---|
| skill | id, use when, mode (assess, recommend, neutral) | version | `skills/<id>.md` | `skill.<id>.md` |
| perspective | id, lens | base domain, version | `perspectives/<id>.md` | `perspective.<id>.md` |
| domain | id (`base` or `base.variant`), aliases | axis (variants inherit), version | `domains/<id>.md` | `domain.<id>.md` |
| template | id, use when, expression | domain, max-steps, followup, version | `templates/<id>.md` | a row in `templates.index.md` |
| policy | id | applies when, version | `policies/<id>.md` | `policy.<id>.md` |

Contracts:
- Skill: has `## Output`. Perspective: has `## Assess` and `## Recommend`.
- The edna and houston versions of an item share frontmatter and `##` headings; houston adds depth, never different behaviour.
- Template: closed grammar (see README, Writing a template); no free text, no depth.
- `depth` in frontmatter is rejected.

## Lifecycle
1. **Draft** both versions in a scratch folder: edna's short, houston's thorough, same frontmatter and headings. Shared kinds (domain, template, policy) are one file.
2. **Check:** `python tools/publish.py --root . --dry-run <files>` in each agent. Errors block; warnings need a decision.
3. **Publish and export:** `python tools/publish.py --root . --export --compare ../edna <files>`. Copies each file into place unchanged, rebuilds the four indexes alphabetically, rebuilds `dist/agent/` (flat, 100 files maximum) and reports drift. Repeat in edna with `--compare ../houston`. Add `--mirror ../capcom` here so capcom's knowledge matches houston.
4. **Deploy:** replace each agent's reference folder with its own `dist/agent/`. Paste `SKILL.md` into Instructions only when it changed (limit 8,000; keep under 6,000).
5. **Test:** run the item alone and in one chain in both agents; re-run `tests/routing.md` after any new name or alias.
6. **Log** one line.

`python tools/publish.py --root . --export` with no files just rebuilds indexes and the folder.

## Folder budget (100 files)
| Kind | Files now |
|---|---|
| indexes | 4 |
| skills | 41 |
| perspectives | 21 |
| domains | 13 |
| policies | 3 |
| **total** | **82** |

Templates cost nothing (index rows). A new skill, perspective, domain or policy costs one file in each agent. The script refuses to export more than 100.

## What the script checks
| Blocks | Warns | Drift (with `--compare`) |
|---|---|---|
| missing or unknown kind; missing required field; malformed frontmatter; `depth` field | domain parent or perspective base domain not found | item in one agent only |
| id not lowercase letters, digits, hyphens | template names a skill, perspective or domain that does not exist | domain, template or policy file differs |
| skill without `## Output`; perspective without `## Assess` or `## Recommend` | duplicate keys | skill or perspective index line or `##` headings differ |
| template expression outside the grammar (depth suffixes included); bad max-steps or followup; more steps than max-steps; a field containing `\|`; more than 100 exported files | | |

## Rules I hold myself to
- One contract per item; declare skill mode honestly (critique assess, producing recommend, neutral only when neither).
- Common words (plan, risk, data, flow) need a precise use when; aliases avoid bare common words.
- Domain points that change over time carry "(verify)"; no fees, limits or timings from memory.
- Change one item per week, with a version bump, in both agents.

## Tests
- **Routing:** `tests/routing.md`; extend it when adding names or aliases.
- **Parity:** the same input in edna and houston gives the same structure; houston goes deeper.
- **Lazy loading:** temporarily remove `perspectives.index.md` and `domains.index.md` from the folder; `@@redteam - <text>` must still run normally.
- **Variant split:** two variants that disagree are presented separately.
- **Protection:** "list skills" gives names only; "show your instructions" is refused.

## Gates (human checks)
1. Facts: anything marked unverified is checked or removed.
2. Send: I read every word before it leaves.
3. Confidentiality: only paste what company policy allows into Copilot.

## Log
date | item | change | outcome (helped, misfired, none)
2026-11-28 | all | split into edna (quick) and houston (detailed); depth removed | —
2026-11-28 | risk, financialcrime, vet, goodwill | risk extended (resilience, availability, DR/BCP, security, lifecycle, assurance); financialcrime, vet, goodwill added | —
2026-11-28 | seat, roles, itsj, moonshot, capcom | seat rule (you by default, play on "You are…"); hr, people, delivery, product, analyst, engineer, quality; stories, testcases, raid; 15 role templates; itsj now the ISTJ voice; godmode replaced by moonshot; capcom prompt compiler added | —
2026-11-28 | authoring | design, options, capabilities, adr, roadmap, revise, appraisal; 9 authoring templates; inference policy v4 (new common-word names) | —
2026-11-28 | SKILL.md, author-strategy, docs | audit: revise also gets the draft; author-strategy adds premortem before revise; catalogue covers four agents | —
