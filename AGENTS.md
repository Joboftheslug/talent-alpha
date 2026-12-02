# Repository guidance

Talent Alpha is being adapted into an OpenAI-focused plugin for ChatGPT and Codex, with Codex verified first. Keep product support claims tied to actual acceptance results.

Read `CONTRIBUTING.md` before making changes and `docs/architecture.md` for the source map. Use the repository's existing lint, formatting, test and workflow-drift checks.

## OpenAI development rules

- Keep research, scoring, validation, rendering and saved-data contracts shared between supported OpenAI hosts.
- Use the current portable plugin format and package all resources required by the skills. Installed skills must not depend on this repository guidance being loaded by the consuming project.
- Follow `docs/agents/openai-runtime.md` for tool discovery, resource paths, independent reviewers, persistence and delivery.
- Preserve the deterministic checked-build path and existing evidence standards. Do not weaken checks to make a new host appear supported.
- Keep profiles, saved roles, run output, credentials and event history outside the installed plugin and out of Git.
- Preserve original attribution and the MIT license. Identify this fork as the maintained source.
- Preserve legacy n8n source/export consistency. Do not describe that route as OpenAI-compatible unless a provider migration is implemented and separately verified.
- Run focused acceptance cases in each claimed host. Report blocked and skipped checks; a local or Codex pass does not establish ChatGPT support.
- Do not publish a release, activate an automation or initiate external sourcing without a user request covering that action.

## Agent skills

### Issue tracker

Track development work in GitHub Issues for `Joboftheslug/talent-alpha-openai`. See `docs/agents/issue-tracker.md`.

### Domain docs

Use one root `GLOSSARY.md` and `docs/adr/` for architecture decision records. Create them when terminology or a decision is resolved. See `docs/agents/domain.md`.
