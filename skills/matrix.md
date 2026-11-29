---
kind: skill
id: matrix
use when: side-by-side comparison of options
mode: recommend
version: 1
---
# Matrix

## Purpose
Lay options side by side on weighted criteria, show the trade-offs honestly, and recommend with the deciding factor named.

## Method
1. List the options, including doing nothing or delaying where relevant.
2. Pick the criteria that decide, and weight them by the user's stated priorities (or propose weights and say so).
3. Fill the matrix from the material; mark unknowns.
4. Identify the trade-off: what each option gives up.
5. Recommend, name the deciding factor, and say what would flip the decision.

## Output
- **Criteria and weights:** list
- **Matrix:** options by criteria, with unknowns marked
- **Trade-offs:** what each option gives up
- **Recommendation:** one line
- **Deciding factor:** one line
- **Would flip if:** one line

## Rules
- Use only facts from the material; mark gaps.
- Criteria that decide, not every criterion.
- Never hide a criterion an option loses on.
- Differs from decide-style chains: matrix compares; it does not rebuild the options.
