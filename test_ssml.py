"""Test if express-as SSML works with edge-tts."""
import asyncio
import edge_tts
import edge_tts.communicate

_orig = edge_tts.communicate.mkssml

def _patch_no_prosody(tc, text):
    """Try express-as WITHOUT prosody wrapping."""
    if isinstance(text, bytes):
        text = text.decode("utf-8")
    return (
        "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' "
        "xmlns:mstts='https://www.w3.org/2001/mstts' xml:lang='en-US'>"
        f"<voice name='{tc.voice}'>"
        f"<mstts:express-as style='cheerful' styledegree='2.0'>"
        f"{text}"
        f"</mstts:express-as>"
        f"</voice></speak>"
    )

def _patch_with_prosody(tc, text):
    """Try express-as WITH prosody wrapping."""
    if isinstance(text, bytes):
        text = text.decode("utf-8")
    return (
        "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' "
        "xmlns:mstts='https://www.w3.org/2001/mstts' xml:lang='en-US'>"
        f"<voice name='{tc.voice}'>"
        f"<mstts:express-as style='cheerful'>"
        f"<prosody rate='{tc.rate}' pitch='{tc.pitch}' volume='{tc.volume}'>"
        f"{text}"
        f"</prosody>"
        f"</mstts:express-as>"
        f"</voice></speak>"
    )

async def test():
    # Test 1: express-as without prosody
    print("Test 1: express-as WITHOUT prosody...")
    edge_tts.communicate.mkssml = _patch_no_prosody
    try:
        c = edge_tts.Communicate("Hello! I am so happy today!", "en-US-AriaNeural")
        await c.save("test_style1.mp3")
        print("  SUCCESS! express-as without prosody works!")
    except Exception as e:
        print(f"  FAILED: {e}")

    # Test 2: express-as with prosody inside
    print("Test 2: express-as WITH prosody...")
    edge_tts.communicate.mkssml = _patch_with_prosody
    try:
        c = edge_tts.Communicate("Hello! I am so happy today!", "en-US-AriaNeural")
        await c.save("test_style2.mp3")
        print("  SUCCESS! express-as with prosody works!")
    except Exception as e:
        print(f"  FAILED: {e}")

    # Test 3: original (no express-as)
    print("Test 3: Original (no express-as)...")
    edge_tts.communicate.mkssml = _orig
    try:
        c = edge_tts.Communicate("Hello! I am so happy today!", "en-US-AriaNeural")
        await c.save("test_original.mp3")
        print("  SUCCESS! Original works (baseline)")
    except Exception as e:
        print(f"  FAILED: {e}")

asyncio.run(test())
