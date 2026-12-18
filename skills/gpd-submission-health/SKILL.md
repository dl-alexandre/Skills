---
name: gpd-submission-health
description: Review Google Play release readiness, listing completeness, and build state using supported gpd commands.
---

# Google Play Submission Health

Use this skill to identify issues that could block a release or store listing update.

## Readiness review

- Confirm the intended app, build, track, and release state.
- Check authentication and CLI diagnostics.
- Review build processing, listing fields, localized content, and required assets using commands present in the generated `gpd-cli` reference.
- Check for unresolved policy, review, or account requirements in Play Console when the CLI cannot expose them.
- Summarize blockers and next steps before changing release state.

Do not assume a preflight command, validation result, policy status, or required field list unless it is returned by a supported command or the Play Console.
