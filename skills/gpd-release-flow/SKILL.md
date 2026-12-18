---
name: gpd-release-flow
description: Plan and review Google Play build releases and staged rollouts using supported gpd commands.
---

# Google Play Release Flow

Use this skill when uploading a build, making it available on a testing track, or managing a production rollout.

## Workflow

1. Confirm the app, build, version, destination track, release state, and rollout goal.
2. Inspect the current app and track state using commands in the generated `gpd-cli` reference.
3. Review the release sequence and any pending edits before changing release state.
4. Ask for explicit user direction before submitting, promoting, halting, or rolling back a release.
5. Check the resulting state before reporting completion.

Do not assume that a release is staged, reversible, or protected by a confirmation flag. Verify behavior from the current CLI schema and resulting Play Console state.
