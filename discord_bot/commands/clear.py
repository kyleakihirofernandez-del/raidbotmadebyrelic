"""
commands/clear.py — /clear command.

Deletes messages authored by this bot from the current server text channel.
Human-authored messages and messages from other bots are never selected.
"""

import discord
from discord import app_commands

from utils.permissions import is_owner


def register(tree: app_commands.CommandTree) -> None:
    """Register the /clear command onto the given command tree."""

    @tree.command(
        name="clear",
        description="Delete all bot messages from this channel.",
    )
    @app_commands.allowed_installs(guilds=True, users=False)
    @app_commands.allowed_contexts(guilds=True, dms=False, private_channels=False)
    async def clear(interaction: discord.Interaction) -> None:
        if not is_owner(interaction):
            await interaction.response.send_message(
                "🚫 Only the bot owners can use `/clear`.",
                ephemeral=True,
            )
            return

        if interaction.guild is None or not isinstance(
            interaction.channel, discord.TextChannel
        ):
            await interaction.response.send_message(
                "❌ `/clear` only works in a server text channel.",
                ephemeral=True,
            )
            return

        bot_member = interaction.guild.me
        if bot_member is None:
            await interaction.response.send_message(
                "❌ I could not verify my server permissions.",
                ephemeral=True,
            )
            return

        permissions = interaction.channel.permissions_for(bot_member)
        missing = []
        if not permissions.read_message_history:
            missing.append("Read Message History")
        if not permissions.manage_messages:
            missing.append("Manage Messages")

        if missing:
            await interaction.response.send_message(
                "❌ I need these permissions in this channel: "
                + ", ".join(missing)
                + ".",
                ephemeral=True,
            )
            return

        bot_user = interaction.client.user
        if bot_user is None:
            await interaction.response.send_message(
                "❌ I could not identify my bot account.",
                ephemeral=True,
            )
            return

        await interaction.response.defer(ephemeral=True)

        try:
            deleted = await interaction.channel.purge(
                limit=None,
                check=lambda message: message.author.id == bot_user.id,
                bulk=True,
            )
        except discord.Forbidden:
            await interaction.followup.send(
                "❌ Discord denied the cleanup. Check my Manage Messages and "
                "Read Message History permissions.",
                ephemeral=True,
            )
            return
        except discord.HTTPException as exc:
            await interaction.followup.send(
                f"❌ Discord could not complete the cleanup: {exc}",
                ephemeral=True,
            )
            return

        await interaction.followup.send(
            f"✅ Deleted **{len(deleted)}** bot message(s) from this channel.",
            ephemeral=True,
        )