import asyncio
import edge_tts

async def main():
    voices = await edge_tts.list_voices()
    for v in voices:
        if v.get("Locale", "").startswith("en-") and v.get("Gender") == "Female":
            print(f"{v['ShortName']:40} {v.get('Locale','?')}")

asyncio.run(main())
