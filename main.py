import argparse, json, re
from datetime import datetime
from factory.config import settings
from factory.generator import generate_video, TOPICS
from factory.voice import synthesize
from factory.renderer import render
from factory.storage import record

def slugify(value):
    return re.sub(r"[^a-zA-Z0-9]+", "-", value.lower()).strip("-")[:48] or "short"

def main():
    parser = argparse.ArgumentParser(description="Local faceless TikTok video factory")
    parser.add_argument("--count", type=int, default=settings.daily_target)
    parser.add_argument("--scripts-only", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.count <= 10:
        parser.error("--count must be between 1 and 10")
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    for i in range(args.count):
        topic = TOPICS[(i + datetime.now().day) % len(TOPICS)]
        print(f"\\n[FACTORY] {i+1}/{args.count}: {topic}")
        video = generate_video(topic, i+1)
        slug = f"{stamp}_{i+1}_{slugify(video.title)}"
        (settings.output_dir / f"{slug}.txt").write_text(
            f"{video.title}\\n\\nHOOK: {video.hook}\\n\\n{video.narration}\\n\\n"
            f"CAPTION: {video.caption}\\n"
            f"HASHTAGS: {' '.join('#'+h for h in video.hashtags)}\\n",
            encoding="utf-8"
        )
        (settings.output_dir / f"{slug}.json").write_text(
            json.dumps(video.to_dict(), indent=2), encoding="utf-8"
        )
        print(f"[SCRIPT] {video.title} ({video.word_count} words)")
        if args.scripts_only:
            continue
        wav = settings.output_dir / f"{slug}.wav"
        has_voice = synthesize(video.narration, wav)
        mp4, seconds = render(video, slug, wav if has_voice else None)
        record(video, mp4, seconds)
        print(f"[READY FOR REVIEW] {mp4} ({seconds:.1f}s)")

if __name__ == "__main__":
    main()
