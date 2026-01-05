import sounddevice as sd
import numpy as np
import soundfile as sf
import time

def record_audio(filename="input.wav", silence_limit=5):
    fs = 44100
    block_duration = 0.2
    block_size = int(fs * block_duration)

    audio = []
    silence_time = 0
    started = False
    noise_levels = []

    print("🎤 Preparing microphone...")
    with sd.InputStream(channels=1, samplerate=fs) as stream:
        for _ in range(int(1 / block_duration)):   # 1 second noise sample
            data, _ = stream.read(block_size)
            noise_levels.append(np.linalg.norm(data) / len(data))

    noise_floor = np.mean(noise_levels)
    threshold = noise_floor * 2.5

    print("🎤 Speak now...")

    def callback(indata, frames, time_info, status):
        nonlocal silence_time, started

        volume = np.linalg.norm(indata) / frames
        audio.append(indata.copy())

        if volume > threshold:
            started = True
            silence_time = 0
        else:
            if started:
                silence_time += block_duration

    with sd.InputStream(callback=callback, channels=1, samplerate=fs):
        while True:
            time.sleep(block_duration)
            if started and silence_time >= silence_limit:
                break

    audio_data = np.concatenate(audio, axis=0)
    sf.write(filename, audio_data, fs)
    print("✅ Recording stopped after silence")




