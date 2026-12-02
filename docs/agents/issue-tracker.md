# Issue tracker: GitHub

Issues and specifications live in GitHub Issues for `Joboftheslug/talent-alpha-openai`:
https://github.com/Joboftheslug/talent-alpha-openai/issues

## Conventions

- Use the connected GitHub tools when they support the operation. Otherwise use an authenticated `gh` CLI and explicitly target `Joboftheslug/talent-alpha-openai` with `--repo`.
- Read an issue's title, body, labels and comments before working on it.
- Create one issue per actionable ticket. Link related specifications, parent issues and dependencies.
- Use native sub-issues and issue dependencies when available. Otherwise put `Part of #<parent>` and `Blocked by: #<number>, #<number>` near the top of the issue body and list children in the parent issue.
- A ticket is unblocked when all its blockers are closed.
- Apply or remove labels as the work changes. Before closing an issue, post the outcome as a comment; handle commenting and closing as separate operations.
- Keep multiline issue bodies and comments in a UTF-8 file when using `gh`, and pass it with `--body-file`.
- Always check the target repository before writing. Never publish this project's work to `mattpocock/skills`.

## Skill operations

When a skill says "publish to the issue tracker", create an issue in this repository. When it says "fetch the relevant ticket", read the matching issue and its comments.

## Pull requests as a triage surface

**PRs as a request surface: no.**

## Wayfinding operations

If `/wayfinder` is installed, use one map issue labelled `wayfinder:map`, with one child issue per ticket. Use `wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling` or `wayfinder:task` for ticket types. Follow native sub-issue ordering, or the parent's task list when sub-issues are unavailable.

Choose the first open, unassigned child with no open blocker. Claim it by assigning it to the driving developer before working. Resolve it by posting the answer, closing the issue, then adding a short result and link to the map's Decisions-so-far section.
