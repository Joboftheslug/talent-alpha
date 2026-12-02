# Install and run

Talent Alpha uses the portable Agent Plugins layout: plugin.json at the root,
skills under skills/, and shared resources inside the same package.

## Codex first

Use the reviewed ZIP or a checkout of this fork. Extract the ZIP into a stable
folder, keeping its directory structure intact. Open a separate working folder
in Codex for settings and runs. For a direct local test, ask Codex:

"Read <absolute plugin folder>/skills/talent-alpha-setup/SKILL.md and follow it
using this working folder. Discover the bundled Python runtime and actual tools."

After setup, ask it to follow skills/talent-alpha/SKILL.md for the saved role.
This explicit-path route avoids relying on automatic skill discovery. In a host
with plugin installation, install the portable package through that host's supported
plugin interface. Verify that both skills and their relative resources are available.
No Claude plugin registration or environment variable is required.

On Windows, quoted executable paths need the PowerShell & operator. The runtime
reference tells the agent to discover bundled Python before trying PATH commands.

## ChatGPT

Use the ZIP with a ChatGPT environment that supports skill/plugin packages and
their scripts/resources. Installation controls and workspace permissions vary;
use the supported plugin interface available in that account. This repository
does not create or publish an account plugin automatically.

If the environment exposes packaged resources through tools instead of local paths,
materialize them through those supported tools before running the scripts. The
same engine and role briefs apply. First run setup and its capability check.

A full scan requires native search, Python/files and independent agent contexts.
A chat lacking independent contexts must report BLOCKED rather than impersonate
two judges. Setup/export may still work. ChatGPT host acceptance is a separate
test; see ACCEPTANCE.md for the current record.

## Keep settings and history

The installed package is read-only. Save working data elsewhere. Codex can reuse a
stable working folder. When storage is session-only, ask for a settings/history
export before leaving. Save the delivered bundle yourself.

The final response distinguishes generated files, working previews/downloads and
confirmed saved settings. If delivery is partial, ask "retry delivery of the last
Talent Alpha card and settings". The skill verifies the original artifact hashes
and retries those files without researching again. A file-service authentication
error may require a supported alternative download route; local export alone does
not protect data after a session ends.

To continue elsewhere, provide the bundle, inspect its organization and roles,
confirm the intended target, then restore into a new empty location. The restore
command refuses existing destinations, conflicting identities and unsafe files.
It does not merge histories or silently replace an active profile.

## Check the package

Run tools/demo.py for a deterministic smoke check, then
evals/card-accuracy/prompt.md for the actual fresh-agent fixture. The latter makes
no live search calls and uses only fictional data. Check both outputs and the
reported limitations before using a real hiring role.

Official format references:
[OpenAI plugin build guide](https://developers.openai.com/plugins/build/plugins),
[ChatGPT skill guide](https://learn.chatgpt.com/docs/build-skills).
