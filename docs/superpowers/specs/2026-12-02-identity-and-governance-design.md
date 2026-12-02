# Talent Alpha identity and governance

The owner approved all four recommendations in the grill-with-docs interview:
owner-controlled merging with mandatory checks, repository naming as
talent-alpha-openai, a recruiter-first README, and promotion of the reviewed OpenAI
work to protected main after GitHub CI passes. This records that approved design.

## Approach

Keep the existing fork and PR instead of creating another repository. Rename its
public identity and links, retain installed IDs/data formats, and make main the
OpenAI edition. A separate permanent OpenAI branch would leave the public front
page misleading; renaming runtime IDs would break existing installations.

Use two complementary main-branch rulesets. One restricts updates to the repository
admin through pull requests only; the personal repository has a single owner.
The other has no bypass and requires a pull request, successful observed CI checks,
resolved review conversations, and blocks deletion and force pushes. Do not require
an approving review from the owner on the owner's own PR. Contributors can propose
changes, but cannot merge them into the stable branch.

## Documentation and package

Present the product as Talent Alpha for ChatGPT and Codex. The README leads with
the recruiting outcome, a fictional sample, installation paths, prompts and current
acceptance limits. Fix Claude-facing quick-start artwork and exclude legacy setup
and sourcing instructions from the OpenAI archive while keeping historical source
in the repository. Preserve original MIT attribution and compatibility names.

Release/package metadata advances to 2.0.2 for the naming/distribution update.
No research, scoring, history or orchestration behavior changes are intended.

## Delivery and verification

Run package and identity regression checks, the full local suite and a packaged
demo. Enable the reviewed CI workflow, obtain successful GitHub runs for the actual
PR head, install the protections, rename the repository and verify links, then
merge the authorized PR. Recheck default-branch identity, protection rules and CI.
Authentication confirmation, if GitHub requires it, belongs to the account owner.
Do not weaken tests or grant apps bypass to get a green merge.
