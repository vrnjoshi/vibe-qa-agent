# Vibe-QA Agent

A Slack agent that reviews AI-generated and vibe-coded software for quality risks. Paste a feature description, a code snippet, or a GitHub PR link, and the agent runs it through a structured QA checklist and returns a risk assessment.

Built for the [Slack Agent Builder Challenge](https://slackhack.devpost.com/).

## What it does

Vibe-coded and AI-generated code often looks correct but skips the parts a QA engineer would catch immediately: missing edge cases, swallowed errors, hardcoded values, weak test coverage, security gaps. This agent runs any input against a 7-category checklist and returns:

- **Risk level** — Critical / High / Medium / Low
- **Flags** — specific issues tied to a checklist category
- **Recommended test focus** — where a QA engineer should look first

The checklist is adapted from the [vibe-qa handbook](https://github.com/vrnjoshi/vibe-qa), a QA reference for testing AI-generated applications.

## How to use it

**DM the agent** — describe a feature or paste code, the agent replies in a thread and keeps context across follow-ups.

**Slash command** — run `/vibe-qa [description or PR link]` in any channel for a one-off review.

**@mention** — mention the agent in a channel to get a response without leaving the conversation.

## How it's built

- **Bolt for Python** for the Slack app framework
- **Groq** (Llama 3.3 70B) for the AI backend — chosen for zero-cost development, OpenAI-compatible API
- **Slack CLI** for local development and sandbox deployment

The checklist logic lives in `agent/agent.py` as a system prompt. The slash command handler is in `listeners/commands/vibe_qa_command.py`.

## Setup

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a free Groq API key at [console.groq.com](https://console.groq.com) (no card required) and add it to `.env`:

```sh
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Run the agent:

```sh
slack run
```

## Future work

- Fetch the checklist live from the [vibe-qa GitHub repo](https://github.com/vrnjoshi/vibe-qa) via the GitHub MCP server, so checklist updates automatically reflect in the agent without a code change
- Fetch PR diffs directly from GitHub URLs instead of requiring pasted code
- Add a feedback loop so flagged issues can be marked as false positives, refining future responses

## Project structure

This project started from the [Bolt for Python Starter Agent](https://github.com/slack-samples/bolt-python-starter-agent) template. Key files:

- `agent/agent.py` — system prompt (the vibe-qa checklist) and the AI call to Groq
- `listeners/commands/vibe_qa_command.py` — `/vibe-qa` slash command handler
- `listeners/events/message.py` — handles DMs and thread replies
- `manifest.json` — Slack app configuration, including the slash command definition