# 🤖 NOVA — Complete Project Structure (FINAL v3)

> **NOVA** = Neural Operations & Voice Assistant
> *"Yes sir~? ...this better be good." (said in a soft, slightly annoyed anime girl voice)*

---

## 📊 Feature Count

| Category | Count |
|----------|-------|
| Original modules | 12 |
| v2 additions (service, personality, observer, avatar, deep system) | 5 |
| v3 additions (25 new features + emotional voice) | 26 |
| **Total features** | **43** |

---

## Complete Directory Tree

```
nova/
│
├── 📄 main.py                          # Entry point — boots everything up
├── 📄 config.yaml                       # All configuration in one place
├── 📄 requirements.txt                  # Python dependencies
├── 📄 setup.py                          # Package setup
├── 📄 .env                              # API keys & secrets (NEVER commit)
├── 📄 .gitignore
├── 📄 README.md
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║            🧠 CORE — THE BRAIN                   ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🧠 core/
│   ├── __init__.py
│   ├── assistant.py                     # Main orchestrator
│   ├── llm_engine.py                    # LLM interface (Ollama / OpenAI / Gemini)
│   ├── planner.py                       # Multi-step task planner & executor
│   ├── tool_registry.py                # Registers all available tools
│   ├── prompt_templates.py             # System prompts & personality
│   ├── 🟢 task_queue.py                # [NEW] Background task queue & manager
│   └── 🟢 self_updater.py              # [NEW #20] Self-update from git
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║          🎤 VOICE — EMOTIONAL ANIME VOICE         ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🎤 voice/
│   ├── __init__.py
│   ├── wake_word.py                     # Wake word detection ("Hey Nova")
│   ├── listener.py                      # Microphone capture & recording
│   ├── stt.py                           # Speech-to-Text (Whisper)
│   ├── voice_manager.py                # Orchestrates full voice loop
│   ├── audio_utils.py                  # Audio format conversion, noise filter
│   ├── 🟢 emotional_tts.py             # [NEW] Emotion-aware TTS engine
│   ├── 🟢 voice_styles.py              # [NEW] Voice presets per emotion
│   ├── 🟢 voice_effects.py             # [NEW] Pitch, speed, breathiness control
│   ├── 🟢 dictation_mode.py            # [NEW #9] Continuous speech-to-text
│   └── 🟢 voice_auth.py                # [NEW #5] Speaker identification
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║        🖥️ SYSTEM — DEEP DEVICE CONTROL            ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🖥️ system/
│   ├── __init__.py
│   ├── shell.py                         # Run terminal/PowerShell commands
│   ├── file_manager.py                 # CRUD files & folders, search
│   ├── app_launcher.py                 # Open/close/switch applications
│   ├── process_manager.py             # List, monitor, kill processes
│   ├── clipboard.py                    # Read/write clipboard
│   ├── screen.py                       # Screenshots, OCR
│   ├── keyboard_mouse.py              # Simulate keyboard & mouse
│   ├── system_info.py                  # CPU, RAM, disk, battery info
│   ├── browser.py                      # Browser automation (Playwright)
│   ├── windows_control.py             # Windows Settings, Registry
│   ├── device_manager.py              # Bluetooth, WiFi, USB, printers
│   ├── network_manager.py            # WiFi, IP config, VPN
│   ├── display_manager.py            # Brightness, resolution, monitors
│   ├── audio_manager.py              # Volume, audio devices, mixer
│   ├── power_manager.py              # Sleep, shutdown, restart, battery
│   ├── window_manager.py             # Minimize, maximize, snap, arrange
│   ├── 🟢 media_controller.py         # [NEW #13] Spotify, YouTube, any media
│   ├── 🟢 clipboard_intel.py          # [NEW #6] Smart clipboard detection
│   └── 🟢 health_dashboard.py         # [NEW #21] System health monitoring
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║        💻 CODE ASSISTANT — REAL-TIME HELPER       ║
│  ╚══════════════════════════════════════════════════╝
│
├── 💻 code_assistant/
│   ├── __init__.py
│   ├── watcher.py                       # File watcher daemon (watchdog)
│   ├── analyzer.py                      # Static analysis (pylint, ruff)
│   ├── ai_reviewer.py                  # LLM-powered code review
│   ├── bug_detector.py                 # Pattern + AI bug detection
│   ├── suggestion_engine.py           # Code improvements
│   └── notifier.py                     # Smart notifications
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║          🧩 AGENTS — SPECIALIZED WORKERS          ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🧩 agents/
│   ├── __init__.py
│   ├── base_agent.py                    # Abstract base for all agents
│   ├── coder_agent.py                  # Write, edit, debug code
│   ├── researcher_agent.py            # Web search, summarize info
│   ├── file_agent.py                   # File organization
│   ├── system_agent.py                # System maintenance
│   ├── email_agent.py                  # Read, draft, send emails
│   ├── scheduler_agent.py            # Reminders, calendar
│   ├── 🟢 web_agent.py                # [NEW #12] Web search & browsing
│   ├── 🟢 summarizer_agent.py         # [NEW #11] Document/article summarizer
│   ├── 🟢 translator_agent.py         # [NEW #15] Multi-language translation
│   └── 🟢 smart_reply_agent.py        # [NEW #24] Suggest replies for emails/chats
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║          🧠 MEMORY — PERSISTENT BRAIN             ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🧠 memory/
│   ├── __init__.py
│   ├── conversation_memory.py          # Short-term chat history
│   ├── long_term_memory.py            # Vector DB for recall
│   ├── user_profile.py                # Learn user preferences
│   ├── context_manager.py            # Active window, project context
│   ├── knowledge_base.py              # Facts, notes, learned info
│   ├── 🟢 session_persistence.py      # [NEW #8] Survive restarts
│   └── 🟢 self_learning.py            # [NEW #19] Learn from corrections
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║      😏 PERSONALITY — SARCASTIC ANIME GIRL        ║
│  ╚══════════════════════════════════════════════════╝
│
├── 😏 personality/
│   ├── __init__.py
│   ├── persona.py                       # Core personality engine
│   ├── mood_engine.py                  # Dynamic mood system
│   ├── dialogue_styles.py             # Response templates per mood
│   ├── sarcasm_generator.py           # Witty response variations
│   ├── memory_personality.py          # Inside jokes, callbacks
│   └── traits.yaml                     # Personality config
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║         👁️ OBSERVER — BEHAVIOR WATCHER            ║
│  ╚══════════════════════════════════════════════════╝
│
├── 👁️ observer/
│   ├── __init__.py
│   ├── activity_tracker.py             # Track active window, usage
│   ├── behavior_model.py              # Baseline "normal" behavior
│   ├── anomaly_detector.py            # Detect unusual behavior
│   ├── proactive_engine.py            # Decide when to speak up
│   ├── 🟢 screen_vision.py            # [NEW #3] AI vision — SEE the screen
│   ├── 🟢 focus_tracker.py            # [NEW #25] Pomodoro & focus mode
│   ├── 🟢 daily_reporter.py           # [NEW #18] End-of-day summary
│   └── patterns.yaml                   # Behavior rules
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║        🎭 AVATAR — ANIME GIRL OVERLAY             ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🎭 avatar/
│   ├── __init__.py
│   ├── overlay_window.py              # Always-on-top floating window
│   ├── avatar_renderer.py            # Render the anime face
│   ├── expression_engine.py          # Map events → anime expressions
│   ├── animation_controller.py       # Smooth transitions
│   ├── bubble_renderer.py            # Speech/thought bubbles
│   ├── state_machine.py              # Avatar state management
│   ├── reactive_engine.py            # Real-time micro-reactions
│   ├── 🟢 costume_manager.py          # [NEW #22] Change outfits/hair
│   │
│   ├── assets/
│   │   ├── faces/                      # 15 anime expression sprites
│   │   │   ├── sparkling_eyes.png
│   │   │   ├── nosebleed.png
│   │   │   ├── ara_ara_smirk.png
│   │   │   ├── sweatdrop.png
│   │   │   ├── chibi_shock.png
│   │   │   ├── crossed_x_eyes.png
│   │   │   ├── flustered_blushing.png
│   │   │   ├── cat_mouth.png
│   │   │   ├── crying_river.png
│   │   │   ├── vascular_anger.png
│   │   │   ├── dead_fish_eyes.png
│   │   │   ├── anime_v_eyes.png
│   │   │   ├── yandere_eyes.png
│   │   │   ├── slit_mouth.png
│   │   │   └── falling_washtub.png
│   │   │
│   │   ├── overlays/                   # Effects layered on face
│   │   │   ├── sparkle_particles.gif
│   │   │   ├── sweat_drop.gif
│   │   │   ├── anger_vein.gif
│   │   │   ├── blush_marks.png
│   │   │   ├── tears_stream.gif
│   │   │   ├── steam_puff.gif
│   │   │   ├── spiral_dizzy.gif
│   │   │   ├── dark_aura.gif
│   │   │   ├── nosebleed_drip.gif
│   │   │   ├── zzz_bubbles.gif
│   │   │   ├── question_mark.gif
│   │   │   └── exclamation.gif
│   │   │
│   │   ├── costumes/                   # [NEW #22] Outfit sets
│   │   │   ├── default/
│   │   │   ├── winter/
│   │   │   ├── summer/
│   │   │   ├── halloween/
│   │   │   ├── christmas/
│   │   │   └── cyberpunk/
│   │   │
│   │   ├── animations/
│   │   │   ├── blink.json
│   │   │   ├── hair_sway.json
│   │   │   ├── head_tilt.json
│   │   │   ├── bounce.json
│   │   │   ├── yawn.json
│   │   │   └── look_around.json
│   │   │
│   │   └── sounds/
│   │       ├── sparkle.wav
│   │       ├── bonk.wav
│   │       ├── hmph.wav
│   │       ├── ara_ara.wav
│   │       ├── ehh.wav
│   │       ├── nyaa.wav
│   │       └── crying.wav
│   │
│   └── electron_app/                   # Rich Electron-based overlay
│       ├── package.json
│       ├── main.js
│       ├── renderer.js
│       ├── index.html
│       └── styles.css
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║       🔄 SERVICE — ALWAYS-ON BACKGROUND           ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🔄 service/
│   ├── __init__.py
│   ├── nova_service.py                 # Windows Service (runs on boot)
│   ├── service_installer.py           # Install/uninstall service
│   ├── startup_manager.py            # Add to Windows startup
│   ├── health_monitor.py             # Auto-restart if crashed
│   ├── ipc_bridge.py                  # Service ↔ UI communication
│   └── nova_service.bat               # Manual start/stop
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║       🟢 INPUT — MULTI-MODE INPUT SYSTEM          ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🟢 input/                            # [NEW MODULE]
│   ├── __init__.py
│   ├── input_router.py                 # Route voice / text / hotkey / drag-drop
│   ├── hotkey_manager.py              # [NEW #2] Global hotkeys (Ctrl+Space etc.)
│   ├── chat_input.py                   # [NEW #1] Silent text chat mode
│   ├── drag_drop_handler.py           # [NEW #17] Drag-drop files/images
│   ├── screenshot_tool.py            # [NEW #10] Capture, annotate, share
│   └── multimodal_parser.py          # [NEW #17] Parse images, files, text
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║       🟢 NOTIFICATIONS — ALERT SYSTEM             ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🟢 notifications/                    # [NEW MODULE]
│   ├── __init__.py
│   ├── toast_manager.py               # [NEW #4] Windows toast notifications
│   ├── sound_alerts.py                # Audio notification cues
│   ├── notification_router.py        # Decide: speak vs toast vs bubble
│   └── priority_filter.py            # Don't spam — filter by importance
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║       🟢 AUTH — SECURITY & AUTHENTICATION         ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🟢 auth/                              # [NEW MODULE]
│   ├── __init__.py
│   ├── voice_id.py                     # [NEW #5] Speaker voice identification
│   ├── pin_lock.py                     # PIN code fallback
│   ├── face_recognition.py           # Optional webcam face auth
│   └── session_manager.py            # Lock after idle, re-auth
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║       🟢 INTEGRATIONS — EXTERNAL SERVICES         ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🟢 integrations/                      # [NEW MODULE]
│   ├── __init__.py
│   ├── calendar_sync.py               # [NEW #14] Google Calendar / Outlook
│   ├── phone_relay.py                 # [NEW #16] Phone notifications (KDE Connect)
│   ├── smart_home.py                  # [NEW #23] Home Assistant / IoT
│   └── cloud_sync.py                  # Sync settings across devices
│
│
│  ╔══════════════════════════════════════════════════╗
│  ║          EXISTING MODULES (unchanged)             ║
│  ╚══════════════════════════════════════════════════╝
│
├── 🔌 plugins/
│   ├── __init__.py
│   ├── plugin_loader.py
│   ├── plugin_base.py
│   ├── spotify_plugin/
│   ├── weather_plugin/
│   └── homeassistant_plugin/
│
├── 🛡️ safety/
│   ├── __init__.py
│   ├── command_filter.py
│   ├── confirmation.py
│   ├── action_logger.py
│   ├── rate_limiter.py
│   ├── permissions.py
│   └── 🟢 offline_manager.py          # [NEW #7] Offline mode fallback
│
├── 🌐 api/
│   ├── __init__.py
│   ├── server.py
│   ├── websocket.py
│   └── routes.py
│
├── 🎨 ui/
│   ├── __init__.py
│   ├── tray_icon.py
│   ├── 🟢 chat_window.py              # [UPGRADED #1] Full chat UI
│   └── assets/
│       ├── icon.png
│       ├── icon_active.png
│       └── sounds/
│
├── 📊 logs/
│   ├── actions.log
│   ├── conversations.log
│   ├── errors.log
│   ├── code_reviews.log
│   ├── observer.log
│   └── 🟢 daily_reports/              # [NEW #18]
│
├── 🗄️ data/
│   ├── vector_db/
│   ├── user_prefs.json
│   ├── wake_word_model/
│   ├── cache/
│   ├── behavior_baseline.json
│   ├── mood_history.json
│   ├── 🟢 voice_profile/              # [NEW #5] Enrolled voice prints
│   ├── 🟢 learning_data/              # [NEW #19] Correction history
│   ├── 🟢 session_state.json          # [NEW #8] Last session snapshot
│   └── 🟢 costumes/                   # [NEW #22] Downloaded costume packs
│
└── 🧪 tests/
    ├── test_voice.py
    ├── test_llm.py
    ├── test_system.py
    ├── test_code_assistant.py
    ├── test_safety.py
    ├── test_agents.py
    ├── test_personality.py
    ├── test_observer.py
    ├── test_avatar.py
    ├── 🟢 test_emotional_tts.py
    ├── 🟢 test_auth.py
    ├── 🟢 test_notifications.py
    ├── 🟢 test_integrations.py
    └── 🟢 test_input.py
```

---

## 🎤 NEW: Emotional Anime Voice System (`voice/`)

> The #1 thing that makes Nova feel REAL — her voice changes with her emotions.
> Not robotic. Not squeaky. A soft, warm anime girl voice that shifts naturally.

### `voice/emotional_tts.py`

```python
"""
Nova's voice changes based on her current emotion/expression.
Uses SSML (Speech Synthesis Markup Language) to control:
  - Pitch (higher when excited, lower when serious)
  - Speed (faster when annoyed, slower when sleepy)
  - Volume (softer when caring, louder when angry)
  - Breathiness (more when flustered, less when confident)
  - Pauses (dramatic pauses for sarcasm)
"""

import edge_tts
import asyncio

class EmotionalTTS:
    """
    The core voice engine — makes Nova sound like a real anime girl.
    
    Base voice: Microsoft "en-US-AriaNeural" (natural, feminine, warm)
    Alternative: "en-US-JennyNeural" (softer) or "ja-JP-NanamiNeural" (Japanese anime)
    """
    
    def __init__(self, config):
        self.base_voice = config.get("voice", "en-US-AriaNeural")
        self.current_emotion = "neutral"
    
    async def speak(self, text: str, emotion: str, expression: str):
        """Generate speech with emotion-appropriate voice styling"""
        
        # Get voice modifiers for current emotion
        style = VOICE_STYLES[emotion]
        
        # Build SSML with emotional parameters
        ssml = self._build_emotional_ssml(text, style, expression)
        
        # Generate audio
        communicate = edge_tts.Communicate(ssml, self.base_voice)
        await communicate.save("response.mp3")
        
        # Play with real-time lip-sync data sent to avatar
        await self.play_with_lipsync("response.mp3")
    
    def _build_emotional_ssml(self, text: str, style: dict, expression: str) -> str:
        """Build SSML markup for emotional speech"""
        
        # Edge TTS AriaNeural supports these style tags natively:
        # cheerful, sad, angry, excited, friendly, terrified,
        # shouting, whispering, hopeful, empathetic
        
        ssml = f'''
        <speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis"
               xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="en-US">
            <voice name="{self.base_voice}">
                <mstts:express-as style="{style['aria_style']}" 
                                  styledegree="{style['intensity']}">
                    <prosody rate="{style['speed']}" 
                             pitch="{style['pitch']}" 
                             volume="{style['volume']}">
                        {self._add_pauses(text, style)}
                    </prosody>
                </mstts:express-as>
            </voice>
        </speak>
        '''
        return ssml
    
    def _add_pauses(self, text: str, style: dict) -> str:
        """Add dramatic pauses for sarcasm, emphasis, etc."""
        if style.get("dramatic_pauses"):
            # Add pause before punchline
            text = text.replace("...", '<break time="600ms"/>')
            text = text.replace("—", '<break time="400ms"/>')
        return text
    
    async def play_with_lipsync(self, audio_path: str):
        """Play audio while sending amplitude data to avatar for mouth sync"""
        # Extract audio amplitude per frame → send to avatar overlay
        # Avatar uses amplitude to open/close mouth in sync
        ...
```

### `voice/voice_styles.py`

```python
"""
Voice presets for every emotion — this is what makes Nova sound ALIVE.

Each style controls:
  - aria_style: Edge TTS built-in emotion style
  - intensity: How strong the emotion is (0.5 - 2.0)
  - pitch: Voice pitch adjustment (-20% to +20%)
  - speed: Speaking speed (-30% to +30%)
  - volume: Volume adjustment
  - dramatic_pauses: Whether to add dramatic pauses
"""

VOICE_STYLES = {
    
    # ═══════════════════════════════════════
    #  DEFAULT — Soft warm anime girl voice
    # ═══════════════════════════════════════
    "neutral": {
        "aria_style": "friendly",
        "intensity": "1.0",
        "pitch": "+5%",          # Slightly higher than default — feminine
        "speed": "+0%",           # Normal speed
        "volume": "medium",
        "dramatic_pauses": False,
        "description": "Calm, warm, slightly playful default voice"
    },
    
    # ═══════════════════════════════════════
    #  SPARKLING EYES ✨ — Excited, eager
    # ═══════════════════════════════════════
    "sparkling_eyes": {
        "aria_style": "excited",
        "intensity": "1.5",
        "pitch": "+12%",          # Higher pitch — genuinely excited
        "speed": "+15%",           # Talks faster when excited
        "volume": "medium-high",
        "dramatic_pauses": False,
        "description": "Bright, eager, can't contain excitement"
    },
    
    # ═══════════════════════════════════════
    #  ARA ARA 😏 — Confident, teasing, low
    # ═══════════════════════════════════════
    "ara_ara": {
        "aria_style": "friendly",
        "intensity": "0.8",
        "pitch": "-3%",           # Slightly lower — mature, confident
        "speed": "-10%",           # Slower, deliberate, savoring the moment
        "volume": "medium",
        "dramatic_pauses": True,   # Pauses for effect: "Ara ara... found it~"
        "description": "Smooth, knowing, slightly seductive teasing tone"
    },
    
    # ═══════════════════════════════════════
    #  CAT MOUTH 😸 — Playful, mischievous
    # ═══════════════════════════════════════
    "cat_mouth": {
        "aria_style": "cheerful",
        "intensity": "1.3",
        "pitch": "+8%",           # Slightly higher — playful
        "speed": "+5%",            # Slightly faster — energetic
        "volume": "medium",
        "dramatic_pauses": False,
        "description": "Cheeky, mischievous, 'I know I'm being sassy' energy"
    },
    
    # ═══════════════════════════════════════
    #  DEAD FISH EYES 😑 — Bored, monotone
    # ═══════════════════════════════════════
    "dead_fish_eyes": {
        "aria_style": "sad",       # Closest to 'flat/bored'
        "intensity": "0.5",        # Very low emotion — monotone
        "pitch": "-5%",            # Lower — no enthusiasm
        "speed": "-15%",            # Slow, dragging, can't be bothered
        "volume": "medium-low",
        "dramatic_pauses": True,    # Long pauses: "...seriously?"
        "description": "Flat, dead inside, maximum 'I don't care' energy"
    },
    
    # ═══════════════════════════════════════
    #  VASCULAR ANGER 💢 — Sharp, exasperated
    # ═══════════════════════════════════════
    "vascular_anger": {
        "aria_style": "angry",
        "intensity": "1.8",
        "pitch": "+3%",            # Slightly higher from frustration
        "speed": "+10%",            # Faster — impatient
        "volume": "high",           # LOUDER
        "dramatic_pauses": True,    # Emphasis pauses: "I TOLD you— about this!"
        "description": "Controlled fury, sharp enunciation, exasperated teacher"
    },
    
    # ═══════════════════════════════════════
    #  CRYING RIVER 😭 — Dramatic, whiny
    # ═══════════════════════════════════════
    "crying_river": {
        "aria_style": "sad",
        "intensity": "1.6",
        "pitch": "+10%",           # Higher — whiny, dramatic
        "speed": "-5%",             # Slightly slower, sniffling
        "volume": "medium",
        "dramatic_pauses": True,    # Dramatic pauses between sobs
        "description": "Over-the-top dramatic crying, anime-style wailing"
    },
    
    # ═══════════════════════════════════════
    #  FLUSTERED / BLUSHING 😊 — Shy, warm
    # ═══════════════════════════════════════
    "flustered": {
        "aria_style": "friendly",
        "intensity": "0.7",
        "pitch": "+8%",            # Higher — shy, small voice
        "speed": "+5%",             # Slightly faster — flustered rushing
        "volume": "medium-low",     # Quieter — shy
        "dramatic_pauses": True,    # Stammering pauses: "T-thanks... I mean—"
        "description": "Shy, stammering, trying to play it cool but failing"
    },
    
    # ═══════════════════════════════════════
    #  NOSEBLEED 🩸 — Flustered, stammering
    # ═══════════════════════════════════════
    "nosebleed": {
        "aria_style": "terrified",  # Closest to 'flustered panic'
        "intensity": "1.2",
        "pitch": "+15%",            # Very high — panicked embarrassment
        "speed": "+20%",             # Fast — stammering
        "volume": "medium-high",
        "dramatic_pauses": True,     # "S-sir?! That's— I— *dies*"
        "description": "Maximum fluster, voice cracking, anime nosebleed energy"
    },
    
    # ═══════════════════════════════════════
    #  CHIBI SHOCK 😶 — Stunned, blank
    # ═══════════════════════════════════════
    "chibi_shock": {
        "aria_style": "terrified",
        "intensity": "1.4",
        "pitch": "+5%",
        "speed": "-20%",            # Slow — processing what just happened
        "volume": "medium-low",      # Quiet — speechless
        "dramatic_pauses": True,     # Long pause: "......what?"
        "description": "Stunned silence followed by slow confused response"
    },
    
    # ═══════════════════════════════════════
    #  YANDERE 👁️ — Sweet but unsettling
    # ═══════════════════════════════════════
    "yandere": {
        "aria_style": "friendly",    # Sounds sweet on surface
        "intensity": "0.6",          # Controlled, measured
        "pitch": "+3%",              # Normal-ish
        "speed": "-15%",              # Deliberately slow
        "volume": "medium-low",       # Quiet... too quiet
        "dramatic_pauses": True,      # Creepy pauses: "You wouldn't... replace me... right?"
        "description": "Unnervingly calm, sweet surface with dark undertone"
    },
    
    # ═══════════════════════════════════════
    #  SLIT MOUTH 😈 — Low, powerful, dramatic
    # ═══════════════════════════════════════
    "slit_mouth": {
        "aria_style": "excited",
        "intensity": "1.3",
        "pitch": "-8%",             # Noticeably lower — dramatic
        "speed": "-10%",             # Slow, savoring the power
        "volume": "medium-high",
        "dramatic_pauses": True,     # "Are you sure... about that? 😈"
        "description": "Deep, powerful, anime villain having fun energy"
    },
    
    # ═══════════════════════════════════════
    #  ANIME V-EYES 😄 — Happy, cheerful
    # ═══════════════════════════════════════
    "anime_v_eyes": {
        "aria_style": "cheerful",
        "intensity": "1.4",
        "pitch": "+7%",             # Bright, happy
        "speed": "+5%",              # Light, bouncy
        "volume": "medium",
        "dramatic_pauses": False,
        "description": "Genuinely happy, warm, satisfied ^_^"
    },
    
    # ═══════════════════════════════════════
    #  SWEATDROP 💧 — Nervous, awkward
    # ═══════════════════════════════════════
    "sweatdrop": {
        "aria_style": "hopeful",     # Trying to be positive but nervous
        "intensity": "0.8",
        "pitch": "+3%",
        "speed": "+5%",              # Slightly rushed — nervous
        "volume": "medium",
        "dramatic_pauses": True,     # "Ahahaha... you okay there? 💧"
        "description": "Nervous laughter, awkward, trying to ease tension"
    },
    
    # ═══════════════════════════════════════
    #  CROSSED X-EYES ❌ — Dazed, defeated
    # ═══════════════════════════════════════
    "crossed_x_eyes": {
        "aria_style": "sad",
        "intensity": "1.0",
        "pitch": "+2%",
        "speed": "-10%",             # Slurred, dazed
        "volume": "medium-low",
        "dramatic_pauses": True,     # "Ughhh... everything broke..."
        "description": "Dazed, dizzy, seeing stars, mumbling"
    },
    
    # ═══════════════════════════════════════
    #  FALLING WASHTUB 🪣 — Comedic pain
    # ═══════════════════════════════════════
    "falling_washtub": {
        "aria_style": "sad",
        "intensity": "1.2",
        "pitch": "+5%",
        "speed": "+10%",             # Fast — flustered self-correction
        "volume": "medium",
        "dramatic_pauses": True,     # "Ow— wait— that was MY fault—"
        "description": "Comedic 'oops', quickly trying to recover dignity"
    },
    
    # ═══════════════════════════════════════
    #  SLEEPY 😴 — Drowsy, mumbling
    # ═══════════════════════════════════════
    "sleepy": {
        "aria_style": "whispering",
        "intensity": "0.5",
        "pitch": "-3%",
        "speed": "-25%",             # Very slow — half asleep
        "volume": "low",             # Quiet, mumbling
        "dramatic_pauses": True,     # "mmm... five more minutes..."
        "description": "Half-asleep, mumbling, words trailing off"
    },
    
    # ═══════════════════════════════════════
    #  CONCERNED 🥺 — Caring but still sassy
    # ═══════════════════════════════════════
    "concerned": {
        "aria_style": "empathetic",
        "intensity": "1.2",
        "pitch": "+3%",
        "speed": "-5%",              # Slightly slower — gentle
        "volume": "medium",
        "dramatic_pauses": False,
        "description": "Genuinely caring, warm, 'I worry about you' energy"
    },
}


# ═══════════════════════════════════════
#  VOICE EFFECTS — Extra anime touches
# ═══════════════════════════════════════

VOICE_EFFECTS = {
    "stammer": {
        "pattern": "T-{word}",              # "T-thanks!"
        "applies_to": ["flustered", "nosebleed"],
    },
    "trailing_off": {
        "pattern": "{text}...",              # Words fade out
        "applies_to": ["sleepy", "dead_fish_eyes"],
    },
    "emphasis_caps": {
        "pattern": "apply SSML emphasis",    # Stress certain words
        "applies_to": ["vascular_anger", "chibi_shock"],
    },
    "cute_suffix": {
        "pattern": "{text}~",               # "Done~" "Ara ara~"
        "applies_to": ["ara_ara", "cat_mouth"],
    },
    "whisper_aside": {
        "pattern": "<prosody volume='x-soft'>({aside})</prosody>",
        "applies_to": ["yandere", "slit_mouth"],
    },
}
```

### `voice/voice_effects.py`

```python
"""
Fine-grained voice manipulation for maximum anime girl authenticity.
These effects layer ON TOP of the base emotional TTS.
"""

class VoiceEffects:
    
    def add_stammer(self, text: str, intensity: float = 0.3) -> str:
        """Add anime-style stammering: 'Thanks' → 'T-Thanks'"""
        import random
        words = text.split()
        for i, word in enumerate(words):
            if random.random() < intensity and len(word) > 2:
                words[i] = f"{word[0]}-{word}"
        return " ".join(words)
    
    def add_trailing(self, text: str) -> str:
        """Words trail off: 'whatever' → 'what...ever...'"""
        if len(text) > 20:
            mid = len(text) // 2
            return text[:mid] + "..." + text[mid:]
        return text + "..."
    
    def add_cute_suffix(self, text: str) -> str:
        """Add anime ~ suffix: 'Done' → 'Done~'"""
        if text.endswith((".", "!")):
            return text[:-1] + "~"
        return text + "~"
    
    def apply_for_expression(self, text: str, expression: str) -> str:
        """Apply the right voice effects based on current expression"""
        
        if expression in ("flustered", "nosebleed"):
            text = self.add_stammer(text, intensity=0.4)
        
        if expression in ("ara_ara", "cat_mouth"):
            text = self.add_cute_suffix(text)
        
        if expression in ("sleepy", "dead_fish_eyes"):
            text = self.add_trailing(text)
        
        if expression == "vascular_anger":
            # EMPHASIZE key words with SSML
            text = self._add_emphasis(text)
        
        return text
```

### Alternative TTS for Even More Realistic Voice

```python
"""
For MAXIMUM quality anime voice, use these alternatives:
"""

# ── Option 1: ElevenLabs (Best quality, paid) ──
# Supports: emotion control, voice cloning, anime voice models
# Can clone ANY anime character's voice from samples
elevenlabs_config = {
    "api_key": "your_key",
    "voice_id": "anime_girl_soft",    # Custom cloned voice
    "model": "eleven_turbo_v2",
    "stability": 0.4,                # Lower = more expressive
    "similarity_boost": 0.8,
    "style": 0.7,                    # Higher = more emotional
}

# ── Option 2: StyleTTS2 (Free, local, high quality) ──
# Open source, runs locally, supports emotion transfer
# Can be fine-tuned on anime voice samples
style_tts_config = {
    "model_path": "data/styletts2_model/",
    "reference_audio": "data/voice_samples/anime_girl.wav",
    "emotion_strength": 0.7,
}

# ── Option 3: GPT-SoVITS (Free, local, anime-focused) ──
# Specifically designed for anime/game character voice cloning
# Train on 1 minute of any anime girl's voice → clone it
gpt_sovits_config = {
    "model_path": "data/gpt_sovits_model/",
    "reference_clips": [
        "data/voice_samples/happy.wav",
        "data/voice_samples/angry.wav",
        "data/voice_samples/sad.wav",
        "data/voice_samples/teasing.wav",
    ],
}

# ── Option 4: VOICEVOX (Free, Japanese anime voices) ──
# Native Japanese anime character voices
# Perfect if you want authentic Japanese anime girl voice
voicevox_config = {
    "speaker_id": 3,                  # Zundamon, cute anime girl
    "speed": 1.0,
    "pitch": 0.0,
    "intonation": 1.2,               # More expressive intonation
}
```

---

## 🟢 All 25 New Features — Key Code

### #1 Silent Chat Mode (`input/chat_input.py`)

```python
"""
Text chat fallback — for when you can't speak.
Activated by: Ctrl+Space or clicking the avatar.
"""

class ChatInput:
    def __init__(self):
        self.chat_visible = False
    
    def toggle(self):
        """Show/hide the floating chat input box"""
        if self.chat_visible:
            self.overlay.hide_chat()
        else:
            self.overlay.show_chat()
            # Small translucent text box appears near avatar
            # User types → Enter → Nova processes → responds via bubble
        self.chat_visible = not self.chat_visible
    
    async def process_text(self, text: str):
        """Process typed input exactly like voice input"""
        response = await self.assistant.process(text)
        self.overlay.show_speech_bubble(response)
        # Optionally still speak the response
        if self.config.speak_on_text_input:
            await self.tts.speak(response)
```

### #2 Global Hotkeys (`input/hotkey_manager.py`)

```python
"""
Global keyboard shortcuts that work from ANY app.
"""
import keyboard

class HotkeyManager:
    DEFAULTS = {
        "ctrl+space":       "toggle_chat",        # Open/close chat input
        "ctrl+shift+n":     "activate_nova",       # Same as wake word
        "ctrl+shift+s":     "screenshot",          # Smart screenshot
        "ctrl+shift+d":     "dictation_toggle",    # Start/stop dictation
        "ctrl+shift+f":     "focus_mode_toggle",   # Pomodoro focus
        "ctrl+shift+q":     "quick_action",        # Quick command palette
        "escape":           "cancel_action",       # Stop current task
    }
    
    def register_all(self):
        for hotkey, action in self.DEFAULTS.items():
            keyboard.add_hotkey(hotkey, lambda a=action: self.dispatch(a))
```

### #3 Screen Vision (`observer/screen_vision.py`)

```python
"""
Nova can SEE your screen — not just read text, but UNDERSTAND what's happening.
Uses GPT-4o / Gemini Vision to analyze screenshots.
"""

class ScreenVision:
    async def analyze_screen(self) -> dict:
        """Take screenshot → send to vision AI → understand context"""
        screenshot = self.capture_screen()
        
        analysis = await self.llm.vision_analyze(
            image=screenshot,
            prompt="""Analyze this screenshot. Tell me:
            1. What application is open?
            2. What is the user doing?
            3. Are there any errors visible?
            4. Is there anything unusual?
            5. What text is highlighted or focused?"""
        )
        return analysis
    
    async def watch_for_errors(self):
        """Periodic check — catch errors user might not notice"""
        while True:
            analysis = await self.analyze_screen()
            if analysis.get("errors_detected"):
                self.nova.react("error_on_screen", analysis)
            await asyncio.sleep(30)  # Check every 30 seconds
```

### #5 Authentication (`auth/voice_id.py`)

```python
"""
Only YOUR voice can control Nova. Strangers get the yandere stare.
"""
from resemblyzer import VoiceEncoder, preprocess_wav

class VoiceID:
    def __init__(self):
        self.encoder = VoiceEncoder()
        self.owner_embedding = self.load_voice_profile()
    
    def enroll(self, audio_samples: list):
        """First-time setup: record 5 sentences to create voice profile"""
        embeddings = [self.encoder.embed_utterance(preprocess_wav(s)) for s in audio_samples]
        self.owner_embedding = np.mean(embeddings, axis=0)
        self.save_voice_profile(self.owner_embedding)
    
    def verify(self, audio) -> bool:
        """Check if the speaker is the owner"""
        embedding = self.encoder.embed_utterance(preprocess_wav(audio))
        similarity = np.dot(embedding, self.owner_embedding)
        return similarity > 0.75  # Threshold
    
    def on_stranger_detected(self):
        """Someone else tried to use Nova"""
        self.avatar.set_expression(AnimeFace.YANDERE_EYES)
        self.tts.speak(
            "I don't recognize your voice. Nice try though. 🙂",
            emotion="yandere"
        )
```

### #9 Dictation Mode (`voice/dictation_mode.py`)

```python
"""
"Nova, start dictation" → continuous speech-to-text
Types everything you say directly into the active text field.
"""

class DictationMode:
    async def start(self):
        self.avatar.set_expression(AnimeFace.SPARKLING_EYES)
        self.tts.speak("Dictation mode on~ I'm all ears!", emotion="sparkling_eyes")
        self.active = True
        
        while self.active:
            audio = await self.listener.record_chunk(duration=5)
            text = await self.stt.transcribe(audio)
            
            if "stop dictation" in text.lower():
                self.active = False
                self.tts.speak("Dictation off~", emotion="anime_v_eyes")
                break
            
            # Type the text into whatever app is focused
            pyautogui.typewrite(text, interval=0.02)
```

### #18 Daily Report (`observer/daily_reporter.py`)

```python
"""
Every evening, Nova gives you a summary of your day.
"""

class DailyReporter:
    async def generate_report(self):
        report = {
            "total_hours_active": self.tracker.get_active_hours(),
            "apps_used": self.tracker.get_app_usage(),
            "top_app": self.tracker.get_most_used_app(),
            "bugs_found": self.code_assistant.bugs_found_today,
            "bugs_fixed": self.code_assistant.bugs_fixed_today,
            "commands_executed": self.safety.action_count_today,
            "mood_summary": self.mood_engine.get_day_summary(),
            "longest_session": self.tracker.get_longest_session(),
        }
        
        # Generate natural language summary
        summary = await self.llm.generate(
            f"""Generate an evening report in Nova's sarcastic personality.
            Data: {report}
            Be funny but informative. Include a sassy comment about their habits."""
        )
        
        # Deliver
        self.avatar.set_expression(AnimeFace.ARA_ARA)
        await self.tts.speak(summary, emotion="ara_ara")
```

### #25 Focus/Pomodoro Mode (`observer/focus_tracker.py`)

```python
"""
"Nova, focus mode" → blocks distractions, tracks work timer.
"""

class FocusTracker:
    async def start_focus(self, minutes: int = 25):
        self.avatar.set_expression(AnimeFace.SLIT_MOUTH)
        await self.tts.speak(
            f"Focus mode activated. {minutes} minutes. No distractions. Let's go.",
            emotion="slit_mouth"
        )
        
        self.blocked_apps = ["Discord", "Twitter", "Reddit", "YouTube", "Instagram"]
        self.focus_active = True
        self.start_time = time.time()
        
        while self.focus_active:
            # Block distracting apps
            active_window = self.tracker.get_active_window()
            if any(app in active_window["title"] for app in self.blocked_apps):
                self.avatar.set_expression(AnimeFace.VASCULAR_ANGER)
                await self.tts.speak(
                    "Hey! You're in focus mode! Close that right now! 💢",
                    emotion="vascular_anger"
                )
                # Minimize the distracting window
                self.window_manager.minimize(active_window["title"])
            
            # Check if time's up
            elapsed = (time.time() - self.start_time) / 60
            if elapsed >= minutes:
                self.avatar.set_expression(AnimeFace.ANIME_V_EYES)
                await self.tts.speak(
                    f"Time's up! You survived {minutes} minutes. Take a break~",
                    emotion="anime_v_eyes"
                )
                self.focus_active = False
            
            await asyncio.sleep(5)
```

---

## Complete `config.yaml` (FINAL)

```yaml
# ╔═══════════════════════════════════════════╗
# ║     NOVA AI ASSISTANT — FINAL CONFIG       ║
# ╚═══════════════════════════════════════════╝

assistant:
  name: "Nova"
  wake_word: "hey nova"
  personality: "sarcastic"
  voice_gender: "female"

# ── Always-On Service ──
service:
  auto_start: true
  start_method: "task_scheduler"
  health_check_interval: 60

# ── LLM Brain ──
llm:
  provider: "ollama"
  model: "llama3.1:70b"
  temperature: 0.7
  max_tokens: 4096
  fallback_provider: "openai"
  fallback_model: "gpt-4o"
  vision_model: "gpt-4o"          # For screen vision

# ── Emotional Voice ── [NEW]
voice:
  stt_engine: "whisper"
  whisper_model: "base"
  tts_engine: "edge-tts"            # edge-tts | elevenlabs | gpt-sovits | voicevox
  tts_voice: "en-US-AriaNeural"
  voice_style: "anime_girl"
  emotion_sync: true                # Voice changes with expression
  stammer_effect: true              # T-thanks when flustered
  cute_suffixes: true               # Done~ Ara ara~
  trailing_off: true                # whatever... when bored
  lipsync_to_avatar: true           # Sync mouth movement to audio
  silence_threshold: 500
  wake_sound: true
  
  # Alternative voice engines (for higher quality)
  elevenlabs:
    enabled: false
    api_key: "${ELEVENLABS_API_KEY}"
    voice_id: "custom_anime_girl"
  gpt_sovits:
    enabled: false
    model_path: "data/gpt_sovits_model/"
  voicevox:
    enabled: false
    speaker_id: 3

# ── Anime Personality ──
personality:
  sarcasm_level: 0.8
  helpfulness: 0.9
  patience: 0.6
  warmth: 0.5
  idle_comment_interval: 600

# ── Avatar Overlay ──
avatar:
  enabled: true
  renderer: "electron"
  style: "anime"
  size: [130, 180]
  position: "bottom_right"
  opacity: 0.92
  theme: "dark"
  border_glow: true
  default_face: "anime_v_eyes"
  expression_hold_time: 5
  transition_speed: 300
  enable_sound_effects: true
  costume: "default"                # [NEW #22]
  costume_auto_seasonal: true       # Auto-change by season

# ── Observer ──
observer:
  enabled: true
  track_active_window: true
  anomaly_cooldown: 300
  working_hours: "09:00-23:00"
  max_session_hours: 3
  screen_vision_enabled: true       # [NEW #3]
  screen_vision_interval: 30        # Seconds between screen checks
  daily_report_time: "21:00"        # [NEW #18]

# ── Input Modes ── [NEW]
input:
  voice_enabled: true
  text_chat_enabled: true           # [NEW #1]
  hotkeys_enabled: true             # [NEW #2]
  drag_drop_enabled: true           # [NEW #17]
  hotkeys:
    toggle_chat: "ctrl+space"
    activate: "ctrl+shift+n"
    screenshot: "ctrl+shift+s"
    dictation: "ctrl+shift+d"
    focus_mode: "ctrl+shift+f"
    quick_command: "ctrl+shift+q"

# ── Notifications ── [NEW]
notifications:
  toast_enabled: true               # [NEW #4]
  sound_enabled: true
  mode: "auto"                      # auto | voice_only | toast_only | both
  quiet_hours: "23:00-07:00"        # Toast only during quiet hours

# ── Authentication ── [NEW]
auth:
  enabled: true                     # [NEW #5]
  method: "voice_id"                # voice_id | pin | face | none
  voice_id_threshold: 0.75
  pin_code: null                    # Set during first-run setup
  lock_after_idle_minutes: 30
  stranger_response: "yandere"      # How Nova reacts to strangers

# ── Clipboard Intelligence ── [NEW]
clipboard:
  enabled: true                     # [NEW #6]
  auto_detect: true
  suggest_actions: true             # "I see you copied a URL. Open it?"
  
# ── Offline Mode ── [NEW]
offline:
  enabled: true                     # [NEW #7]
  local_llm: "ollama"
  local_model: "llama3.1:8b"       # Smaller model for offline
  auto_switch: true                 # Auto-detect internet loss

# ── Conversation Continuity ── [NEW]
session:
  persist_on_shutdown: true         # [NEW #8]
  resume_on_boot: true
  save_interval: 60                 # Save state every 60 seconds

# ── Dictation ── [NEW]
dictation:
  enabled: true                     # [NEW #9]
  trigger_phrase: "start dictation"
  stop_phrase: "stop dictation"

# ── Screenshot ── [NEW]
screenshot:
  enabled: true                     # [NEW #10]
  save_path: "~/Pictures/Nova Screenshots/"
  auto_annotate: true
  share_method: "clipboard"         # clipboard | file | upload

# ── Web Search ── [NEW]
web:
  enabled: true                     # [NEW #12]
  search_engine: "google"
  auto_summarize: true
  max_results: 5

# ── Media Control ── [NEW]
media:
  enabled: true                     # [NEW #13]
  default_player: "spotify"
  voice_commands: true              # "play", "pause", "next", "volume up"

# ── Calendar ── [NEW]
calendar:
  enabled: true                     # [NEW #14]
  provider: "google"                # google | outlook
  reminder_advance: 15              # Minutes before event

# ── Language ── [NEW]
language:
  primary: "en"                     # [NEW #15]
  secondary: "hi"                   # Hindi
  mixed_mode: true                  # Understand Hinglish
  translate_on_demand: true

# ── Phone Integration ── [NEW]
phone:
  enabled: false                    # [NEW #16]
  method: "kde_connect"             # kde_connect | pushbullet
  show_notifications: true
  allow_sms_reply: false

# ── Self-Learning ── [NEW]
learning:
  enabled: true                     # [NEW #19]
  learn_from_corrections: true
  learn_preferences: true
  adapt_personality: false          # Don't auto-change personality

# ── Self-Update ── [NEW]
update:
  enabled: true                     # [NEW #20]
  auto_check: true
  check_interval: "daily"
  git_repo: null                    # Set to your repo URL

# ── System Health ── [NEW]
health:
  enabled: true                     # [NEW #21]
  monitor_cpu_temp: true
  monitor_disk_health: true
  warn_battery_below: 20
  warn_storage_below_gb: 10

# ── Smart Home ── [NEW]
smart_home:
  enabled: false                    # [NEW #23]
  provider: "home_assistant"
  url: "http://homeassistant.local:8123"

# ── Smart Replies ── [NEW]
smart_reply:
  enabled: true                     # [NEW #24]
  monitor_apps: ["Outlook", "Gmail", "Slack", "Teams"]
  auto_suggest: true
  suggestion_position: "above_avatar"

# ── Focus Mode ── [NEW]
focus:
  enabled: true                     # [NEW #25]
  default_duration: 25              # Pomodoro default
  break_duration: 5
  blocked_apps: ["Discord", "Twitter", "Reddit", "YouTube", "Instagram"]
  block_method: "minimize"          # minimize | warn | hard_block

# ── Code Assistant ──
code_assistant:
  enabled: true
  watch_paths:
    - "C:/Users/heman/projects"
    - "C:/Users/heman/Downloads/files"
  file_types: [".py", ".js", ".ts", ".java", ".cpp", ".c"]
  auto_review: true
  notify_severity: "medium"

# ── Safety ──
safety:
  blocked_commands: ["format", "rm -rf /"]
  confirm_before: ["delete", "send_email", "install", "shutdown", "restart"]
  max_commands_per_minute: 30
  log_all_actions: true

# ── Memory ──
memory:
  vector_db: "chromadb"
  max_conversation_history: 50
  enable_long_term: true

# ── Plugins ──
plugins:
  enabled: ["spotify", "weather"]
```

---

## Updated Dependencies (FINAL)

```txt
# ── LLM ──
ollama
openai
langchain>=0.2
langgraph
google-generativeai          # Gemini for vision

# ── Voice (Emotional) ──
pvporcupine                  # Wake word
openai-whisper               # Speech-to-text
edge-tts                     # Emotional TTS (primary)
sounddevice                  # Audio recording
numpy                        # Audio processing
resemblyzer                  # [NEW] Voice ID / speaker verification
librosa                      # [NEW] Audio analysis for lip-sync

# ── Optional Premium TTS ──
# elevenlabs                 # ElevenLabs API (paid, best quality)
# torch torchaudio           # For StyleTTS2 / GPT-SoVITS (local)

# ── System Control ──
pyautogui                    # Mouse & keyboard
mss                          # Screenshots
psutil                       # Process management
pyperclip                    # Clipboard
playwright                   # Browser automation
pywin32                      # Windows API
comtypes                     # COM automation
pycaw                        # Audio control
screen-brightness-control    # Display brightness
keyboard                     # [NEW] Global hotkeys

# ── Code Analysis ──
watchdog                     # File watcher
ruff                         # Python linter
pylint                       # Code analysis

# ── Memory & Learning ──
chromadb                     # Vector database
sentence-transformers        # Text embeddings

# ── UI & Avatar ──
pystray                      # System tray
Pillow                       # Image processing
# Electron (npm install in avatar/electron_app/)

# ── Notifications ──
win10toast-persist           # [NEW] Windows toast notifications
plyer                        # [NEW] Cross-platform notifications

# ── Integrations ──
google-auth google-api-python-client  # [NEW] Google Calendar
# kde-connect / pushbullet   # Phone relay

# ── API ──
fastapi
uvicorn
websockets

# ── Utilities ──
pyyaml
python-dotenv
loguru
rich
requests
beautifulsoup4               # [NEW] Web scraping for search
duckduckgo-search            # [NEW] Web search API
```

---

## Final Architecture Diagram

```mermaid
graph TD
    subgraph "🔄 Always-On Service"
        SVC["Windows Service<br/>Auto-boot"]
        HC["Health Monitor"]
        SVC -.-> HC
    end

    subgraph "🔐 Authentication"
        AUTH["Voice ID / PIN"]
    end

    subgraph "📥 Multi-Mode Input"
        VOICE["🎤 Voice<br/>Wake Word"]
        CHAT["⌨️ Text Chat<br/>Ctrl+Space"]
        HOTKEY["🔥 Hotkeys"]
        DRAG["📎 Drag & Drop"]
        DICT["📝 Dictation"]
    end

    subgraph "🧠 Brain"
        LLM["🤖 LLM Engine"]
        PLAN["📋 Task Planner"]
        LEARN["🧠 Self-Learning"]
        MEM["💾 Memory<br/>Persistent"]
    end

    subgraph "😏 Personality"
        PERS["Sarcastic Engine"]
        MOOD["Mood System"]
        DIAL["Dialogue Styles"]
    end

    subgraph "🎤 Emotional Voice"
        ETTS["Emotional TTS"]
        VSTYLE["Voice Styles<br/>15 emotions"]
        VFOX["Voice Effects<br/>Stammer, trailing~"]
        SYNC["Lip-Sync Data"]
    end

    subgraph "🎭 Anime Avatar"
        OVR["Floating Overlay"]
        EXPR["15 Anime Faces"]
        REACT["Reactive Engine"]
        COST["Costume System"]
    end

    subgraph "👁️ Observer"
        TRACK["Activity Tracker"]
        VISION["Screen Vision AI"]
        ANOM["Anomaly Detector"]
        FOCUS["Focus/Pomodoro"]
        DAILY["Daily Report"]
    end

    subgraph "🖥️ System Control"
        SYS["Windows Control"]
        DEV["Devices"]
        FILES["Files"]
        MEDIA["Media Control"]
        CLIP["Clipboard Intel"]
        HEALTH["Health Dashboard"]
    end

    subgraph "🔔 Notifications"
        TOAST["Toast Popups"]
        BUBBLE["Speech Bubbles"]
        SOUND["Sound Alerts"]
    end

    subgraph "🌐 External"
        WEB["Web Search"]
        CAL["Calendar"]
        PHONE["Phone Relay"]
        HOME["Smart Home"]
        REPLY["Smart Replies"]
    end

    SVC --> AUTH --> VOICE
    SVC --> AUTH --> CHAT
    HOTKEY --> LLM
    VOICE --> LLM
    CHAT --> LLM
    DRAG --> LLM
    DICT --> LLM

    LLM --> PLAN
    LLM --> LEARN --> MEM
    PLAN --> SYS & DEV & FILES & MEDIA & CLIP & HEALTH
    PLAN --> WEB & CAL & PHONE & HOME & REPLY

    LLM --> PERS --> MOOD --> DIAL
    DIAL --> ETTS --> VSTYLE --> VFOX --> SYNC

    MOOD --> EXPR --> OVR
    SYNC --> OVR
    REACT --> OVR
    COST --> OVR

    TRACK --> ANOM --> ETTS
    VISION --> ANOM
    FOCUS --> ETTS
    DAILY --> ETTS

    ETTS --> TOAST & BUBBLE & SOUND

    style LLM fill:#667eea,stroke:#5a67d8,color:#fff
    style ETTS fill:#ed64a6,stroke:#d53f8c,color:#fff
    style OVR fill:#9f7aea,stroke:#805ad5,color:#fff
    style AUTH fill:#f56565,stroke:#e53e3e,color:#fff
    style VISION fill:#ecc94b,stroke:#d69e2e,color:#000
    style TRACK fill:#48bb78,stroke:#38a169,color:#fff
```

---

## Build Order (Recommended Phases)

```
Phase 1 — GET HER TALKING (Week 1-2)
├── core/          → LLM brain
├── voice/         → Wake word + STT + basic TTS
└── Result: "Hey Nova" → she responds

Phase 2 — GIVE HER PERSONALITY (Week 2-3)
├── personality/   → Sarcasm, moods, dialogue
├── voice/emotional_tts → Voice matches emotions
└── Result: She sounds like an anime girl with attitude

Phase 3 — GIVE HER A FACE (Week 3-4)
├── avatar/        → Floating overlay + 15 expressions
├── reactive_engine → Real-time face reactions
└── Result: Anime girl on your screen, reacting live

Phase 4 — GIVE HER HANDS (Week 4-6)
├── system/        → File, app, device control
├── input/         → Hotkeys, chat mode, drag-drop
├── safety/        → Guardrails before she breaks things
└── Result: She can control your entire laptop

Phase 5 — GIVE HER EYES (Week 6-7)
├── observer/      → Behavior tracking, screen vision
├── code_assistant/ → Real-time bug detection
└── Result: She watches, learns, and speaks up

Phase 6 — MAKE HER PERMANENT (Week 7-8)
├── service/       → Auto-start, always-on
├── auth/          → Voice ID security
├── memory/        → Conversation persistence
├── notifications/ → Toast alerts
└── Result: She's always there, secure, remembers everything

Phase 7 — PREMIUM FEATURES (Week 8+)
├── integrations/  → Calendar, phone, smart home
├── focus mode, daily reports, smart replies
├── costume system, self-update, dictation
└── Result: A complete personal AI assistant
```

---

> [!IMPORTANT]
> **Voice is EVERYTHING.** If Nova sounds robotic, the entire illusion breaks.
> Start with Edge TTS (free, good enough) but plan to upgrade to **GPT-SoVITS** or
> **ElevenLabs** once the basics work. The emotional voice system is what separates
> a cool project from a truly magical experience.
