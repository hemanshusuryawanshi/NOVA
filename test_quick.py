import os
os.environ['PYTHONIOENCODING'] = 'utf-8'

"""
Quick test — verify Nova's brain and voice work.
Tests LLM connection + emotional TTS without needing a microphone.
"""

import asyncio
import os
import sys
import yaml
from pathlib import Path
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from core.assistant import Nova
from voice.emotional_tts import EmotionalTTS

console = Console()


async def test_brain():
    """Test the LLM connection."""
    console.print("\n[bold cyan]═══ TEST 1: Brain (LLM Connection) ═══[/bold cyan]\n")

    load_dotenv()
    
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)

    nova = Nova(config)

    # Test with a simple message
    test_messages = [
        "Hello Nova, are you there?",
        "What can you do?",
        "Thanks, you're awesome!",
    ]

    for msg in test_messages:
        console.print(f"  [yellow]You:[/yellow] {msg}")
        response = await nova.process(msg)
        emotion = response['emotion']
        text = response['text']
        provider = response['provider']
        time_taken = response['time']

        console.print(f"  [magenta]Nova [{emotion}]:[/magenta] {text}")
        console.print(f"  [dim](via {provider}, {time_taken:.1f}s)[/dim]\n")

    return True


async def test_voice():
    """Test emotional TTS — Nova speaks out loud."""
    console.print("\n[bold cyan]═══ TEST 2: Voice (Emotional TTS) ═══[/bold cyan]\n")

    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)

    tts = EmotionalTTS(config.get("voice", {}))

    test_lines = [
        ("Yes sir? What do you need?", "neutral"),
        ("Ooh, a challenge! Now we're talking!", "sparkling_eyes"),
        ("Ara ara~ found your little bug, sir.", "ara_ara"),
        ("...seriously? You're asking me THAT?", "dead_fish_eyes"),
        ("T-thanks! I mean, obviously I'm great!", "flustered"),
    ]

    for text, emotion in test_lines:
        console.print(f"  [magenta]Nova [{emotion}]:[/magenta] {text}")
        await tts.speak(text, emotion)
        console.print(f"  [green]✅ Played[/green]\n")

    tts.cleanup()
    return True


async def main():
    console.print(
        Panel(
            "[bold]Testing NOVA - Brain + Voice[/bold]\n"
            "This will test LLM connection and speak out loud.",
            title="Test Suite",
            border_style="cyan",
        )
    )

    try:
        await test_brain()
        console.print("[bold green]✅ Brain test PASSED[/bold green]\n")
    except Exception as e:
        console.print(f"[bold red]❌ Brain test FAILED: {e}[/bold red]\n")

    try:
        await test_voice()
        console.print("[bold green]✅ Voice test PASSED[/bold green]\n")
    except Exception as e:
        console.print(f"[bold red]❌ Voice test FAILED: {e}[/bold red]\n")

    console.print(
        Panel(
            "[bold green]All tests complete![/bold green]\n"
            "If both passed, run [cyan]python main.py[/cyan] to start Nova!",
            title="Done",
            border_style="green",
        )
    )


if __name__ == "__main__":
    asyncio.run(main())
