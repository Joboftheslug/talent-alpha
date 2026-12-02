# Deliver existing files, then report what was confirmed

Use this after saved setup or a successful checked build. No upload, preview or
local export alone proves that settings will survive another chat.

1. Export settings/history with continuity.py, inspect it, and keep it with the
   card. Choose a new delivery manifest outside the installed package:

   <python> "<plugin-root>/skills/talent-alpha/scripts/delivery.py" prepare --bundle "<settings-and-history.json>" --card "<run>/overnight_card.html" --out "<run>/delivery-manifest.json"

   For setup omit --card. The manifest stores paths and hashes, not file contents.
   Never replace an existing manifest or recreate it to conceal changed files.
2. Discover the host's supported artifact tools. Try a real preview/download.
   If a file service reports missing authentication, stop that route; do not read
   credentials, invent a URL or repeat the same failed upload. Use another
   supported attachment/download route if available. Otherwise report partial
   delivery with the preserved paths and an inline result summary.
3. Write delivery-observations.json using only observed outcomes. For example:

   {"card":{"status":"preview_available","location":"actual preview identifier"},"settings":{"status":"failed","detail":"file service reported missing authentication"}}

   Allowed statuses: local_only, preview_available (card only), download_available,
   saved, failed. Success needs an actual location. Failed needs a reason. saved
   also needs a confirmation string recording the user's confirmation or a
   successful durable-storage operation; never infer saving from an upload or
   download button. Omit unavailable observations; they default to local_only.
4. Run the checker before delivery retries and after observing the result:

   <python> "<plugin-root>/skills/talent-alpha/scripts/delivery.py" check --manifest "<run>/delivery-manifest.json" --observations "<run>/delivery-observations.json"

   Changed/missing artifacts block retry. Exit 0 means a valid report: read its
   status. PARTIAL lists files still needing delivery. DELIVERED means the card
   is previewable/downloadable and settings are downloadable; it does not mean
   settings were saved. settings_saved is true only for confirmed saved status.
   The checker verifies local bytes, not the authenticity of host observations.
5. Report separately: card generated, card preview/download available, settings
   exported, settings download available, settings saved or unconfirmed. Explain
   any blocked route. For session storage, tell the user to save the bundle and
   attach it in the next chat. Never call local export durable storage.

On a retry, use the original manifest and unchanged files. Retry delivery only;
do not research, rescore, rebuild or update history. An unavailable older session
must be reported honestly; never invent recovery of missing settings or history.
