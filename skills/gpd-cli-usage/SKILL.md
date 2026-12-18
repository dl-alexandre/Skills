---
name: gpd-cli-usage
description: Discover and use the supported Google Play Developer CLI commands, arguments, and flags.
---

# GPD CLI Usage

Use the generated command reference in `gpd-cli` as the source for current command paths and options. It is built from `gpd schema` for the installed CLI version.

## Reliable command discovery

- Check the installed version and schema before choosing a command.
- Use `gpd doctor` and `gpd auth status` to diagnose setup and authentication.
- Treat names, arguments, and flags absent from the generated reference as unsupported until the schema confirms them.
- Do not infer output defaults, exit codes, global flags, or safety switches from examples for another version.

For release, metadata, pricing, and submission workflows, use the relevant focused GPD skill after confirming the available command syntax.
