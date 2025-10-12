import io
import soundfile as sf
import sounddevice as sd
import websockets
import asyncio
import numpy as np

from domain.ports.nlp_port import Avatar

class LipSyncAdapter:

    def __init__(self, avatar : Avatar) -> None:
        self.avatar = avatar

    async def play(self,audio_bytes):
        try:
            uri = "ws://127.0.0.1:8001"
            async with websockets.connect(uri) as websocket:
                if await self.avatar.authenticate(websocket):
                    print("✅ Connecté à VTube Studio")
                    await self.play_wav_and_sync(websocket, audio_bytes)
                else:
                    print("❌ Authentification échouée")
        except Exception as e:
            print(f"❌ Erreur WebSocket : {e}")

    async def play_wav_and_sync(self,websocket, wav_stream: io.BytesIO):
        print("test1231")
        wav_stream.seek(0)
        print(type(wav_stream))
        data, samplerate = sf.read(wav_stream)
        chunk_duration = 0.05  # 50 ms
        chunk_size = int(chunk_duration * samplerate)


        # Lance la lecture audio complète en tâche parallèle
        sd.play(data, samplerate)

        # Découpe et envoie les volumes synchronisés
        for i in range(0, len(data), chunk_size):
            chunk = data[i:i+chunk_size]

            # Calcule le volume RMS
            volume = np.sqrt(np.mean(chunk**2))

            # Envoie à VTube Studio
            await self.avatar.sendVolume(websocket, volume)

            # Synchronise avec la durée réelle du chunk
            await asyncio.sleep(chunk_duration)

        sd.wait()  # Attends que la lecture soit finie