import shutil, requests
from factory.config import settings

print("FFmpeg:", shutil.which("ffmpeg") or "MISSING")
print("FFprobe:", shutil.which("ffprobe") or "MISSING")
print("Piper:", shutil.which(settings.piper_executable) or "not installed / voice disabled")
try:
    response = requests.get(settings.ollama_url + "/api/tags", timeout=5)
    response.raise_for_status()
    models = [m.get("name") for m in response.json().get("models", [])]
    print("Ollama: connected")
    print("Models:", ", ".join(models) if models else "none pulled")
except Exception as exc:
    print("Ollama: unavailable:", exc)
