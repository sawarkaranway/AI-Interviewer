from record import record_audio
from stt import listen_and_transcribe
from tts import speak
from brain import think

first = think()
print("🤖 AI:", first)
speak(first)

while True:
    record_audio()
    user_text = listen_and_transcribe("input.wav")

    if not user_text.strip():
        print("🤫 No speech detected. Try again.")
        continue

    print("👤 You:", user_text)

    ai_reply = think(user_text)
    print("🤖 AI:", ai_reply)
    speak(ai_reply)

