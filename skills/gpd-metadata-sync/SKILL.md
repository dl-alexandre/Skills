---
name: gpd-metadata-sync
description: Plan Google Play listing, localization, and asset synchronization with supported gpd commands.
---

# Google Play Metadata Sync

Use this skill to update store listings, translations, screenshots, or other app assets.

## Workflow

1. Confirm the app, locales, and fields or assets the user wants changed.
2. Use supported read operations from the generated `gpd-cli` reference to inspect current values.
3. Prepare and review the proposed metadata and asset changes before sending them.
4. Verify the resulting listing after the update.

Keep locale and asset coverage explicit. Do not assume a Fastlane-compatible command, file layout, field name, or overwrite-protection flag unless the current schema confirms it.
