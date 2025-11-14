import asyncio

from adapters.TTS.AzurAdapter import AzurAdapter
from adapters.audio.AudioOutput import AudioOutput
from adapters.nlp.openai_adapter import OpenAIAdapter
from adapters.TTS.EvenLabsAdapter import EvenLabsAdapter
from adapters.audio.VoiceListener import VoiceListener
from adapters.lypsync_adapter.LipSyncAdapter import LipSyncAdapter
from adapters.avatar.vtubeStudio_adapter import VtubeStudioAdapter
from application.use_cases.voice_assistant import VoiceAssistant

if __name__ == "__main__":
    mode = 4
    if mode == 0:
        nlp = OpenAIAdapter()
        avatar = VtubeStudioAdapter()
        listener = VoiceListener()
        tts = AzurAdapter()
        audio = LipSyncAdapter(avatar)

        service = VoiceAssistant(nlp, avatar, listener, tts,audio)

        try:
            asyncio.run(service.run())
        except KeyboardInterrupt:
            print("🛑 Stopped manually.")
    if mode == 1:
        nlp = OpenAIAdapter()
        avatar = None
        listener = VoiceListener()
        tts = EvenLabsAdapter()
        audio = AudioOutput()

        service = VoiceAssistant(nlp, avatar, listener, tts, audio)

        try:
            asyncio.run(service.run())
        except KeyboardInterrupt:
            print("🛑 Stopped manually.")

    if mode == 2:
        nlp = OpenAIAdapter()
        avatar = None
        listener = VoiceListener()
        tts = AzurAdapter()
        audio = AudioOutput()

        service = VoiceAssistant(nlp, avatar, listener, tts, audio)

        try:
            asyncio.run(service.run())
        except KeyboardInterrupt:
            print("🛑 Stopped manually.")


    if mode == 4:
        nlp = OpenAIAdapter()
        avatar = VtubeStudioAdapter()
        listener = VoiceListener()
        tts = AzurAdapter()
        audio = LipSyncAdapter(avatar)

        service = VoiceAssistant(nlp, avatar, listener, tts,audio)

        try:
            asyncio.run(service.run())
        except KeyboardInterrupt:
            print("🛑 Stopped manually.")




