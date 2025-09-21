import websockets
from dotenv import load_dotenv

PLUGIN_NAME = "CustomLipsyncPlugin"
# "WavLipSync"
PLUGIN_DEV = "Leonard Antonin"
uri = "ws://127.0.0.1:8001"
TOKEN_FILE = "vtubestudio_token.json"
load_dotenv()
from elevenlabs.client import ElevenLabs
import os
from dotenv import load_dotenv


PLUGIN_DEV = "Leonard Antonin"
uri = "ws://127.0.0.1:8001"
TOKEN_FILE = "vtubestudio_token.json"
load_dotenv()
import json
import uuid

import io

class EvenLabsAdapter():
    def __init__(self):
        pass


    def synthesize(self, str):
        client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
        audio = client.text_to_speech.convert(
            text=str,
            voice_id="6vTyAgAT8PncODBcLjRf",
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128",
        )
        # levenlabs.play(audio)
        return io.BytesIO(b"".join(audio))