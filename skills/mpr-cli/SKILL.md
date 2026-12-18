---
name: mpr-cli
description: Query USDA MyMarketNews commodity reports and market data through the mpr CLI.
---

# MyMarketNews CLI

Use `mpr` for USDA MyMarketNews commodity reports, prices, and market information.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
mpr --version
mpr schema
mpr doctor
mpr auth status
mpr completion bash
mpr check-update
```

## Working guidance

- Specify the relevant commodity, market or location, and time period when researching prices.
- Keep units, report dates, and geographic coverage with any summary so figures remain interpretable.
- Do not assume API key names, configuration locations, or output options; use the CLI's documented setup and inspect its schema.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `mpr schema`; command paths omit the binary name._
- `reports` — Discover available reports
- `reports list` — List published reports
  - Flags: `--json` (bool), `--table` (bool), `--market` (string), `--office` (string), `--market-type` (string), `--refresh` (bool)
- `reports search` — Search report titles
  - Arguments: `term` (string)
  - Flags: `--regex` (bool), `--refresh` (bool)
- `reports show` — Show metadata for a report
  - Arguments: `slug-id` (string)
  - Flags: `--refresh` (bool)
- `get` — Fetch report data
  - Arguments: `slug-id` (string)
  - Flags: `--section` (string), `--all-sections` (bool), `--sort` (string), `--desc` (bool), `--where` ([]string), `--between` ([]string), `--in` ([]string), `--report-date` (string), `--pub-date` (string), `--report-year` (string), `--report-month` (string), `--limit-days` (int), `--chunk-days` (int), `--merge` (bool), `--format` (string)
- `corrections` — Fetch corrections for a report section
  - Arguments: `slug-id` (string)
  - Flags: `--since` (string), `--section` (string), `--all-sections` (bool), `--sort` (string), `--desc` (bool), `--where` ([]string), `--between` ([]string), `--in` ([]string), `--report-date` (string), `--pub-date` (string), `--report-year` (string), `--report-month` (string), `--limit-days` (int), `--chunk-days` (int), `--merge` (bool), `--format` (string)
- `recent` — Fetch recent report data
  - Arguments: `slug-id` (string)
  - Flags: `--last-days` (int), `--last-reports` (int), `--section` (string), `--all-sections` (bool), `--sort` (string), `--desc` (bool), `--where` ([]string), `--between` ([]string), `--in` ([]string), `--report-date` (string), `--pub-date` (string), `--report-year` (string), `--report-month` (string), `--limit-days` (int), `--chunk-days` (int), `--merge` (bool), `--format` (string)
- `email` — Request an emailed ZIP of CSV data
  - Arguments: `slug-id` (string)
  - Flags: `--to` (string), `--section` (string), `--all-sections` (bool), `--sort` (string), `--desc` (bool), `--where` ([]string), `--between` ([]string), `--in` ([]string), `--report-date` (string), `--pub-date` (string), `--report-year` (string), `--report-month` (string), `--limit-days` (int), `--chunk-days` (int), `--merge` (bool), `--format` (string)
- `timeseries` — Fetch time series data
  - Arguments: `slug-id` (string)
  - Flags: `--section` (string), `--all-sections` (bool), `--sort` (string), `--desc` (bool), `--where` ([]string), `--between` ([]string), `--in` ([]string), `--report-date` (string), `--pub-date` (string), `--report-year` (string), `--report-month` (string), `--limit-days` (int), `--chunk-days` (int), `--merge` (bool), `--format` (string)
- `price-alert` — Check report prices against a threshold
  - Arguments: `slug-id` (string)
  - Flags: `--section` (string), `--price-field` (string), `--date-field` (string), `--start` (string), `--end` (string), `--direction` (string), `--threshold` (float64)
- `compare` — Compare prices across historical periods
  - Arguments: `slug-id` (string)
  - Flags: `--section` (string), `--price-field` (string), `--date-field` (string), `--start-a` (string), `--end-a` (string), `--start-b` (string), `--end-b` (string)
- `version` — Show version information
- `url` — Print the composed API URL
  - Arguments: `slug-id` (string)
  - Flags: `--section` (string), `--all-sections` (bool), `--sort` (string), `--desc` (bool), `--where` ([]string), `--between` ([]string), `--in` ([]string), `--report-date` (string), `--pub-date` (string), `--report-year` (string), `--report-month` (string), `--limit-days` (int), `--chunk-days` (int), `--merge` (bool), `--format` (string)
- `curl` — Print an equivalent curl command
  - Arguments: `slug-id` (string)
  - Flags: `--section` (string), `--all-sections` (bool), `--sort` (string), `--desc` (bool), `--where` ([]string), `--between` ([]string), `--in` ([]string), `--report-date` (string), `--pub-date` (string), `--report-year` (string), `--report-month` (string), `--limit-days` (int), `--chunk-days` (int), `--merge` (bool), `--format` (string)
- `completion` — Generate shell completion script
  - Arguments: `shell` (string)
- `check-update` — Check for available updates
  - Flags: `--force` (bool)
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- Global flags: `--help` (kong.helpFlag), `--base-url` (string), `--timeout` (time.Duration), `--rps` (float64), `--cache-ttl` (time.Duration), `--cache-dir` (string), `--debug` (bool), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool)
<!-- END GENERATED CLI REFERENCE -->
