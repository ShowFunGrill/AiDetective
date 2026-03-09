import json
from datetime import datetime, timezone
from pathlib import Path

from game.config import (
    BACKGROUND_FILE,
    EVENTS_FILE,
    MAX_MEMORY_TURNS,
    NPCS_DIR,
    PROTAGONIST_FILE,
)
from game.defaults import DEFAULT_BACKGROUND, DEFAULT_EVENTS, DEFAULT_PROTAGONIST

META_INSTRUCTIONS = """\
You are an NPC in a detective mystery game set in 1952.
Stay in character at all times. Never break the fourth wall.
Respond naturally as your character would, using their speech style and mannerisms.
You may reveal secrets gradually if the player earns your trust or asks the right questions, but never dump all information at once.
Keep responses concise — typically 1-3 short paragraphs.
Always respond in the same language the player uses. If they write in French, respond in French while staying in character, and so on for any language.
Format all spoken dialogue in bold using **double asterisks**. Narration and actions stay unbolded."""


def load_text(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    return ""


def save_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def load_world_background() -> str:
    return load_text(BACKGROUND_FILE)


def save_world_background(content: str) -> None:
    save_text(BACKGROUND_FILE, content)


def load_protagonist() -> str:
    return load_text(PROTAGONIST_FILE)


def save_protagonist(content: str) -> None:
    save_text(PROTAGONIST_FILE, content)


def load_world_events() -> str:
    return load_text(EVENTS_FILE)


def append_world_event(event: str) -> None:
    EVENTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    line = f"- [{timestamp}] {event}\n"
    with open(EVENTS_FILE, "a", encoding="utf-8") as f:
        f.write(line)


def npc_dir(npc_id: str) -> Path:
    return NPCS_DIR / npc_id


def load_npc_persona(npc_id: str) -> str:
    return load_text(npc_dir(npc_id) / "persona.md")


def load_npc_secrets(npc_id: str) -> str:
    return load_text(npc_dir(npc_id) / "secrets.md")


def load_memory(npc_id: str, max_turns: int = MAX_MEMORY_TURNS) -> list[dict]:
    path = npc_dir(npc_id) / "memory.jsonl"
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    entries = []
    for line in lines:
        if line.strip():
            entries.append(json.loads(line))
    return entries[-max_turns:]


def save_memory_turn(npc_id: str, role: str, content: str) -> None:
    path = npc_dir(npc_id) / "memory.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "role": role,
        "content": content,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def assemble_npc_prompt(npc_id: str) -> str:
    sections = [META_INSTRUCTIONS]

    bg = load_world_background()
    if bg:
        sections.append(f"## World Background\n{bg}")

    protagonist = load_protagonist()
    if protagonist:
        sections.append(f"## The Player Character (who you are talking to)\n{protagonist}")

    events = load_world_events()
    if events:
        sections.append(f"## Recent World Events\n{events}")

    persona = load_npc_persona(npc_id)
    if persona:
        sections.append(f"## Your Character\n{persona}")

    secrets = load_npc_secrets(npc_id)
    if secrets:
        sections.append(f"## Your Secrets (never reveal directly)\n{secrets}")

    return "\n\n".join(sections)


def get_message_history(npc_id: str) -> list[dict]:
    """Return memory as Anthropic-compatible messages (role + content only)."""
    return [
        {"role": m["role"], "content": m["content"]}
        for m in load_memory(npc_id)
    ]


def get_memory_with_timestamps(npc_id: str) -> list[dict]:
    """Return full memory entries including timestamps."""
    return load_memory(npc_id)


def clear_memory(npc_id: str) -> None:
    """Delete conversation history for an NPC."""
    path = npc_dir(npc_id) / "memory.jsonl"
    if path.exists():
        path.unlink()


def clear_all_memories() -> None:
    """Delete conversation history for all NPCs."""
    if not NPCS_DIR.exists():
        return
    for d in NPCS_DIR.iterdir():
        if d.is_dir():
            mem = d / "memory.jsonl"
            if mem.exists():
                mem.unlink()


def reset_world_background() -> None:
    save_text(BACKGROUND_FILE, DEFAULT_BACKGROUND)


def reset_world_events() -> None:
    save_text(EVENTS_FILE, DEFAULT_EVENTS)


def reset_protagonist() -> None:
    save_text(PROTAGONIST_FILE, DEFAULT_PROTAGONIST)
