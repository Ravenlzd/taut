# TikTok Faceless Factory

Free, local-first starter: Ollama creates original scripts, Piper optionally creates a
female voiceover, Pillow creates vertical scene cards, and FFmpeg renders MP4s.

## Requirements
- Python 3.10+
- FFmpeg and ffprobe on PATH
- Ollama running locally, with `qwen2.5:7b` pulled
- Optional Piper TTS and a female English `.onnx` voice model

## Windows setup
```powershell
cd tiktok-faceless-factory
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen2.5:7b
Copy-Item .env.example .env
```
Install FFmpeg and add its `bin` folder to PATH. Configure `PIPER_MODEL` in `.env`
with the full path to a Piper female voice `.onnx` model. Keep its matching `.onnx.json`
file beside it. Piper is optional; without it, the factory still renders silent MP4s
and saves narration scripts.

## Run
```powershell
python scripts/check_setup.py
python main.py --count 1
python main.py --count 3
python main.py --count 3 --scripts-only
```
Videos, scripts and metadata are saved in `output/`. The SQLite database tracks
generated hooks and ready-for-review videos.

## Publishing
This project creates review-ready MP4s. Publish manually or use an eligible,
authorized TikTok Content Posting API integration. It does not automate browser
clicks or bypass TikTok controls.

## Copyright
Use original narration and generated graphics, your own footage, public-domain
material, or assets licensed for social publishing. Do not repost anime episodes,
other creators' videos, or copyrighted music without permission.
