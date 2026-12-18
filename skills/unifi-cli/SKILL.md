---
name: unifi-cli
description: Manage local UniFi Network controllers with the unifi CLI.
---

# Local UniFi Controller CLI

Use `unifi` for a local UniFi Network controller. The separate `usm` CLI is for cloud Site Manager work.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
unifi --version
unifi schema
unifi doctor
unifi auth status
unifi completion bash
unifi check-update
```

## Working guidance

- Confirm the controller and site before inspecting or changing network state.
- Distinguish local-controller operations from cloud Site Manager operations.
- Do not assume configuration files, credential variables, controller endpoints, or unsupported security settings; use the CLI's documented setup and inspect diagnostics.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `unifi schema`; command paths omit the binary name._
- `init` — Interactive configuration setup
  - Flags: `--force` (bool), `--no-test` (bool)
- `config` — Capture and compare configuration snapshots
- `config snapshot` — Save a secret-free configuration snapshot
  - Flags: `--site` (string), `--output` (string)
- `config diff` — Compare two saved snapshots offline
  - Arguments: `before` (string), `after` (string)
- `health` — Report controller and network health
- `health report` — Create a site health report
  - Arguments: `site` (string)
- `ping` — Test connectivity to controller
- `sites` — Manage sites
- `sites list` — List all sites
- `sites stats` — Show site health and statistics
  - Arguments: `site` (string)
- `networks` — Manage networks/VLANs
- `networks list` — List all networks/VLANs
  - Flags: `--site` (string)
- `networks create` — Create a new network/VLAN
  - Arguments: `name` (string)
  - Flags: `--site` (string), `--vlan` (int), `--subnet` (string), `--purpose` (string), `--dhcp` (bool), `--guest` (bool)
- `networks enable` — Enable a network/VLAN
  - Arguments: `network-id` (string)
  - Flags: `--site` (string)
- `networks check` — Check QoS and Smart Queue settings on WAN networks
  - Flags: `--site` (string)
- `devices` — Manage devices
- `devices list` — List all devices
  - Flags: `--site` (string)
- `devices adopt` — Adopt a pending device by MAC address
  - Arguments: `mac` (string)
  - Flags: `--site` (string)
- `devices provision` — Provision (configure) a device
  - Arguments: `device-id` (string)
  - Flags: `--site` (string)
- `devices restart` — Restart a device by MAC address
  - Arguments: `mac` (string)
  - Flags: `--site` (string)
- `devices locate` — Flash device LED to locate it physically
  - Arguments: `mac` (string)
  - Flags: `--site` (string), `--duration` (int), `--stop` (bool)
- `devices forget` — Remove (forget) a device from the site
  - Arguments: `mac` (string)
  - Flags: `--site` (string), `--force` (bool)
- `clients` — Manage clients
- `clients list` — List connected clients
  - Flags: `--site` (string)
- `clients block` — Block a client by MAC address
  - Arguments: `mac` (string)
  - Flags: `--site` (string)
- `clients unblock` — Unblock a client by MAC address
  - Arguments: `mac` (string)
  - Flags: `--site` (string)
- `dns` — Manage local DNS records (split-horizon DNS)
- `dns list` — List all local DNS records
  - Flags: `--site` (string)
- `dns create` — Create a new DNS record (hostname override)
  - Arguments: `key` (string), `value` (string)
  - Flags: `--site` (string), `--type` (string)
- `dns update` — Update an existing DNS record
  - Arguments: `record-id` (string)
  - Flags: `--site` (string), `--key` (string), `--value` (string)
- `dns delete` — Delete a DNS record
  - Arguments: `record-id` (string)
  - Flags: `--site` (string), `--force` (bool)
- `dns enable` — Enable a DNS record
  - Arguments: `record-id` (string)
  - Flags: `--site` (string)
- `dns disable` — Disable a DNS record
  - Arguments: `record-id` (string)
  - Flags: `--site` (string)
- `firewall` — Manage firewall rules
- `firewall list` — List all firewall rules
  - Flags: `--site` (string)
- `firewall create` — Create a new firewall rule
  - Arguments: `name` (string)
  - Flags: `--site` (string), `--action` (string), `--protocol` (string), `--src-address` (string), `--dst-address` (string), `--dst-port` (string), `--rule-set` (string), `--description` (string), `--logging` (bool)
- `firewall enable` — Enable a firewall rule by ID
  - Arguments: `rule-id` (string)
  - Flags: `--site` (string)
- `firewall disable` — Disable a firewall rule by ID
  - Arguments: `rule-id` (string)
  - Flags: `--site` (string)
- `firewall delete` — Delete a firewall rule by ID
  - Arguments: `rule-id` (string)
  - Flags: `--site` (string), `--force` (bool)
- `traffic` — Manage traffic rules (QoS/bandwidth control)
- `traffic list` — List traffic rules
  - Flags: `--site` (string)
- `traffic enable` — Enable a traffic rule
  - Arguments: `rule` (string)
  - Flags: `--site` (string)
- `traffic disable` — Disable a traffic rule
  - Arguments: `rule` (string)
  - Flags: `--site` (string)
- `stats` — Show bandwidth and traffic statistics
- `stats bandwidth` — Show bandwidth usage statistics
  - Flags: `--site` (string), `--period` (string), `--device` (string), `--output` (string), `--sort-by` (string), `--top-n` (int)
- `settings` — Manage controller settings
- `settings list` — List controller/site settings
  - Flags: `--site` (string), `--category` (string)
- `settings get` — Get a specific setting value
  - Arguments: `key` (string)
  - Flags: `--site` (string)
- `settings optimize` — Diagnose and fix hardware offloading for full speed
  - Flags: `--site` (string), `--fix` (bool), `--force` (bool)
- `settings dpi` — Manage Deep Packet Inspection (DPI) settings
  - Flags: `--site` (string), `--status` (bool), `--enable` (bool), `--disable` (bool)
- `system` — System diagnostics and management
- `system diagnose` — Run comprehensive system health diagnostic
  - Flags: `--site` (string)
- `system restart` — Restart UniFi services
  - Arguments: `service` (string)
  - Flags: `--site` (string)
- `system ssh` — Execute SSH commands on UDM Pro Max
  - Arguments: `check-type` (string)
- `users` — Manage local UniFi users
- `users list` — List local UniFi users
- `users create` — Create a new local user
  - Arguments: `name` (string)
  - Flags: `--user` (string), `--email` (string), `--user-password` (string), `--role` (string), `--is-admin` (bool)
- `users delete` — Delete a local user
  - Arguments: `user-id` (string)
  - Flags: `--force` (bool)
- `users set-password` — Set password for a user
  - Arguments: `user` (string)
  - Flags: `--new-password` (string)
- `backups` — Manage controller backups
- `backups list` — List available backups
- `backups create` — Create a manual backup
  - Flags: `--encrypt` (bool)
- `backups download` — Download a backup file
  - Arguments: `backup` (string)
  - Flags: `--output` (string)
- `backups restore` — Restore from a backup
  - Arguments: `backup` (string)
  - Flags: `--force` (bool)
- `firmware` — Manage device firmware
- `firmware list` — List firmware status for all devices
- `firmware upgrade` — Upgrade firmware for a device
  - Arguments: `device` (string)
  - Flags: `--version` (string)
- `port` — Manage switch ports
- `port list` — List switch ports with status
  - Flags: `--device` (string), `--site` (string)
- `port set` — Configure port settings
  - Arguments: `port-id` (string)
  - Flags: `--profile` (string), `--poe` (string), `--enable` (bool), `--disable` (bool)
- `hotspot` — Manage hotspot guests
- `hotspot list` — List hotspot guests
- `hotspot authorize` — Authorize a guest
  - Arguments: `mac` (string)
  - Flags: `--duration` (int)
- `hotspot unauthorize` — Unauthorize a guest
  - Arguments: `mac` (string)
- `hotspot kick` — Kick a guest from the network
  - Arguments: `mac` (string)
- `wlan` — Manage wireless networks (SSIDs)
- `wlan list` — List wireless networks
  - Flags: `--site` (string)
- `wlan create` — Create a new wireless network (SSID)
  - Arguments: `name` (string)
  - Flags: `--site` (string), `--wifi-password` (string), `--network` (string), `--guest` (bool), `--security` (string), `--hide-ssid` (bool), `--band` (string)
- `wlan enable` — Enable a wireless network
  - Arguments: `wlan` (string)
  - Flags: `--site` (string)
- `wlan disable` — Disable a wireless network
  - Arguments: `wlan` (string)
  - Flags: `--site` (string)
- `wlan set-pass` — Set wireless network password
  - Arguments: `wlan` (string), `password` (string)
  - Flags: `--site` (string)
- `wlan delete` — Delete a wireless network
  - Arguments: `wlan` (string)
  - Flags: `--site` (string), `--force` (bool)
- `vouchers` — Manage hotspot vouchers
- `vouchers list` — List vouchers
  - Flags: `--site` (string)
- `vouchers create` — Create new vouchers
  - Flags: `--site` (string), `--count` (int), `--duration` (int), `--quota` (int), `--note` (string)
- `vouchers delete` — Delete vouchers
  - Arguments: `id` (string)
  - Flags: `--site` (string), `--expired` (bool)
- `version` — Show version information
  - Flags: `--check` (bool)
- `check-update` — Check for available updates
  - Flags: `--force` (bool)
- `completion` — Generate shell completion scripts
  - Arguments: `shell` (string)
- `watch` — Real-time monitoring of devices and clients
  - Flags: `--site` (string), `--type` (string), `--interval` (int), `--filter` (string)
- `wi-fi` — WiFi optimization and analysis
- `wi-fi optimize` — Analyze WiFi and show optimization recommendations
  - Flags: `--site` (string), `--apply-all` (bool)
- `wi-fi set-band-steering` — Configure band steering
  - Arguments: `wlan` (string)
  - Flags: `--site` (string), `--mode` (string)
- `wi-fi set-airtime-fairness` — Enable/disable airtime fairness
  - Arguments: `wlan` (string)
  - Flags: `--site` (string), `--enable` (bool), `--disable` (bool)
- `wi-fi set-io-t-optimize` — Enable/disable IoT optimization
  - Arguments: `wlan` (string)
  - Flags: `--site` (string), `--enable` (bool), `--disable` (bool)
- `schema` — Print the machine-readable command tree
- `doctor` — Inspect local settings without contacting the service
  - Flags: `--offline` (bool)
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- Global flags: `--help` (kong.helpFlag), `--base-url` (string), `--username` (string), `--password` (string), `--api-key` (string), `--timeout` (int), `--format` (string), `--color` (string), `--no-headers` (bool), `--verbose` (bool), `--debug` (bool), `--insecure-skip-verify` (bool), `--is-uni-fi-os` (bool), `--config-file` (string), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool), `--profile` (string)
<!-- END GENERATED CLI REFERENCE -->
