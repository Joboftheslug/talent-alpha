# Talent Alpha identity and governance implementation plan

> **For agentic workers:** Use superpowers:executing-plans inline, then a fresh whole-change review.

**Goal:** Make the OpenAI edition the clearly named, protected default repository.
**Architecture:** Retain the shared engine and installed identity; update public copy,
distribution inventory and repository controls. Two main rulesets separate merge
authority from mandatory quality checks.
**Tech stack:** Markdown/SVG/JSON, Python package tooling, GitHub Actions and rulesets.
**Spec:** docs/superpowers/specs/2026-12-02-identity-and-governance-design.md

## Global constraints

- Public repository: Joboftheslug/talent-alpha-openai; product: Talent Alpha for ChatGPT and Codex.
- Keep plugin/module ID talent-alpha, both skill names and all persisted filenames.
- Preserve OnePromptMan attribution and MIT; keep legacy n8n source/export consistency.
- Main accepts owner-controlled PR merges with successful tests, no force push or deletion.
- Existing test evidence remains dated; do not claim new live-source or durable-delivery acceptance.

## Review focus

- Owner's own PR must be mergeable after checks without bypassing mandatory CI.
- Collaborators must not gain merge rights through the quality rule's bypass settings.
- Repository rename must update active links without rewriting historical attribution.
- Installed archives must not direct ChatGPT/Codex users into Claude installation.
- Compatible profiles/history must remain recognized after a presentation-only rename.

## Tasks

- [x] Add a packaging regression asserting legacy-only guides are excluded and stable identity retained; observe failure, fix inventory and rerun.
- [x] Update README, quick-start SVG, active URLs, metadata/version and development guidance; add ownership/governance documentation and preserve historical records.
- [x] Run focused/full local checks and packaged demo; obtain fresh independent review; fix material findings and commit.
- [ ] Enable reviewed Actions, publish the branch, run CI on its actual head and inspect failures rather than bypassing them.
- [ ] Configure both main rulesets, rename repository and update presentation, verify owner-only merging and mandatory checks, merge PR #1, verify main.

## Execution record

- User answered yes to all four concrete recommendations; no repeat approval for those actions is needed.
- Reuse the clean isolated feature checkout and existing PR. Local and remote histories differ but their reviewed trees match; publish with guarded GitHub tree/commit/ref tools.
- Ruling: implement the approved plan inline. Additional documentation-only edits do not warrant tests that merely mirror prose; packaging behavior gets a regression test.
- Ruling: do not require code-owner approval on the owner's own PR. Separate owner-only update permission from a non-bypassable quality rule to avoid self-review deadlock.
- Existing remote source/evidence head: 195f44eb406f5c7db081c6a27c106e626839e231; local equivalent tree: f9e65ff7b23789f38d246c2e8e651c3f7b7ec343.
- Packaging RED reproduced legacy setup guide inside the archive; GREEN: all 13 packaging/identity checks passed, including extracted-package demo and capability checks.
- Local full suite: 238 passed, 1 Windows symlink-permission skip in 77.82s. Ruff lint/format, legacy export consistency, SVG parsing and dependency audit passed. Audit used a workspace cache because the default user cache was not writable.
- Independent review: no blocking findings; live GitHub rules and required checks must be verified before merge.
- GitHub Actions enabled; its prior disabled-fork banner is gone. Ruleset setup and remote CI follow.
- Repository renamed to Joboftheslug/talent-alpha-openai and About description updated. Owner-controlled merges ruleset 28587847 is active on the default branch, with repository-admin bypass restricted to pull requests.
- GitHub showed no workflow runs after the branch update and PR reopen despite an enabled workflow, valid pull_request trigger and mergeable PR. Add push checks for codex/** development branches to test the reviewed branch directly; retain the existing PR and main triggers and read-only token permissions. Remote results must pass before merge.
