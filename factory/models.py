from dataclasses import dataclass, asdict
import json, re

@dataclass
class ShortVideo:
    title: str
    hook: str
    narration: str
    scenes: list[str]
    caption: str
    hashtags: list[str]
    category: str = "mixed-entertainment"

    @property
    def word_count(self):
        return len(re.findall(r"\\b[\\w'-]+\\b", self.narration))

    def to_dict(self):
        return asdict(self)

def extract_json(raw):
    raw = raw.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\\s*", "", raw)
        raw = re.sub(r"\\s*```$", "", raw)
    start, end = raw.find("{"), raw.rfind("}")
    if start < 0 or end < start:
        raise ValueError("Model did not return JSON")
    return json.loads(raw[start:end + 1])

def validate_video(data):
    required = ["title", "hook", "narration", "scenes", "caption", "hashtags"]
    missing = [k for k in required if k not in data]
    if missing:
        raise ValueError(f"Missing fields: {missing}")
    scenes = [str(x).strip() for x in data["scenes"] if str(x).strip()]
    if not scenes:
        raise ValueError("At least one scene is required")
    return ShortVideo(
        title=str(data["title"]).strip()[:90],
        hook=str(data["hook"]).strip()[:140],
        narration=str(data["narration"]).strip(),
        scenes=scenes[:6],
        caption=str(data["caption"]).strip()[:300],
        hashtags=[str(x).lstrip("#") for x in data["hashtags"]][:6],
        category=str(data.get("category", "mixed-entertainment"))
    )
