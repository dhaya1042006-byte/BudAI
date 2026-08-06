import sys
import openwakeword
from openwakeword.model import Model
import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
from commands.router import execute
import wave
import time
from tts.speaker import speak
from backend import ask_backend
import re

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def clean_for_speech(text):

    text = re.sub(r'https?://\S+', '', text)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = re.sub(r'`(.*?)`', r'\1', text)
    text = re.sub(r'#+\s*', '', text)
    text = re.sub(r'>', '', text)
    text = re.sub(r'[-•]', '', text)
    text = re.sub(r'\[(.*?)\]\((.*?)\)', r'\1', text)
    text = re.sub(r'[^\w\s.,?!:;\'"-]', '', text)
    text = text.replace("\n", ". ")
    text = re.sub(r'\s+', ' ', text)

    return text.strip()

SAMPLE_RATE = 16000
WAKE_BLOCK_SIZE = 1280
COMMAND_DURATION = 5
WAKE_THRESHOLD = 0.60       # Wake word sensitivity threshold
MIN_TRIGGER_COUNT = 4        # Require sustained wake word detection
SILENCE_RMS_THRESHOLD = 250  # Filter out silence/ambient noise
MAX_INACTIVE_TURNS = 2       # Auto-sleep after 2 quiet/invalid turns

WAKE_WORDS = ["hey bud", "bud", "budai", "hey budai", "hey jarvis"]

print("Loading wake-word model...")

openwakeword.utils.download_models()

wake_model = Model(
    wakeword_models=["hey_jarvis"]
)

print("Loading Whisper...")

whisper_model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

print("\n================================")
print("        🤖 BUD VOICE")
print("================================")
print("👂 Waiting for wake word...")
print("Say: Hey Bud (or Hey Jarvis)\n")


def is_audio_silent(audio, threshold=SILENCE_RMS_THRESHOLD):
    rms = np.sqrt(np.mean(audio.astype(np.float32)**2))
    return rms < threshold


def listen_for_wake_word():

    detected = False
    trigger_count = 0
    buffer = np.array([], dtype=np.int16)
    last_check_time = time.time()

    def callback(indata, frames, time_info, status):

        nonlocal detected, trigger_count, buffer, last_check_time

        if status:
            print(status)

        audio = np.squeeze(indata.copy())

        # 1. OpenWakeWord check (for hey_jarvis)
        prediction = wake_model.predict(audio)
        highest_score = max(prediction.values())

        if highest_score > WAKE_THRESHOLD:
            trigger_count += 1
            if trigger_count >= MIN_TRIGGER_COUNT:
                detected = True
                return
        else:
            trigger_count = 0

        # 2. Phrase check for "Hey Bud" / "Bud" / "BudAI"
        buffer = np.append(buffer, audio)
        if len(buffer) > 24000:  # Keep last 1.5s
            buffer = buffer[-24000:]

        now = time.time()
        if now - last_check_time > 0.8:
            last_check_time = now
            if not is_audio_silent(buffer, threshold=300):
                try:
                    with wave.open("wake.wav", "wb") as file:
                        file.setnchannels(1)
                        file.setsampwidth(2)
                        file.setframerate(SAMPLE_RATE)
                        file.writeframes(buffer.tobytes())

                    segments, _ = whisper_model.transcribe("wake.wav", language="en")
                    text = " ".join(s.text.strip().lower() for s in segments)

                    text_clean = (
                        text.replace(".", "")
                        .replace(",", "")
                        .replace("?", "")
                        .replace("!", "")
                        .strip()
                    )

                    if any(w in text_clean for w in WAKE_WORDS):
                        print(f"\n🔥 Wake phrase detected: '{text_clean}'")
                        detected = True
                except Exception:
                    pass

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
        blocksize=WAKE_BLOCK_SIZE,
        callback=callback
    ):
        while not detected:
            time.sleep(0.05)

    return detected


def record_command():

    print("🎤 Listening for your command...")

    audio = sd.rec(
        int(SAMPLE_RATE * COMMAND_DURATION),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    return audio


def transcribe(audio):

    with wave.open("command.wav", "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(SAMPLE_RATE)
        file.writeframes(audio.tobytes())

    print("🧠 Processing...")

    segments, info = whisper_model.transcribe(
        "command.wav",
        language="en"
    )

    text = " ".join(
        segment.text.strip()
        for segment in segments
    )

    # Filter common whisper silence hallucinations
    hallucinations = [
        "subtitles by", "thank you for watching", "amara.org",
        "you", "thanks for watching", "subscriber", "subscribe"
    ]
    lower_text = text.lower().strip()
    if any(h in lower_text for h in hallucinations) and len(lower_text.split()) <= 4:
        return ""

    return text


while True:

    # Wait for wake word
    listen_for_wake_word()

    print("\n🔥 WAKE WORD DETECTED!")
    speak("Yeah... How can I help you?")

    consecutive_silent_turns = 0

    # Conversation mode
    while True:

        command_audio = record_command()

        # Audio silence / energy check
        if is_audio_silent(command_audio):
            print("🤫 Silence detected.")
            consecutive_silent_turns += 1
            if consecutive_silent_turns >= MAX_INACTIVE_TURNS:
                speak("Going to sleep. Say Hey Bud when you need me.")
                break
            else:
                speak("I didn't hear anything.")
                continue

        text = transcribe(command_audio)

        text = (
            text.lower()
                .replace(".", "")
                .replace(",", "")
                .replace("?", "")
                .replace("!", "")
                .strip()
        )

        # Nothing heard or hallucinated
        if text == "":
            print("🤫 Empty or unclear transcription.")
            consecutive_silent_turns += 1
            if consecutive_silent_turns >= MAX_INACTIVE_TURNS:
                speak("Going to sleep. Say Hey Bud when you need me.")
                break
            else:
                speak("I didn't catch that.")
                continue

        # Reset silence counter on valid speech
        consecutive_silent_turns = 0

        print(f"\n🗣️ You said: {text}")

        # Exit conversation
        if text in [
            "bye",
            "goodbye",
            "sleep",
            "stop listening",
            "cancel"
        ]:
            speak("Okay. Waiting for the wake word.")
            break

        response = execute(text)

        if response is None:
            print("🤖 Thinking...")
            response = ask_backend(text)

        response = clean_for_speech(response)

        print(f"🤖 BUD: {response}")

        speak(response)

        print("\n👂 Listening for follow-up...\n")