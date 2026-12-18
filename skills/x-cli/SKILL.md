---
name: x-cli
description: Work with X through the x CLI for supported post, search, timeline, media, and account tasks.
---

# X CLI

Use `x` for X tasks supported by the installed CLI, including reading and creating social content.

## Discover the supported interface

Use the CLI's schema as the source of truth for application commands, arguments, and flags. The reference below is generated from that schema.

```bash
x --version
x schema
x doctor
x auth status
x completion bash
x check-update
```

## Working guidance

- Confirm the account and intended audience before publishing or changing social content.
- Treat posting, following, and deleting as external actions; confirm the exact content or target before submitting.
- Do not assume credential variables, account login commands, or media options; use the CLI's documented setup and inspect its schema.

## Generated command reference

<!-- BEGIN GENERATED CLI REFERENCE -->
_Generated from `x schema`; command paths omit the binary name._
- `status` — Show scaffold status and planned capabilities
- `doctor` — Check auth, browser, and native transport readiness
  - Flags: `--offline` (bool)
- `login` — Authenticate with X using browser
  - Flags: `--force` (bool), `--name` (string)
- `refresh` — Refresh authentication session
  - Flags: `--name` (string)
- `logout` — Remove stored authentication credentials
  - Flags: `--name` (string)
- `profiles` — List all configured profiles
- `profiles export` — Export a profile to JSON file
  - Arguments: `name` (string)
  - Flags: `--output` (string)
- `profiles import` — Import a profile from JSON file
  - Arguments: `input` (string)
  - Flags: `--overwrite` (bool), `--rename` (bool), `--new-name` (string)
- `profiles backup` — Backup all profiles to JSON file
  - Arguments: `output` (string)
  - Flags: `--all` (bool)
- `profiles restore` — Restore profiles from backup file
  - Arguments: `input` (string)
  - Flags: `--overwrite` (bool), `--skip` (bool)
- `analyze-txid` — Analyze a captured txid JSONL corpus
  - Arguments: `file` (string)
  - Flags: `--operation` (string), `--full-bits` (bool)
- `harvest-txid` — Extract salt samples from txid trace
  - Arguments: `file` (string)
- `compare-txid` — Compare salts across operations to detect patterns
  - Arguments: `file` (string)
- `capture` — Capture X web operations from a live browser session
  - Arguments: `url` (string)
  - Flags: `--duration` (time.Duration), `--filter` (string), `--output` (string), `--no-body` (bool)
- `analytics` — Analytics dashboard for engagement metrics
  - Flags: `--user` (string), `--tweet` (string), `--trending` (bool), `--best-times` (bool), `--days` (int), `--export` (string)
- `feed` — Fetch the home timeline
  - Flags: `--type` (string), `--max` (int)
- `favorites` — Fetch bookmarked posts
  - Flags: `--max` (int)
- `search` — Search posts
  - Arguments: `query` (string)
  - Flags: `--type` (string), `--max` (int), `--from-user` (string), `--min-likes` (int), `--min-retweets` (int), `--date-range` (string), `--has-media` (bool), `--is-reply` (bool), `--is-retweet` (bool)
- `tweet` — Show a post and replies
  - Arguments: `id` (string)
  - Flags: `--max-replies` (int)
- `dm` — Browse direct message inbox and conversations
- `dm inbox` — List recent direct message conversations
  - Flags: `--max` (int)
- `dm show` — Show a direct message conversation
  - Arguments: `conversation` (string)
  - Flags: `--max` (int)
- `dm send` — Send a direct message to an existing conversation
  - Arguments: `conversation` (string), `text` (string)
- `communities` — Show community metadata and posts
- `communities show` — Show community metadata
  - Arguments: `community-id` (string)
- `communities posts` — Show posts from a community
  - Arguments: `community-id` (string)
  - Flags: `--max` (int)
- `news` — Show current news from Explore
  - Flags: `--max` (int)
- `spaces` — Show space metadata
- `spaces show` — Show space metadata
  - Arguments: `space-id` (string)
- `trends` — Show current trending topics
  - Flags: `--max` (int)
- `list` — Fetch posts from a list
  - Arguments: `list-id` (string)
  - Flags: `--max` (int)
- `lists` — Show list metadata, members, and followers
- `lists show` — Show list metadata
  - Arguments: `list-id` (string)
- `lists members` — Show members of a list
  - Arguments: `list-id` (string)
  - Flags: `--max` (int)
- `lists followers` — Show followers of a list
  - Arguments: `list-id` (string)
  - Flags: `--max` (int)
- `user` — Show a user profile
  - Arguments: `screen-name` (string)
- `user-posts` — Fetch posts from a user
  - Arguments: `screen-name` (string)
  - Flags: `--max` (int)
- `user-summary` — Generate LLM-readable summary of a user's recent posts
  - Arguments: `screen-name` (string)
  - Flags: `--max` (int)
- `likes` — Fetch posts liked by a user
  - Arguments: `screen-name` (string)
  - Flags: `--max` (int)
- `followers` — Fetch followers for a user
  - Arguments: `screen-name` (string)
  - Flags: `--max` (int)
- `following` — Fetch accounts followed by a user
  - Arguments: `screen-name` (string)
  - Flags: `--max` (int)
- `mentions` — Monitor mentions with optional filtering and notifications
  - Flags: `--watch` (bool), `--since` (string), `--filter` (string), `--from-user` (string), `--notify` (bool), `--interval` (string), `--reset` (bool), `--max` (int)
- `post` — Create a new post
  - Arguments: `text` (string)
  - Flags: `--thread` (bool), `--file` (string), `--text-file` (string), `--template` (string), `--vars` (map[string]string)
- `draft` — Manage draft posts
- `draft save` — Save a draft post
  - Arguments: `text` (string)
- `draft list` — List all drafts
- `draft post` — Post a draft
  - Arguments: `id` (string)
- `draft edit` — Edit a draft
  - Arguments: `id` (string), `text` (string)
- `draft delete` — Delete a draft
  - Arguments: `id` (string)
- `schedule` — Manage scheduled posts
- `schedule save` — Schedule a post for later manual publishing
  - Arguments: `text` (string)
  - Flags: `--time` (string)
- `schedule list` — List locally scheduled posts
  - Flags: `--all` (bool)
- `schedule cancel` — Cancel a locally scheduled post
  - Arguments: `id` (string)
- `schedule post` — Preview or explicitly publish one scheduled post
  - Arguments: `id` (string)
  - Flags: `--execute` (bool)
- `schedule run` — Preview or explicitly publish posts that are due
  - Flags: `--execute` (bool)
- `template` — Manage post templates
- `template save` — Save a template
  - Arguments: `name` (string)
  - Flags: `--file` (string), `--text` (string), `--category` (string), `--description` (string), `--vars` (map[string]string)
- `template list` — List all templates
  - Flags: `--category` (string)
- `template show` — Show template content
  - Arguments: `name` (string)
- `template delete` — Delete a template
  - Arguments: `name` (string)
- `template preview` — Preview a template with variables
  - Arguments: `name` (string)
  - Flags: `--vars` (map[string]string)
- `template export` — Export a template
  - Arguments: `name` (string)
  - Flags: `--file` (string)
- `template import` — Import a template
  - Arguments: `file` (string)
- `delete` — Delete one of your posts
  - Arguments: `id` (string)
- `like` — Like a post
  - Arguments: `id` (string)
  - Flags: `--batch` (string)
- `unlike` — Unlike a post
  - Arguments: `id` (string)
  - Flags: `--batch` (string)
- `retweet` — Repost a post
  - Arguments: `id` (string)
  - Flags: `--batch` (string)
- `unretweet` — Undo a repost
  - Arguments: `id` (string)
  - Flags: `--batch` (string)
- `bookmark` — Bookmark a post
  - Arguments: `id` (string)
  - Flags: `--batch` (string)
- `unbookmark` — Remove a bookmark
  - Arguments: `id` (string)
  - Flags: `--batch` (string)
- `quote` — Quote a post with comment
  - Arguments: `id` (string), `text` (string)
- `follow` — Follow a user
  - Arguments: `screen-name` (string)
  - Flags: `--batch` (string)
- `unfollow` — Unfollow a user
  - Arguments: `screen-name` (string)
  - Flags: `--batch` (string)
- `article` — Publish a long-form article (requires X Premium)
- `article read` — Read an article by ID or URL
  - Arguments: `id` (string)
  - Flags: `--raw` (bool)
- `article publish` — Publish a long-form article
  - Arguments: `markdown` (string)
  - Flags: `--cover` (string), `--title` (string), `--submit` (bool)
- `version` — Show version information
- `completion` — Generate shell completion scripts
  - Arguments: `shell` (string)
  - Flags: `--code` (bool)
- `schema` — Print the machine-readable command tree
- `auth` — Authentication
- `auth status` — Report local credential sources
  - Flags: `--offline` (bool)
- `check-update` — Check for a newer release
  - Flags: `--force` (bool)
- Global flags: `--help` (kong.helpFlag), `--config-file` (string), `--format` (string), `--json` (bool), `--markdown` (bool), `--profile` (string), `--auth-token` (string), `--ct-0` (string), `--proxy` (string), `--trace-tx-id-file` (string), `--trace-tx-id-ops` (string), `--verbose` (bool), `--debug` (bool), `--no-color` (bool), `--version` (bool), `--output` (string), `--dry-run` (bool), `--quiet` (bool), `--no-input` (bool)
<!-- END GENERATED CLI REFERENCE -->
