import wave
import io
import pyaudio

class AudioOutput:
    def __init__(self, device_index=None):
        self.p = pyaudio.PyAudio()
        self.device_index = device_index
        print("works")

    def play(self, audio_bytes):
        # assuming audio_bytes is a WAV buffer
        wf = wave.open(io.BytesIO(audio_bytes), 'rb')

        stream = self.p.open(
            format=self.p.get_format_from_width(wf.getsampwidth()),
            channels=wf.getnchannels(),
            rate=wf.getframerate(),
            output=True,
            output_device_index=self.device_index  # 👈 route to VB-Cable
        )

        data = wf.readframes(1024)
        while data:
            stream.write(data)
            data = wf.readframes(1024)

        stream.stop_stream()
        stream.close()