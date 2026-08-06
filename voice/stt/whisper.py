from faster_whisper import WhisperModel
import wave

print("Loading Whisper model...")

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

print("Whisper ready.")


def transcribe(audio_file):

    segments, info = model.transcribe(
        audio_file,
        language="en"
    )

    text = " ".join(segment.text for segment in segments)

    return text.strip()