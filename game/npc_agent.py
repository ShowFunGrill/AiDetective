import os

import anthropic
from dotenv import load_dotenv

from game.config import MAX_TOKENS, MODEL, PROJECT_ROOT
from game.context_manager import (
    assemble_npc_prompt,
    get_message_history,
    save_memory_turn,
)

load_dotenv(PROJECT_ROOT / ".env")


def get_client() -> anthropic.Anthropic:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your-api-key-here":
        raise ValueError(
            "Set ANTHROPIC_API_KEY in .env (AiDetective/.env)"
        )
    return anthropic.Anthropic(api_key=api_key)


def chat_with_npc(npc_id: str, user_message: str) -> str:
    """Send a message to an NPC and return their response."""
    client = get_client()
    system_prompt = assemble_npc_prompt(npc_id)
    history = get_message_history(npc_id)
    messages = history + [{"role": "user", "content": user_message}]

    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system_prompt,
        messages=messages,
        temperature=1.0,
        thinking={
            "type": "enabled",
            "budget_tokens": 200,
        },
    )

    # Extract text block (skip thinking blocks)
    assistant_text = ""
    for block in response.content:
        if block.type == "text":
            assistant_text = block.text
            break

    save_memory_turn(npc_id, "user", user_message)
    save_memory_turn(npc_id, "assistant", assistant_text)

    return assistant_text
