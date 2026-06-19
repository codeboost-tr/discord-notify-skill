---
name: discord-notify
description: Send a governed notification to a Discord channel under scoped egress, gating broad posts behind human approval before anything leaves the workspace.
runx:
  category: ops
---

# Discord Notify

Decide whether a single Discord post is safe to send, who it reaches, and where it must stop for a human. The skill creates a reviewable plan to send one message to one Discord channel, and requires an explicit gate when the post would notify broadly (e.g., @everyone).

## What this skill does

`discord-notify` produces a `notify_plan`: a sealed intent to post one message to one Discord channel. The plan names the provider actions a connector lane would run, but it does not call the Discord API itself. Delivery is a separate, gated step; this skill stops at the reviewable plan.

The hard line it draws: a notification to `#alerts` without pings is routine. A post that fires `@everyone` across a large server is not, and requires approval.

## When to use this skill

- An agent needs to post a status, alert, or summary to one Discord channel.
- A workflow wants the post reviewed before it pings `@everyone` or `@here`.

## Inputs

- `channel_id` (required): the destination Discord channel ID.
- `message` (required): the message content to send.
