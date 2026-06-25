from logging import Logger

from slack_bolt.context.ack.async_ack import AsyncAck
from slack_bolt.context.say.async_say import AsyncSay
from slack_sdk.web.async_client import AsyncWebClient

from agent import run_agent

import re

def to_slack_mrkdwn(text: str) -> str:
    """Convert standard markdown to Slack's mrkdwn format."""
    # Convert **bold** to *bold*
    text = re.sub(r"\*\*(.+?)\*\*", r"*\1*", text)
    # Convert markdown headers (##, ###, etc.) to bold lines
    text = re.sub(r"^#{1,6}\s*(.+)$", r"*\1*", text, flags=re.MULTILINE)
    # Convert markdown bullets (- item) to Slack bullets (• item)
    text = re.sub(r"^-\s+", "• ", text, flags=re.MULTILINE)
    return text

async def handle_vibe_qa_command(
    ack: AsyncAck,
    command: dict,
    say: AsyncSay,
    client: AsyncWebClient,
    logger: Logger,
):
    """Handle the /vibe-qa slash command."""
    await ack()

    text = command.get("text", "").strip()

    if not text:
        await say(
            text="Usage: `/vibe-qa [GitHub PR URL or feature description]`\n"
            "Paste a PR link or describe the feature you want reviewed.",
        )
        return

    try:
        response_text, _ = await run_agent(text)
        slack_formatted = to_slack_mrkdwn(response_text)
        await say(text=slack_formatted)
    except Exception as e:
        logger.exception(f"Failed to handle /vibe-qa command: {e}")
        await say(text=f":warning: Something went wrong! ({e})")