# How a scan works

A target is one hiring role, its company offer, source industries and recruiting
constraints. Settings are confirmed once, then reused. Different roles have separate
event histories even when they see the same company event.

1. Native search finds dated company-level layoffs, closures and enabled funding
   distress. News coverage remains Reported-tier unless the primary filing is verified.
2. Dedupe removes previously seen source IDs and stale events. Distinct URLs about
   the same real-world event can still be distinct IDs.
3. A scanner shortlists plausible matches. A deterministic join restores trusted
   facts and labels inferred functions.
4. Advocate and Skeptic independently score the same evidence. A separate critic
   reviews each verdict before either can reach the builder.
5. The checked builder blends tiers, holds sharp disagreement, caps shown signals
   and validates/render the HTML. It records shown and held IDs only after checks pass.
6. The host delivers the card, summary and any required continuity export.

S/A/B/C are prioritization judgments, not statements about an individual's
availability. Six axes assess openness, role, product, region, size and stage.
Unknown size/stage facts stay neutral. Outreach drafts and leverage must remain
grounded in the saved offer and evidence.

This fork runs on demand. It does not create schedules, email cards or start
external sourcing without a separate request and integration test.
