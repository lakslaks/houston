---
kind: policy
id: domains
applies when: a domain is used
version: 2
---
# Domains: resolution

1. Base: the `[domain]` typed, else the template's domain setting, else the base domain of each perspective used (from `perspectives.index`). Load `domains.index`, then `domain.<base>`.
2. Variants: a `[base.variant]` tag names one directly. Otherwise identify variants on the base's axis from, in order: the user's request, earlier turns, agent parameters, metadata of attached files. Match only ids and aliases in `domains.index`. Maximum 3 variants.
3. Load `domain.<base.variant>` for each.
4. Conflict: a variant overrides the base on the same point.
5. Several variants: do not collapse differences. Present each variant's position separately, labelled by axis value; state shared points once.
6. No variant identified: use the base only, and say in one line that `<axis>`-specific positions may differ.
7. Variant named but not in the index, or its file is missing: base only; mark variant-specific points "unverified".
8. Base missing: run without a domain.
9. A domain point marked "(verify)" is reported as unverified.
