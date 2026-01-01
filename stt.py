import whisper
import os

model = whisper.load_model("base")

def listen_and_transcribe(audio_file):
    os.environ["PATH"] += os.pathsep + os.getcwd()
    result = model.transcribe(audio_file)
    return result["text"]

