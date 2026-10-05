"""commands/blank.py — /blank slash command."""

import discord
from discord import app_commands

BLANK_SEND_COUNT = 5
BLANK_FILLER_COUNT = 1_000
BLANK_MESSAGE = "\u200e " + "\u3164" * BLANK_FILLER_COUNT


def register(tree: app_commands.CommandTree) -> None:
    """Register the /blank command onto the given command tree."""

    @tree.command(
        name="blank",
        description="Send a visually blank message five times.",
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def blank(interaction: discord.Interaction) -> None:
        await interaction.response.send_message(
            "✅ Sending five blank messages…",
            ephemeral=True,
        )

        can_send_directly = interaction.app_permissions.send_messages
        for index in range(BLANK_SEND_COUNT):
            try:
                if can_send_directly:
                    await interaction.channel.send(BLANK_MESSAGE)
                else:
                    await interaction.followup.send(
                        BLANK_MESSAGE,
                        ephemeral=False,
                        wait=True,
                    )
            except discord.Forbidden:
                await interaction.followup.send(
                    "❌ I don't have permission to send messages in this channel.",
                    ephemeral=True,
                )
                return
            except discord.HTTPException as exc:
                await interaction.followup.send(
                    f"❌ Failed to send blank message #{index + 1}: `{exc}`.",
                    ephemeral=True,
                )
                return
