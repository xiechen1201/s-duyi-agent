import os
from pathlib import Path

from dotenv import load_dotenv

_project_root = Path(__file__).resolve().parents[2]
load_dotenv(_project_root / ".env")

OPENAI_API_KEY: str = os.environ.get("OPENAI_API_KEY")  # type: ignore
OPENAI_BASE_URL: str = os.environ.get("OPENAI_BASE_URL")  # type: ignore
OPENAI_MODEL: str = os.environ.get("OPENAI_MODEL")  # type: ignore
