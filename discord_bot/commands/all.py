"""
commands/all.py — /all announcement command.

This command uses Discord's user-installed app permissions to broadcast:
  • Only the bot owner can run it.
  • It sends one message per accessible text channel.
  • @everyone/@here/user-role mentions are suppressed.
  • The command result is private to the person who ran it.
  • Works even if bot isn't a server member (requires user-installed app permissions).
"""

import asyncio
import discord
from discord import app_commands

from config.settings import BOT_OWNER_IDS

# Deliberate pacing to avoid flooding Discord or overwhelming a server.
ANNOUNCEMENT_DELAY = 0.5


def register(tree: app_commands.CommandTree) -> None:
    """Register the /all command onto the given command tree."""

    @tree.command(
        name="all",
        description="Send announcements to all channels the bot can access.",
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=False, private_channels=False)
    @app_commands.describe(
        msg="The announcement message",
        amount="Number of times to send the message per channel",
    )
    async def all_command(
        interaction: discord.Interaction,
        msg: str,
        amount: int = 1,  # Default to 1 if not specified
    ) -> None:
        # Only the bot owner can broadcast across a server.
        if interaction.user.id not in BOT_OWNER_IDS:
            await interaction.response.send_message(
                "🚫 Only the bot owner can use `/all`.",
                ephemeral=True,
            )
            return

        if interaction.guild is None:
            await interaction.response.send_message(
                "❌ `/all` only works inside a server.",
                ephemeral=True,
            )
            return

        # Prevent excessive spam - limit to reasonable amount
        if amount < 1:
            await interaction.response.send_message(
                "❌ Amount must be at least 1.",
                ephemeral=True,
            )
            return
            
        if amount > 10:
            await interaction.response.send_message(
                "⚠️ Maximum amount is 10 per channel to prevent spam. "
                "You requested {amount}. Please reduce the amount.",
                ephemeral=True,
            )
            return

        # Get channels - using cache since bot may not be a member
        channels = []
        bot_member = interaction.guild.me
        
        # If bot is a member, use permission checks
        if bot_member is not None:
            channels = [
                channel
                for channel in interaction.guild.text_channels
                if channel.permissions_for(bot_member).send_messages
            ]
        else:
            # Bot is not a member - use app permissions (user-installed)
            # The bot can still send messages if the user has permission
            # and the app has the necessary scopes
            try:
                # Get all text channels
                for channel in interaction.guild.text_channels:
                    # Check if the bot can send messages via app permissions
                    # This is less strict since user permissions may grant access
                    try:
                        # Try to get permissions - if we can view the channel, we can probably send
                        perms = channel.permissions_for(interaction.guild.me) if interaction.guild.me else None
                        if perms is None or perms.send_messages:
                            channels.append(channel)
                    except:
                        # Skip channels we can't access
                        continue
            except Exception as e:
                await interaction.response.send_message(
                    f"❌ Error accessing channels: {str(e)}",
                    ephemeral=True,
                )
                return

        if not channels:
            await interaction.response.send_message(
                "❌ I don't have permission to send messages in any text channel.",
                ephemeral=True,
            )
            return

        await interaction.response.send_message(
            f"✅ Sending announcement **{amount}** time(s) to **{len(channels)}** accessible channel(s). "
            f"This may take a moment.",
            ephemeral=True,
        )

        # Prevent user/role/everyone notifications from an unattended broadcast.
        allowed_mentions = discord.AllowedMentions.none()
        sent = 0
        failed = 0

        # Send the message the specified number of times
        for _ in range(amount):
            for channel in channels:
                try:
                    await channel.send(msg, allowed_mentions=allowed_mentions)
                    sent += 1
                except (discord.Forbidden, discord.NotFound, discord.HTTPException):
                    failed += 1

                # Keep a deliberate pause between channels to respect Discord limits.
                await asyncio.sleep(ANNOUNCEMENT_DELAY)

        await interaction.followup.send(
            f"✅ Announcement complete: **{sent}** messages sent, **{failed}** skipped.",
            ephemeral=True,
        )