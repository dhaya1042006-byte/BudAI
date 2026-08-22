import pyttsx3
import re

engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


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

    print(f"🔊 {text}")

    engine.stop()              # Clear previous speech
    engine.say(text)
    engine.runAndWait()