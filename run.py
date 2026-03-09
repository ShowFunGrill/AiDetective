"""Entry point: launches the Streamlit app."""

import subprocess
import sys
from pathlib import Path

APP_PATH = Path(__file__).resolve().parent / "game" / "app.py"

if __name__ == "__main__":
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", str(APP_PATH)],
        cwd=str(Path(__file__).resolve().parent),
    )
