---
name: aca-cli
description: Work with Apple's Advanced Commerce API through the aca CLI. Use for subscription changes, migrations, cancellations, revocations, and refund requests.
---

# Advance Commerce CLI

Use `aca` for Apple's Advanced Commerce operations. Treat subscription and transaction mutations as consequential changes.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
aca --version
aca schema
aca doctor
aca auth status
aca completion bash
aca check-update
```

## Working guidance

- Confirm the app, environment, transaction, and intended operation before changing commerce state.
- Review the current transaction state and the exact effect of a mutation before submitting it.
- Do not assume credential names, configuration flags, or a dry-run option; use the CLI's documented setup and inspect its schema.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `aca schema`; command paths omit the binary name._
- `config` — Manage CLI configuration
- `config show` — Print current config
- `config init` — Write config file
  - Flags: `--issuer` (string), `--kid` (string), `--bid` (string), `--p8` (string)
- `config validate` — Validate config
- `sub` — Subscription operations
- `sub report` — Report subscription status and lifecycle from the App Store Server API
  - Arguments: `transaction-id` (string)
- `sub change-price` — Change subscription price
  - Arguments: `transaction-id` (string)
  - Flags: `--request-id` (string), `--currency` (string), `--storefront` (string), `--sku` (string), `--price` (int64)
- `sub change-metadata` — Change subscription metadata
  - Arguments: `transaction-id` (string)
  - Flags: `--json` (string), `--request-id` (string)
- `sub migrate` — Migrate subscription
  - Arguments: `transaction-id` (string)
  - Flags: `--json` (string), `--request-id` (string)
- `sub revoke` — Revoke subscription
  - Arguments: `transaction-id` (string)
  - Flags: `--json` (string), `--request-id` (string), `--yes` (bool)
- `sub cancel` — Cancel subscription
  - Arguments: `transaction-id` (string)
  - Flags: `--json` (string), `--request-id` (string), `--path` (string)
- `tx` — Transaction operations
- `tx investigate` — Investigate transaction details, history, and refunds
  - Arguments: `transaction-id` (string)
- `tx request-refund` — Request transaction refund
  - Arguments: `transaction-id` (string)
  - Flags: `--request-id` (string)
- `raw` — Low-level Advanced Commerce calls
- `raw post` — POST arbitrary Advanced Commerce path
  - Arguments: `path` (string)
  - Flags: `--json` (string)
- `version` — Show version information
- `update` — Check for available updates
  - Flags: `--force` (bool)
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- `check-update` — Check for a newer release
  - Flags: `--force` (bool)
- `completion` — Generate a shell completion script
  - Arguments: `shell` (string)
- Global flags: `--help` (kong.helpFlag), `--config` (string), `--env` (string), `--dry-run` (bool), `--version` (bool), `--output` (string), `--quiet` (bool), `--no-input` (bool)
<!-- END GENERATED CLI REFERENCE -->
