# ChatGPT reliability follow-up

> Execute inline using executing-plans, with a fresh independent review before updating the existing PR and private plugin. The user approved all four improvements and both updates.

## Approved design

Keep the shared standard-library Python engine and existing profile/history formats.
1. Make delivery observable: preserve immutable artifact hashes, distinguish local generation, preview, download and confirmed saving, and verify existing files before retrying delivery. An authentication failure is reported, never disguised as durable storage. No automatic research rerun.
2. Add an explicit evaluation date to new cards and label the existing build timestamp Generated. Keep actual UTC history timestamps/pruning. Verify event ages, date labels and generated/history times independently against observed build bounds.
3. Add concrete company-to-person inference counterexamples to the shared judge guidance and a dedicated pressure evaluation. Retain independent critics and existing scoring.
4. Record the actual ChatGPT tests and limitations, update the existing draft PR and private plugin as version 2.0.1, then rerun installed-host acceptance.

## Tasks

- [x] Delivery: add failing CLI tests for partial delivery, saved-vs-download, changed files and protected inputs; implement a small artifact manifest checker and wire setup/run instructions and packaging.
- [x] Dates: add failing tests for mislabeled evaluation, wrong ages and host timestamps; update renderer/schema/verifier and regenerate shared-template legacy exports.
- [x] Guidance/evidence: add the observed inference failures as examples/evaluation; record the 2.0.0 ChatGPT baseline and current status. Run full tests, formatting, workflow drift and dependency audit.
- [ ] Review, package, update the existing PR and plugin preserving identity/audience, then test 2.0.1 in a fresh ChatGPT conversation. Publish final observed results and links.

## Review focus

Changed/missing artifacts must block retry; a preview must not count as saved settings;
unknown or unsupported host observations must not count as delivery success;
historical evaluation must not alter normal processing timestamps or pruning;
old saved cards must still render. Tests cover these boundaries.

## Execution record

- Existing isolated feature checkout: codex/openai-talent-alpha, clean at start. Remote PR head 26958d70ed34ea45c19548618bccc2d68acb1f49; local equivalent reviewed tree retained. Reuse it rather than creating another checkout.
- Baseline: ChatGPT 2.0.0 actual fixture and setup passed, critics removed unsupported claims; file service authentication blocked persistent delivery; dates ambiguous. This is the observed failing baseline for instruction changes.
- Ruling: user already approved the four-item design and execution. Continue without another approval round.
- Ruling: preserve the installed account-generated manifest metadata in the update archive; repository attribution remains OnePromptMan and MIT. No private account metadata is committed.
- Delivery/date RED: 14 failing checks demonstrated absent delivery handling, accepted wrong ages/window/build/history timestamps and missing date separation. GREEN: 23 focused checks passed.
- Review fix RED: settings-as-card aliases/content and HTML fragments passed incorrectly (four failures); contradictory legend reproduced separately. Fixed early retry routing, artifact separation/type checks, deterministic re-render comparison and legend. GREEN: 27 focused checks passed.
- Legacy title policy already requires source-stated functions, so the shared legend correction applies to both renderers. Regenerated both workflow exports and the golden HTML sample.
- Full-suite collection initially encountered old inaccessible scratch directories owned by a different Windows execution account. Run the complete tests/ suite with a new external temporary directory and disabled cache. No tests are excluded from tests/.
- Dependency audit: no known vulnerabilities. Lint and export drift pass; final formatting/full suite and installed-host retest follow.
- Final local suite: 237 passed, 1 Windows symlink-permission skip in 69.84s. Lint/format and legacy drift passed. Fresh reviewer confirmed all four Important findings resolved. Installed-host retest remains next.
