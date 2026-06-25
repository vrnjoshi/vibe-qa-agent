from slack_bolt.async_app import AsyncApp

from .vibe_qa_command import handle_vibe_qa_command


def register(app: AsyncApp):
    app.command("/vibe-qa")(handle_vibe_qa_command)