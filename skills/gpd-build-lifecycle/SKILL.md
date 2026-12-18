---
name: gpd-build-lifecycle
description: Track Google Play build processing and release state using supported gpd commands.
---

# Google Play Build Lifecycle

Use this skill to follow an app build from upload through processing and availability on a track.

## Workflow

1. Confirm the app, artifact, version code, and intended track.
2. Use the generated `gpd-cli` reference to locate the supported upload and status commands.
3. Check processing and track state before attempting a dependent release action.
4. Confirm the build and rollout details with the user before publishing, halting, or rolling back.

Do not assume a status command, retention behavior, release flag, or version-code rule beyond what the current CLI schema and Google Play state establish.
