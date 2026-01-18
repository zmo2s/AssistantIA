import asyncio
from queue import Queue
import threading
import io
from pydub import AudioSegment
class VoiceAssistant:
    def __init__(self, nlp, avatar, listener, tts,audio):
        self.nlp = nlp
        self.avatar = avatar
        self.listener = listener
        self.tts = tts
        self.audio = audio
        self.queue = Queue()
        self.wake_word = ""

    def save_wav_from_bytesio(self, wav_stream: io.BytesIO, filename: str):
        wav_stream.seek(0)
        data = wav_stream.read()

        # Check if data already looks like a WAV file (starts with "RIFF")
        if data.startswith(b"RIFF"):
            with open(filename, "wb") as f:
                f.write(data)
            print(f"✅ Saved WAV to {filename} (already proper WAV)")
        else:
            # Try to decode with pydub/ffmpeg (works for MP3, OGG, etc.)
            audio = AudioSegment.from_file(io.BytesIO(data))
            audio.export(filename, format="wav")
            print(f"✅ Converted and saved to WAV: {filename}")

    def mic_listener(self):
        while True:
            phrase = self.listener.listen_and_transcribe()
            if phrase and self.wake_word.lower() in phrase.lower():
                print("✅ Wake word detected")
                self.queue.put(phrase)

    async def processor(self):
        while True:
            phrase = await asyncio.to_thread(self.queue.get)
            if not phrase.strip():
                print("❌ Phrase vide, ignorée")
                continue

            reply = self.nlp.ask(phrase)
            audio_bytes = self.tts.synthesize(reply)
            self.save_wav_from_bytesio(audio_bytes, "output.wav")

            print(audio_bytes)
            await self.audio.play(audio_bytes)



            self.queue.task_done()

    async def run(self):
        threading.Thread(target=self.mic_listener, daemon=True).start()
        await self.processor()
