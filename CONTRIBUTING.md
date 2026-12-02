# Contributing

Read AGENTS.md, docs/architecture.md and the applicable runtime contracts before
editing. Keep the shared Python engine, skill instructions and checks consistent.
The runtime has no third-party Python dependencies. The original author and MIT
license must remain credited.

Use Python 3.10+ and Node 24 for development. In Codex, discover the bundled Python
before trying PATH executables. Create a local environment and install
requirements-dev.txt plus ruff==0.17.3. Node is required for the retained n8n
JavaScript regression tests; it is not a plugin runtime dependency.

## Checks

Run from the repository root with your resolved development executables:

```text
<python> -m ruff check .
<python> -m ruff format --check .
<python> -m pytest -q
<python> n8n/tools/build_workflows.py --check
<python> -m pip_audit -r requirements-dev.txt
```

On restricted Windows installations, use a new owned pytest temporary directory
outside the installed checkout, for example --basetemp=../pytest-run-unique.
Do not claim a full pass if Node tests skip. CI runs supported Python versions
and the dependency audit; install pip-audit to reproduce the latter locally.

Changes to n8n/code, n8n/prompts, the shared template or targeting playbook require
regenerating both legacy workflow exports. Do not patch embedded export strings
without their maintained source. The legacy provider has not been migrated.

## Package

```text
<python> tools/package_plugin.py --out ../talent-alpha-openai.zip
```

Choose a new archive path outside the checkout. The packager validates metadata,
skill entry points and required resources. It includes fictional fixtures needed
by the demo and excludes local data, caches, environments and legacy n8n exports.
It packages the current files; use a reviewed clean commit for a release.

Extract the ZIP into a path containing spaces and run tools/demo.py. For skill
changes, also follow evals/card-accuracy/prompt.md with actual fresh host agents.
The deterministic demo does not replace that application test. Record host-specific
acceptance and limitations in docs/verification; see docs/ACCEPTANCE.md.

Never commit real candidate, employee or client data, credentials, working
profiles or run history. Keep product copy plain and free of em dashes.
Development issues belong to Joboftheslug/talent-alpha-openai. Do not publish a release,
merge a shared branch or activate external services merely to test a change.

Contributions are released under the repository's MIT license.
