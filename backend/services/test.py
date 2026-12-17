
import pyaudio
import numpy as np
from openwakeword.model import Model

# Audio configuration
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK = 1280  # 80 ms of audio

# Load the wake-word model
model = Model(
    wakeword_models=["hey_jarvis"],
    inference_framework="onnx"
)

# Initialize microphone
audio = pyaudio.PyAudio()

stream = audio.open(
    format=FORMAT,
    channels=CHANNELS,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

print("Microphone is active.")
print('Say "Hey Jarvis" to test wake-word detection.')
print("Press Ctrl+C to stop.\n")

try:
    while True:
        # Read microphone audio
        audio_data = stream.read(CHUNK, exception_on_overflow=False)

        # Convert audio bytes into the format openWakeWord expects
        audio_frame = np.frombuffer(audio_data, dtype=np.int16)

        # Run wake-word prediction
        prediction = model.predict(audio_frame)

        # Get the confidence score
        score = prediction["hey_jarvis"]

        print(f"\rWake-word confidence: {score:.3f}", end="")

        if score >= 0.5:
            print("\nWake word detected!")

except KeyboardInterrupt:
    print("\nStopping microphone test...")

finally:
    stream.stop_stream()
    stream.close()
    audio.terminate()
