"""
commands/hi.py — /hi slash command.
Sends a message repeatedly with a configurable delay.
Requires bot-owner or explicit /addperms grant.
"""

import asyncio
from urllib.parse import urlparse

import discord
from discord import app_commands

from config.settings import (
    AMOUNT_MIN, AMOUNT_MAX,
    SPEED_MIN, SPEED_DEFAULT,
    MAX_FOLLOWUPS,
)
from utils.permissions import is_allowed


def register(tree: app_commands.CommandTree) -> None:
    """Register the /hi command onto the given command tree."""

    @tree.command(
        name="hi",
        description="Send a message repeatedly with a configurable delay.",
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.describe(
        amount="Number of times to send the message (1–100)",
        text="The message to send",
        speed="Delay in seconds between messages (min 0.1, default 1.0)",
        photo="Optional image attachment to include",
        image_url="Optional direct image URL to include",
    )
    async def hi(
        interaction: discord.Interaction,
        amount: int,
        text: str,
        speed: float = SPEED_DEFAULT,
        photo: discord.Attachment | None = None,
        image_url: str | None = None,
    ) -> None:

        # ── Permission check ──────────────────────────────────────────────────
        if not is_allowed(interaction):
            await interaction.response.send_message(
                "🚫 You don't have permission to use `/hi`.",
                ephemeral=True,
            )
            return

        # ── Input validation ──────────────────────────────────────────────────
        if not (AMOUNT_MIN <= amount <= AMOUNT_MAX):
            await interaction.response.send_message(
                f"❌ **amount** must be between {AMOUNT_MIN} and {AMOUNT_MAX}. "
                f"You provided `{amount}`.",
                ephemeral=True,
            )
            return

        if speed < SPEED_MIN:
            await interaction.response.send_message(
                f"❌ **speed** must be at least {SPEED_MIN}s. You provided `{speed}`.",
                ephemeral=True,
            )
            return

        if photo is not None and image_url is not None:
            await interaction.response.send_message(
                "❌ Choose either **photo** or **image_url**, not both.",
                ephemeral=True,
            )
            return

        if photo is not None and photo.content_type is not None:
            if not photo.content_type.startswith("image/"):
                await interaction.response.send_message(
                    "❌ The **photo** attachment must be an image.",
                    ephemeral=True,
                )
                return

        if image_url is not None:
            parsed_url = urlparse(image_url)
            if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
                await interaction.response.send_message(
                    "❌ **image_url** must be a valid `http://` or `https://` URL.",
                    ephemeral=True,
                )
                return

        image_url_to_send = photo.url if photo is not None else image_url
        image_embed = None
        if image_url_to_send is not None:
            image_embed = discord.Embed().set_image(url=image_url_to_send)

        # ── Choose send strategy ──────────────────────────────────────────────
        # Guild-member bot → channel.send() (no followup cap).
        # User-installed in foreign server → followup (Discord caps at 5).
        can_send_directly = interaction.app_permissions.send_messages

        if not can_send_directly and amount > MAX_FOLLOWUPS:
            await interaction.response.send_message(
                f"⚠️ The bot isn't a member of this server, so Discord limits it to "
                f"**{MAX_FOLLOWUPS} messages** per command via user-install. "
                f"Invite the bot to this server for the full 1–100 range.\n\n"
                f"Sending **{MAX_FOLLOWUPS}** message(s) now…",
                ephemeral=True,
            )
            amount = MAX_FOLLOWUPS
        else:
            await interaction.response.send_message(
                f"✅ Sending **{amount}** message(s) with a **{speed}s** delay. Starting now…",
                ephemeral=True,
            )

        # ── Send messages ─────────────────────────────────────────────────────
        for i in range(amount):
            try:
                if can_send_directly:
                    await interaction.channel.send(text, embed=image_embed)
                else:
                    # Explicitly request a public followup. The private
                    # confirmation above must not make the repeated messages
                    # private as well.
                    await interaction.followup.send(
                        text,
                        embed=image_embed,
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
                    f"❌ Failed to send message #{i + 1}: {exc}",
                    ephemeral=True,
                )
                return

            if i < amount - 1:
                await asyncio.sleep(speed)
