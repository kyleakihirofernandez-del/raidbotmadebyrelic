"""
commands/addperms.py — /addperms slash command.
Grants a user permission to use restricted bot commands.
Only the hard-coded bot owner may run this command.
"""

import discord
from discord import app_commands

from utils.permissions import is_owner, grant, allowed_users


def register(tree: app_commands.CommandTree) -> None:
    """Register the /addperms command onto the given command tree."""

    @tree.command(
        name="addperms",
        description="Grant a user permission to use bot commands.",
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.describe(user="The Discord user to grant access to")
    async def addperms(
        interaction: discord.Interaction,
        user: discord.User,
    ) -> None:

        # ── Only the bot owner can run this ───────────────────────────────────
        if not is_owner(interaction):
            await interaction.response.send_message(
                "🚫 Only the bot owner can grant permissions.",
                ephemeral=True,
            )
            return

        # ── Grant access ──────────────────────────────────────────────────────
        added = grant(user.id)

        if not added:
            await interaction.response.send_message(
                f"ℹ️ **{user.display_name}** already has access.",
                ephemeral=True,
            )
            return

        await interaction.response.send_message(
            f"✅ **{user.display_name}** (`{user.id}`) now has access to all bot commands.\n"
            f"They can use restricted commands in any server this bot is in, "
            f"or via the user-installed app anywhere.",
            ephemeral=True,
        )
        print(f"[perms] Granted access to {user} ({user.id}) "
              f"by {interaction.user} ({interaction.user.id})")
