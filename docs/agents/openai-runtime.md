# OpenAI runtime contract

This contract defines the intended execution behavior for Talent Alpha in Codex and ChatGPT. Verify each host before claiming support.

## Discover capabilities before a run

Find the actual search, file, Python, agent and user-input tools exposed by the current host. Use connected tools when they support the requested operation. Do not assume Claude tool names or registered Claude agent types exist.

Resolve Python 3.10 or newer using the host's bundled runtime when available, then normal executable discovery. A missing command on PATH alone does not establish that Python is unavailable.

Resolve packaged resources from the loaded skill or plugin location. Keep those resources read-only. Use a distinct writable working location for profiles, target files, run artifacts, cards and event history. Quote file paths safely on Windows and POSIX hosts.

If search, required resources, Python, writable storage or independent agent contexts are unavailable, explain what is blocked. Setup may still collect a draft profile when safe. Do not turn missing tools into an empty successful scan.

## Model and reviewer roles

Use the user's configured, permitted OpenAI model choices. Do not carry Claude model aliases into the OpenAI workflow or silently select unavailable replacements. Record the actual host and model identities where exposed.

Load the scanner, Advocate, Skeptic and critic briefs explicitly. Run the scanner first, then the deterministic source join.

Give Advocate and Skeptic the same trusted input in separate fresh contexts. Withhold both verdicts until the initial independent passes finish. Parallel execution is preferred; sequential execution is valid only with fresh contexts and no sharing of the other judge's verdict.

Use separate output paths and scope each brief to its own inputs. Do not claim tool or filesystem permissions are enforced when only instructions provide the restriction.

The critic reviews each verdict separately and reports findings without editing producer output. Keep the existing repair limits and earlier verdicts. Unresolved blocking findings stop the checked build.

## Evidence and checked output

Preserve source IDs, URLs, dates and evidence classifications. News about a company does not prove that a named person is available. Keep company-level research distinct from individual candidate decisions.

Use the existing production builder to validate, render and record outcomes. Never bypass a failed build with lower-level rendering or state-recording commands. Preserve held items and the reasons for holding them.

## Settings and history

Reuse the confirmed profile and targets. Preserve saved-data formats, including existing profile filenames. Keep each role's history separate, process multi-role runs sequentially and restore the previously active role afterwards.

Never run jobs concurrently against the same state or output location.

In Codex, use and verify a stable working folder. In ChatGPT, inspect actual storage capabilities rather than assuming files persist between chats. If cross-session durability is unavailable, return an explicit settings-and-history export and explain how to restore it. Validate target identity and structure before restoring; do not overwrite existing state silently.

A checked local card and its recorded history do not prove successful transfer to another host. Preserve output for delivery retries and report partial delivery accurately.

## Delivery and later actions

Present the HTML card through an available file preview or download and give a concise inline summary with held-item reasons. Runtime data stays outside the source repository.

Keep profiles and settings private to the chosen working location. Do not claim an email, schedule, sourcing handoff or external update succeeded unless the user requested it and the operation actually completed.

Test on-demand runs first. Scheduling, automatic sourcing-tool actions and migrating legacy n8n model nodes require separate work and acceptance evidence.

## Compatibility claims

Use PASS, FAIL, BLOCKED or UNSUPPORTED for host acceptance results. A package that loads is not an end-to-end pass. A Codex pass does not establish ChatGPT support. Record the actual client, relevant tools and models, storage route, artifacts and check results.
