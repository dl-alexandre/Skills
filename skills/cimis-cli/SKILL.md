---
name: cimis-cli
description: Query California Irrigation Management Information System weather data through the cimis CLI for stations, weather observations, and evapotranspiration.
---

# CIMIS CLI

Use `cimis` to work with California CIMIS station and weather data for irrigation planning.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
cimis --version
cimis schema
cimis doctor
cimis auth status
cimis completion bash
cimis check-update
```

## Working guidance

- Confirm the station and date range before requesting observations.
- Keep units and time intervals explicit when comparing weather data or estimating irrigation needs.
- Do not assume an API key variable or setup command; use the CLI's documented setup and inspect authentication status.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `cimis schema`; command paths omit the binary name._
- `version` — Show version information
- `check-updates` — Check for available updates
  - Flags: `--force` (bool), `--json` (bool)
- `init` — Initialize a local CIMIS database
- `fetch` — Fetch recent data for one station
  - Flags: `--station` (int), `--days` (int), `--hourly` (bool)
- `fetch-streaming` — Fetch and store data using the streaming API
  - Flags: `--stations` (string), `--year` (int), `--start` (string), `--end` (string), `--concurrency` (int), `--gzip` (bool), `--format` (string), `--dry-run` (bool), `--perf` (bool), `--allocs` (bool), `--retries` (int), `--out` (string)
- `ingest` — Ingest daily data into the local database
  - Flags: `--station` (int), `--year` (int), `--compression` (int)
- `ingest-opt` — Ingest daily data using optimized encoding
  - Flags: `--station` (int), `--year` (int), `--compression` (int)
- `query` — Query locally stored data
  - Flags: `--station` (int), `--start` (string), `--end` (string), `--hourly` (bool), `--perf` (bool), `--cache` (string)
- `stats` — Show database statistics
- `verify` — Verify database contents
- `profile` — Profile CIMIS CLI operations
  - Flags: `--cpu` (string), `--heap` (string), `--allocs` (string), `--goroutines` (string), `--mutex` (string), `--duration` (time.Duration), `--server` (string), `--stats` (bool), `--station` (int), `--year` (int)
- `export` — Export locally stored daily weather data
  - Flags: `--stations` (string), `--start` (string), `--end` (string), `--format` (string), `--out` (string)
- `irrigation-report` — Summarize crop water demand from stored weather data
  - Flags: `--station` (int), `--start` (string), `--end` (string), `--kc` (float64), `--effective-rainfall-mm` (float64), `--out` (string)
- `schedule` — Manage local scheduled weather exports
- `schedule add` — Save a local recurring export definition
  - Arguments: `name` (string)
  - Flags: `--cron` (string), `--stations` (string), `--days-back` (int), `--format` (string), `--out` (string)
- `schedule list` — List saved export definitions
- `schedule run` — Run one saved export definition now
  - Arguments: `name` (string)
- `schedule remove` — Remove a saved export definition
  - Arguments: `name` (string)
- `register` — Open the CIMIS registration page
- `login` — Open the CIMIS login page
- `api-docs` — Open CIMIS API documentation
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- `check-update` — Check for a newer release
  - Flags: `--force` (bool), `--json` (bool)
- `completion` — Generate a shell completion script
  - Arguments: `shell` (string)
- Global flags: `--help` (kong.helpFlag), `--data-dir` (string), `--app-key` (string), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool), `--profile` (string)
<!-- END GENERATED CLI REFERENCE -->
