"""
utils/permissions.py — Permission helpers shared across commands.
"""

import json
import discord
from config.settings import BOT_OWNER_IDS, PERMS_FILE


# ── Storage ────────────────────────────────────────────────────────────────────

def load_allowed_users() -> set[int]:
    """Load the set of allowed user IDs from disk."""
    if PERMS_FILE.exists():
        try:
            data = json.loads(PERMS_FILE.read_text())
            return set(data.get("allowed_users", []))
        except (json.JSONDecodeError, OSError):
            pass
    return set()


def save_allowed_users(users: set[int]) -> None:
    """Persist the set of allowed user IDs to disk."""
    PERMS_FILE.write_text(json.dumps({"allowed_users": list(users)}, indent=2))


# In-memory set, synced with perms.json on every change
allowed_users: set[int] = load_allowed_users()


# ── Helpers ────────────────────────────────────────────────────────────────────

def is_owner(interaction: discord.Interaction) -> bool:
    return interaction.user.id in BOT_OWNER_IDS


def is_allowed(interaction: discord.Interaction) -> bool:
    """True if the user is the bot owner OR explicitly granted access."""
    return is_owner(interaction) or interaction.user.id in allowed_users


def grant(user_id: int) -> bool:
    """Add a user to the allowed set. Returns False if already present."""
    if user_id in allowed_users:
        return False
    allowed_users.add(user_id)
    save_allowed_users(allowed_users)
    return True
