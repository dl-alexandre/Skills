---
name: abc-cli
description: Manage Apple Business Connect listings with the abc CLI. Use for business locations, place cards, hours, and Apple Maps listing tasks.
---

# Apple Business Connect CLI

Use `abc` for work on Apple Business Connect listings, including business locations and place cards.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
abc --version
abc schema
abc doctor
abc auth status
abc completion bash
abc check-update
```

## Working guidance

- Confirm the business and location before changing listing information.
- Review proposed hours, contact details, categories, and media with the user before applying updates.
- Do not assume an authentication variable or login command; use the CLI's documented setup and check its status with `auth status`.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `abc schema`; command paths omit the binary name._
- `auth` — Manage authentication
- `auth login` — Store credentials in OS keyring
  - Flags: `--client-id` (string), `--client-secret` (string)
- `auth logout` — Remove credentials from OS keyring
  - Flags: `--force` (bool)
- `auth status` — Check authentication status
  - Flags: `--offline` (bool)
- `audit` — Content quality audit for locations
  - Arguments: `location-id` (string)
  - Flags: `--strict` (bool)
- `bimi` — BIMI (Brand Indicators) validation
- `bimi validate` — Validate SVG logo for BIMI compliance
  - Arguments: `file` (string)
  - Flags: `--fix` (bool)
- `doctor` — Run diagnostics and troubleshoot issues
  - Flags: `--show-all` (bool), `--offline` (bool)
- `locations` — Manage business locations
- `locations list` — List all locations
  - Flags: `--company-id` (string), `--limit` (int), `--page-token` (string), `--output-format` (string)
- `locations get` — Get a location by ID
  - Arguments: `id` (string)
  - Flags: `--output-format` (string)
- `locations create` — Create a new location
  - Arguments: `name` (string)
  - Flags: `--street` (string), `--city` (string), `--region` (string), `--postal-code` (string), `--country` (string), `--phone` (string), `--category` (string), `--dry-run` (bool), `--output-format` (string)
- `locations update` — Update a location
  - Arguments: `id` (string)
  - Flags: `--name` (string), `--phone` (string), `--dry-run` (bool), `--output-format` (string)
- `locations delete` — Delete a location
  - Arguments: `id` (string)
  - Flags: `--confirm` (bool), `--dry-run` (bool)
- `locations sync` — Sync locations from file (CSV/JSON)
  - Arguments: `file` (string)
  - Flags: `--dry-run` (bool), `--prune` (bool), `--confirm` (bool), `--workers` (int), `--rate-ms` (int), `--max-creates` (int), `--max-updates` (int), `--max-deletes` (int), `--max-create-percent` (string), `--max-update-percent` (string), `--max-delete-percent` (string), `--output-format` (string)
- `mail` — Manage Branded Mail and domain verification
- `mail check` — Check DNS records for Branded Mail readiness
  - Arguments: `domain` (string)
- `mail sync` — Sync multiple domains for verification
  - Arguments: `file` (string)
- `queue` — Manage offline operation queue
- `queue list` — List queued operations
  - Flags: `--status` (string)
- `queue status` — Show queue statistics
- `queue sync` — Process all pending operations
  - Flags: `--retry-failed` (bool)
- `queue clear` — Clear completed and canceled operations
  - Flags: `--force` (bool)
- `shell` — Interactive REPL mode
- `showcases` — Manage showcases
- `showcases list` — List showcases for a location
  - Arguments: `location-id` (string)
  - Flags: `--limit` (int), `--page-token` (string), `--output-format` (string)
- `showcases get` — Get a showcase by ID
  - Arguments: `location-id` (string), `showcase-id` (string)
  - Flags: `--output-format` (string)
- `showcases create` — Create a new showcase
  - Arguments: `location-id` (string), `title` (string)
  - Flags: `--description` (string), `--type` (string), `--output-format` (string)
- `showcases update` — Update a showcase
  - Arguments: `location-id` (string), `showcase-id` (string)
  - Flags: `--title` (string), `--description` (string), `--output-format` (string)
- `showcases delete` — Delete a showcase
  - Arguments: `location-id` (string), `showcase-id` (string)
  - Flags: `--confirm` (bool)
- `showcases sync` — Sync showcases from template (bulk)
  - Arguments: `template` (string)
  - Flags: `--data` (string), `--dry-run` (bool), `--confirm` (bool)
- `insights` — View location insights
- `insights get` — Get insights for a location
  - Arguments: `location-id` (string)
  - Flags: `--period` (string), `--start-date` (string), `--end-date` (string), `--output-format` (string)
- `insights export` — Export insights data for BI integration
  - Arguments: `location-id` (string)
  - Flags: `--days` (int), `--export-fmt` (string), `--output` (string)
- `insights heatmap` — Generate engagement heatmap visualization
  - Arguments: `location-id` (string)
  - Flags: `--output` (string), `--ascii` (bool), `--days` (int)
- `insights compare` — Compare insights between locations (A/B testing)
  - Arguments: `location-a` (string), `location-b` (string)
  - Flags: `--metric` (string), `--days` (int)
- `status` — View overall account status dashboard
  - Flags: `--summary` (bool), `--details` (bool), `--quiet` (bool), `--watch` (bool)
- `webhooks` — Manage Apple webhooks for real-time events
- `webhooks listen` — Start local server to receive webhook events
  - Flags: `--port` (int), `--secret` (string), `--slack` (string), `--discord` (string)
- `version` — Show version information
- `check-update` — Check for available updates
  - Flags: `--force` (bool)
- `completion` — Generate shell completion script
  - Arguments: `shell` (string)
- `schema` — Print the machine-readable command tree
- Global flags: `--help` (kong.helpFlag), `--config-file` (string), `--api-url` (string), `--timeout` (int), `--no-cache` (bool), `--cache-dir` (string), `--cache-ttl` (int), `--verbose` (bool), `--debug` (bool), `--format` (string), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool), `--profile` (string)
<!-- END GENERATED CLI REFERENCE -->
