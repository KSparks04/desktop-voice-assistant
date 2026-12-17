
import pyaudio
import numpy as np
from openwakeword.model import Model


class WakeWordService:

    def __init__(self, threshold=0.7):
        self.threshold = threshold
        self.model = Model(
            wakeword_models=["hey_jarvis"],
            inference_framework="onnx"
        )

        self.audio = pyaudio.PyAudio()
        self.stream = None

    def wait_for_wake_word(self):
        """Wait until the configured wake word is detected."""

        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=1280
        )

        print('Waiting for "Hey Jarvis"...')

        try:
            while True:
                audio_data = self.stream.read(
                    1280,
                    exception_on_overflow=False
                )

                audio_frame = np.frombuffer(
                    audio_data,
                    dtype=np.int16
                )

                prediction = self.model.predict(audio_frame)
                score = prediction["hey_jarvis"]

                print(f"\rConfidence: {score:.4f}", end="")

                if score >= self.threshold:
                    print("\nWake word detected!")
                    return True

        finally:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None

    def close(self):
        """Release PyAudio resources."""
        self.audio.terminate()
