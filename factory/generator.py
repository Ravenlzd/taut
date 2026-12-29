import requests
from .config import settings
from .models import extract_json, validate_video

TOPICS = [
    "a bizarre but true everyday-life fact",
    "a relatable late-night overthinking scenario",
    "an internet culture mystery with a surprising explanation",
    "a strange animal ability",
    "a harmless social situation that escalates comically",
    "a surprising technology fact affecting ordinary people",
    "a tiny historical coincidence told like a thriller",
    "a fictional what-would-you-do dilemma"
]

SYSTEM = " ".join([
    "You write original, high-retention vertical short-video scripts for a broad 16-24 audience.",
    "Be punchy, funny, surprising and conversational, never fake-news-like.",
    "Return ONLY valid JSON with keys title, hook, narration, scenes, caption, hashtags, category.",
    "Narration must be 65-85 words, suitable for 20-35 seconds of speech.",
    "Scenes must contain 4-6 short visual descriptions, one per beat.",
    "Do not request copyrighted characters, clips, songs or other creators' content.",
    "Do not fabricate statistics or present fiction as fact.",
    "Start with an immediate hook, deliver a reveal or punchline, and end with a natural comment prompt."
])

FALLBACK = {
    "title": "The 2 AM Brain Glitch",
    "hook": "Why does your brain remember embarrassing moments at 2 AM?",
    "narration": (
        "Why does your brain remember embarrassing moments at 2 AM? You're lying in bed, "
        "completely peaceful, and suddenly your memory plays that awkward thing you said "
        "three years ago in 4K. Your brain is built to notice potential social mistakes, "
        "because fitting in mattered for survival. So no, your brain isn't trying to ruin "
        "your night. It's just running ancient software. What's the most random memory "
        "your brain keeps replaying?"
    ),
    "scenes": [
        "A glowing digital clock reads 2:07 AM in a dark bedroom",
        "A person lies awake staring at the ceiling",
        "A dramatic replay symbol appears over a memory bubble",
        "A retro computer displays ancient software loading",
        "A notification pops up: embarrassing memory unlocked"
    ],
    "caption": "Your brain really has the worst timing 💀",
    "hashtags": ["relatable", "funny", "brain", "fyp"]
}

def generate_video(topic, index):
    prompt = (
        f"Create one original short about: {topic}. Make it specific, vivid and easy to "
        f"visualize. Narration should sound natural when spoken by a female voice. "
        f"This is batch item {index}; choose a distinct angle."
    )
    payload = {
        "model": settings.ollama_model,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "format": "json",
        "options": {"temperature": 0.85}
    }
    try:
        response = requests.post(
            f"{settings.ollama_url}/api/chat", json=payload, timeout=180
        )
        response.raise_for_status()
        video = validate_video(extract_json(response.json()["message"]["content"]))
        if not 55 <= video.word_count <= 100:
            raise ValueError(f"Unexpected script length: {video.word_count} words")
        return video
    except Exception as exc:
        print(f"[WARN] Ollama generation failed: {exc}; using fallback script.")
        return validate_video(FALLBACK)
