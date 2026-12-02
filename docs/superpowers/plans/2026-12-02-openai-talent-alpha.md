# Talent Alpha OpenAI Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans. Execute inline with a final independent whole-branch review. Steps use checkbox syntax for tracking.

**Goal:** Deliver an OpenAI-focused Talent Alpha package and verify its full fictional pipeline in Codex before claiming broader host support.
**Architecture:** Keep the Python research engine; add portable packaging, explicit runtime discovery and validated continuity export/restore. Skills orchestrate real fresh-context agents using available host tools.
**Tech Stack:** Python 3.10+ standard library, Markdown skills, Agent Plugins JSON; pytest and Ruff for development; Node for retained n8n regression checks.
**Spec:** ../specs/2026-12-02-openai-talent-alpha-design.md

## Global Constraints
- Source: Joboftheslug/talent-alpha; base a7ee94c53785a718712093c8189aafe775d1b10c.
- OpenAI-focused; Codex first, ChatGPT separately. No invented host acceptance.
- Preserve schemas, scoring, source evidence, existing profile filenames and role histories.
- Installed resources are read-only. No real personnel data in source or fixtures.
- No publication, schedules, external sourcing actions or shared-branch merge in this execution.
- Python standard library runtime only; portable filesystem behavior; no em dashes in product copy.
- Keep n8n source and exports as legacy, with consistency checks.
- Approval to implement the reviewed design also authorizes this routine implementation plan; execute without a further planning approval loop.

## Review Focus
- Restoring untrusted state must reject traversal, drive paths, symlink escapes and extra files before writing.
- Restoring into an existing workspace must refuse collisions and organization/role conflicts.
- A broken or incomplete package must fail before users attempt a run, including in a path with spaces.
- Missing search/agents/storage must produce a truthful blocked result, not success with empty research.
- Fresh agent contexts must withhold the other judge's verdict and never update history after a rejected build.

### Task 1: Runtime and continuity
**Files:** create skills/talent-alpha/scripts/runtime.py, continuity.py; tests/test_openai_runtime.py, tests/test_continuity.py.
**Interfaces:** runtime.py check --work-dir PATH --capabilities JSONFILE --mode live|fixture emits a JSON report; external capability flags are an explicit host observation, not claims verified by Python. continuity.py export --work-dir PATH --out FILE and restore --bundle FILE --work-dir NEW_PATH --organization NAME --role ID (repeatable for expected target IDs) transfer only a validated profile, optional registry and referenced state files. Restore accepts only a new destination to prevent silent overwrites.
- [ ] Write subprocess tests for missing capabilities, packaged-resource resolution, installed-folder rejection and a real writable workspace.
- [ ] Write round-trip, wrong organization/roles, corrupt state, extra file, traversal, absolute path, symlink and existing destination tests for continuity.
- [ ] Observe failures before implementation.
- [ ] Implement runtime discovery and a versioned JSON continuity envelope; validate all content before writing and stage restore in a temporary sibling then rename.
- [ ] Run new tests and existing target/state/build tests. Commit.

### Task 2: Portable package
**Files:** create plugin.json, tools/package_plugin.py; replace tests/test_manifest.py; remove active .claude-plugin manifests; update MODULE.yaml, skill metadata.
**Interfaces:** package_plugin.py --out ZIP validates identity/version/onboarding skill and referenced assets, packages only allowed runtime resources and fictional demo inputs, and rejects symlinks/private runtime files.
- [ ] Write archive tests that extract to a directory with spaces and run tools/demo.py and runtime.py.
- [ ] Test invalid manifest/resource, missing role brief, private workspace exclusion and overwrite refusal; observe failures.
- [ ] Implement package builder and OpenAI 2.0.0 manifest, synchronize versions and preserve MIT/author attribution.
- [ ] Run packaging tests. Commit.

### Task 3: OpenAI workflows and guidance
**Files:** both product SKILL.md files; agents/*.md; skills/talent-alpha/references/OPENAI_RUNTIME.md; README.md, PROFILE-SPEC.md, CONNECTORS.md, CONTRIBUTING.md, docs/INSTALL.md, architecture.md, how-it-works.md, ACCEPTANCE.md, sourcing-handoff.md; AGENTS.md and docs/agents/*; evals/card-accuracy/prompt.md and graders; tests/test_card_accuracy_eval.py.
**Interfaces:** explicit <plugin-root>, <python>, <workspace>; role briefs are loaded as files, not registered Claude agents. Onboarding and run use runtime.py; continuity uses the Task 1 CLI. Fixture mode uses the frozen 2026-09-07 input batch and real model stages, without network.
- [ ] Record baseline failures from original Claude-specific instructions.
- [ ] Adapt setup first, preserving role validation and confirmed organization; test missing capabilities and continuity behavior with a fresh agent.
- [ ] Adapt run orchestration, preserving scanner/join/independent judges/critic repair/checked build ordering; test via the full Task 4 fixture run.
- [ ] Replace obsolete Claude-harness source-string checks with executable portable acceptance-record validation, retaining deterministic semantic tests.
- [ ] Rewrite public docs and acceptance table to distinguish implemented behavior, Codex fixture evidence and unverified ChatGPT/live-news behavior.
- [ ] Run full deterministic checks. Commit.

### Task 4: Codex acceptance, review and delivery
**Files:** tools/check_acceptance.py and tests/test_acceptance.py if a structured acceptance verifier is needed; docs/verification/2026-12-02-openai.md; user-facing ZIP and fictional HTML in outputs.
**Interfaces:** acceptance evidence records actual stage contexts, host/model disclosure, critic results, build exit, output paths and repeat dedupe results. No self-declared success substitutes for successful stages.
- [ ] Build and extract the plugin package into a clean path containing spaces.
- [ ] Use the extracted instructions and resources in actual Codex tools. Spawn a scanner, two fresh judges and separate critics, preserving stage artifacts outside Git.
- [ ] Run checked build, validation and repeated dedupe; exercise continuity restore in a fresh workspace.
- [ ] Run Ruff check, Ruff format --check, pytest, workflow export check and dependency audit.
- [ ] Have a fresh reviewer inspect the whole change; fix significant findings with a failing regression test then rerun relevant/full checks.
- [ ] Commit reviewed changes, create a feature-branch draft PR if available, and deliver the validated ZIP and fictional card. Do not merge main or publish/install an account plugin without further authorization.
- [ ] Report ChatGPT installation/live acceptance and real-news targeting as unverified if they cannot be exercised here.
