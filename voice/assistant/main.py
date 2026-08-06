from bud import listen_for_wake_word
from bud import record_command
from stt.whisper import transcribe
from tts.speaker import speak


while True:

    if listen_for_wake_word():

        speak("Yes, I am listening")

        record_command()

        command = transcribe("command.wav")

        print("You:", command)

        speak("You said " + command)