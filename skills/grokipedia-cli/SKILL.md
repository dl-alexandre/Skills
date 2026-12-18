---
name: grokipedia-cli
description: Search and read Grokipedia knowledge articles through the grokipedia CLI.
---

# Grokipedia CLI

Use `grokipedia` to search and read knowledge articles. Treat returned material as a source to verify when accuracy matters.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
grokipedia --version
grokipedia schema
grokipedia doctor
grokipedia auth status
grokipedia completion bash
grokipedia check-update
```

## Working guidance

- Search with the user's subject and use returned article identifiers as provided by the CLI.
- Distinguish article claims from independently verified facts, and cite the article when summarizing it.
- Do not assume private endpoints, contribution workflows, configuration variables, or output flags; inspect the schema first.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `grokipedia schema`; command paths omit the binary name._
- `search` — Search for pages in Grokipedia
  - Arguments: `query` (string)
  - Flags: `--limit` (int), `--offset` (int), `--format` (string)
- `page` — Retrieve a page by slug
  - Arguments: `slug` (string)
  - Flags: `--content` (bool), `--no-links` (bool), `--format` (string)
- `links` — List links from a page
  - Arguments: `slug` (string)
  - Flags: `--internal` (bool), `--external` (bool), `--tree` (bool), `--format` (string)
- `edits` — List edit requests
  - Flags: `--limit` (int), `--status` (string), `--exclude-user` ([]string), `--counts` (bool), `--format` (string)
- `edits-by-slug` — List edit requests for a page
  - Arguments: `slug` (string)
  - Flags: `--limit` (int), `--offset` (int), `--format` (string)
- `typeahead` — Typeahead search for page titles
  - Arguments: `query` (string)
  - Flags: `--limit` (int), `--format` (string)
- `constants` — List API constants and enums
  - Flags: `--format` (string)
- `suggest` — Suggest a new article
  - Arguments: `title` (string)
  - Flags: `--description` (string), `--content` (string), `--sources` (string), `--format` (string)
- `edit` — Suggest an edit to an existing article
  - Arguments: `slug` (string)
  - Flags: `--summary` (string), `--proposed-content` (string), `--original-content` (string), `--section-title` (string), `--evidence` ([]string), `--content` (string), `--original-text` (string), `--sources` (string), `--format` (string)
- `track` — Fetch and save a local article snapshot
  - Arguments: `slug` (string)
- `history` — List saved local article snapshots
  - Arguments: `slug` (string)
  - Flags: `--format` (string)
- `changes` — Compare the latest local article snapshots
  - Arguments: `slug` (string)
  - Flags: `--format` (string)
- `export` — Export a saved article snapshot without network access
  - Arguments: `slug` (string)
  - Flags: `--format` (string), `--output` (string)
- `list` — List pages (browse / discover)
  - Flags: `--limit` (int), `--offset` (int), `--category` (string), `--format` (string), `--count` (bool)
- `stats` — Show global Grokipedia statistics
  - Flags: `--format` (string)
- `preview` — Lightweight page preview
  - Arguments: `slug` (string)
  - Flags: `--format` (string)
- `tts` — List text-to-speech sections for an article
  - Arguments: `slug` (string)
  - Flags: `--format` (string)
- `random` — Show a random page
  - Flags: `--content` (bool), `--category` (string), `--format` (string)
- `doctor` — Run diagnostics (API, cache, config). Try 'grokipedia doctor -v' for details
  - Flags: `--offline` (bool)
- `completion` — Generate shell completion script
  - Arguments: `shell` (string)
- `version` — Show version information
- `check-updates` — Check for available updates
  - Flags: `--force` (bool)
- `schema` — Print the machine-readable command tree
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- `check-update` — Check for a newer release
  - Flags: `--force` (bool)
- Global flags: `--help` (kong.helpFlag), `--config-file` (string), `--api-url` (string), `--timeout` (int), `--no-cache` (bool), `--cache-dir` (string), `--cache-ttl` (int), `--verbose` (bool), `--debug` (bool), `--color` (string), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool)
<!-- END GENERATED CLI REFERENCE -->
