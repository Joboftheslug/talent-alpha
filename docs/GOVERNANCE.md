# Repository governance

Talent Alpha for ChatGPT and Codex is maintained by @Joboftheslug at
https://github.com/Joboftheslug/talent-alpha-openai. Anyone may propose a change
through an issue or pull request. Only the repository owner merges into `main`.

## Stable branch policy

Two complementary GitHub rulesets apply to `main`:

- **Owner-controlled merges:** restrict updates; repository admins may bypass only
  through a pull request. In this personal repository, the owner is the sole admin.
- **Main quality checks:** no bypass actors; require a pull request, successful CI
  for Python 3.10, 3.11 and 3.14, an up-to-date branch, and resolved conversations.
  Block deletion and force pushes.

The owner's authority to merge does not bypass required tests. No approving-review
count is required: GitHub does not permit authors to approve their own PRs. The
owner-only update rule controls merging instead. CODEOWNERS routes review requests
and identifies ownership; it does not grant access or replace branch rules.

Work on feature branches. Keep GitHub Actions enabled and verify check names against
actual runs when changing the workflow. Do not add broad app, write-role or maintain-
role bypasses. Review these rules if ownership moves to an organization or another
administrator is introduced. Owners can edit repository settings; these rules do
not protect against compromise of the owner's account or its authorized credentials.

## Releases and identity

The public name is Talent Alpha for ChatGPT and Codex; the repository name is
talent-alpha-openai. The installed plugin ID, skills and saved-data filenames retain
their existing names for compatibility. See the [identity decision](adr/0001-preserve-installed-identity.md).

Record host acceptance honestly. A package check or passing fictional fixture does
not verify live news, scheduled operation or durable saving. Account plugin updates
and GitHub release publishing require an explicit request; merging source is not
automatic publication of either.

Keep the original MIT license and attribution. Legacy integrations are historical
reference; the OpenAI package excludes their installation and sourcing guides.
