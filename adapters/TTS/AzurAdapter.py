import io
import azure.cognitiveservices.speech as speechsdk

SPEECH_KEY = "6BD3CVQxR7tPKv5hADsdaRvEkYL6BAQ8d9AIhtOA5stQOaMkypkBJQQJ99BIAC5T7U2XJ3w3AAAYACOGzyiS"
REGION = "francecentral"

class AzurAdapter():

    def __init__(self):
        super().__init__()
        self.buffer = io.BytesIO()

    def write(self, data: bytes):
        self.buffer.write(data)
        return len(data)

    def close(self):
        pass
    def synthesize(self,text: str) -> io.BytesIO:
        print("Azur running")
        # Configure Azure
        speech_config = speechsdk.SpeechConfig(subscription=SPEECH_KEY, region=REGION)
        # fr-FR-DeniseNeural
        # en-US-NancyNeural
        speech_config.speech_synthesis_voice_name = "fr-FR-DeniseNeural"
        speech_config.set_speech_synthesis_output_format(
            speechsdk.SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3
        )

        audio_stream = AzurAdapter()
        output_stream = speechsdk.audio.PushAudioOutputStream(audio_stream)
        audio_config = speechsdk.audio.AudioOutputConfig(stream=output_stream)

        print("[TTS] Synthesizer configured")

        synthesizer = speechsdk.SpeechSynthesizer(speech_config, audio_config)
        result = synthesizer.speak_text_async(text).get()

        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            print("[TTS] Synthesis completed successfully")

        else:
            print("[TTS] ERROR:", result)
            raise RuntimeError("Azure TTS failed:", result)

        audio_stream.buffer.seek(0)
        return audio_stream.buffer

