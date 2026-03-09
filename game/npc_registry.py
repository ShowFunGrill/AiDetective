from game.config import NPCS_DIR


def discover_npcs() -> list[str]:
    """Return sorted list of NPC IDs found in context/npcs/."""
    if not NPCS_DIR.exists():
        return []
    return sorted(
        d.name
        for d in NPCS_DIR.iterdir()
        if d.is_dir() and (d / "persona.md").exists()
    )


def display_name(npc_id: str) -> str:
    """Convert folder name to display name: 'detective_harris' → 'Detective Harris'."""
    return npc_id.replace("_", " ").title()
