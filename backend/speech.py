import asyncio
import edge_tts
import tempfile
import os
import pygame

VOICE = "en-GB-ThomasNeural"

async def generate_speech(text, output_file):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(output_file)

def speak(text):
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        output_file = f.name

    try:
        asyncio.run(generate_speech(text, output_file))

        if not pygame.mixer.get_init():
            pygame.mixer.init()

        pygame.mixer.music.load(output_file)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

    finally:
        if pygame.mixer.get_init():
            pygame.mixer.music.unload()

        if os.path.exists(output_file):
            os.remove(output_file)
