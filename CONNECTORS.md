# Capabilities and evidence

Talent Alpha uses actual host tools, discovered at runtime. It does not require a
specific search-tool name, a model alias, a paid API key or a background service.

| Capability | Setup | Full scan |
| --- | --- | --- |
| Read packaged resources and run Python 3.10+ | Required to validate saved settings | Required |
| Writable workspace outside installation | Required | Required |
| Native web search | Optional | Required for live research; excluded from fixture |
| Independent fresh agent contexts | Optional | Required |
| Durable storage | Optional with explicit export/restore | Optional with explicit export/restore |

Python's capability checker validates local paths and storage against an explicit
host-observation record. It does not call remote search or establish account access.
Missing tools block the dependent stage, and failed research is not an empty result.

## Evidence tiers

- Filed: a dated official WARN filing, supported by the primary government document.
- Reported: dated news/search coverage, single-source until corroborated.
- Company-stated: saved facts from the hiring company's profile, not independent research.

Preserve the original event URL, title, snippet and date. Search coverage of a
filing is not automatically the filing. A source naming a company is not evidence
that a particular person is available.

The original authenticated WARN Firehose/Perplexity/Gmail/Anthropic integrations
belong to the retained legacy n8n route. No such service is connected by installing
this OpenAI package. See the archived guide at https://github.com/Joboftheslug/talent-alpha-openai/blob/main/docs/setup.md for that historical route.
