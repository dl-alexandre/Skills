---
name: usm-cli
description: Manage UniFi sites through the cloud-based UniFi Site Manager using the usm CLI.
---

# UniFi Site Manager CLI

Use `usm` for cloud Site Manager workflows across UniFi sites. Use `unifi` for a local Network controller.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
usm --version
usm schema
usm doctor
usm auth status
usm completion bash
usm check-update
```

## Working guidance

- Confirm whether the task concerns cloud Site Manager or a local controller before selecting a tool.
- Verify the target site before making changes that affect its configuration or operations.
- Do not assume API key names, config fields, or login commands; use the CLI's documented setup and inspect authentication status.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `usm schema`; command paths omit the binary name._
- `init` — Interactive configuration setup
  - Flags: `--force` (bool)
- `config` — Capture and compare configuration snapshots
- `config snapshot` — Save a secret-free configuration snapshot
  - Arguments: `site-id` (string)
  - Flags: `--output` (string)
- `config diff` — Compare two saved snapshots offline
  - Arguments: `before` (string), `after` (string)
- `health` — Report site and network health
- `health report` — Create a site network health report
  - Arguments: `site-id` (string)
- `sites` — Manage sites
- `sites list` — List all sites
  - Flags: `--page-size` (int), `--search` (string)
- `sites get` — Get a specific site
  - Arguments: `site-id` (string)
- `sites create` — Create a new site
  - Arguments: `name` (string)
  - Flags: `--description` (string)
- `sites update` — Update a site
  - Arguments: `site-id` (string)
  - Flags: `--name` (string), `--description` (string)
- `sites delete` — Delete a site
  - Arguments: `site-id` (string)
  - Flags: `--force` (bool)
- `sites health` — Get site health
  - Arguments: `site-id` (string)
- `sites stats` — Get site statistics
  - Arguments: `site-id` (string)
  - Flags: `--period` (string)
- `sites exec` — Execute a command across multiple sites
  - Flags: `--command` (string), `--sites` ([]string), `--all-sites` (bool)
- `sites compare` — Compare configurations between sites
  - Flags: `--sites` ([]string), `--output` (string)
- `sites report` — Generate a summary report of all sites
  - Flags: `--output` (string)
- `hosts` — Manage hosts/consoles
- `hosts list` — List all hosts
  - Flags: `--page-size` (int), `--search` (string)
- `hosts get` — Get a specific host
  - Arguments: `host-id` (string)
- `hosts health` — Get host health
  - Arguments: `host-id` (string)
- `hosts stats` — Get host statistics
  - Arguments: `host-id` (string)
  - Flags: `--period` (string)
- `hosts restart` — Restart a host
  - Arguments: `host-id` (string)
  - Flags: `--force` (bool)
- `devices` — Manage devices
- `devices list` — List all devices
  - Arguments: `site-id` (string)
  - Flags: `--page-size` (int), `--search` (string)
- `devices get` — Get a specific device
  - Arguments: `site-id` (string), `device-id` (string)
- `devices restart` — Restart a device
  - Arguments: `site-id` (string), `device-id` (string)
  - Flags: `--force` (bool)
- `devices upgrade` — Upgrade device firmware
  - Arguments: `site-id` (string), `device-id` (string)
  - Flags: `--force` (bool)
- `devices adopt` — Adopt a new device
  - Arguments: `site-id` (string), `mac-address` (string)
- `clients` — Manage clients
- `clients list` — List all clients
  - Arguments: `site-id` (string)
  - Flags: `--page-size` (int), `--wired-only` (bool), `--wireless-only` (bool), `--search` (string)
- `clients stats` — Get client statistics
  - Arguments: `site-id` (string), `mac-address` (string)
- `clients block` — Block a client
  - Arguments: `site-id` (string), `mac-address` (string)
- `clients unblock` — Unblock a client
  - Arguments: `site-id` (string), `mac-address` (string)
- `wlans` — Manage wireless networks
- `wlans list` — List all WLANs
  - Arguments: `site-id` (string)
  - Flags: `--page-size` (int), `--search` (string)
- `wlans get` — Get a specific WLAN
  - Arguments: `site-id` (string), `wlanid` (string)
- `wlans create` — Create a new WLAN
  - Arguments: `site-id` (string), `name` (string)
  - Flags: `--ssid` (string), `--security` (string), `--wlan-password` (string), `--vlan` (int), `--band` (string), `--hidden` (bool), `--pmf-mode` (string), `--wpa-3-support` (bool), `--mac-filter` (bool), `--mac-filter-policy` (string)
- `wlans update` — Update a WLAN
  - Arguments: `site-id` (string), `wlanid` (string)
  - Flags: `--name` (string), `--security` (string), `--wlan-password` (string), `--enabled` (bool), `--hidden` (bool), `--vlan` (int), `--band` (string), `--pmf-mode` (string)
- `wlans delete` — Delete a WLAN
  - Arguments: `site-id` (string), `wlanid` (string)
  - Flags: `--force` (bool)
- `alerts` — Manage alerts
- `alerts list` — List all alerts
  - Flags: `--site-id` (string), `--page-size` (int), `--archived` (bool), `--search` (string)
- `alerts ack` — Acknowledge an alert
  - Arguments: `site-id` (string), `alert-id` (string)
- `alerts archive` — Archive an alert
  - Arguments: `site-id` (string), `alert-id` (string)
- `events` — View events
- `events list` — List all events
  - Flags: `--site-id` (string), `--page-size` (int)
- `networks` — Manage networks
- `networks list` — List all networks
  - Arguments: `site-id` (string)
  - Flags: `--page-size` (int)
- `networks enable` — Enable a network
  - Arguments: `site-id` (string), `network-id` (string)
- `networks disable` — Disable a network
  - Arguments: `site-id` (string), `network-id` (string)
  - Flags: `--force` (bool)
- `whoami` — Show authenticated user information
- `version` — Show version information
  - Flags: `--check` (bool)
- `check-update` — Check for available updates
  - Flags: `--force` (bool)
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- `completion` — Generate a shell completion script
  - Arguments: `shell` (string)
- Global flags: `--help` (kong.helpFlag), `--format` (string), `--color` (string), `--no-headers` (bool), `--verbose` (bool), `--debug` (bool), `--api-key` (string), `--base-url` (string), `--timeout` (int), `--config-file` (string), `--local` (bool), `--host` (string), `--username` (string), `--password` (string), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool), `--profile` (string)
<!-- END GENERATED CLI REFERENCE -->
