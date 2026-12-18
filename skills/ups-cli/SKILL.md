---
name: ups-cli
description: Track UPS shipments and manage shipping workflows through the ups CLI.
---

# UPS CLI

Use `ups` for UPS shipment tracking and shipping tasks supported by the installed CLI.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
ups --version
ups schema
ups doctor
ups auth status
ups completion bash
ups check-update
```

## Working guidance

- Confirm the shipment, origin, destination, and requested service before taking a shipping action.
- Treat label creation, pickup changes, and other operational changes as user-authorized actions; confirm their details before submitting.
- Do not assume API credential names, authentication fields, or command flags; use the CLI's documented setup and inspect its schema.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `ups schema`; command paths omit the binary name._
- `version` — Show version information
- `check-update` — Check for available updates
  - Flags: `--force` (bool)
- `completion` — Generate shell completion script
  - Arguments: `shell` (string)
- `track` — Track one or more UPS shipments
  - Arguments: `tracking-numbers` ([]string)
  - Flags: `--file` (string), `--raw` (bool)
- `exceptions` — Report delivery exceptions for UPS shipments
  - Arguments: `tracking-numbers` ([]string)
  - Flags: `--file` (string)
- `rate` — Get shipping rates
  - Flags: `--from` (string), `--to` (string), `--weight` (string), `--country-from` (string), `--country-to` (string), `--weight-unit` (string), `--service` (string), `--compare` (bool), `--shipper` (string), `--raw` (bool)
- `ship` — Create or validate shipments
  - Flags: `--from` (string), `--to` (string), `--shipper` (string), `--country-from` (string), `--country-to` (string), `--weight` (string), `--weight-unit` (string), `--service` (string), `--account` (string), `--request-id` (string), `--label-format` (string), `--label-out` (string), `--force` (bool), `--validate` (bool), `--create` (bool), `--confirm-production` (bool), `--confirm-charge` (bool), `--raw` (bool)
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- Global flags: `--help` (kong.helpFlag), `--config-file` (string), `--api-url` (string), `--timeout` (int), `--no-cache` (bool), `--cache-dir` (string), `--cache-ttl` (int), `--verbose` (bool), `--debug` (bool), `--format` (string), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool), `--profile` (string)
<!-- END GENERATED CLI REFERENCE -->
