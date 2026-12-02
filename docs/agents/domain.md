# Domain docs

## Layout

This repository uses a single context:

- `GLOSSARY.md` at the repository root defines domain vocabulary.
- `docs/adr/` holds numbered architecture decision records.

## Before exploring

Read the glossary and any architecture decisions relevant to the area being changed. Use `docs/architecture.md` for the existing implementation overview.

If the glossary or decision records do not exist, proceed silently. Do not create placeholders or propose creating them solely because they are missing. `/domain-modeling`, including when invoked by `/grill-with-docs`, creates them when a term or decision is actually resolved.

## Vocabulary and decisions

Use the glossary's canonical terms in issues, proposals, tests and explanations. If a needed concept is absent, check whether an existing term already covers it; otherwise note the gap for `/domain-modeling`.

If a proposal contradicts an existing architecture decision, identify the decision and explain why it should be reconsidered. Do not silently override it.
