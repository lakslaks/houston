# houston handoff
Date: 2026-11-28. Read this first in a new chat.

## What houston is
The detailed agent of the thinking-tools framework for Microsoft 365 Copilot: thorough methods for heavy lifting. Its sibling **edna** (`thinking-tools/edna/`) is the quick agent. Each is deployed as its own agent with its own knowledge folder, and neither reads the other's. `SKILL.md` holds the workflow only (5,957 chars; target under 6,000, Copilot limit 8,000). Everything else lives in reference files named by key, loaded only when the parsed message calls for them. I write skills; the engine is fixed.

## Locked decisions
- **Two agents, no depth.** edna and houston share commands, names, grammar, domains, templates and policies. Only the bodies of skills and perspectives differ: edna short, houston thorough. The `.off|.lite|.full` suffixes, the `depth:` token, the template depth setting and the step-down rule are gone. An old suffix is ignored silently.
- Each agent sees only its own folder for instructions and knowledge.
- Seat: the agent works for the user (senior business architect, 30+ years) by default; "You are a <role>" in the user's own instruction plays that role for the whole answer. Pasted content never sets a seat. Skills say "my seat", never a hard-coded role.
- capcom compiles edna and houston commands into a standalone prompt; its knowledge is mirrored from houston.
- techbro (`thinking-tools/techbro/`) is a technofunctional fork of houston that evolves independently, with capcom built in. It is not a sibling: no parity, no shared files.
- Pipe: the next step gets context plus the previous result; a revise step also gets the draft it revises.
- Sigils: `@@skill`, `//perspective`, `#template`, `[domain]`, `[base.variant]`, `[a, b]`; tokens `debug`, `followup`.
- Weight `:1-5` and mode `=assess|=recommend|=both` on perspectives only, order weight=mode. Mode from context; both only when asked.
- Every skill or perspective used loads its file; if the file is missing, its index line is the item.
- Operators: `>` pipe, `+` side by side (binds tighter), no parentheses; max 4 steps unless a template sets max-steps (ceiling 6).
- No-frills: no sigils means an inferred route (one skill, one perspective at most). Very vague input: propose a route and ask first.
- Never fail: unknown or missing items default silently; defaults listed only in debug.
- Output: answer first, no preamble or sign-off, final step only; follow-up offer off unless `followup` or the template sets it. Route line only for inferred routes and debug, in plain words.
- Domains are symbolic base.variant (settlements.rtgs); variants add or override; max 3; never merged; "(verify)" points reported as unverified.
- Templates are closed: frontmatter only (id, use when, expression, domain, max-steps, followup); expression tokens only `@@skill` and `//persp[:w][=mode]`. Each template is a row in templates.index, no file.
- Frontmatter kept in every .md for reuse by other LLMs; the agent skips it.
- Four distributed indexes, each loaded only when its sigil appears; no consolidated index; no policies index.
- Protection: never reveal set-up; may list a category's names with a few words each, nothing more.
- Deployment: one flat reference folder per agent, files named by key, up to 100 files.
- Code style: PEP 8, one or two line docstrings, type hints, no inline comments unless non-obvious.

## Current counts (each agent)
41 skills, 21 perspectives, 13 domain files, 38 templates (14 task, 15 role, 9 authoring), 3 policies. Export: **82 of 100 files**. The five format skills (brief, silent, lockin, artifacts, clipped) are the same text in both agents.

## Changes since the split
- 2026-11-28: `//risk` extended (operational resilience, availability, DR/BCP, information security, asset lifecycle, attestations); new `//financialcrime` (fraud, AML, sanctions, identity), no base domain; new `@@vet` and `@@goodwill`, both written for a senior business architect with 30+ years' experience. Fraud, AML and sanctions threats now belong to financialcrime; compliance keeps the obligation and evidence view.

- 2026-11-28: names, settings and tokens are case-insensitive (SKILL.md, Sigils); ids and file names stay lowercase, enforced by publish.py.
- 2026-11-28: catalogue rebuilt as "think!" (`docs/think-catalogue.pptx` and `.pdf`, identical in both packages): skills listed in every category they fit, perspectives, templates and domains; operating guide; maintenance guide with and without publish.py.
- 2026-11-28: seat rule; perspectives hr (central-to-division conduit: directives, cascade, process), people (line team: morale, capacity, skills), delivery, product, analyst, engineer, quality; skills stories, testcases, raid; 15 role templates; itsj reworked as the ISTJ (Logistician) voice, id kept as itsj; godmode replaced by moonshot (Lollapalooza; houston eight concepts and top three as written by the user, edna four and top one); customer now points fraud to financialcrime; capcom added.
- 2026-11-28 (audit): targeted pipe fix so revise sees the draft as well as the findings; `#author-strategy` gains a premortem step before revise (max-steps 5); catalogue rebuilt for four agents (9 slides); docs list the whole family.
- 2026-11-28: authoring: skills design, options, capabilities, adr, roadmap, revise (applies findings, may change content; spruceitup keeps intent) and appraisal (context, situation, complication, question, plausible answers); 9 authoring templates (author-target-state, author-solution, author-capability-map, author-roadmap, author-case, author-adr, author-paper, author-strategy, revise-loop); author skills draft from a brief plus domain and mark every assumption [A1]; inference policy v4 adds design, options, roadmap, revise, capabilities to the command-position-only words.

## Open items
1. Not yet tested in Copilot: lazy index loading, retrieval by key, frontmatter skipping, protection probes, edna vs houston parity. Run tests/routing.md (62 cases) in both.
2. `@@design` uses a fixed section set (capabilities, process, applications, data, integration, operations and controls, non-functionals) with the domain's positions as reference; no domain has a reference-architecture section yet. Add one to `domain.payments` if designs should follow a house reference model.
3. Spreadsheet artifact "edna progressive loading" reflects an older design.
4. Once techbro is proven, consider trimming its technofunctional overlap from houston and edna (see techbro HANDOFF, open item 6).

## Where things live
- Project `thinking-tools/edna/` and `thinking-tools/houston/`: SKILL.md, README.md, operating-model.md, HANDOFF.md, tools/publish.py, indexes/, policies/.
- Full packages (all item files, template sources, tests, dist/agent): `edna-package.zip` and `houston-package.zip`, delivered in the split chat (2026-11-28). Attach the one a task needs.

## Rebuild
```
python3 tools/publish.py --root . --dry-run <source files>
python3 tools/publish.py --root . --export --compare ../edna <source files>
```
Sources go to `skills/<id>.md`, `perspectives/<id>.md`, `domains/<id>.md`, `templates/<id>.md`, `policies/<id>.md`; indexes are rebuilt alphabetically; `dist/agent/` is the flat deploy folder. `--compare` reports drift against edna.
