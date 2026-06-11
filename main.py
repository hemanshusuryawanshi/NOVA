"""
NOVA -- Personal AI Assistant
"Yes sir~? ...this better be good."

Phase 1: Voice-activated AI with sarcastic anime personality.

How to run:
    python main.py

First time? Make sure to:
    1. Install dependencies:  pip install -r requirements.txt
    2. Add API keys to .env file
    3. Have a microphone connected
"""

import asyncio
import os
import sys
import yaml
from pathlib import Path
from dotenv import load_dotenv
from loguru import logger
from rich.console import Console
from rich.panel import Panel

from core.assistant import Nova
from voice.voice_manager import VoiceManager


# Configure logging
logger.remove()
logger.add(
    sys.stderr,
    format=(
        "<green>{time:HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan> | "
        "<level>{message}</level>"
    ),
    level="INFO",
)
logger.add(
    "logs/nova.log",
    rotation="10 MB",
    retention="7 days",
    level="DEBUG",
)

console = Console()


def load_config() -> dict:
    """Load configuration from config.yaml."""
    config_path = Path(__file__).parent / "config.yaml"

    if not config_path.exists():
        logger.error(f"Config file not found: {config_path}")
        sys.exit(1)

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    return config


def check_api_keys():
    """Verify that at least one API key is configured."""
    groq_key = os.getenv("GROQ_API_KEY", "")
    gemini_key = os.getenv("GEMINI_API_KEY", "")

    has_groq = groq_key and groq_key != "your_groq_api_key_here"
    has_gemini = gemini_key and gemini_key != "your_gemini_api_key_here"

    if not has_groq and not has_gemini:
        console.print(
            Panel(
                "[bold red]No API keys found![/bold red]\n\n"
                "Add at least one API key to your [cyan].env[/cyan] file:\n\n"
                "  [green]GROQ_API_KEY[/green]=your_key_here\n"
                "  Get free key at: https://console.groq.com\n\n"
                "  [green]GEMINI_API_KEY[/green]=your_key_here\n"
                "  Get free key at: https://aistudio.google.com/apikey\n",
                title="Setup Required",
                border_style="red",
            )
        )
        sys.exit(1)

    if has_groq:
        console.print("  [green]OK[/green] Groq API key found (primary)")
    else:
        console.print("  [yellow]--[/yellow] No Groq key - skipping primary")

    if has_gemini:
        console.print("  [green]OK[/green] Gemini API key found (fallback)")
    else:
        console.print("  [yellow]--[/yellow] No Gemini key - skipping fallback")


def show_banner():
    """Display the startup banner."""
    console.print()
    console.print(
        Panel(
            "[bold cyan]NOVA[/bold cyan] -- AI Assistant\n"
            '[italic]"Yes sir~? ...this better be good."[/italic]',
            border_style="magenta",
        )
    )
    console.print()


async def main():
    """Boot up NOVA and start the voice loop."""

    # Load environment variables
    load_dotenv()

    # Show startup banner
    show_banner()
    console.print("[bold]Starting up...[/bold]\n")

    # Check API keys
    check_api_keys()
    console.print()

    # Load config
    config = load_config()
    console.print("  [green]OK[/green] Config loaded")

    # Initialize the brain
    assistant = Nova(config)
    console.print("  [green]OK[/green] Brain initialized")

    # Initialize voice system
    voice = VoiceManager(config, assistant)
    console.print("  [green]OK[/green] Voice system ready")

    console.print()
    console.print(
        Panel(
            "[bold green]NOVA is online![/bold green]\n\n"
            "[bold cyan]Two ways to wake Nova:[/bold cyan]\n"
            "  1. Say [bold]'Hey Jarvis'[/bold] out loud\n"
            "  2. Press [bold]ENTER[/bold] key\n\n"
            "Press [bold red]Ctrl+C[/bold red] to shut down",
            title="Ready",
            border_style="green",
        )
    )
    console.print()

    # Start the voice loop
    try:
        await voice.run_loop()
    except KeyboardInterrupt:
        console.print("\n[yellow]Shutting down Nova...[/yellow]")
    finally:
        voice.cleanup()
        console.print("[green]Nova has gone to sleep. Goodbye![/green]")


if __name__ == "__main__":
    asyncio.run(main())
