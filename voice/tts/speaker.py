import sys
import pyttsx3
import re

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def clean_for_speech(text: str):

    text = text.replace("**", "")
    text = text.replace("*", "")
    text = text.replace("`", "")

    text = re.sub(r"^#+\s*", "", text, flags=re.MULTILINE)

    text = text.replace("•", "")
    text = text.replace("-", " ")

    text = re.sub(r"\n+", ". ", text)

    return text.strip()


def speak(text):

    text = clean_for_speech(str(text))
    if not text:
        return

    try:
        print(f"🔊 {text}")
    except Exception:
        print(f"[Bud]: {text}")

    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 170)
        engine.setProperty("volume", 1.0)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"TTS Error: {e}")