
import speech_recognition as sr
from speech import speak


class SpeechService:

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    def calibrate(self):
        """Calibrate the microphone to ambient noise."""

        with self.microphone as source:
            print("Calibrating microphone...")
            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )


    def listen(self):
        """Listen for speech and return recognized text."""
        with self.microphone as source:
            print("Listening...")

            audio = self.recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=20
            )

        try:
            command = self.recognizer.recognize_google(audio)
            return command.lower()

        except sr.UnknownValueError:
            return ""

        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            return ""

    def speak(self, message: str):
        """Convert text into spoken audio."""

        speak(message)
