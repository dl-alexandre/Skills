---
name: aca-cli
description: Use the aca CLI to configure and call Apple's Advanced Commerce API for subscription changes, migrations, cancellations, revocations, and transaction refund requests.
---

# Advance Commerce CLI

Use `aca` to work with Apple's Advanced Commerce API. It sends signed App Store Server requests using an App Store Connect API key.

## Configure

Initialize the local configuration with the issuer ID, key ID, app bundle ID, and path to the `.p8` private key:

```bash
aca config init \
  --issuer <issuer-id> \
  --kid <key-id> \
  --bid <bundle-id> \
  --p8 <private-key-path> \
  --env sandbox
aca config validate
```

Use `--env prod` for production. The config is stored in the user's config directory; pass `--config <path>` to use a different file. Do not print or expose private key contents.

## Inspect requests safely

Use `--dry-run` to review the method, URL, and request body before sending a mutation:

```bash
aca sub cancel <transaction-id> --json @cancel.json --dry-run
```

JSON payloads can be supplied inline with `--json '{...}'` or from a file with `--json @file.json`.

## Subscription operations

```bash
aca sub change-price <transaction-id> --sku <sku> --price <milliunits> --currency USD --storefront USA
aca sub change-metadata <transaction-id> --json @metadata.json
aca sub migrate <transaction-id> --json @migrate.json
aca sub cancel <transaction-id> --json @cancel.json
aca sub revoke <transaction-id> --json @revoke.json --yes
```

## Transaction refund requests

```bash
aca tx request-refund <transaction-id>
```

Use `aca --help` and the relevant command's `--help` for current flags and payload requirements. Do not retry a mutation until its previous result is understood.
