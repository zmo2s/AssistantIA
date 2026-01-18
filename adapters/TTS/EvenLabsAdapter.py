import asyncio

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

    import io
    import asyncio
    import pyaudio
    from pydub import AudioSegment

    class AudioOutput:
        @staticmethod
        async def play(wav_source: io.BytesIO, device_name: str = "Voicemeeter Input"):
            """
            Plays an in-memory WAV (BytesIO) through:
            🎙 Voicemeeter Input
            🎧 SteelSeries Sonar - Microphone
            🔊 Headphones
            """
            if not isinstance(wav_source, io.BytesIO):
                raise TypeError("❌ wav_source must be a BytesIO object")

            p = pyaudio.PyAudio()

            # 🔎 Find device by partial name
            def find_device_by_name(name_part):
                for i in range(p.get_device_count()):
                    dev = p.get_device_info_by_index(i)
                    if name_part.lower() in dev["name"].lower() and dev["maxOutputChannels"] > 0:
                        print(f"🎯 Using device: {dev['name']} (index={i})")
                        return i
                raise RuntimeError(f"❌ No device with '{name_part}' found")

            # 🎯 Device selection
            vm_index = find_device_by_name("Voicemeeter Input")
            sonar_index = find_device_by_name("SteelSeries Sonar - Microphone")
            headphones_index = find_device_by_name("Haut-parleurs")  # Adjust name if needed

            # 🎵 Load WAV from BytesIO
            wav_source.seek(0)
            wav = AudioSegment.from_file(wav_source, format="wav").set_channels(1)  # mono
            raw_bytes = wav.raw_data

            # ▶️ Play synchronously in background
            def _play_sync():
                print("🎧 Playing on Voicemeeter + Sonar + Headphones...")

                stream_vm = p.open(format=p.get_format_from_width(wav.sample_width),
                                   channels=1, rate=wav.frame_rate,
                                   output=True, output_device_index=vm_index)

                stream_sonar = p.open(format=p.get_format_from_width(wav.sample_width),
                                      channels=1, rate=wav.frame_rate,
                                      output=True, output_device_index=sonar_index)

                stream_hp = p.open(format=p.get_format_from_width(wav.sample_width),
                                   channels=1, rate=wav.frame_rate,
                                   output=True, output_device_index=headphones_index)

                chunk_size = 1024
                for i in range(0, len(raw_bytes), chunk_size):
                    frame = raw_bytes[i:i + chunk_size]
                    stream_vm.write(frame)
                    stream_sonar.write(frame)
                    stream_hp.write(frame)

                stream_vm.close()
                stream_sonar.close()
                stream_hp.close()

            await asyncio.to_thread(_play_sync)
            p.terminate()

            print("✨ Finished playing on all devices!")

    def synthesize1(self, str):
        client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
        audio = client.text_to_speech.convert(
            text=str,
            voice_id="6vTyAgAT8PncODBcLjRf",
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128",
        )
        # levenlabs.play(audio)
        return io.BytesIO(b"".join(audio))