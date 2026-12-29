from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

@dataclass(frozen=True)
class Settings:
    ollama_url: str = os.getenv("OLLAMA_URL", "http://localhost:11434").rstrip("/")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")
    piper_model: str = os.getenv("PIPER_MODEL", "").strip()
    piper_executable: str = os.getenv("PIPER_EXECUTABLE", "piper")
    output_dir: Path = ROOT / os.getenv("OUTPUT_DIR", "output")
    width: int = int(os.getenv("VIDEO_WIDTH", "1080"))
    height: int = int(os.getenv("VIDEO_HEIGHT", "1920"))
    min_seconds: int = int(os.getenv("MIN_SECONDS", "20"))
    max_seconds: int = int(os.getenv("MAX_SECONDS", "35"))
    daily_target: int = int(os.getenv("DAILY_TARGET", "3"))

settings = Settings()
settings.output_dir.mkdir(parents=True, exist_ok=True)
