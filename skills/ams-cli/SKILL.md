---
name: ams-cli
description: Query Apple Maps Server through the ams CLI for geocoding, search, directions, and place information.
---

# Apple Maps Server CLI

Use `ams` for Apple Maps geospatial queries, including geocoding, place search, and directions.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
ams --version
ams schema
ams doctor
ams auth status
ams completion bash
ams check-update
```

## Working guidance

- Preserve the user's original address or coordinates when resolving an ambiguous place.
- Check coordinate order, units, and requested travel mode in the schema before forming a query.
- Do not assume token variable names or token setup commands; use the CLI's documented setup and inspect authentication status.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `ams schema`; command paths omit the binary name._
- `auth` — Manage Apple Maps authentication
- `auth token` — Exchange a Maps token for an access token
  - Flags: `--raw` (bool), `--json` (bool)
- `auth check` — Check token status and expiry
  - Flags: `--token` (string)
- `auth jwt` — Generate an ES256 JWT from a private key
  - Flags: `--team-id` (string), `--private-key` (string), `--key-id` (string), `--origin` (string), `--env` (bool)
- `geocode` — Geocode an address
  - Arguments: `address` ([]string)
  - Flags: `--csv` (bool), `--output` (string), `--max-queries` (int), `--json` (bool), `--limit` (int), `--file` (string), `--concurrency` (int)
- `reverse` — Reverse geocode coordinates
  - Arguments: `coordinates` (string)
  - Flags: `--json` (bool), `--limit` (int)
- `directions` — Get directions between locations
  - Arguments: `origin` (string), `destination` (string)
  - Flags: `--json` (bool), `--mode` (string), `--eta` (bool)
- `search` — Search for places
  - Arguments: `query` ([]string)
  - Flags: `--near` (string), `--region` (string), `--near-address` (string), `--limit` (int), `--category` (string), `--json` (bool), `--no-cache` (bool)
- `cache` — Manage the geocode cache
- `cache stats` — Show cache statistics
- `cache clear` — Clear cached entries
- `snapshot` — Generate a static map image
  - Arguments: `center` (string)
  - Flags: `--zoom` (int), `--size` (string), `--format` (string), `--output` (string)
- `unified` — Search and generate a snapshot
  - Arguments: `query` ([]string)
  - Flags: `--near` (string), `--zoom` (int), `--output` (string)
- `config` — Manage CLI configuration
- `config get` — Get a configuration value
  - Arguments: `key` (string)
- `config set` — Set a configuration value
  - Arguments: `key` (string), `value` (string)
- `config list` — List configuration values
- `config path` — Show the config file path
- `ping` — Check API connectivity
  - Flags: `--request-id` (bool)
- `check-update` — Check for available updates
  - Flags: `--force` (bool), `--clear` (bool)
- `version` — Show version information
- `help` — Show help for a command
  - Arguments: `command` ([]string)
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- `completion` — Generate a shell completion script
  - Arguments: `shell` (string)
- Global flags: `--help` (kong.helpFlag), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool), `--profile` (string)
<!-- END GENERATED CLI REFERENCE -->
