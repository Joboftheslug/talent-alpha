# Preserve installed identity when renaming the OpenAI edition

The public repository is renamed to Joboftheslug/talent-alpha-openai and the product
is presented as Talent Alpha for ChatGPT and Codex. Plugin/module IDs, skill names,
profile names and history paths retain talent-alpha and onepromptman-profile.md:
they identify existing installations and saved data, so a cosmetic rename must not
orphan history or reset deduplication. Renaming every internal identifier was
rejected in favor of compatibility; original attribution and MIT licensing remain.
