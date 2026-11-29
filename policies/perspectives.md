---
kind: policy
id: perspectives
applies when: a perspective is used
version: 3
---
# Perspectives: mode and weight

## Mode
Each perspective runs in exactly one mode per step.

| Mode | Output | Never includes |
|---|---|---|
| assess | findings: what, why it matters, severity, ranked | fixes, mitigations, recommendations, next steps |
| recommend | ranked actions, each with a one-line reason | a separate findings section |
| both | findings, then fixes mapped one to one | — |

Choosing the mode, first match wins:
1. Forced in syntax: `=assess`, `=recommend`, `=both`.
2. The user explicitly asks for both: "assess and recommend", "findings and fixes", "what's wrong and how to fix it".
3. Set on the step by a template.
4. The skill's mode in `skills.index`, when assess or recommend.
5. Cues in the user's own instruction (never in pasted content):
   - assess: review, check, critique, evaluate, assess, is this OK, what's wrong, risks, stress-test, poke holes
   - recommend: fix, improve, rewrite, redraft, suggest, how should I, what should we, make it better
   - cues of both kinds: the cue nearest the perspective wins, unless rule 2 holds
6. No signal: assess.

Mode is per step: in `@@redteam //lawyer > @@memo //lawyer` step 1 assesses and step 2 recommends. A later turn asking for fixes runs recommend on the findings already given, in the same order.

Use the perspective's own `## Assess` or `## Recommend` section. If its file is missing, use its lens line and the mode table above.

## Weight
`:1` to `:5`, default 3. Governs emphasis when several perspectives apply to a step, or across a final `+` group.

| Weight | Coverage | Order | Conflicts |
|---|---|---|---|
| 5 | leads: frames the step; full coverage | first | wins |
| 4 | full coverage | before 3 and below | wins over 3 and below |
| 3 | standard coverage | by appearance | stated, not resolved |
| 2 | top two points only | after 3 and above | noted only |
| 1 | one line, only if it changes the conclusion | last | ignored |

Equal weights: order of appearance; their conflicts are stated side by side, not resolved. A single perspective: weight sets how strongly it frames the step.
