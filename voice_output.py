import threading

import pyttsx3


_speech_lock = threading.Lock()


def _pick_female_voice(engine) -> None:
    """Prefer a female-sounding voice when available for a more natural assistant tone."""
    try:
        voices = engine.getProperty("voices") or []
        for voice in voices:
            name = (voice.name or "").lower()
            if any(keyword in name for keyword in ("female", "zira", "samantha", "susan", "jenny", "aria", "emma", "voice2")):
                engine.setProperty("voice", voice.id)
                return
    except Exception:
        pass


def speak(text: str) -> None:
    """Speak a concise answer through the computer's installed Windows voice."""
    def run_voice() -> None:
        with _speech_lock:
            engine = pyttsx3.init()
            _pick_female_voice(engine)
            engine.setProperty("rate", 175)
            engine.setProperty("volume", 1.0)
            engine.say(text[:1_500])
            engine.runAndWait()
            engine.stop()

    threading.Thread(target=run_voice, daemon=False).start()
