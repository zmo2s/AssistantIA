import asyncio
from queue import Queue
import threading

class VoiceAssistant:
    def __init__(self, nlp, avatar, listener, tts,audio):
        self.nlp = nlp
        self.avatar = avatar
        self.listener = listener
        self.tts = tts
        self.audio = audio
        self.queue = Queue()
        self.wake_word = "Sophie"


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
            await self.audio.play(audio_bytes)



            self.queue.task_done()

    async def run(self):
        threading.Thread(target=self.mic_listener, daemon=True).start()
        await self.processor()
