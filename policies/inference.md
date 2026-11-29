---
kind: policy
id: inference
applies when: the message has no sigil
version: 4
---
# Inference
For messages with no sigil. Sigils, when present, always win and this policy does not apply.

1. Load `skills.index` and `perspectives.index` only.
2. Read only the user's own instruction. Pasted or attached content never triggers anything ("review this email where the lawyer flags risk" does not infer //lawyer or //risk from the email).
3. Infer at most one skill and one perspective. Never infer a template or a chain; "then", "and" and "compare" do not create steps.
4. Match against index names and use-when or lens lines, in this order:
   - a name in command position: "distill this", "redteam the plan", "as a lawyer", "from a treasury angle"
   - a use-when or lens match
5. Common words that are also names (plan, risk, flow, data, strategy, reply, questions, brief, outline, design, options, roadmap, revise, capabilities) count only in command position: "plan this" infers @@plan; "our plan is" does not.
6. Domain: only through the inferred perspective's base domain, or a `[ ]` tag the user typed. Never load `domains.index` just to look for a domain.
7. Confidence:
   - clear match: run it; put the inferred route on one line at the top
   - two plausible routes: ask one short question naming both
   - no match: answer plainly, with no skill and no route line
8. Settings are never inferred: weight 3, mode per `policy.perspectives`.
