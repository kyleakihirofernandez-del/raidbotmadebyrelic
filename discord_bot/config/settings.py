"""
config/settings.py — Central configuration for the bot.
All constants and environment-variable reads live here.
"""

import os

# ── Discord ────────────────────────────────────────────────────────────────────

DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN", "")

# Users allowed to run owner-only server commands such as /all and /clear.
BOT_OWNER_IDS = {
    1528054997646970930,
    1265692910020460578,
}

# ── /hi limits ────────────────────────────────────────────────────────────────

AMOUNT_MIN    = 1
AMOUNT_MAX    = 100
SPEED_MIN     = 0.1
SPEED_DEFAULT = 1.0

# Discord caps interaction followup messages at 5 per token (user-install limit)
MAX_FOLLOWUPS = 5

# ── Discord message limit ─────────────────────────────────────────────────────

DISCORD_MAX_CHARS = 1990
