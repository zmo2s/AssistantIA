import asyncio
import pyaudio
from pydub import AudioSegment
import os

class AudioOutput:
    async def play(wav_path, device_name: str = "Voicemeeter Input"):
        """
        Plays a WAV file as if it were coming from the microphone
        by sending it to a virtual device (Voicemeeter Input),
        AND also to SteelSeries Sonar - Microphone so you can hear it.
        """
        wav_path = r"C:\Users\anto9\PycharmProjects\pythonProject3\output.wav"
        device_name: str = "Voicemeeter Input"

        if not os.path.exists(wav_path):
            raise FileNotFoundError(f"❌ File not found: {wav_path}")

        p = pyaudio.PyAudio()

        # 🔎 Find device index
        def find_device_by_name(name_part):
            for i in range(p.get_device_count()):
                dev = p.get_device_info_by_index(i)
                if name_part.lower() in dev["name"].lower() and dev["maxOutputChannels"] > 0:
                    print(f"✅ Using device: {dev['name']} (index={i})")
                    return i
            raise RuntimeError(f"No device found containing '{name_part}'")

        # 🎚️ Find Voicemeeter and SteelSeries Sonar devices
        vm_index = find_device_by_name(device_name)
        sonar_index = find_device_by_name("SteelSeries Sonar - Microphone")

        # 🎵 Load WAV
        wav = AudioSegment.from_wav(wav_path).set_channels(1)  # force mono
        raw_bytes = wav.raw_data



        

        # 🟢 Run blocking playback in background thread
        def _play_sync():
            stream_vm = p.open(
                format=p.get_format_from_width(wav.sample_width),
                channels=1,
                rate=wav.frame_rate,
                output=True,
                output_device_index=vm_index
            )
            stream_sonar = p.open(
                format=p.get_format_from_width(wav.sample_width),
                channels=1,
                rate=wav.frame_rate,
                output=True,
                output_device_index=sonar_index
            )

            chunk_size = 1024
            for i in range(0, len(raw_bytes), chunk_size):
                data = raw_bytes[i:i + chunk_size]
                stream_vm.write(data)
                stream_sonar.write(data)

            stream_vm.stop_stream();
            stream_vm.close()
            stream_sonar.stop_stream();
            stream_sonar.close()

        await asyncio.to_thread(_play_sync)
        print("✅ WAV finished playing to Voicemeeter + SteelSeries Sonar - Microphone")


# -------------------------
# Example usage
# -------------------------
if __name__ == "__main__":
    # Full path to your WAV file
    wav_file = r"C:\Users\anto9\PycharmProjects\pythonProject3\voix.wav"
    asyncio.run(AudioOutput.play(wav_file))
