import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 165)

    voices = engine.getProperty("voices")
    for v in voices:
        if "india" in v.name.lower() or "english" in v.name.lower():
            engine.setProperty("voice", v.id)
            break

    engine.say(text)
    engine.runAndWait()
    engine.stop()

