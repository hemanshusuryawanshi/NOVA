"""Test: Same voice (Michelle), emotions through words + tone."""
import os
os.environ['PYTHONIOENCODING'] = 'utf-8'

import asyncio
import sys
import yaml
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from voice.emotional_tts import EmotionalTTS


async def main():
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)

    tts = EmotionalTTS(config.get("voice", {}))

    test_lines = [
        ("Yes sir, what do you need?", "neutral",
         "NEUTRAL - Normal, warm"),
        ("Oh my god, this is amazing! I love it!", "sparkling_eyes",
         "EXCITED - Brighter, slightly faster"),
        ("Ara ara, look what we have here, sir.", "ara_ara",
         "ARA ARA - Slower, smoother"),
        ("Ugh. Seriously. You're asking me that.", "dead_fish_eyes",
         "BORED - Flatter, quieter"),
        ("T-thanks! I mean, whatever, I don't care!", "flustered",
         "FLUSTERED - Stammering, quieter"),
        ("How DARE you! I spent three hours on that!", "vascular_anger",
         "ANGRY - Louder, sharper"),
        ("You want to replace me? Is that what you said?", "yandere",
         "YANDERE - Slow, quiet, eerily calm"),
        ("So tired... can we just... do this later...", "sleepy",
         "SLEEPY - Slow, very quiet"),
    ]

    for text, emotion, label in test_lines:
        print(f"\n  >> {label}")
        print(f"     Nova: {text}")
        await tts.speak(text, emotion)
        print(f"     [done]")
        await asyncio.sleep(0.3)

    tts.cleanup()
    print("\n  Same Michelle voice throughout! Emotions in the words.")


if __name__ == "__main__":
    asyncio.run(main())
