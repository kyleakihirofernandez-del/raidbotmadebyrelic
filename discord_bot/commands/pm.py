"""
commands/pm.py — /pm slash command.

Sends a private DM to a target user a specified number of times.

Usage:
  /pm <user> <text> <amount>

  user   — @mention OR raw user ID (works cross-server via user-install)
  text   — the message to send
  amount — how many times to send it (1–100)

How it works:
  • In a shared server  → resolves the @mention or ID and DMs them.
  • Via user-install    → fetches any Discord user by ID and DMs them,
                          even if they're in a completely different server.

The bot DMs the target user directly, so no channel permission is needed.
"""

import asyncio
import discord
from discord import app_commands

from config.settings import AMOUNT_MIN, AMOUNT_MAX

# Re-use /hi limits for amount
PM_AMOUNT_MIN = AMOUNT_MIN   # 1
PM_AMOUNT_MAX = AMOUNT_MAX   # 100
PM_DELAY      = 0.5          # seconds between DMs to avoid hitting rate limits


def register(tree: app_commands.CommandTree) -> None:
    """Register the /pm command onto the given command tree."""

    @tree.command(
        name="pm",
        description="Send a DM to a user a number of times.",
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    @app_commands.describe(
        user="@mention or user ID of the person to DM",
        text="The message to send",
        amount="How many times to send it (1–100)",
    )
    async def pm(
        interaction: discord.Interaction,
        user: str,
        text: str,
        amount: int,
    ) -> None:

        # ── Amount validation ─────────────────────────────────────────────────
        if not (PM_AMOUNT_MIN <= amount <= PM_AMOUNT_MAX):
            await interaction.response.send_message(
                f"❌ **amount** must be between {PM_AMOUNT_MIN} and {PM_AMOUNT_MAX}. "
                f"You provided `{amount}`.",
                ephemeral=True,
            )
            return

        # ── Resolve the target user ───────────────────────────────────────────
        # Accept both raw IDs (1234567890) and @mentions (<@1234567890>)
        raw = user.strip().lstrip("<@!").rstrip(">")
        try:
            user_id = int(raw)
        except ValueError:
            await interaction.response.send_message(
                "❌ Couldn't parse that as a user. Use an @mention or a numeric user ID.",
                ephemeral=True,
            )
            return

        try:
            # fetch_user works for ANY Discord user, even outside the current server
            target = await interaction.client.fetch_user(user_id)
        except discord.NotFound:
            await interaction.response.send_message(
                f"❌ No Discord user found with ID `{user_id}`.",
                ephemeral=True,
            )
            return
        except discord.HTTPException as exc:
            await interaction.response.send_message(
                f"❌ Failed to look up that user: `{exc}`",
                ephemeral=True,
            )
            return

        # ── Confirm before sending ────────────────────────────────────────────
        await interaction.response.send_message(
            f"✅ Sending **{amount}** DM(s) to **{target.display_name}**… ",
            ephemeral=True,
        )

        # ── Send DMs ──────────────────────────────────────────────────────────
        sent = 0
        for i in range(amount):
            try:
                await target.send(text)
                sent += 1
            except discord.Forbidden:
                # Target has DMs disabled or has blocked the bot
                await interaction.followup.send(
                    f"❌ Couldn't DM **{target.display_name}** — their DMs are closed or "
                    f"they've blocked the bot. Sent {sent}/{amount} message(s).",
                    ephemeral=True,
                )
                return
            except discord.HTTPException as exc:
                await interaction.followup.send(
                    f"❌ Failed on message #{i + 1}: `{exc}`. "
                    f"Sent {sent}/{amount} message(s).",
                    ephemeral=True,
                )
                return

            # Small delay between messages to respect Discord's DM rate limit
            if i < amount - 1:
                await asyncio.sleep(PM_DELAY)

        # ── Done ──────────────────────────────────────────────────────────────
        await interaction.followup.send(
            f"✅ Done! Sent **{sent}** message(s) to **{target.display_name}**.",
            ephemeral=True,
        )
        print(f"[pm] {interaction.user} ({interaction.user.id}) → "
              f"{target} ({target.id}) × {sent}")
