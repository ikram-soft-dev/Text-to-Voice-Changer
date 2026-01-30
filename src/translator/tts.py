"""TTS helpers extracted from `app.py`.

Provides two simple backends:
- Google TTS (`gTTS`) which returns an in-memory mp3 buffer
- System TTS (`pyttsx3`) which synthesizes to a temp file and returns bytes

These functions are intentionally small and return `io.BytesIO` objects
so the caller (for example a Streamlit app) can call `st.audio()` on them.
"""
from typing import Optional
import io
import tempfile
import os

try:
    from gtts import gTTS
except Exception:
    gTTS = None

try:
    import pyttsx3
except Exception:
    pyttsx3 = None

_ENGINE = None

def init_tts():
    """Lazily initialize and return a `pyttsx3` engine (if available)."""
    global _ENGINE
    if pyttsx3 is None:
        return None
    if _ENGINE is None:
        _ENGINE = pyttsx3.init()
    return _ENGINE


def generate_speech_gtts(text: str, lang: str = "en", accent: str = "com", slow: bool = False) -> Optional[io.BytesIO]:
    """Return speech audio as `io.BytesIO` using `gTTS`.

    If `gTTS` isn't installed this returns None.
    """
    if gTTS is None:
        return None
    buf = io.BytesIO()
    tts = gTTS(text, lang=lang, tld=accent, slow=slow)
    tts.write_to_fp(buf)
    buf.seek(0)
    return buf


def generate_speech_pyttsx3(text: str, voice_type: str = "female", rate: int = 150) -> Optional[io.BytesIO]:
    """Synthesize speech using `pyttsx3` and return an in-memory mp3 buffer.

    Returns None if `pyttsx3` is unavailable or synthesis fails.
    """
    engine = init_tts()
    if engine is None:
        return None
    try:
        voices = engine.getProperty('voices')
        if voice_type == "male" and len(voices) > 0:
            engine.setProperty('voice', voices[0].id)
        elif voice_type == "female" and len(voices) > 1:
            engine.setProperty('voice', voices[1].id)
        engine.setProperty('rate', rate)
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        temp_file.close()
        engine.save_to_file(text, temp_file.name)
        engine.runAndWait()
        with open(temp_file.name, 'rb') as f:
            audio_bytes = f.read()
        os.unlink(temp_file.name)
        return io.BytesIO(audio_bytes)
    except Exception:
        return None
