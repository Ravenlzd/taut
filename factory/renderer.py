import subprocess
from pathlib import Path
from .config import settings
from .visuals import make_scene

def audio_duration(path):
    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration",
           "-of", "default=noprint_wrappers=1:nokey=1", str(path)]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return max(1.0, float(result.stdout.strip()))

def render(video, slug, audio_path=None):
    work = settings.output_dir / f".{slug}_work"
    work.mkdir(parents=True, exist_ok=True)
    images = []
    for i, scene in enumerate(video.scenes):
        image = work / f"scene_{i:02d}.png"
        make_scene(scene, i, image, settings.width, settings.height)
        images.append(image)

    duration = audio_duration(audio_path) if audio_path and audio_path.exists() else max(
        settings.min_seconds, min(settings.max_seconds, video.word_count / 2.7)
    )
    segment = duration / len(images)
    concat = work / "concat.txt"
    with concat.open("w", encoding="utf-8") as handle:
        for image in images:
            handle.write(f"file '{image.as_posix()}'\n")
            handle.write(f"duration {segment:.3f}\n")
        handle.write(f"file '{images[-1].as_posix()}'\n")

    output = settings.output_dir / f"{slug}.mp4"
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat)]
    if audio_path and audio_path.exists():
        cmd += ["-i", str(audio_path), "-map", "0:v:0", "-map", "1:a:0", "-shortest"]
    else:
        cmd += ["-f", "lavfi", "-i",
                "anullsrc=channel_layout=stereo:sample_rate=44100",
                "-map", "0:v:0", "-map", "1:a:0", "-shortest"]
    cmd += ["-vf", f"scale={settings.width}:{settings.height},fps=30,format=yuv420p",
            "-c:v", "libx264", "-preset", "medium", "-crf", "22",
            "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(output)]
    subprocess.run(cmd, check=True)
    return output, duration
