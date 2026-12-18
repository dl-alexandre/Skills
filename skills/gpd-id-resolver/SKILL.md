---
name: gpd-id-resolver
description: Resolve Google Play app, track, release, and monetization identifiers with supported gpd commands.
---

# Google Play ID Resolver

Use this skill when a Google Play operation requires a specific app, track, release, product, subscription, or tester identifier.

## Resolution guidance

- Prefer identifiers returned by supported read operations over guessing from display names.
- Verify that each identifier belongs to the intended app and environment before using it in a mutation.
- Use the generated `gpd-cli` reference to find available lookup commands and required arguments.
- Keep returned IDs and account data scoped to the task.

Do not assume a package flag, ID format, alias, or list-all option unless the schema includes it.
