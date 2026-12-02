# Talent Alpha OpenAI fork design

Talent Alpha will become an OpenAI-focused plugin for running recruiting research and producing checked HTML cards in Codex and ChatGPT. Codex is the first verification target. ChatGPT support will be verified independently in the actual execution environment used for a run.

This is a review draft. No repository changes, plugin installation, publication or scheduled runs are authorized by this document alone.

## Confirmed decisions

- Source repository: `Joboftheslug/talent-alpha`.
- Run the research and generate cards in both Codex and ChatGPT; test Codex first.
- Make this fork OpenAI-focused. Maintaining Claude compatibility is no longer a goal.
- Track development work in this repository's GitHub Issues, which is now enabled.
- Create `AGENTS.md` for repository guidance.
- Review the design and revised configuration before applying repository changes.

## Approaches considered

A shared version could retain Claude support and add OpenAI instructions around the same engine. That would preserve more installation routes but also require maintaining and testing their different tools, agent definitions and packaging.

The selected approach is an OpenAI-focused fork. Keep the useful research contracts and deterministic Python engine, and replace the active Claude installation and orchestration instructions with OpenAI workflows. This gives ChatGPT and Codex a clear supported path.

A hosted service is not part of this change. The current workflow can use native search, independent agents and bundled Python where those capabilities are available. Adding hosting, API billing or another data store requires a separate decision.

## Scope

The first release supports an on-demand sequence: configure a role, find current company signals, filter old and previously handled events, obtain independent assessments, validate and render a card, then save the outcome.

Retain company-level research, source links, explicit uncertainty, separate role histories and human review. News does not prove that an individual is available for hire. The workflow does not contact candidates.

The following are proposed scope boundaries:

- The existing n8n files remain available as legacy reference material. Migrating their Anthropic nodes to OpenAI is outside this change. The main installation guide will describe the OpenAI plugin, and will not advertise the legacy n8n route as OpenAI-compatible.
- Scheduling and automatic sourcing-tool actions are deferred. The first release must complete and verify a manual run. Enabling a schedule or initiating an external sourcing workflow needs a separate user request.
- Preserve saved profile and target formats. In particular, do not rename `onepromptman-profile.md` merely for branding.
- Preserve original authorship and the MIT license while identifying this repository as the maintained source for the fork.
- Do not publish a plugin, alter sharing, create an API key or start an automation during the implementation.

## Proposed architecture

### One research engine

Retain the Python implementation for target validation, deduplication, source joins, scoring, HTML rendering and event recording. It already locates its own resources relative to its installed files.

Keep the current event windows and scoring contracts unless a separately reviewed change requires otherwise. The migration must not change who appears on a card just to accommodate a different host.

The model stages remain scanner, Advocate, Skeptic and critic. These become explicit role briefs loaded by the OpenAI workflow, rather than relying on Claude to discover named agent files.

### OpenAI packaging

Add a portable root `plugin.json` with the supported Agent Plugins schema and OpenAI presentation metadata. Keep the plugin identity `talent-alpha` and expose setup and run as separate skills. Package all referenced scripts, schemas, briefs and templates together.

Retire the active `.claude-plugin/` installation manifests and Claude-only evaluation instructions after updating dependent tests and documentation. Git history preserves the original packaging. Remove hard-coded `sonnet`, `opus`, Claude tool names and `CLAUDE_PLUGIN_ROOT` assumptions from active OpenAI instructions.

Use `AGENTS.md` for repository development guidance. Installed skills must contain or reference the instructions needed to run the product; they must not depend on a consuming project loading this repository's `AGENTS.md`.

### Runtime discovery

At setup, discover the capabilities actually exposed by the current host:

1. A supported web-search tool, with source URLs and dates.
2. Access to the installed plugin's resources.
3. Python 3.10 or newer, using the bundled runtime where available.
4. A writable working location for profiles, intermediate files, cards and history.
5. Separate agent contexts for the independent assessments.

Resolve resource paths from the actual loaded skill or plugin location. Keep installed resources read-only. Resolve data and output paths from the user's working location, not the installation directory.

Use available user-input and connector tools rather than hard-coded Claude names. Use the user's configured, permitted OpenAI model choices; record the actual model used where the host exposes it. Do not invent aliases or override model preferences merely because the old implementation used different models for producers and critics.

If a required capability is unavailable, explain the missing step and keep any valid draft output. Do not label a partial run as a checked full run. In particular, a single agent pretending to be two judges does not satisfy independence.

### Independent review

Run the scanner before the trust join. Only source-backed candidates pass to the judges. Run Advocate and Skeptic in separate fresh contexts with the same trusted input and neither verdict supplied to the other. Parallel execution is preferred when supported.

If concurrent execution is unavailable, sequential execution is acceptable only in separate fresh contexts, with the first verdict withheld from the second. Use separate output locations and tightly scoped instructions. Do not claim filesystem access is restricted unless the host actually enforces it.

Run a separate critic against each verdict. The critic reports findings and does not modify producer output. Preserve the existing bounded repair limit, keep earlier verdicts for audit, and stop the checked build when blocking findings remain.

The original deterministic builder remains the only production path to publish the final card and update seen-event history. Do not bypass a failed check with a lower-level command.

### Saved settings and history

Reuse the existing profile, target registry and role-specific history files. Keep them outside the installed package and out of Git. Retain the active role after a multi-role run; process roles sequentially and never run concurrent jobs against the same state or output path.

In Codex, use a stable user working folder and test persistence with a second run and a fresh session. In ChatGPT, inspect the actual storage available to the execution environment. Do not assume a file created in one chat will be available in another.

When durable storage across sessions is unavailable, deliver an explicit settings-and-history export for the user to restore on the next run. Restore only after checking its format and target identity, and never overwrite existing state silently. This is a supported manual continuity route, not automatic persistence. Installed capability alone does not establish storage durability.

State recording follows the existing local checked-build contract. A rendered, validated local card can be recorded; copying it into another host or delivering a download link is not an atomic transaction with the local state update. Preserve the built output for retry and report delivery failure accurately.

### Delivery and user experience

Setup explains the product in recruiting language, collects or reuses the confirmed organization and role, proposes search priorities, and saves the confirmed plan. Routine runs reuse that plan.

Show the HTML card through the host's available file preview or download mechanism and provide a short result summary. Retain source links, reasons for held items and any limitations of the research. Never claim an email was sent, a schedule was created or a sourcing system was updated unless the corresponding requested action succeeded.

Native web-search findings retain their evidence classification. A platform change does not turn reported news into an authenticated official filing.

## Repository and documentation changes

- Expand `AGENTS.md` with the OpenAI migration direction, development checks and rules for product claims.
- Keep `docs/agents/issue-tracker.md` pointed at this repository.
- Keep `docs/agents/domain.md` as a single-context layout, with glossary terms and decisions created only when resolved.
- Add `docs/agents/openai-runtime.md` for the host-specific execution contract.
- Update both product skills, the four agent briefs, setup/install guidance, README, architecture, connector/data-flow descriptions and acceptance cases.
- Update package and evaluation checks to test the OpenAI contract instead of preserving obsolete Claude strings.
- Update version metadata and changelog consistently. A major release is the proposed version choice because the supported installation route changes.
- Label the retained n8n material clearly and preserve its source/export consistency checks.

## Acceptance criteria

### Existing deterministic behavior

Run the repository's lint, formatting, tests and workflow-drift checks, with the needed Python and Node runtimes. Confirm the fictional card, tier reconciliation, freshness filters, source joins, escaping and state-preservation cases still pass. A skipped relevant check must be reported.

### Packaging and capability handling

Validate the portable manifest and both skill definitions. Resolve every referenced resource from a clean installed package, including paths containing spaces. Check that missing search, Python, writable storage or independent agent contexts yields an accurate blocked result.

### Codex first

Run a fictional end-to-end acceptance case through the actual OpenAI agent tools: scanner, independent judges, critics and deterministic checked build. Record the host, available model identities, outputs and validation results. Test missing profile, resumed setup, multiple roles, disagreement, failed validation and a second run against saved history.

A live-news case requires a user-confirmed hiring organization and target. The implementation must not invent those inputs. Fictional acceptance may complete before that case, but a live run is not claimed until tested.

### ChatGPT separately

Install the same reviewed package in an eligible ChatGPT environment and repeat the applicable fixture and capability cases. Test that cards can be opened or downloaded and that history can be restored by the actual supported storage route.

Record supported surfaces precisely. A Codex pass does not establish a ChatGPT pass, and a run in one ChatGPT environment does not establish every web, desktop or mobile configuration.

### Release claims

Mark each acceptance case PASS, FAIL, BLOCKED or UNSUPPORTED with evidence. Claim support only for tested combinations. Scheduling remains unverified until it is separately implemented and tested across real scheduled runs.

## Decisions left to implementation

Choose the smallest portable manifest and resource-layout changes that meet the current documented format. Preserve stable file formats and deterministic behavior. Use focused tests for runtime discovery, packaging, state restoration and context independence, rather than tests that merely look for new wording.

The review draft proposes retaining n8n as legacy, deferring scheduling and sourcing-tool actions, and using explicit export/restore when ChatGPT cannot provide durable storage. These choices require approval along with the design.

## Sources

- [Current Talent Alpha workflow](https://github.com/Joboftheslug/talent-alpha/blob/main/skills/talent-alpha/SKILL.md)
- [Current architecture](https://github.com/Joboftheslug/talent-alpha/blob/main/docs/architecture.md)
- [Current acceptance cases](https://github.com/Joboftheslug/talent-alpha/blob/main/docs/ACCEPTANCE.md)
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [OpenAI skills guidance](https://learn.chatgpt.com/docs/build-skills)
