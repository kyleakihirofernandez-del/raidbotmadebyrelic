"""
config/settings.py — Central configuration for the bot.
All constants and environment-variable reads live here.
"""

import os
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────────────

BOT_DIR    = Path(__file__).parent.parent
PERMS_FILE = BOT_DIR / "perms.json"

# ── Discord ────────────────────────────────────────────────────────────────────

DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN", "")

# Users allowed to run owner-only commands such as /addperms and /all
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
