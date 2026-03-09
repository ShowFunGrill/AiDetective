from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONTEXT_DIR = PROJECT_ROOT / "context"
WORLD_DIR = CONTEXT_DIR / "world"
NPCS_DIR = CONTEXT_DIR / "npcs"

BACKGROUND_FILE = WORLD_DIR / "background.md"
EVENTS_FILE = WORLD_DIR / "events.md"
PROTAGONIST_FILE = WORLD_DIR / "protagonist.md"

# API settings
MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 1024

# Memory
MAX_MEMORY_TURNS = 20
