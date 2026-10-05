"""
Discord Bot — Main entry point.

Commands
────────
  /hi <amount> <text> [speed] [photo] [image_url]
                                        Spam a message, optionally with an image
  /blank                                Send a visually blank message five times
  /pm <user> <text> <amount>             DM a user a number of times
  /all <msg> <amount>                    One safe announcement per text channel (owner only)
  /clear                                 Delete bot messages from the current channel (owner only)

Folder structure
────────────────
  bot.py               ← you are here
  config/
    settings.py        ← all constants & env-var reads
  commands/
    hi.py              ← /hi logic
    blank.py           ← /blank logic
    pm.py              ← /pm logic
    all.py             ← /all announcement logic
  utils/
    permissions.py     ← owner checks for admin commands
    message_utils.py   ← Discord message splitting

Run
───
  python discord_bot/bot.py
"""

import sys
import os

# Make sibling packages (config/, utils/, commands/) importable
sys.path.insert(0, os.path.dirname(__file__))

import discord
from discord import app_commands

from config.settings import DISCORD_TOKEN
import commands.hi       as cmd_hi
import commands.blank    as cmd_blank
import commands.pm       as cmd_pm
import commands.all      as cmd_all
import commands.clear    as cmd_clear

# ── Bot setup ──────────────────────────────────────────────────────────────────

intents = discord.Intents.default()
client  = discord.Client(intents=intents)
tree    = app_commands.CommandTree(client)

# ── Register all commands ──────────────────────────────────────────────────────

cmd_hi.register(tree)
cmd_blank.register(tree)
cmd_pm.register(tree)
cmd_all.register(tree)
cmd_clear.register(tree)

# ── Events ─────────────────────────────────────────────────────────────────────

@client.event
async def on_ready() -> None:
    await tree.sync()
    print(f"✅  Logged in as {client.user}  (ID: {client.user.id})")
    print("    Commands: /hi  /blank  /pm  /all  /clear")

# ── Entry point ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if not DISCORD_TOKEN:
        raise RuntimeError(
            "DISCORD_TOKEN is not set. Add your bot token as a Replit secret."
        )
    client.run(DISCORD_TOKEN)
