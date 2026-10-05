# Discord Bot

A Discord bot with five slash commands:

| Command | Description | Who can use it |
|---|---|---|
| `/hi <amount> <text> [speed] [photo] [image_url]` | Send a message repeatedly, optionally with an image | Anyone who installs the app on their profile |
| `/blank` | Send the same visually blank message five times | Anyone who installs the app on their profile |
| `/pm <user> <text> <amount>` | Send repeated direct messages | Anyone |
| `/all <msg> <amount>` | One safe announcement per accessible text channel | Bot owners only |
| `/clear` | Delete bot-authored messages from the current text channel | Bot owners only |

## Commands

### `/hi <amount> <text> [speed]`

Sends `text` exactly `amount` times with `speed` seconds between messages.
Each message can optionally include one image.

- `amount`: 1–100
- `speed`: minimum 0.1 seconds, default 1.0 seconds
- `photo`: optional Discord image attachment
- `image_url`: optional `http://` or `https://` image URL
- Use either `photo` or `image_url`, not both.
- Anyone who installs the app on their Discord profile can use this command.

### `/blank`

Sends the same fixed payload five times: a left-to-right mark, a space, then
1,000 Hangul filler characters (`U+3164`). Each message is 1,002 characters.
Anyone who installs the app on their Discord profile can use this command.

### `/pm <user> <text> <amount>`

Sends a direct message to a Discord user. The target can be an `@mention` or
numeric user ID, including a user outside the current server. Anyone can use
this command. Confirmation messages are private to the command user.

### `/all <msg> <amount>`

Sends one announcement to every text channel where the bot has `Send Messages`
permission. It is owner-only, requires `amount: 1`, uses a controlled pace,
suppresses mass mentions, and gives a private completion summary.

Repeated server-wide broadcasts and millisecond-speed flooding are disabled.
The bot must be invited to the server as a guild bot.

### `/clear`

Deletes all messages authored by this bot from the current server text
channel. Messages authored by human users or other bots are preserved. The
command is restricted to bot owners and requires the bot to have `Manage
Messages` and `Read Message History` in the channel. The result is private and
reports how many messages were deleted.

## Setup

### Discord Developer Portal

1. Go to <https://discord.com/developers/applications> and open the app.
2. Under **Bot**, no privileged intents are required for slash commands.
3. Under **Installation**:
   - Enable **Guild Install** and **User Install** if profile installation is needed.
   - Guild scopes: `bot` and `applications.commands`.
   - Guild permission: `Send Messages`.
   - User-install scope: `applications.commands`.
4. Store the bot token as the `DISCORD_TOKEN` Replit secret.

### Invite the bot

Use **OAuth2 → URL Generator**:

- Scopes: `bot`, `applications.commands`
- Permission: `Send Messages`

Guild installation is required for `/all` and `/clear`, because they need
server channel access and permissions to post or manage messages.
`/all` and `/clear` remain limited to the configured bot owners.

### Run

```bash
python discord_bot/bot.py
```

The Replit **Discord Bot** workflow runs this automatically.

## Project structure

```text
discord_bot/
├── bot.py                  # Entry point and command registration
├── config/
│   └── settings.py         # Constants and environment-variable reads
├── commands/
│   ├── hi.py               # /hi
│   ├── pm.py               # /pm
│   ├── all.py              # /all safe announcement
│   └── clear.py            # /clear bot-message cleanup
├── utils/
│   └── permissions.py      # Owner checks for restricted server commands
├── perms.json              # Legacy allow-list backup; no longer read
└── README.md               # This file
```

## Privacy

Bot confirmations use ephemeral responses where Discord supports them. A bot
cannot remove Discord's own native slash-command interaction or audit metadata.
A DM is visible to its recipient by design.