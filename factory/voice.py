import subprocess
from pathlib import Path
from .config import settings

def synthesize(text: str, destination: Path) -> bool:
    if not settings.piper_model:
        print("[INFO] Set PIPER_MODEL to enable female voiceover.")
        return False
    cmd = [settings.piper_executable, "--model", settings.piper_model,
           "--output_file", str(destination)]
    try:
        subprocess.run(cmd, input=text, text=True, check=True,
                       capture_output=True, timeout=120)
        return destination.exists() and destination.stat().st_size > 1000
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired) as exc:
        print(f"[WARN] Piper voice generation failed: {exc}")
        return False
