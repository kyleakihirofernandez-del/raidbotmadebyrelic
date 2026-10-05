# s3lfbotmadebyvoid

A Python Discord bot with slash commands for messaging and channel moderation.

## Run & Operate

- Start the **Discord Bot** workflow, or run `uv run --project . python discord_bot/bot.py`.
- Required Replit Secret: `DISCORD_TOKEN`. Never put the token in source files or logs.
- Slash commands are synced when the bot connects to Discord.
- Invite scopes: `bot` and `applications.commands`. `/clear` also requires `Manage Messages` and `Read Message History`.

## Commands

- `/hi` — available to anyone who installs the app on their Discord profile.
- `/blank` — send the same visually blank message five times; profile installs are supported.
- `/pm` — send direct messages to a Discord user.
- `/all` — send an owner-only announcement across accessible text channels.
- `/clear` — remove messages authored by this bot from the current text channel.

`/all` and `/clear` remain owner-only. The old `/addperms` command is removed.

## Stack

- Python 3.11
- discord.py 2.7.1
- Replit Secrets for the Discord bot token

## Where things live

- `discord_bot/bot.py` — bot startup and command registration
- `discord_bot/commands/` — slash-command implementations
- `discord_bot/config/settings.py` — token lookup, owner IDs, and limits
- `discord_bot/perms.json` — retained legacy allow-list backup; no longer read
- `discord_bot/README.md` — Discord application setup and detailed command documentation

## Gotchas

- The bot needs a valid `DISCORD_TOKEN` secret and must be invited to a server before it can respond there.
- The API server and mockup preview are separate starter artifacts and are not needed by the Discord Bot workflow.
