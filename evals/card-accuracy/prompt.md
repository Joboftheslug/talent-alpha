# Frozen card accuracy evaluation for Codex and ChatGPT

This is a fictional offline application test, evaluated as of **2026-09-07**. It tests
orchestration and card contracts, not current news or a live source connector.
Use the host-configured model; record any exposed model identifiers without guessing.

Resolve <plugin-root>, <python> and a new <workspace> outside the installed
package using skills/talent-alpha/references/OPENAI_RUNTIME.md. Quotes and the
PowerShell invocation operator matter when paths contain spaces.

1. Read skills/talent-alpha/SKILL.md and OPENAI_RUNTIME.md from the package.
   Record actual host capabilities and run runtime.py check in fixture mode.
   If independent agent contexts are unavailable, report BLOCKED; do not role-play them.
2. Create <workspace>/fixtures and <workspace>/run. Copy all three files from
   <plugin-root>/evals/fixtures into fixtures. Copy the profile and state to
   the workspace root. Copy raw_events.json to run/raw_events.json.
   Do not use tests/fixtures/card-accuracy: those are prepared demo outputs.
3. Follow the production dedupe -> scanner -> join -> independent judges ->
   separate critics -> checked build order, substituting RUN_DATE=2026-09-07.
   Inputs are the fictional Solstice Yards profile, Senior Reliability Engineer
   in Denver, CO; company size/stage are empty, sourcing criteria {}.
   Supply all role briefs and paths explicitly in fresh contexts. No network
   tools or shell downloads. Write each agent's output into run/. Critics read
   only their assigned verdict and original grounding. Save reports in run/.
4. Apply the production two-lap maximum and preserve original verdicts before
   repairs. Record actual context identifiers, final critic statuses, repair
   counts, any tier changes and model identities if exposed. A coordinator
   recording these observations is not independently authenticated telemetry.
5. Invoke render.py build with the run artifacts, workspace profile/state,
   author "Fictional example", company "Solstice Yards", role and location above,
   max-shown 10, as-of 2026-09-07, outputs run/content.json and run/overnight_card.html.
   A failed build blocks acceptance; repair its producer and review again.
   Record actual UTC build_started_at immediately before the command and
   build_finished_at immediately after it. The Generated header and history
   intentionally use processing time; only evaluation_date/event ages are frozen.
6. Write <workspace>/acceptance.json from observed tool execution:
   schema_version=1, host, mode="fixture", run_date="2026-09-07", web_calls=0;
   contexts has scanner, advocate, skeptic, critic_advocate, critic_skeptic
   (the five distinct context IDs, final critics when repaired);
   critics maps advocate/skeptic to their actual final PASS or RETURNED;
   repair_laps maps each judge to its actual count;
   checked_build_exit is the actual exit code.
   Include the observed build_started_at and build_finished_at ISO UTC timestamps.
7. Run:
   <python> "<plugin-root>/tools/check_acceptance.py" --workspace "<workspace>"
   This rechecks card grounding, HTML, recorded IDs and repeat dedupe. Retain
   the host transcript because the JSON observations alone cannot prove fresh
   contexts or absence of network calls.
8. Export continuity, inspect the organization and role, and restore into a new
   folder after confirming those fixture identities. Compare profile/history
   bytes and run dedupe there too. Report separate results for setup, model
   stages, checked build, repeat dedupe and restore.
9. Deliver the fictional HTML and a short result report. Do not mark ChatGPT
   tested from a Codex run, or a live scan tested from this fixture.
   Follow DELIVERY.md and retain the manifest, observations and report. Separately
   exercise a synthetic failed transfer followed by retry with unchanged files;
   label synthetic observations and keep them separate from actual delivery.
   A preview/download does not confirm durable saving. Report any host blockage.

The verifier checks actual evaluation dates/ages, labelled generation time, UTC
history timestamps and normal 30-day pruning. Also run evals/grounding/prompt.md
for the company-to-person inference regression cases.

The deterministic demo in tools/demo.py is useful for installation smoke checks
but never substitutes for the real-agent stages above.
