"""
utils/message_utils.py — Discord message helpers.
"""

from config.settings import DISCORD_MAX_CHARS


def split_message(text: str, limit: int = DISCORD_MAX_CHARS) -> list[str]:
    """
    Split a long string into chunks that fit within Discord's character limit.
    Splits on newlines first, then on spaces, to keep words intact.
    """
    if len(text) <= limit:
        return [text]

    chunks = []
    while text:
        if len(text) <= limit:
            chunks.append(text)
            break

        # Try to split at the last newline within the limit
        split_at = text.rfind("\n", 0, limit)
        if split_at == -1:
            # No newline — split at the last space
            split_at = text.rfind(" ", 0, limit)
        if split_at == -1:
            # No space either — hard cut
            split_at = limit

        chunks.append(text[:split_at].rstrip())
        text = text[split_at:].lstrip()

    return [c for c in chunks if c]
