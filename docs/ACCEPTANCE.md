# Acceptance status

Version 2.0.0 targets ChatGPT and Codex with one engine. Claim support only for the
checks actually completed in the named host. A deterministic demo and a package
validation are not end-to-end host acceptance.

| Check | Status |
| --- | --- |
| Original engine baseline | PASS: 181 tests before changes |
| Final regression suite | PASS: 218 tests, 1 Windows symlink-permission skip; Ruff, legacy exports and dependency audit pass |
| Codex fictional setup and capability degradation | PASS: saved/validated role, continuity export/inspect; live blocked when tools absent |
| Portable archive extracted into a path containing spaces | PASS: deterministic demo and capability discovery |
| Codex fresh-agent fictional pipeline | PASS: five fresh contexts, both critics PASS, checked build and repeat dedupe passed; see docs/verification/2026-12-02-openai.md |
| ChatGPT installed-host pipeline | UNVERIFIED: requires a suitable account environment |
| Live-news research and production role targeting | UNVERIFIED: frozen examples do not test current source retrieval |
| Scheduled cross-session runs and delivery | UNVERIFIED: outside this on-demand port |
| Legacy n8n account/provider migration | NOT PART OF THIS PORT; exports retained with regression checks |

## Reproduce

Use evals/card-accuracy/prompt.md with a new workspace and the packaged resources.
Retain actual tool observations: host, model IDs when exposed, fresh context IDs,
critic reports/repair counts, checked-build result, output paths, repeated dedupe
and restored-state behavior. Do not copy the prepared demo verdicts into this run.

tools/check_acceptance.py checks observed-record consistency and the real output
artifacts. It reruns card grounding, HTML verification and dedupe, but cannot prove
the authenticity of the supplied host transcript. A reviewer checks that fresh
contexts actually ran and that offline tests made no network calls.

For each future host run, test missing search, missing independent contexts,
unavailable Python/resources, unwritable storage, two separate roles, restore
conflicts and failed delivery. Confirm previously active role restoration after
an all-targets error. Record PASS/FAIL/BLOCKED and skipped work explicitly.

Real-news acceptance must separately check source coverage, dates, role fit and
honest empty/failure behavior before relying on results.
