# Talent Alpha for ChatGPT and Codex

![Version](https://img.shields.io/badge/version-2.0.1-blue)

Research fresh company-level layoffs, closures and funding distress against a saved
hiring role. Get a checked HTML card with ranked signals, source links, a why-now,
an outreach draft and a company-specific reason to move.

This is the OpenAI-focused fork maintained at
[Joboftheslug/talent-alpha](https://github.com/Joboftheslug/talent-alpha), based on
OnePromptMan's MIT-licensed Talent Alpha. Original attribution and the engine's
data formats are preserved.

## Start

Follow [installation](docs/INSTALL.md), then ask:
- "Set up Talent Alpha for my company and hiring role."
- "Run Talent Alpha for ENG-01."
- "Run the fictional Talent Alpha acceptance case."

The workflow uses the host's available OpenAI models and native research tools.
It needs Python 3.10+, readable packaged resources, writable working storage and
genuinely independent agent contexts. Setup can save settings without research
tools; a live scan cannot proceed without them.

[Acceptance status](docs/ACCEPTANCE.md) distinguishes Codex fixture tests from
ChatGPT and live-news tests. A package loading successfully is not a complete
research test. No API key or hosted service is added by this fork.

## What happens

Native research -> source-ID dedupe -> scanner -> deterministic source join ->
independent Advocate and Skeptic -> separate read-only critics -> checked build.

Cards identify companies and functions, not people. Uncertain or sharply disputed
signals remain held for human review. Nothing automatically contacts candidates,
starts a sourcing campaign or schedules future runs.

Save settings and event history in a workspace outside the installed plugin.
For session-only storage, export a settings/history bundle and restore it after
checking its organization and roles. Existing onepromptman-profile.md, role
registries and per-role state filenames remain compatible.

## Try the deterministic demo

With a resolved Python 3.10+ executable:

```text
<python> "tools/demo.py" --out "../talent-alpha-demo"
```

Use a new output folder; quote paths and prefix a quoted executable with & in
PowerShell. This creates a fictional card evaluated as of 2026-09-07 using prepared
judgments. Its Generated header and history use the actual UTC processing time.
It tests the renderer, not model orchestration or live news.

## Development

Read [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md) and the
[architecture guide](docs/architecture.md). Development work is tracked in
[this fork's GitHub Issues](https://github.com/Joboftheslug/talent-alpha/issues).
The runtime is Python standard library only; development checks use pytest, Ruff
and Node for legacy workflow regression tests.

Build the portable archive with:

```text
<python> tools/package_plugin.py --out ../talent-alpha-openai.zip
```

The archive includes skills, role briefs, scripts, templates and fictional test
inputs. It excludes Git, local environments, runtime profiles/history and n8n.

## Legacy n8n

The original [n8n workflows](https://github.com/Joboftheslug/talent-alpha/tree/main/n8n) remain source-compatible reference, including
their Anthropic model nodes. They are not an OpenAI implementation and are excluded
from the OpenAI plugin archive. See [legacy setup](docs/setup.md) if maintaining
that separate route. Automatic scheduling and provider migration are separate work.
