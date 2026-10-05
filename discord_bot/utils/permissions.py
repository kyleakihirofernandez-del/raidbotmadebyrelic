"""
utils/permissions.py — Permission helpers shared across commands.
"""

import discord
from config.settings import BOT_OWNER_IDS


# ── Helpers ────────────────────────────────────────────────────────────────────

def is_owner(interaction: discord.Interaction) -> bool:
    return interaction.user.id in BOT_OWNER_IDS
