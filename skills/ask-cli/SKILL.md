---
name: ask-cli
description: Query App Store Connect App StoreKit APIs through the ask CLI for products, subscriptions, and transaction information.
---

# App StoreKit CLI

Use `ask` for App StoreKit information such as in-app purchase products, subscriptions, and transaction state.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
ask --version
ask schema
ask doctor
ask auth status
ask completion bash
ask check-update
```

## Working guidance

- Confirm the app and requested product or subscription before looking up transaction details.
- Minimize the customer information included in requests and in returned summaries.
- Do not assume environment variable names or an interactive login command; use the CLI's documented setup and check authentication status.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `ask schema`; command paths omit the binary name._
- `config` — Manage configuration
- `config init` — Initialize config file
  - Flags: `--path` (string)
- `config validate` — Validate configuration
- `transaction` — Transaction operations
- `transaction get` — Get transaction info
  - Flags: `--transaction-id` (string)
- `transaction history` — Get transaction history
  - Flags: `--transaction-id` (string), `--revision` (string), `--start-date` (string), `--end-date` (string), `--product-id` ([]string), `--product-type` ([]string), `--sort` (string), `--subscription-group-id` ([]string), `--ownership-type` (string), `--revoked` (*bool), `--version` (string)
- `transaction investigate` — Combine transaction info, full history, and refund history
  - Flags: `--transaction-id` (string)
- `transaction app` — Get app transaction info
  - Flags: `--transaction-id` (string)
- `transaction app-account-token` — Set app account token
  - Flags: `--original-transaction-id` (string), `--body` (string)
- `notification` — Notification operations
- `notification history` — Get notification history
  - Flags: `--body` (string), `--pagination-token` (string)
- `notification test` — Request test notification
- `notification test-status` — Get test notification status
  - Flags: `--test-notification-token` (string)
- `refund` — Refund operations
- `refund history` — Get refund history
  - Flags: `--transaction-id` (string), `--revision` (string)
- `subscription` — Subscription operations
- `subscription status` — Get all subscription statuses
  - Flags: `--transaction-id` (string), `--status` ([]string)
- `subscription report` — Report current subscription status and transaction lifecycle
  - Flags: `--transaction-id` (string)
- `subscription extend` — Extend subscription renewal date
  - Flags: `--original-transaction-id` (string), `--body` (string)
- `subscription extend-mass` — Extend renewal date for all active subscribers
  - Flags: `--body` (string), `--yes` (bool)
- `subscription extend-status` — Get status of renewal date extension request
  - Flags: `--product-id` (string)
- `order` — Order operations
- `order lookup` — Look up order id
  - Flags: `--order-id` (string)
- `messaging` — Retention messaging operations
- `messaging image` — Image operations
- `messaging image list` — List images
- `messaging image upload` — Upload image
  - Flags: `--image-id` (string), `--file` (string)
- `messaging image delete` — Delete image
  - Flags: `--image-id` (string), `--yes` (bool)
- `messaging message` — Message operations
- `messaging message list` — List messages
- `messaging message upload` — Upload message
  - Flags: `--message-id` (string), `--body` (string)
- `messaging message delete` — Delete message
  - Flags: `--message-id` (string), `--yes` (bool)
- `messaging default` — Default message configuration
- `messaging default configure` — Configure default message
  - Flags: `--product-id` (string), `--locale` (string), `--body` (string)
- `messaging default delete` — Delete default message
  - Flags: `--product-id` (string), `--locale` (string), `--yes` (bool)
- `consumption` — Consumption information
- `consumption send` — Send consumption information (v2)
  - Flags: `--transaction-id` (string), `--body` (string)
- `consumption send-v1` — Send consumption information (v1)
  - Flags: `--transaction-id` (string), `--body` (string)
- `external` — External purchase reporting
- `external send` — Send external purchase report
  - Flags: `--body` (string)
- `external get` — Retrieve external purchase report
- `completion` — Generate shell completion scripts
- `completion bash` — Generate bash completions
- `completion zsh` — Generate zsh completions
- `completion fish` — Generate fish completions
- `completion powershell` — Generate powershell completions
- `check-updates` — Check for available updates
  - Flags: `--force` (bool)
- `version` — Print the ask version
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- `check-update` — Check for a newer release
  - Flags: `--force` (bool)
- Global flags: `--help` (kong.helpFlag), `--config` (string), `--format` (string), `--jq` (string), `--table-columns` ([]string), `--request-id` (string), `--timeout` (time.Duration), `--debug` (bool), `--dry-run` (bool), `--issuer-id` (string), `--key-id` (string), `--bundle-id` (string), `--private-key-path` (string), `--private-key` (string), `--env` (string), `--max-retries` (int), `--retry-backoff-ms` (int), `--version` (bool), `--output` (string), `--quiet` (bool), `--no-input` (bool), `--profile` (string)
<!-- END GENERATED CLI REFERENCE -->
